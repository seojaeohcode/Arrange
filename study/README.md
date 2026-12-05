# 북마크 제목 생성 및 군집화 시스템 · 실험 자료

캡스톤에서 개발한 A!rrange가 저장 시점에 한 페이지의 제목을 제안하고, 정리 시점에 목록 전체의 소속과 카테고리명을 정하는 과정을 담았다. 졸업논문의 각 그림과 표에 사용한 자료는 다음과 같다.

| 논문 | 무엇을 비교했는가 | 확인할 자료 |
| --- | --- | --- |
| 그림 3–6·9–10, 표 2 | 실제 웹페이지 열 편을 저장한 뒤 같은 목록을 정리했다. 원래 제목과 제안 제목으로 각각 정리한 결과도 비교했다. | [주소·제목·요약·소속](web10/pages.json), [제목·명명 요청과 실제 반환 문구](web10/prompts.json), [군집별 이름과 명명 입력 ID](web10/categories.json), [‘헬로 월드’를 다시 연 기록](web10/reopen.json) |
| 그림 7–8 | 별도의 파이썬 자습서 한 편에서 요약에 쓰일 문장을 골랐다. 제목 요청문에서 원래 제목과 요약이 들어간 위치도 확인했다. | [해당 자습서](https://docs.python.org/ko/3/tutorial/controlflow.html), [문장 수·순위 검증값과 요약](tutorial/expected.json), [현재 탭 저장·가져오기·제목 요청의 입력](tutorial/inputs.json) |
| 그림 11, 표 3–4 | 캡스톤의 제목 생성 실험은 원문·요약과 KoGPT 미세조정 여부를, 군집화 실험은 제목·요약·태그의 일곱 조합을 비교했다. 수치는 2025년 발행 논문의 표 2·6에서 가져왔다. | [발행 논문](https://doi.org/10.30693/SMJ.2025.14.10.16), [제목 생성 원표 수치](kci-table-2.csv), [군집화 원표 수치](kci-table-6.csv) |
| 표 5–7 | 서버 사용 설명서의 예시 30건 중 앞 10건과 전체 30건을 각각 군집화했다. 같은 30건에 대해서는 UMAP 출력 차원과 주제별 분포를 비교했다. | [당시 README의 입력](https://github.com/seojaeohcode/Arrange/blame/9c9a777/README.md#L61), [식별자·제목·요약](examples30/items.json), [조건별 소속](examples30/assignments.json), [주제 판독 근거](examples30/topics.json), [지표](examples30/metrics.json) |

논문 도판  [그림 4](figures/04.png) · [그림 5](figures/05.png) · [그림 6](figures/06.png) · [그림 7](figures/07.png) · [그림 8](figures/08.png) · [그림 9](figures/09.png) · [그림 10](figures/10.png) · [그림 11](figures/11.png)

## 그림 3의 열 편

저장 순서와 북마크 식별자(ID)는 아래와 같다. 제안 제목과 요약을 군집화에 입력했다. 주소는 원문을 다시 열 때 사용한다. 이름을 짓는 단계에서는 같은 군집에서 저장 순서상 앞선 최대 다섯 글을 선택한다.

| ID | 실제 저장한 페이지 | 목록의 표시 제목 | 군집 | 이름 생성에 사용 |
| ---: | --- | --- | ---: | --- |
| 0 | [Git - Git 설치](<https://git-scm.com/book/ko/v2/%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0-Git-%EC%84%A4%EC%B9%98>) | Git 설치와 기초 이해하기 | 1 | 사용 |
| 1 | [8. 에러와 예외](<https://docs.python.org/ko/3/tutorial/errors.html>) | 예외 처리와 에러 관리 방법 | 0 | 사용 |
| 2 | [헬로 월드 - GitHub 문서](<https://docs.github.com/ko/get-started/using-github/hello-world>) | GitHub 끌어오기 요청과 병합 과정 설명 | 1 | 사용 |
| 3 | [Git - 수정하고 저장소에 저장하기](<https://git-scm.com/book/ko/v2/Git%EC%9D%98-%EA%B8%B0%EC%B4%88-%EC%88%98%EC%A0%95%ED%95%98%EA%B3%A0-%EC%A0%80%EC%9E%A5%EC%86%8C%EC%97%90-%EC%A0%80%EC%9E%A5%ED%95%98%EA%B8%B0>) | Git 파일 상태 관리 방법 | 1 | 사용 |
| 4 | [5. 자료 구조](<https://docs.python.org/ko/3/tutorial/datastructures.html>) | 리스트 컴프리헨션 활용 방법 | 0 | 사용 |
| 5 | [새 리포지토리 만들기 - GitHub 문서](<https://docs.github.com/ko/repositories/creating-and-managing-repositories/creating-a-new-repository>) | 새 리포지토리 만들기 방법 | 1 | 사용 |
| 6 | [Git - 되돌리기](<https://git-scm.com/book/ko/v2/Git%EC%9D%98-%EA%B8%B0%EC%B4%88-%EB%90%98%EB%8F%8C%EB%A6%AC%EA%B8%B0>) | Git 명령어로 되돌리기 방법 설명 | 1 | 사용 |
| 7 | [6. 모듈](<https://docs.python.org/ko/3/tutorial/modules.html>) | 모듈 임포트 방법과 사용법 | 0 | 사용 |
| 8 | [끌어오기 요청 만들기 - GitHub 문서](<https://docs.github.com/ko/pull-requests/how-tos/create-pull-requests/creating-a-pull-request>) | 끌어오기 요청 만들기 방법 안내 | 1 | 미사용 |
| 9 | [Git - 커밋 히스토리 조회하기](<https://git-scm.com/book/ko/v2/Git%EC%9D%98-%EA%B8%B0%EC%B4%88-%EC%BB%A4%EB%B0%8B-%ED%9E%88%EC%8A%A4%ED%86%A0%EB%A6%AC-%EC%A1%B0%ED%9A%8C%ED%95%98%EA%B8%B0>) | Git 히스토리 조회 명령어와 옵션 | 1 | 미사용 |

군집 0의 이름은 ‘파이썬 프로그래밍 기초 문법과 활용법’, 군집 1은 ‘분산형 버전 관리 시스템과 깃 활용법’이다. 그림에서 테두리로 표시한 ID 2 ‘헬로 월드’의 제안 제목은 ‘GitHub 끌어오기 요청과 병합 과정 설명’이다. 이름의 원래 띄어쓰기는 모델 응답 파일에 보존했다. [그림 3](fig3/figure3.png) · [정리 직전 화면](fig3/before.png) · [정리 직후 화면](fig3/after.png)

개발 당시 제목과 이름에 지정한 모델은 GPT-3.5-turbo였다. 위 열 편을 저장한 실행에서는 제목에 GPT-4o mini, 이름에 GPT-4.1 mini를 사용했다. 저장한 모델 버전과 요청문은 [호출 기록](web10/prompts.json)에 있다. 이름은 소속이 정해진 뒤에 생성한다. 제안 제목은 군집화 입력에도 사용하므로 다른 제목이 반환되면 소속까지 달라질 수 있다. [서버 구현](../backend/main.py) · [제목 요청문](../backend/services.py)

## 재현 방법

저장소를 내려받아 최상위 폴더에서 실행한다. 요약은 당시 저장한 HTML에서 다시 추출해 실제 저장값과 대조한 본문을 사용한다. 웹사이트의 현재 내용을 읽으면 문서가 바뀌어 다른 요약이 나올 수 있다. 각 문서의 URL, 당시 HTML과 재현용 본문의 SHA-256은 [페이지 기록](web10/pages.json)에 있다.

**1. 문장 추출과 요약.** Node.js 24에서 확장 프로그램의 요약 함수를 그대로 실행한다. 열 편의 요약 전문과 별도 자습서의 294개 후보 문장·선택한 여덟 문장·915자 요약을 대조한다.

```bash
node study/summaries.mjs
```

**2. 제목·소속·이름.** 기준 환경은 Linux x86-64, Python 3.12, CPU다. 아래 명령은 저장한 문서 벡터를 사용해 원래 서버의 표준화 → PCA 10성분 → UMAP 20차원 → HDBSCAN을 다시 계산한다. 표 6의 비교 조건에서는 UMAP 출력만 2차원으로 바꾼다. 제목과 이름에는 실제 요청문과 일치하는지 확인한 뒤 보관된 모델 응답을 사용한다. 따라서 API 키나 유료 호출 없이 제안 제목, 이름의 입력, 군집 배정 및 표 5–7을 대조할 수 있다.

```bash
python3.12 -m venv .venv
. .venv/bin/activate
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.6.0+cpu
python -m pip install -r study/requirements.txt
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 python study/replay.py
```

문서 벡터도 다시 만들려면 같은 환경에서 아래 명령을 실행한다. 고정 버전의 공개 모델을 한 번 내려받아 사용한다. 입력 텍스트에서 다시 계산한 벡터를 보관값과 비교하고, ‘헬로 월드’의 1,240토큰과 그림 4에 인용된 구절의 위치(93–145번째 토큰)도 대조한다. [임베딩 모델](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2/tree/1110a243fdf4706b3f48f1d95db1a4f5529b4d41) · [토큰 범위](web10/tokens.json)

```bash
huggingface-cli download sentence-transformers/all-MiniLM-L6-v2 --revision 1110a243fdf4706b3f48f1d95db1a4f5529b4d41 --local-dir .models/minilm
OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 python study/replay.py --model .models/minilm
```

**3. 그림 3을 다시 조립하기.** 두 화면의 목록과 별도로 촬영한 탭·주소창을 조합한다. 원래 정리 후 화면과 카테고리명의 띄어쓰기를 적용한 화면을 함께 보관했다. Pillow와 Noto Sans CJK Bold가 설치된 Linux에서 `python study/fig3/compose.py`를 실행하면 [논문에 사용한 PNG](fig3/figure3.png)를 생성한다.

## 예시 30건의 해석

표 5–7의 입력은 개발팀이 미리 작성한 식별자·제목·요약이다. 위 열 편처럼 URL에서 본문을 가져오는 단계는 없다. [30건의 제목·요약과 나중에 조사한 참고 URL](../README.md#bookmarks)에서 둘을 구분해 확인할 수 있다. 표 5에서는 10건에서 30건으로 늘린 뒤, 처음 열 건의 45쌍 가운데 다섯 쌍이 갈라지고 다섯 쌍이 새로 묶였다. 두 글이 모두 미분류이면 함께 묶인 쌍에서 제외했다.

표 6·7의 기준 주제는 발행 논문에서 사용한 여섯 주제에 따라 AI가 제목·요약을 읽고 사후에 부여했다. 20차원 결과와 이 분류의 일치도는 ARI 0.133, NMI 0.373이다. 30건에서는 명명 요청에 포함되는 문서의 범위를 확인하기 위해 이름 응답을 고정했다. 영화 글 다섯 편은 한 군집에 모였으나 이름 생성에 쓰인 앞 다섯 편에는 들지 않았다. 2차원에서의 군집 배정은 라이브러리 버전에 따라서도 달라졌다. 동일한 30건으로 출력 차원만 바꾸는 계산은 각 환경에서 `python study/examples30/coordinates.py`로 실행한다. [환경별 패키지 버전 및 결과](examples30/version-comparison.json)

## 원문 출처

각 글의 저작권과 이용 조건은 해당 출처를 따른다. 위 URL별로 Readability가 추출한 텍스트와 그로부터 만든 요약을 보관했다. Git 안내서 원문은 Scott Chacon·Ben Straub의 *Pro Git* 한국어판(CC BY-NC-SA 3.0), GitHub 문서는 GitHub와 기여자들의 문서(CC BY 4.0), 파이썬 자습서는 Python Software Foundation과 기여자들의 문서다. [Pro Git 한국어판 라이선스](https://github.com/progit/progit2-ko/blob/master/LICENSE.asc) · [GitHub 문서 라이선스](https://github.com/github/docs/blob/main/LICENSE) · [Python 라이선스](PYTHON-LICENSE.txt)
