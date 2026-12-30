# 배포 버전 기록

웹은 web-vX.Y.Z, Windows 프로그램은 desktop-vX.Y.Z로 별도 관리합니다.
기존 기록을 확인하여 사후 태그를 등록했습니다. 아래 시각은 배포 생성 시각(한국 시간)입니다.
Vercel의 gitDirty=1 표시 때문에 태그는 배포 메타데이터의 기준 커밋을 가리키며, 당시 업로드된 모든 파일과 일치함을 보장하지 않습니다.
커밋되지 않은 배포 변경의 정확한 내용은 현재 기록만으로 복원하지 않았습니다.

| 버전 | 배포 시각 (KST) | 기준 커밋 | 배포 주소 |
| --- | --- | --- | --- |
| web-v0.1.0 | 2026-10-08T20:39:15+09:00 | 52ceac6 | https://frontend-1wdyhcgun-woosukk.vercel.app |
| web-v0.1.1 | 2026-10-08T21:24:09+09:00 | 52ceac6 | https://frontend-dayc67zqn-woosukk.vercel.app |
| web-v0.2.0 | 2026-10-08T21:35:46+09:00 | 9ddc811 | https://frontend-ma876fa90-woosukk.vercel.app |
| web-v0.2.1 | 2026-10-08T21:39:50+09:00 | 6f102db | https://frontend-p3za2oo30-woosukk.vercel.app |
| web-v0.3.0 | 2026-10-09T20:38:08+09:00 | 90665d6 | https://frontend-cbz55qtpg-woosukk.vercel.app |
| web-v0.4.0 | 2026-10-09T20:52:49+09:00 | f9b01d5 | https://frontend-dczl086w6-woosukk.vercel.app |
| web-v0.5.0 | 2026-10-09T22:16:19+09:00 | 8ab6211 | https://frontend-8klx8pbu7-woosukk.vercel.app |
| web-v0.5.1 | 2026-10-09T22:24:39+09:00 | 89d3e62 | https://frontend-i92y8l15l-woosukk.vercel.app |

## Windows 프로그램

- desktop-v0.1.0: 기존 태그를 유지합니다. 당시 태그는 master의 과거 커밋을 가리키므로 배포 소스 기록으로 사용할 수 없습니다.
- desktop-v0.1.1: ce61646, 기업명 자동 종목 조회가 반영된 현재 소스.
- 현재 실행 파일은 기존 desktop-v0.1.0 릴리스의 다운로드 주소에 있습니다. 이전 0.1.0 바이너리는 교체되어 별도 보관되지 않았습니다.
- 현재 바이너리 SHA256: 1e40027dad2c9d59ed5b6f60d7616b752681650793c11270c5e28218d20d9aa9.
- 로컬 작업 중 파일이 있었으므로, 바이너리 전체가 태그 소스만으로 동일 재현된다고 보장하지 않습니다.

## 앞으로 배포할 때

1. 승인된 변경만 커밋하고 깨끗한 작업 트리에서 빌드합니다.
2. 웹/데스크톱별 버전을 올립니다. 기능 추가는 minor, 수정은 patch를 올립니다.
3. 배포 성공과 필요한 검증을 확인한 뒤 실제 빌드 커밋에 annotated tag를 붙입니다.
4. 태그를 GitHub에 푸시하고 배포 URL, 변경 사항, 검증 결과, 제한을 릴리스에 기록합니다.
5. 실행 파일은 새 버전 릴리스에 별도 첨부하고 이전 버전 자산을 덮어쓰지 않습니다.
6. 배포하지 않은 코드 변경은 배포 버전으로 기록하지 않습니다.

Railway의 과거 배포는 이번에 정확한 배포 커밋/시각 기록을 확인하지 못해 태그를 추정해서 만들지 않았습니다.


## 2026-10-27 검증 배포

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| desktop-v0.5.0 | b9f2f87e65d27f944c79b7813c28206519e00826 | https://github.com/woosukkk/MarketCouncil/releases/tag/desktop-v0.5.0 |
| web-v0.11.0 | b9f2f87e65d27f944c79b7813c28206519e00826 | https://frontend-m12kpx7qw-woosukk.vercel.app |

현재 공개 다운로드는 desktop-v0.5.0의 MarketCouncil-Windows.zip입니다. 위 Windows 프로그램 절의 0.1.x 현재 파일·해시 설명은 과거 기록입니다. 0.4.0 릴리스 자산은 유지했습니다.

