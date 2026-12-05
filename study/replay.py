"""Re-run the archived server with frozen page inputs and recorded language-model replies."""
import argparse
from collections import Counter, deque
from itertools import combinations
import json
from pathlib import Path
import sys
from types import SimpleNamespace
from unittest.mock import patch

import numpy as np
from fastapi.testclient import TestClient
from sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))


def read(path):
    return json.loads((HERE / path).read_text(encoding="utf-8"))


def pairs(labels):
    return {(i, j) for i, j in combinations(range(len(labels)), 2)
            if labels[i] >= 0 and labels[i] == labels[j]}


class Encoder:
    def __init__(self, model):
        self.model = model

    def encode(self, texts):
        assert texts == self.texts
        if self.model is None:
            return self.vectors.copy()
        computed = self.model.encode(texts)
        np.testing.assert_allclose(computed, self.vectors, atol=2e-6, rtol=2e-5)
        return computed


class RecordedMessages:
    def __init__(self):
        self.calls = deque()
        self.check_calls = False

    def create(self, **request):
        if self.check_calls:
            record = self.calls.popleft()
            assert request["model"] == "gpt-3.5-turbo"
            replayed = dict(request, model=record["request"]["model"])
            assert replayed == record["request"], "모델에 전달되는 요청문이 달라졌습니다."
            response = record["content"]
        else:
            response = "검사용 이름"
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=response))])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", help="고정 버전 all-MiniLM-L6-v2의 로컬 디렉터리")
    args = parser.parse_args()
    model = None
    if args.model:
        import torch
        from sentence_transformers import SentenceTransformer
        torch.set_num_threads(1)
        torch.set_num_interop_threads(1)
        model = SentenceTransformer(args.model, device="cpu")
        saved = read("web10/tokens.json")
        pages = read("web10/pages.json")
        texts = [p["display_title"] + " " + p["summary"] for p in pages]
        encoding = model.tokenizer(texts, truncation=False, return_offsets_mapping=True)
        assert [len(ids) for ids in encoding["input_ids"]] == saved["input_token_counts_including_special_tokens"]
        for key in ("figure4", "figure6_and_9"):
            quote = saved[key]["quote"]
            begin = texts[2].index(quote)
            end = begin + len(quote)
            ids = [i + 1 for i, (a, b) in enumerate(encoding["offset_mapping"][2]) if a < end and b > begin]
            assert [ids[0], ids[-1]] == saved[key]["token_span_1based"]
    encoder, messages = Encoder(model), RecordedMessages()
    client = SimpleNamespace(chat=SimpleNamespace(completions=messages))
    dependencies = {
        "openai": SimpleNamespace(OpenAI=lambda **opts: client),
        "backend.config": SimpleNamespace(OPENAI_API_KEY="offline"),
        "sentence_transformers": SimpleNamespace(SentenceTransformer=lambda name: encoder),
    }
    sys.modules.update(dependencies)
    from backend.main import app
    import backend.main as server

    route = TestClient(app)
    def cluster(items, vectors, expected):
        encoder.texts = [item["title"] + " " + item["summary"] for item in items]
        encoder.vectors = vectors
        res = route.post("/cluster", json={"items": items})
        res.raise_for_status()
        data = res.json()
        assert data["clusters"] == [dict(id=row["id"], cluster=k) for row, k in zip(items, expected, strict=True)]
        return data["categories"]

    web = read("web10/pages.json")
    messages.calls.extend(read("web10/prompts.json"))
    messages.check_calls = True
    for row in web:
        res = route.post("/generate_title", json={"title": row["page_title"], "summary": row["summary"]})
        res.raise_for_status()
        assert res.json()["title"] == row["display_title"]
    def web_items(field):
        return [dict(id=r["id"], title=r[field], summary=r["summary"]) for r in web]

    labels = [r["cluster"] for r in web]
    names = cluster(web_items("display_title"), np.load(HERE / "web10/display.npy"), labels)
    assert not messages.calls
    for record in read("web10/categories.json"):
        key = record["cluster"]
        assert names[str(key)] == record["raw_name"]
        assert [r["id"] for r in web if r["cluster"] == key][:5] == record["input_ids"]
    messages.check_calls = False
    original = [r["original_title_cluster"] for r in web]
    cluster(web_items("page_title"), np.load(HERE / "web10/original.npy"), original)
    print("표 2: 제안 제목 10건, 두 카테고리명과 명명 입력 일치. 원래 제목 조건도 일치.")

    items = read("examples30/items.json")["items"]
    labels = read("examples30/assignments.json")
    with np.load(HERE / "examples30/vectors.npz") as archive:
        encoder.vectors = archive["first9"]
        encoder.texts = [r["title"] + " " + r["summary"] for r in items[:9]]
        try:
            route.post("/cluster", json={"items": items[:9]})
        except ValueError as exc:
            assert "n_components=10" in str(exc) and "9" in str(exc), str(exc)
        else:
            raise AssertionError("아홉 문서에 PCA 10성분을 적용할 수 없어야 합니다.")
        cluster(items[:10], archive["first10"], labels["first10"])
        cluster(items, archive["all30"], labels["all30"])
        original_umap = server.umap.UMAP
        def two_dimensions(**options):
            return original_umap(**dict(options, n_components=2))
        with patch.object(server.umap, "UMAP", two_dimensions):
            cluster(items, archive["all30"], labels["dimensions2"])

    before, after = pairs(labels["first10"]), pairs(labels["all30"][:10])
    changes = pairs(labels["all30"]) ^ pairs(labels["dimensions2"])
    assert (len(before - after), len(after - before), len(changes)) == (5, 5, 104)
    topics = read("examples30/topics.json")["items"]
    assert [t["id"] for t in topics] == [r["id"] for r in items]
    for key in ("reference_topic", "alternate_topic"):
        truth = [t[key] for t in topics]
        for dimension, column in [("2", "dimensions2"), ("20", "all30")]:
            ref = read("examples30/metrics.json")["results"][key]["by_dimension"][dimension]
            assert abs(adjusted_rand_score(truth, labels[column]) - ref["ari"]) < 1e-9
            assert abs(normalized_mutual_info_score(truth, labels[column]) - ref["nmi_arithmetic"]) < 1e-9
    print("표 5·6: 기존 45쌍 중 이탈 5쌍·합류 5쌍. 2차원·20차원 간 104쌍 변동. 기준·대안 주제의 ARI와 NMI 모두 일치.")
    print("표 7: 군집별 주제 분포")
    for group in sorted(set(labels["all30"])):
        subset = [t for t, k in zip(topics, labels["all30"]) if k == group]
        print(group, dict(Counter(t["reference_topic"] for t in subset)), "명명 입력 ID", [t["id"] for t in subset[:5]])

if __name__ == "__main__":
    main()
