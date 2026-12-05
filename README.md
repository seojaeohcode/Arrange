# API 문서

## 개요
이 문서는 백엔드 서비스의 `main.py` 파일에 있는 API 엔드포인트에 대한 개요를 제공합니다. 이 서비스는 FastAPI로 구축되었으며, 제목 생성, 북마크 일괄 처리, 서비스 상태 확인 기능을 제공합니다.

## 엔드포인트
### 0. 서버 IP
http://54.196.39.51:8000 (/generate_title) -> 예시

### 1. 제목 생성
- **URL**: `/generate_title`
- **메서드**: POST
- **요청 본문**:
  - `title` (string): 기존 제목.
  - `summary` (string): 제목을 생성할 요약문.
- **응답**:
  - `title` (string): 제공된 요약문과 제목을 기반으로 생성된 제목. `{"title":"다국어 악성 패키지"}`
- **설명**: 이 엔드포인트는 요약문과 기존 제목을 입력으로 받아 동일한 언어로 간결하고 적절한 제목을 반환합니다. **제목에 더 많은 가중치를 두어 생성합니다.**

#### 프롬프트 설명
이 프롬프트는 주어진 요약문과 제목을 기반으로, 동일한 언어로 간결하고 적절한 제목을 생성하도록 설계되었습니다. 특히, 제목에 더 많은 가중치를 두어 생성합니다. 프롬프트는 다음과 같은 규칙을 따릅니다:
- 요약문과 제목의 언어를 감지하여 동일한 언어로 응답합니다.
- 1‒8개의 완전한 어절만 사용하며, 어절을 중간에 끊지 않습니다.
- 출력은 한 줄로, 마침표·따옴표·쉼표 없이 작성됩니다.
- **max_tokens**: 15

### 2. 북마크 일괄 처리
- **URL**: `/cluster`
- **메서드**: POST
- **요청 본문**:
  - `items` (list of objects): 각 객체는 `id` (integer), `title` (string), `summary` (string) 필드를 포함해야 합니다.
- **응답**:
  - `clusters` (list of objects): 각 객체는 `id` (integer)와 `cluster` 번호 (integer)를 포함합니다.
  - `categories` (dictionary): 각 클러스터 ID에 대한 생성된 카테고리 제목을 포함합니다. 예를 들어, `"categories":{"0":"여행 및 리뷰", ...}`와 같이 클러스터 ID와 해당 카테고리 제목이 쌍으로 제공됩니다.
- **설명**:  
  입력된 원본 북마크 제목과 요약을 바탕으로,  
  1) 입력된 제목과 요약을 결합하여 텍스트를 생성하고,  
  2) 이 텍스트를 임베딩하고 표준화한 후 PCA와 UMAP을 사용하여 차원을 축소하며,  
  3) HDBSCAN을 사용하여 클러스터링을 수행하고,  
  4) 각 클러스터에 대해 GPT로 대표 카테고리 제목을 생성하는 통합 API입니다.  
  각 북마크는 `id`로 구분되며, 응답에는 각 `id`에 대한 클러스터 정보와 클러스터 ID에 대한 카테고리 제목이 포함됩니다.

#### 프롬프트 설명
이 프롬프트는 각 클러스터에 대해 적절한 카테고리 제목을 생성하도록 설계되었습니다. 프롬프트는 다음과 같은 규칙을 따릅니다:
- 각 클러스터의 요약과 제목을 결합하여 텍스트를 생성합니다.
- 1‒4개의 완전한 명사 어절만 사용하며, 단어를 중간에 자르지 않습니다.
- 구두점·따옴표·괄호 없이 한국어로 작성됩니다.
- 결과는 '카테고리명' 한 줄만 출력됩니다.
- **max_tokens**: 15

### 3. 헬스 체크
- **URL**: `/health-check`
- **메서드**: GET
- **응답**:
  - `status` (string): 서비스가 실행 중임을 나타내는 간단한 상태 메시지 (예: "ok").
- **설명**: 이 엔드포인트는 서비스의 상태를 확인하는 데 사용됩니다.