검증한 커밋의 git archive 스냅샷에서 빌드해 기존 미커밋 작업을 포함하지 않았습니다. 웹의 운영 주소는 https://frontend-six-pi-h5i7tztups.vercel.app 이며, Vercel 배포 dpl_GAAWK2MqLR8aJxACQN774HPxAAqM의 프로덕션 연결과 공개 페이지 응답을 확인했습니다. 두 버전은 annotated tag로 실제 빌드 커밋을 가리킵니다. 상세 검증과 제한은 release-verification-2026-10-27.md 및 이슈 #23을 참조합니다.


## 2026-10-28 관리자 측정 배포

- web-v0.12.0: 0918b6e8255c9ce44e8f8682e7ab949e8ca87432
- 배포 주소: https://frontend-5akd9zjnw-woosukk.vercel.app
- 운영 주소: https://frontend-six-pi-h5i7tztups.vercel.app/app?view=admin
- Vercel 배포: dpl_7xhd1fqxmiFxU3TzGvwx9vyBTBDt, READY와 기존 운영 주소 연결 확인.
- 단계/API 토큰 관측과 답변 근거 품질 관리자 탭을 배포했다. 기존 Windows 다운로드 desktop-v0.5.0은 유지한다. 상세 수집은 최신 소스 실행부터 지원하며 이번에 새 Windows 패키지를 만들지 않았다.
- 깨끗한 커밋 스냅샷을 배포했고 공개 /, /app?view=admin, /download 및 실제 JS index-BRrqQEMN.js 응답과 새 기능 문구를 확인했다.

## 2026-10-29 Windows 상세 계측 배포

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| desktop-v0.6.0 | ba1c20d2235b3d7015350409fadeae9d6e580814 | https://github.com/woosukkk/MarketCouncil/releases/tag/desktop-v0.6.0 |
| web-v0.12.1 | ba1c20d2235b3d7015350409fadeae9d6e580814 | https://frontend-okye0n5e9-woosukk.vercel.app |

현재 다운로드는 0.6.0이며 0.5.0의 기존 자산은 유지한다. 새 Windows 분석부터 상세 단계·API 관측·토큰 비용 추정 JSON을 생성한다. 실제 ZIP/EXE·공개 SHA-256·웹 운영 주소와 번들을 확인했다. Vercel 배포는 dpl_8DrSig2TpDDgFU9E6PMQiaKQH5XB이며 운영 주소는 https://frontend-six-pi-h5i7tztups.vercel.app 이다. 두 annotated tag는 실제 빌드 커밋을 가리킨다. 실제 유료 분석·EXE 예약 등록·다른 PC 전체 실행은 검증하지 않았다. 자세한 결과는 release-verification-2026-10-29.md 및 이슈 #25에 기록했다.


## 2026-11-03 웹 한영 전환 배포

- web-v0.13.0: `0323f210d26b7787be2d4c7b2a30bca2ffaac97e`
- 배포 주소: https://frontend-azflc9zsf-woosukk.vercel.app
- 운영 주소: https://frontend-six-pi-h5i7tztups.vercel.app
- Vercel 배포: `dpl_4gUQPuxjojoucv4GNzryYcF1arV2`, READY와 운영 별칭 연결 확인.
- 소개·리서치·다운로드 오른쪽 위 언어 전환, 선호 저장과 영문 UI를 배포했다. 분석 본문·인용은 원문을 유지하며 Windows 0.6.0 다운로드는 그대로 사용한다.
- 최종 웹 테스트 55개와 빌드가 통과한 커밋의 깨끗한 스냅샷을 배포했다. 공개 세 경로와 실제 JS 번들 응답, 운영 브라우저 전환·기존 로그인 상태 유지를 확인했다. 상세 범위와 제한은 [한영 전환 검증](web-language-2026-11-03.md) 및 이슈 #27에 기록했다.


## 2026-11-03 다기업 Windows 다운로드 배포

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| desktop-v0.7.0 | 8a15dcd8e1d26d91ec9bfd1ac303dc4bc9836c38 | https://github.com/woosukkk/MarketCouncil/releases/tag/desktop-v0.7.0 |
| web-v0.13.1 | 8a15dcd8e1d26d91ec9bfd1ac303dc4bc9836c38 | https://frontend-60iybme2q-woosukk.vercel.app |

