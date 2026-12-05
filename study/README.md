# 북마크 제목 생성 및 군집화 시스템 · 실험 자료

이 문서는 졸업논문 「북마크 제목 생성 및 군집화 시스템」의 실험 자료다. 그림이나 표 번호를 찾으면 해당 실험에 쓴 페이지와 입력, 결과를 확인할 수 있다.

| 논문의 그림·표 | 실험과 자료 |
| --- | --- |
| 그림 3–6, 표 2 | [웹페이지 열 편의 원래 제목·주소와 저장 순서](#web10). [제안 제목·요약과 두 조건의 군집 배정](web10/pages.json), [토큰 범위](web10/tokens.json), [군집별 카테고리명과 이름 생성에 쓰인 글](web10/categories.json) |
| 그림 7–8 | [별도로 저장한 파이썬 자습서 한 편](#tutorial). [문장 선택 결과](tutorial/expected.json), [저장 경로별 요약과 제목 요청문의 입력](tutorial/inputs.json) |
| 그림 9–10 | 위 열 편 중 세 번째로 저장한 ‘헬로 월드’(ID 2). [제목 요청과 응답](web10/prompts.json), [다시 열린 주소와 방문 횟수](web10/reopen.json) |
| 그림 11, 표 3–4 | 캡스톤에서 실시한 [제목 생성·군집화 비교 실험](#capstone). [발행 논문](https://doi.org/10.30693/SMJ.2025.14.10.16), [제목 생성 수치](kci-table-2.csv), [군집화 수치](kci-table-6.csv) |
| 표 5–7 | [서버 설명서의 예시 30건 전체와 사후 조사한 참고 URL](#samples30). 표 5는 [목록 크기별 소속](examples30/assignments.json), 표 6은 [차원별 지표](examples30/metrics.json)와 [환경별 결과](examples30/version-comparison.json), 표 7은 [각 글에 부여한 주제](examples30/topics.json)와 군집 배정을 대조한다. |

논문 도판  [그림 4](figures/04.png) · [그림 5](figures/05.png) · [그림 6](figures/06.png) · [그림 7](figures/07.png) · [그림 8](figures/08.png) · [그림 9](figures/09.png) · [그림 10](figures/10.png) · [그림 11](figures/11.png)

<a name="web10"></a>

## 그림 3–6·9–10과 표 2에 사용한 웹페이지 열 편

저장 순서와 북마크 식별자(ID)는 아래와 같다. 제안 제목과 요약을 군집화에 입력했다. 주소는 원문을 다시 열 때 사용한다. 이름을 짓는 단계에서는 같은 군집에서 저장 순서상 앞선 최대 다섯 글을 선택한다.

| ID | 저장 당시 페이지 제목 | 원문 URL | 목록에 표시된 제안 제목 | 군집 | 이름 생성에 사용 |
| ---: | --- | --- | --- | ---: | --- |
| 0 | Git - Git 설치 | [https://git-scm.com/book/ko/v2/시작하기-Git-설치](<https://git-scm.com/book/ko/v2/%EC%8B%9C%EC%9E%91%ED%95%98%EA%B8%B0-Git-%EC%84%A4%EC%B9%98>) | Git 설치와 기초 이해하기 | 1 | 사용 |
| 1 | 8. 에러와 예외 | [https://docs.python.org/ko/3/tutorial/errors.html](<https://docs.python.org/ko/3/tutorial/errors.html>) | 예외 처리와 에러 관리 방법 | 0 | 사용 |
| 2 | 헬로 월드 - GitHub 문서 | [https://docs.github.com/ko/get-started/using-github/hello-world](<https://docs.github.com/ko/get-started/using-github/hello-world>) | GitHub 끌어오기 요청과 병합 과정 설명 | 1 | 사용 |
| 3 | Git - 수정하고 저장소에 저장하기 | [https://git-scm.com/book/ko/v2/Git의-기초-수정하고-저장소에-저장하기](<https://git-scm.com/book/ko/v2/Git%EC%9D%98-%EA%B8%B0%EC%B4%88-%EC%88%98%EC%A0%95%ED%95%98%EA%B3%A0-%EC%A0%80%EC%9E%A5%EC%86%8C%EC%97%90-%EC%A0%80%EC%9E%A5%ED%95%98%EA%B8%B0>) | Git 파일 상태 관리 방법 | 1 | 사용 |
| 4 | 5. 자료 구조 | [https://docs.python.org/ko/3/tutorial/datastructures.html](<https://docs.python.org/ko/3/tutorial/datastructures.html>) | 리스트 컴프리헨션 활용 방법 | 0 | 사용 |
| 5 | 새 리포지토리 만들기 - GitHub 문서 | [https://docs.github.com/ko/repositories/creating-and-managing-repositories/creating-a-new-repository](<https://docs.github.com/ko/repositories/creating-and-managing-repositories/creating-a-new-repository>) | 새 리포지토리 만들기 방법 | 1 | 사용 |
| 6 | Git - 되돌리기 | [https://git-scm.com/book/ko/v2/Git의-기초-되돌리기](<https://git-scm.com/book/ko/v2/Git%EC%9D%98-%EA%B8%B0%EC%B4%88-%EB%90%98%EB%8F%8C%EB%A6%AC%EA%B8%B0>) | Git 명령어로 되돌리기 방법 설명 | 1 | 사용 |
| 7 | 6. 모듈 | [https://docs.python.org/ko/3/tutorial/modules.html](<https://docs.python.org/ko/3/tutorial/modules.html>) | 모듈 임포트 방법과 사용법 | 0 | 사용 |
| 8 | 끌어오기 요청 만들기 - GitHub 문서 | [https://docs.github.com/ko/pull-requests/how-tos/create-pull-requests/creating-a-pull-request](<https://docs.github.com/ko/pull-requests/how-tos/create-pull-requests/creating-a-pull-request>) | 끌어오기 요청 만들기 방법 안내 | 1 | 미사용 |
| 9 | Git - 커밋 히스토리 조회하기 | [https://git-scm.com/book/ko/v2/Git의-기초-커밋-히스토리-조회하기](<https://git-scm.com/book/ko/v2/Git%EC%9D%98-%EA%B8%B0%EC%B4%88-%EC%BB%A4%EB%B0%8B-%ED%9E%88%EC%8A%A4%ED%86%A0%EB%A6%AC-%EC%A1%B0%ED%9A%8C%ED%95%98%EA%B8%B0>) | Git 히스토리 조회 명령어와 옵션 | 1 | 미사용 |

군집 0의 이름은 ‘파이썬 프로그래밍 기초 문법과 활용법’, 군집 1은 ‘분산형 버전 관리 시스템과 깃 활용법’이다. 그림에서 테두리로 표시한 ID 2 ‘헬로 월드’의 제안 제목은 ‘GitHub 끌어오기 요청과 병합 과정 설명’이다. 이름의 원래 띄어쓰기는 모델 응답 파일에 보존했다. [그림 3](fig3/figure3.png) · [정리 직전 화면](fig3/before.png) · [정리 직후 화면](fig3/after.png)

개발 당시 제목과 이름에 지정한 모델은 GPT-3.5-turbo였다. 위 열 편을 저장한 실행에서는 제목에 GPT-4o mini, 이름에 GPT-4.1 mini를 사용했다. 저장한 모델 버전과 요청문은 [호출 기록](web10/prompts.json)에 있다. 이름은 소속이 정해진 뒤에 생성한다. 제안 제목은 군집화 입력에도 사용하므로 다른 제목이 반환되면 소속까지 달라질 수 있다. [서버 구현](../backend/main.py) · [제목 요청문](../backend/services.py)

<a name="tutorial"></a>

## 그림 7–8에 사용한 파이썬 자습서

| 저장 당시 페이지 제목 | 원문 URL | 논문에서 확인한 내용 |
| --- | --- | --- |
| 4. 기타 제어 흐름 도구 | <https://docs.python.org/ko/3/tutorial/controlflow.html> | 그림 7은 같은 페이지의 문장 294개에서 8개를 선택해 915자 요약을 얻는 과정을 보여 준다. 그림 8은 같은 제목과 요약이 모델 요청문의 어느 칸에 전달됐는지 보여 준다. |

[당시 추출한 본문](tutorial/article.txt) · [선택된 문장과 요약](tutorial/expected.json) · [저장 경로별 요청과 모델 입력](tutorial/inputs.json)

<a name="capstone"></a>

## 그림 11과 표 3–4의 캡스톤 실험

그림 11과 표 3은 웹 문서와 사람이 작성한 제목 8,500쌍을 사용한 실험이다. 표 4는 북마크 30건에 대해 제목·요약·태그의 일곱 가지 조합을 비교한 실험이다. 두 실험의 결과는 [『스마트미디어저널』 발행본](https://doi.org/10.30693/SMJ.2025.14.10.16)의 표 2·6에 실려 있다. 익산시 기사에 대한 두 제목은 같은 논문의 표 3에서, 실행 화면은 그림 1에서 확인할 수 있다. [표 2 수치](kci-table-2.csv) · [표 6 수치](kci-table-6.csv)

<a name="samples30"></a>

## 표 5–7에 사용한 북마크 30건

표 5–7의 입력은 개발팀이 미리 작성한 식별자·제목·요약이다. 위 열 편처럼 URL에서 본문을 가져오는 단계는 없다. 아래 표에는 입력한 제목·요약과 사후에 조사한 참고 URL을 함께 제시했다. ‘원문 후보’는 글의 구체적 단서와 일치하는 페이지이고, ‘주제 참고’는 같은 주제의 자료다. 이 URL들은 군집화 요청에 전송되지 않았다. 표 5에서는 10건에서 30건으로 늘린 뒤, 처음 열 건의 45쌍 가운데 다섯 쌍이 갈라지고 다섯 쌍이 새로 묶였다. 두 글이 모두 미분류이면 함께 묶인 쌍에서 제외했다.

표 6·7의 기준 주제는 발행 논문에서 사용한 여섯 주제에 따라 AI가 제목·요약을 읽고 사후에 부여했다. 20차원 결과와 이 분류의 일치도는 ARI 0.133, NMI 0.373이다. 30건에서는 명명 요청에 포함되는 문서의 범위를 확인하기 위해 이름 응답을 고정했다. 영화 글 다섯 편은 한 군집에 모였으나 이름 생성에 쓰인 앞 다섯 편에는 들지 않았다. 2차원에서의 군집 배정은 라이브러리 버전에 따라서도 달라졌다. 동일한 30건으로 출력 차원만 바꾸는 계산은 각 환경에서 `python study/examples30/coordinates.py`로 실행한다. [환경별 패키지 버전 및 결과](examples30/version-comparison.json)

서버가 요구하는 최소 문서 수는 같은 목록의 처음 9건으로 확인했다. [당시 예시 입력](https://github.com/seojaeohcode/Arrange/blob/9c9a77783117e3039f8650f46c77fae32b51e908/README.md?plain=1#L61) · [실제 입력 30건](examples30/items.json) · [9건·10건·30건 재현 코드](replay.py)

| 입력 ID | 입력 제목 | 입력 요약 | 조사한 참고 페이지와 URL |
| ---: | --- | --- | --- |
| 1 | 보안 캠페인 출시 | GitHub의 보안 캠페인 기능으로 개발자-보안 전문가 협업 강화 및 AI 기반 보안 부채 해결 지원 | [Found means fixed: Reduce security debt at scale with GitHub security campaigns](<https://github.blog/security/application-security/found-means-fixed-reduce-security-debt-at-scale-with-github-security-campaigns/>) · 원문 후보 |
| 2 | AB180 성장기 | AB180 인턴십 → 정규직 성장 경험과 엔지니어링 문화 공유 | [주니어 개발자의 시작: AB180에서 배운 엔지니어링 문화 (AB180 인턴 후기)](<https://engineering.ab180.co/stories/backend-growth-in-ab180>) · 원문 후보 |
| 3 | 바이브코딩 한계 | 바이브코딩과 객체지향 프로그래밍 간 충돌 및 한계 설명 | [바이브코딩이 객체지향 프로그래밍과 어울리지 않는 이유](<https://hyeon9mak.github.io/why-vibe-coding-is-incompatible-with-oop/>) · 원문 후보 |
| 4 | DDD 헥사고날 사례 | 지그재그 서비스에 적용한 DDD 헥사고날 아키텍처 소개 | [코드 사례로 보는 Domain-Driven 헥사고날 아키텍처](<https://devblog.kakaostyle.com/ko/2025-03-21-1-domain-driven-hexagonal-architecture-by-example/>) · 원문 후보 |
| 5 | 터미널 함수 25 | 리눅스/윈도우 유용 터미널 명령어 25선 정리 | [리눅스 명령줄 초보자를 위한 25가지 필수 명령어](<https://www.itworld.co.kr/article/3614772/%EB%A6%AC%EB%88%85%EC%8A%A4-%EB%AA%85%EB%A0%B9%EC%A4%84-%EC%B4%88%EB%B3%B4%EC%9E%90%EB%A5%BC-%EC%9C%84%ED%95%9C-25%EA%B0%80%EC%A7%80-%ED%95%84%EC%88%98-%EB%AA%85%EB%A0%B9%EC%96%B4.html>) · 주제 참고 |
| 6 | UX 포트폴리오 작성 | 디자인 철학과 데이터 기반 UX 포트폴리오 작성법 | [5 Steps to Creating a UX-Design Portfolio](<https://www.nngroup.com/articles/ux-design-portfolios/>) · 주제 참고 |
| 7 | 하나에 집중하기 | UX 라이팅에서 하나의 메시지에 집중하는 전략 | [\[일하면서 성장하는 중입니다\] 마케터가 직접 쓰며 배운 실전 UX 라이팅 - 모비인사이드 MOBIINSIDE](<https://www.mobiinside.co.kr/2022/05/04/marketing-ux-writing/>) · 주제 참고 |
| 8 | 심미성 vs 사용성 | 심미성과 사용성 균형 사례 소개 | [The Aesthetic-Usability Effect](<https://www.nngroup.com/articles/aesthetic-usability-effect/>) · 주제 참고 |
| 9 | B2B 디자인 인사이트 | B2B SaaS 제품 디자인 경험과 인사이트 공유 | [보법이 다른 B2B 디자인](<https://spoqa.github.io/2025/04/21/b2b-design.html>) · 주제 참고 |
| 10 | Ai 감성 쇼핑 | 11번가 Ai Feed 기반 감성적 쇼핑 경험 소개 | [11번가, 생성형 AI 접목한 쇼핑 도우미 ‘Ai 피드’ 출시](<https://zdnet.co.kr/view/?no=20241023080753>) · 주제 참고 |
| 11 | 서울 테마별 여행 코스 | 서울의 다양한 테마별 명소 추천 | [서울도보해설관광 : 코스 안내 및 예약](<https://korean.visitseoul.net/walking-tour>) · 주제 참고 |
| 12 | 서울 2박3일 여행 코스 | 전통과 현대를 아우르는 2박 3일 코스+맛집/숙소 정보 | [왕초보를 위한 서울 2박 3일 코스](<https://korean.visitseoul.net/mvp/%EC%99%95%EC%B4%88%EB%B3%B4%EB%A5%BC%EC%9C%84%ED%95%9C%EC%84%9C%EC%9A%B82%EB%B0%953%EC%9D%BC%EC%BD%94%EC%8A%A4/KON034735>) · 주제 참고 |
| 13 | 신라스테이 서울 2박3일 | 신라스테이 숙소 중심 2박3일 서울 여행기 | [\[국내숙소\] 신라스테이 광화문 프리미어 디럭스 후기 & 헬스장](<https://hanryang03.tistory.com/2>) · 주제 참고 |
| 14 | 서울 필수 여행 10선 | 서울 전통과 현대 필수 명소 10곳 추천 | [서울의 즐길거리 베스트 10 - 서울에서 제일 유명한 것은 무엇일까요? - Go Guides](<https://kr.hotels.com/go/south-korea/kr-best-things-to-do-seoul>) · 주제 참고 |
| 15 | 서울 여행 올인원 가이드 | 서울 관광명소, 음식, 숙박, 교통 완벽 가이드 | [Seoul Tourist Guide (2025)](<https://world.seoul.go.kr/wp-content/uploads/2025/01/2025-Tourist-guidebookENG.pdf>) · 주제 참고 |
| 16 | COS 미니백&H&M 세일 | COS 미니백 착용 후기 및 H&M 세일 구매기 | [\[COS\] 코스 퀼티드 미니백/구름백 구매 내돈내산 리뷰](<https://leebambi.tistory.com/29>) · 주제 참고 |
| 17 | 엘리 쇼핑리뷰 모음 | 생활용품/가전제품 쇼핑 리뷰 모음 | [엘리의 소소한 생활정보 봄철 옷 정리 꿀템 추천! 의류 보관 압축팩 vs 방습제 실사용 비교](<https://sosoelli.tistory.com/entry/%EB%B4%84%EC%B2%A0-%EC%98%B7-%EC%A0%95%EB%A6%AC-%EA%BF%80%ED%85%9C-%EC%B6%94%EC%B2%9C-%EC%9D%98%EB%A5%98-%EB%B3%B4%EA%B4%80-%EC%95%95%EC%B6%95%ED%8C%A9-vs-%EB%B0%A9%EC%8A%B5%EC%A0%9C-%EC%8B%A4%EC%82%AC%EC%9A%A9-%EB%B9%84%EA%B5%90>) · 주제 참고 |
| 18 | 만다리나덕 백팩 리뷰 | 만다리나덕 여성 백팩 할인 구매 후기 | [\[만다리나덕\] 만다리나덕 여성 백팩 MAGNOLIA(M7T11651)](<https://kkosoonne.tistory.com/entry/%EB%A7%8C%EB%8B%A4%EB%A6%AC%EB%82%98%EB%8D%95-%EB%A7%8C%EB%8B%A4%EB%A6%AC%EB%82%98%EB%8D%95-%EC%97%AC%EC%84%B1-%EB%B0%B1%ED%8C%A9-MAGNOLIAM7T11651>) · 원문 후보 |
| 19 | 쌤소나이트 에텔 백팩 리뷰 | 쌤소나이트 에텔 백팩 특징 및 추천 | [여성 직장인 백팩 추천! 투미 보야져가 부담스럽다면? 쌤소나이트레드 21년S/S 신상 에텔(ETELL)백팩 HS503001 HS509001](<https://bravolife.tistory.com/91>) · 원문 후보 |
| 20 | 20대30대 여성 데일리백 | 20~30대 여성용 데일리 백 추천 | [20대, 30대 여자 직장인 데일리백 추천 (+ 내돈내산 후기)](<https://simple-isthebest.tistory.com/783>) · 주제 참고 |
| 21 | DFS vs BFS 선택 기준 정리 | 그래프 탐색 시 DFS/BFS 선택 기준 설명 | [DFS와 BFS](<https://devopenlibrary.github.io/CS-Study/Algorithm/ag_dfs_bfs.html>) · 주제 참고 |
| 22 | DP 문제 총정리 및 구현 예시 | DP 개념 및 다양한 구현 예시 소개 | [\[실전 알고리즘\] 0x10강 - 다이나믹 프로그래밍](<https://blog.encrypted.gg/974>) · 주제 참고 |
| 23 | 백트래킹 연습 문제 모음 | 백트래킹 개념과 실전 연습 문제 모음 | [basic-algo-lecture/workbook/0x0C.md at master · encrypted-def/basic-algo-lecture](<https://github.com/encrypted-def/basic-algo-lecture/blob/master/workbook/0x0C.md>) · 주제 참고 |
| 24 | 2024 카카오 인턴십 코딩테스트 해설 | 2024 카카오 인턴십 코딩테스트 문제 해설 | [2024 카카오 겨울 인턴십 코딩테스트 문제해설 - tech.kakao.com](<https://tech.kakao.com/posts/610>) · 원문 후보 |
| 25 | 알고리즘 스터디 저장소 | GitHub 기반 알고리즘 문제풀이 저장소 | [GitHub - Seongho0503/Algo_Study: 코딩테스트 대비 알고리즘 및 SQL 스터디입니다.](<https://github.com/Seongho0503/Algo_Study>) · 주제 참고 |
| 26 | 위플래쉬: 천재는 행복한가 | 위플래쉬를 통해 천재성과 행복의 관계를 고찰 | [\[2016 오늘의 영화 - 위플래쉬Whiplash\] 천재와 광기 사이의 텐션](<https://www.cultura.co.kr/news/articleView.html?idxno=3072>) · 주제 참고 |
| 27 | 혹성탈출: 새로운 시대 리뷰 | 리부트 시리즈 4편, 유인원 노아 성장기 | [\[리뷰\] '혹성탈출: 새로운 시대', 더 깊어진 눈으로 리더의 자질을 묻다](<https://cine21.com/news/view/?mag_id=105067>) · 주제 참고 |
| 28 | 어바웃 타임: 시간의 소중함 | 시간여행 소재로 일상의 소중함을 강조 | [오늘, 지금 이순간의 소중함을 일깨워준 영화 <어바웃 타임> 리뷰](<https://won-daily-log.tistory.com/entry/%EC%98%A4%EB%8A%98-%EC%A7%80%EA%B8%88-%EC%9D%B4%EC%88%9C%EA%B0%84%EC%9D%98-%EC%86%8C%EC%A4%91%ED%95%A8%EC%9D%84-%EC%9D%BC%EA%B9%A8%EC%9B%8C%EC%A4%80-%EC%98%81%ED%99%94-%EC%96%B4%EB%B0%94%EC%9B%83-%ED%83%80%EC%9E%84-%EB%A6%AC%EB%B7%B0>) · 주제 참고 |
| 29 | 포레스트 검프: 순수함의 힘 | 포레스트의 순수함을 통한 인생 가치 전달 | [\[영화후기\] 포레스트 검프 Forrest Gump (1994)](<https://tdfy.tistory.com/entry/%EC%98%81%ED%99%94%ED%9B%84%EA%B8%B0-%ED%8F%AC%EB%A0%88%EC%8A%A4%ED%8A%B8-%EA%B2%80%ED%94%84-Forrest-Gump-1994>) · 주제 참고 |
| 30 | 기생충: 계급사회의 민낯 | 현대 계급사회를 다룬 영화 기생충 리뷰 | [\[<기생충> 비평①\] <기생충>을 통해 봉준호가 보여주는 이미지의 잉여와 그것이 불러일으키는 정서에 대하여](<https://host.cine21.com/news/view/?idx=0&mag_id=93248>) · 주제 참고 |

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

## 원문 출처

각 글의 저작권과 이용 조건은 해당 출처를 따른다. 위 URL별로 Readability가 추출한 텍스트와 그로부터 만든 요약을 보관했다. Git 안내서 원문은 Scott Chacon·Ben Straub의 *Pro Git* 한국어판(CC BY-NC-SA 3.0), GitHub 문서는 GitHub와 기여자들의 문서(CC BY 4.0), 파이썬 자습서는 Python Software Foundation과 기여자들의 문서다. [Pro Git 한국어판 라이선스](https://github.com/progit/progit2-ko/blob/master/LICENSE.asc) · [GitHub 문서 라이선스](https://github.com/github/docs/blob/main/LICENSE) · [Python 라이선스](PYTHON-LICENSE.txt)