## 테스트
1. curl -Xgenerate_title" -H "Content-Type: application/json" -d"'{"title": "트랜스포머 기반 탐지", "summary": "이 논문은 트랜스포머 기반 다국어 악성 패키지 탐지 방법을 제안한다."}'
2. curl -X POST "http://54.196.39.51:8000/cluster" -H "Content-Type: application/json" -d '{"items":[{"id":1,"title":"보안 캠페인 출시","summary":"GitHub의 보안 캠페인 기능으로 개발자-보안 전문가 협업 강화 및 AI 기반 보안 부채 해결 지원"},{"id":2,"title":"AB180 성장기","summary":"AB180 인턴십 → 정규직 성장 경험과 엔지니어링 문화 공유"},{"id":3,"title":"바이브코딩 한계","summary":"바이브코딩과 객체지향 프로그래밍 간 충돌 및 한계 설명"},{"id":4,"title":"DDD 헥사고날 사례","summary":"지그재그 서비스에 적용한 DDD 헥사고날 아키텍처 소개"},{"id":5,"title":"터미널 함수 25","summary":"리눅스/윈도우 유용 터미널 명령어 25선 정리"},{"id":6,"title":"UX 포트폴리오 작성","summary":"디자인 철학과 데이터 기반 UX 포트폴리오 작성법"},{"id":7,"title":"하나에 집중하기","summary":"UX 라이팅에서 하나의 메시지에 집중하는 전략"},{"id":8,"title":"심미성 vs 사용성","summary":"심미성과 사용성 균형 사례 소개"},{"id":9,"title":"B2B 디자인 인사이트","summary":"B2B SaaS 제품 디자인 경험과 인사이트 공유"},{"id":10,"title":"Ai 감성 쇼핑","summary":"11번가 Ai Feed 기반 감성적 쇼핑 경험 소개"},{"id":11,"title":"서울 테마별 여행 코스","summary":"서울의 다양한 테마별 명소 추천"},{"id":12,"title":"서울 2박3일 여행 코스","summary":"전통과 현대를 아우르는 2박 3일 코스+맛집/숙소 정보"},{"id":13,"title":"신라스테이 서울 2박3일","summary":"신라스테이 숙소 중심 2박3일 서울 여행기"},{"id":14,"title":"서울 필수 여행 10선","summary":"서울 전통과 현대 필수 명소 10곳 추천"},{"id":15,"title":"서울 여행 올인원 가이드","summary":"서울 관광명소, 음식, 숙박, 교통 완벽 가이드"},{"id":16,"title":"COS 미니백&H&M 세일","summary":"COS 미니백 착용 후기 및 H&M 세일 구매기"},{"id":17,"title":"엘리 쇼핑리뷰 모음","summary":"생활용품/가전제품 쇼핑 리뷰 모음"},{"id":18,"title":"만다리나덕 백팩 리뷰","summary":"만다리나덕 여성 백팩 할인 구매 후기"},{"id":19,"title":"쌤소나이트 에텔 백팩 리뷰","summary":"쌤소나이트 에텔 백팩 특징 및 추천"},{"id":20,"title":"20대30대 여성 데일리백","summary":"20~30대 여성용 데일리 백 추천"},{"id":21,"title":"DFS vs BFS 선택 기준 정리","summary":"그래프 탐색 시 DFS/BFS 선택 기준 설명"},{"id":22,"title":"DP 문제 총정리 및 구현 예시","summary":"DP 개념 및 다양한 구현 예시 소개"},{"id":23,"title":"백트래킹 연습 문제 모음","summary":"백트래킹 개념과 실전 연습 문제 모음"},{"id":24,"title":"2024 카카오 인턴십 코딩테스트 해설","summary":"2024 카카오 인턴십 코딩테스트 문제 해설"},{"id":25,"title":"알고리즘 스터디 저장소","summary":"GitHub 기반 알고리즘 문제풀이 저장소"},{"id":26,"title":"위플래쉬: 천재는 행복한가","summary":"위플래쉬를 통해 천재성과 행복의 관계를 고찰"},{"id":27,"title":"혹성탈출: 새로운 시대 리뷰","summary":"리부트 시리즈 4편, 유인원 노아 성장기"},{"id":28,"title":"어바웃 타임: 시간의 소중함","summary":"시간여행 소재로 일상의 소중함을 강조"},{"id":29,"title":"포레스트 검프: 순수함의 힘","summary":"포레스트의 순수함을 통한 인생 가치 전달"},{"id":30,"title":"기생충: 계급사회의 민낯","summary":"현대 계급사회를 다룬 영화 기생충 리뷰"}]}'

<a name="bookmarks"></a>

### 군집화 요청에 사용한 예시 북마크 30건

[졸업논문 실험 자료와 재현 방법](study/)에서 그림 3에 사용한 실제 웹페이지 열 편과 아래 예시 30건의 실험 조건을 각각 확인할 수 있다.

아래 표의 식별자·제목·요약은 위의 `/cluster` 요청에 입력한 값이다. 원래 예시에는 각 웹페이지의 주소가 없다. 참고 링크는 예시의 내용을 토대로 나중에 조사했다. ‘원문 후보’는 사건이나 제품 등 구체적인 단서가 일치하는 페이지이고, ‘주제 참고’는 같은 주제를 설명하는 자료다. 당시 원주소로 확인된 항목은 없다.

[기존 입력 예시 원문 보기](https://github.com/seojaeohcode/Arrange/blob/9c9a77783117e3039f8650f46c77fae32b51e908/README.md?plain=1#L61)

| ID | 입력 제목 | 입력 요약 | 조사한 참고 링크 |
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