공개 다운로드를 0.7.0으로 전환했다. 기존 0.6.0 자산은 유지한다. 깨끗한 커밋 스냅샷에서 Python 126개·웹 57개와 빌드를 통과했고, 실제 ZIP/EXE·공개 digest/체크섬과 운영 주소·번들을 확인했다. Vercel 배포는 dpl_C3biXzbTdHE1obQDJE4P4MBB9aFG다. 다기업 조회·재무 공급과 저장 분리는 확인했으며 새 유료 AI 토론 품질·별도 PC 전체 실행은 검증하지 않았다. 자세한 결과는 [0.7.0 배포 검증](release-verification-2026-11-03-v070.md) 및 이슈 #28을 참고한다.


## 2026-11-05 기업별 근거 준비·공식 선정 배포

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| desktop-v0.8.0 | 40d0a3d5fe1e2a3c7a755297f98f4fa73d6353ae | https://github.com/woosukkk/MarketCouncil/releases/tag/desktop-v0.8.0 |
| web-v0.14.0 | 40d0a3d5fe1e2a3c7a755297f98f4fa73d6353ae | https://frontend-c6qo0d7tk-woosukk.vercel.app |

6기업 선택·관리자 근거 현황과 Windows 원문 준비/gate/공식 선택을 적용했다. 사용자 요청으로 전체 테스트는 보류하고 프로덕션 빌드·패키지 초기화·공개 화면을 확인했다. 미국 2기업은 SEC 공시 접근 제한이 남아 있어 최소 자료 미달로 차단한다. 상세 범위와 보류 항목은 [0.8.0 배포 기록](release-verification-2026-11-05-v080.md) 및 #29에 기록했다.


## 2026-11-05 발행사 원문·기업 관계·공통 평가 화면

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| desktop-v0.8.1 | ac19ff88d88578d13e66fbaa17eb248eaef160eb | https://github.com/woosukkk/MarketCouncil/releases/tag/desktop-v0.8.1 |
| web-v0.15.0 | 3c9200fd2c1b927f673e9c436cc9e7cc0da36a76 | https://frontend-bdtixb4e5-woosukk.vercel.app |

SEC 실패 시 발행사 원문으로 수집을 이어가고 웹에 출처 기반 관계 지도 및 관리자 공통 평가 기준을 적용했다. 실제 분석·새 테스트·벤치마크·EXE 실행은 사용자 요청으로 보류했다. 빌드/배포 반영과 패키지 무결성만 확인했다. 상세 범위와 남은 제한은 [배포 기록](release-verification-2026-11-05-v081.md)과 #31에 남긴다.


## 기업 관계 공개 보류

웹 `web-v0.15.1`은 `2bb4ead5a6bd5f7aa276a7d9d5441b27117571fe`에서 빌드했다. Vercel 배포 `dpl_4mZBWAWHnjdveDgxkDFTgNUtTvwu`를 운영 주소에 연결했다. 관계도는 로컬 개발 전용으로 전환했다. 운영 번들에서 지도와 데이터가 제외되고 관리자 평가 화면과 Windows 0.8.1 다운로드가 포함됨을 확인했다. 이전 관계도 배포의 개별 주소는 비로그인 요청에 인증 리디렉션을 반환했다. 배포 기록은 #31을 참고한다.


## 2026-11-05 리서치 라이브러리 기간별 열람

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| web-v0.15.2 | 465ee2edf44eb22b3092d479749710b8f6a9f541 | https://frontend-ml02fkurs-woosukk.vercel.app |

지난 리서치를 기간별로 묶어 열람하도록 했다. Vercel 배포 `dpl_HcrVD9T18e1HJS9cEpyr9K25UgYN`(CLI, 2026-11-05 18:09 KST)를 운영 주소에 연결했다. 배포 기록은 #33을 참고한다. 2026-11-10 Vercel API로 운영 별칭이 이 배포를 가리키고 Git 메타의 커밋이 태그와 같음을 다시 확인했다. 이후 만든 Windows 0.9.0 후보 웹 배포 `dpl_Ft87dzcHnCH84X92P6zHA9kVtapz`는 #35에 따라 운영 별칭에 연결하지 않았다.


## 2026-12-07 랜딩 점 격자 배경

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| web-v0.16.0 | 209a726c86b2c67f682ae934c953fe8c746a1924 | https://frontend-i8kbrddun-woosukk.vercel.app |

