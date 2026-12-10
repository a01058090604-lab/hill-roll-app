# 언덕 굴리기 — 안드로이드 앱 프로젝트

웹 게임을 Capacitor로 감싼 안드로이드 앱이에요. 광고(AdMob 보상형 광고: "광고 보고 이어하기")가 들어 있어요.

## 폴더 구성

| 경로 | 내용 |
|---|---|
| `www/index.html` | 게임 본체 (수정은 여기서) |
| `www/three.min.js`, `www/fonts/` | 3D 라이브러리와 글꼴 (인터넷 없이도 실행) |
| `android/` | 안드로이드 스튜디오로 여는 프로젝트 |
| `assets/` | 앱 아이콘, 시작 화면 원본 |
| `store/` | 플레이스토어 등록용 아이콘(512), 대표 이미지(1024×500), 스크린샷 4장 |
| `privacy.html` | 개인정보처리방침 (인터넷에 올려서 링크를 플레이 콘솔에 입력) |
| `store-listing.md` | 스토어 설명 글 초안 |

## 1. PC 준비 (처음 한 번)

1. Node.js 22 이상 설치 — https://nodejs.org
2. Android Studio 설치 — https://developer.android.com/studio
3. 이 폴더에서 터미널을 열고:
   ```
   npm install
   npx cap sync android
   npx cap open android
   ```
   안드로이드 스튜디오가 열리면 처음에 필요한 파일을 내려받느라 몇 분 걸려요.

## 2. 폰에서 테스트

- 폰의 개발자 옵션 → USB 디버깅을 켜고 PC에 연결 → 안드로이드 스튜디오에서 ▶ 실행.
- 지금은 **구글 테스트 광고**가 나와요("Test Ad" 표시). 이게 정상이에요.
- 게임을 고쳤으면 `www/index.html` 수정 → `npx cap sync android` → 다시 실행.

## 3. AdMob 설정 (출시 전에 꼭)

1. https://admob.google.com 가입 → **앱 추가**(Android, 아직 스토어에 없음 선택).
2. **앱 ID**(`ca-app-pub-xxxx~yyyy`)를 복사해서
   `android/app/src/main/AndroidManifest.xml`의 `com.google.android.gms.ads.APPLICATION_ID` 값에 붙여넣기.
3. **광고 단위 → 보상형** 하나 만들고 ID(`ca-app-pub-xxxx/zzzz`)를 복사해서
   `www/index.html`에서 `AD_REWARDED='...'` 값을 바꾸고, `ADS_TEST=true`를 `false`로.
4. AdMob → 개인정보 보호 및 메시지 → **GDPR 동의 메시지**를 만들어 두면 유럽 사용자에게 동의 창이 자동으로 떠요.
5. 출시 후 내 앱을 연결하고, 앱 루트에 `app-ads.txt`가 필요하다고 나오면 안내대로 개인정보처리방침을 올린 사이트에 올리면 돼요.

> ⚠️ 테스트하는 동안 **내 실제 광고를 직접 누르면 계정이 정지될 수 있어요.** 실제 ID로 바꾼 뒤에는 내 폰에서 광고를 누르지 마세요.

## 4. 앱 ID(패키지 이름) 정하기

지금은 `com.hillroll.game`이에요. 한 번 출시하면 못 바꾸니까 원하는 이름이 있으면 **처음 올리기 전에** 바꿔요.
`capacitor.config.json`의 `appId`, `android/app/build.gradle`의 `applicationId`와 `namespace`, `android/app/src/main/res/values/strings.xml`을 같이 바꾸면 돼요.

## 5. 출시용 파일(AAB) 만들기

안드로이드 스튜디오 → **Build → Generate Signed App Bundle / APK** → Android App Bundle →
새 키 저장소(.jks) 만들기 → release → 완료.
`android/app/release/app-release.aab`가 생겨요.

> ⚠️ 키 저장소 파일과 비밀번호는 **절대 잃어버리면 안 돼요.** 따로 백업해 두세요.

버전을 올릴 때는 `android/app/build.gradle`의 `versionCode`(1, 2, 3…)와 `versionName`을 올려요.

## 6. 플레이 콘솔

1. https://play.google.com/console 에서 개발자 계정 만들기 (등록비 25달러, 신원 확인).
2. **앱 만들기** → 게임 / 무료.
3. **스토어 등록정보**: `store/` 폴더 이미지와 `store-listing.md` 글 사용.
4. **앱 콘텐츠**: 개인정보처리방침 링크, 광고 포함 "예", 콘텐츠 등급 설문, 타겟층(13세 이상 권장), 데이터 보안 설문(아래 참고).
5. **비공개 테스트** 트랙에 AAB 업로드 → 테스터 12명 이상 등록 → **14일 연속** 참여 유지.
6. 14일이 지나면 **프로덕션 액세스 신청** → 심사 → 출시.

### 데이터 보안 설문 답변 참고

- 앱이 직접 모으는 데이터: 없음 (게임 데이터는 기기에만 저장)
- 광고 SDK(Google AdMob)가 수집: **기기 또는 기타 ID**(광고 ID), **대략적인 위치**, **앱 활동/진단 정보** — 목적: 광고 및 분석
- 전송 중 암호화: 예 / 데이터 삭제 요청: 앱 삭제 시 기기 데이터 삭제
