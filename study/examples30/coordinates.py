"""Compare the documented UMAP output dimensions in the currently installed environment."""
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path

import numpy as np
from hdbscan import HDBSCAN
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from umap import UMAP

here = Path(__file__).resolve().parent
with np.load(here / "vectors.npz") as archive:
    x = PCA(n_components=10, random_state=42).fit_transform(StandardScaler().fit_transform(archive["all30"]))
together = {}
for size in (2, 20):
    coords = UMAP(n_neighbors=15, min_dist=0, metric="cosine", n_components=size, init="random", random_state=42).fit_transform(x)
    labels = HDBSCAN(min_cluster_size=3, min_samples=1, metric="euclidean").fit_predict(coords)
    together[size] = {(i, j) for i, j in combinations(range(len(labels)), 2) if labels[i] >= 0 and labels[i] == labels[j]}
changed = len(together[2] ^ together[20])
print("UMAP", version("umap-learn"), "NumPy", version("numpy"), "scikit-learn", version("scikit-learn"), "변동", changed, "/ 435쌍")
archive = json.loads((here / "version-comparison.json").read_text())
for name, run in archive["runs"].items():
    if all(version(k) == v for k, v in run["packages"].items()):
        expected = archive["within_environment_2_vs_20"][name]
        if expected["available"]:
            assert changed == expected["changed"]
            print("보관된 같은 버전의 결과와 일치합니다.")