랜딩 첫 화면 뒤에 React Bits의 Dot Grid 배경을 넣었다. 점 격자가 첫 화면 전체 폭에 깔리고 5초마다 임의의 위치에서 물결이 화면 끝까지 퍼진다. 배경은 첫 화면 뒤에 따로 불러오며, 숨겨진 탭·화면 밖·움직임 줄이기 설정에서는 물결을 내지 않는다. `debate_focus`의 #35 다운로드 0.9.0 변경은 `desktop-v0.9.0` 릴리스가 아직 없어 제외했다. 그래서 `web-v0.15.2`(`465ee2e`) 위에 점 배경 커밋 4개만 얹은 배포용 커밋 `209a726`의 `git archive` 스냅샷에서 빌드했고, 이 커밋은 `debate_focus` 위에 있지 않다. 스냅샷에서 웹 테스트 78개와 빌드를 통과했다. Vercel 배포 `dpl_EbTR5Fqy79Ex5rSoBFdnMz67PJU7`(CLI)를 운영 주소에 연결했다. 운영 `/`, `/app`, `/download`가 200을 반환하고, 번들에 DotGrid 파일이 있으며 다운로드 링크는 0.8.1을 유지함을 확인했다. 실제 휴대폰 성능과 움직임 줄이기 설정의 실제 동작은 확인하지 않았다. 배포 기록은 #40을 참고한다.


## 2026-12-07 Windows 0.9.0과 다운로드 안내

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| desktop-v0.9.0 | 4ce60f6abd98f989995e9304e9606a89dfdedfc6 | https://github.com/woosukkk/MarketCouncil/releases/tag/desktop-v0.9.0 |
| web-v0.17.0 | 4ce60f6abd98f989995e9304e9606a89dfdedfc6 | https://frontend-b0uaddzbb-woosukk.vercel.app |

로그인 후 실행 확인·날짜별 실행 이력(#34), 관심도 기반 공식 기업 선정(#38), 토론 프롬프트 캐시 공유와 수집 병렬화(#39), 토론 반박 규칙(#41)을 Windows 0.9.0에 담았다. 웹은 다운로드 안내를 0.9.0으로 바꾸고 사이드바 메뉴·12px 하한·Bull/Bear 구분 디자인을 함께 반영했다. 같은 커밋의 `git archive` 스냅샷에서 Windows 패키지와 웹을 빌드했다. ZIP은 382,846,483바이트, SHA-256 `852573d31a6754abd065920401f185681e76ac3b8b8757a1268726f81f04fb3f`이며 CRC·EXE·빌드 메타데이터(`source_commit` 일치)를 확인했고 `.env`·결과·문서·벡터 DB 경로가 없음을 확인했다. 별도 임시 프로필에서 EXE `--self-check`가 종료 코드 0으로 통과했다. 스냅샷에서 웹 테스트 78개와 빌드를 통과했고, Python 테스트 466개(건너뜀 12)는 같은 Python 코드에서 #41 때 통과했다. Vercel 배포 `dpl_6hcEvJqyRvJCgVkYJVqLDevGG54A`(CLI)를 운영 주소에 연결했고, 운영 `/`, `/app`, `/download`가 200이며 번들 다운로드 링크가 `desktop-v0.9.0`이고 릴리스 ZIP·SHA256.txt 주소가 200임을 확인했다. 실제 유료 분석, 다른 PC에서의 설치·실행, 줄인 패키지로 실제 웹 수집은 확인하지 않았다. 배포 기록은 #35를 참고한다.


## 2026-12-22 랜딩·다운로드 다이어그램

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| web-v0.18.0 | 5abdf3f01c0947e86926ea4458449b6e661e5dc5 | https://frontend-cnwt80mx3-woosukk.vercel.app |

랜딩의 접근 방식 아래에 근거 준비 → 공통 근거 카탈로그 → Bull/Bear/Moderator 토론 → 인용 검증 → PC 저장 → 선택 업로드 흐름을 한 장으로 보여 주는 다이어그램을 넣었다. 다운로드 페이지는 설치 순서 다이어그램(6단계)을 앞에 두고, 0.9.0 업데이트 내역·공식 운영자 설정·근거 준비 검증 설명은 접어 두었다. 두 다이어그램 모두 한·영 SVG를 언어에 따라 바꿔 보여 준다. 같은 커밋의 `git archive` 스냅샷에서 웹 테스트 78개와 빌드를 통과했다. Vercel 배포 `dpl_35fCjNhMPsZRchnQJv8FAXFnibLp`(CLI)가 운영 주소에 연결됐고, 운영 `/`, `/app`, `/download`가 200이며 번들에 영문 다이어그램 문구가 있음을 확인했다. 휴대폰 실제 화면에서의 가로 스크롤 표시는 확인하지 않았다. 배포 기록은 #42를 참고한다.

## 2026-12-30 웹 UI 점검 수정

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| web-v0.18.1 | ac1a7a3d12e7f06ae9136513a8798cf89ca52367 | https://frontend-fpf4tl5wi-woosukk.vercel.app |

검색창 초점 표시, 토론 목록·마이페이지 조회 실패 안내와 다시 불러오기, 필터 빈 결과 문구, 다운로드 페이지 Ctrl+클릭, 커뮤니티 `h1`(#44)을 반영했다. 이후 커밋 `012b907`(#43)의 관리자 화면 캐시 쓰기 비용 표시는 포함하지 않았다. 같은 커밋의 `git archive` 스냅샷에서 웹 테스트 78개와 빌드를 통과했다. Vercel 배포 `dpl_C5kzubyBfg9oaw74SAdbPAESWWiJ`(CLI)가 운영 주소에 연결됐고, 운영 `/`, `/app`, `/download`가 200이며 번들에 새 문구가 있고 다운로드 링크는 0.9.0을 유지함을 확인했다. 운영 화면에서 검색창 초점 표시, 커뮤니티 `h1`, Ctrl+클릭, 토론 목록 실패 후 재시도(브라우저에서 요청 실패를 흉내 냄)를 확인했다. 로그인이 필요한 마이페이지 수정 2개와 모바일 화면은 운영에서 확인하지 않았다. 배포 기록은 #47을 참고한다.


## 2026-12-30 Windows 0.10.0과 비용 검산

| 버전 | 실제 빌드 커밋 | 배포 주소 |
| --- | --- | --- |
| desktop-v0.10.0 | 50fc1fad4394811c1475cee3596c178d322bf258 | https://github.com/woosukkk/MarketCouncil/releases/tag/desktop-v0.10.0 |
| web-v0.18.2 | 50fc1fad4394811c1475cee3596c178d322bf258 | https://frontend-7i7bxuo2k-woosukk.vercel.app |

Windows 0.9.0은 2026-12-11에 종료된 `gpt-5-mini`를 고정해 써서 분석이 실패한다. 0.10.0은 모델을 `gpt-6-luna`로 바꾸고, 분석 실패 이유를 표시하고(#43), 캐시 쓰기 요금을 비용 추정에 넣고(#43), 비어 있던 매출을 `Operating Revenue`로 채운다(#45). 웹은 관리자 화면의 비용 검산과 단가 표시에 같은 규칙을 넣고 다운로드 안내를 0.10.0으로 바꿨다. 커밋 이름에는 웹 0.18.1로 적혀 있지만, 그 번호는 같은 날 #47 배포가 먼저 써서 0.18.2로 태그했다. 같은 커밋의 `git archive` 스냅샷에서 Windows 패키지와 웹을 만들었다. ZIP은 382,849,290바이트, SHA-256 `2ea14e37ad603126bf924509445d034c905afe2d886e92a3ffab00bbeefb4a53`이며 CRC·EXE·`source_commit` 일치와 `.env`·결과·문서·벡터 DB·자격 증명 경로가 없음을 확인했다. 별도 임시 프로필에서 EXE `--self-check`가 종료 코드 0으로 통과했다. 스냅샷에서 웹 테스트 79개를 통과했고, 같은 커밋의 GitHub CI(Python·웹)가 성공했다. Vercel 배포 `dpl_5ZQjGuVsRr8P11mm4gGmF7d2XaPA`(CLI)를 운영 주소에 연결했고, 운영 `/`, `/app`, `/download`가 200이며 번들에 `desktop-v0.10.0` 링크와 캐시 쓰기 검산이 있음을 확인했다. 이 패키지로 실제 유료 분석·웹 수집, 다른 PC 실행, 로그인이 필요한 관리자 화면의 새 기록 표시는 확인하지 않았다. 배포 기록은 #46을 참고한다.
