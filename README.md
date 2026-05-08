# PMS 홈화면 바로가기 (PWA 런처)

꿀스테이 모바일 PMS(`https://pms.coolstay.co.kr/motel-biz-mobile/login`)를
**아이폰/안드로이드 홈화면에 앱처럼** 추가할 수 있게 해주는 PWA 런처입니다.

---

## 동작 방식

1. 사장님이 휴대폰 브라우저로 이 페이지 URL을 엽니다.
2. **"홈 화면에 추가"** 한 번만 누르면 끝.
3. 이후 홈화면 아이콘을 누르면 → **풀스크린(주소창 없음)** 으로 PMS 로그인이 바로 뜸.
4. 처음 페이지 진입 시에는 안내 + "PMS 로그인 열기" 버튼 노출.
5. 홈화면에서 실행됐을 때(`display-mode: standalone`)는 자동으로 PMS로 리다이렉트.

---

## 파일 구성

| 파일 | 역할 |
|---|---|
| `index.html` | 런처 페이지 (안내화면 + 자동 리다이렉트) |
| `manifest.json` | PWA 매니페스트 (앱 이름/색상/아이콘) |
| `icon-192.png` | 홈화면 아이콘 (192×192) |
| `icon-512.png` | 홈화면 아이콘 (512×512, 안드로이드 스플래시) |
| `_make_icons.py` | 아이콘 재생성용 스크립트 (수정 시 사용) |

---

## 배포 방법 (HTTPS 필수!)

PWA는 **HTTPS**에서만 동작합니다. 아래 중 한 가지로 호스팅하세요.

### ⭐ 가장 간단: Netlify Drop (무료, 1분)
1. 이 폴더(`PMS_홈화면_바로가기`)를 통째로 zip으로 압축
2. https://app.netlify.com/drop 접속
3. zip을 그대로 드래그앤드롭
4. 발급되는 URL (예: `https://random-name-12345.netlify.app`) 사용
5. 사장님들에게 이 URL을 카톡/문자로 전달

### GitHub Pages (무료, 도메인 깔끔)
1. GitHub에 새 레포지토리 생성 (예: `coolstay-pms-launcher`)
2. 이 폴더의 5개 파일을 업로드
3. Settings → Pages → Source: `main` 브랜치 / `/root` 선택
4. `https://[유저명].github.io/coolstay-pms-launcher` 발급

### 회사 도메인이 있다면
- `pms-app.coolstay.co.kr` 같은 서브도메인에 정적 파일로 올리면 가장 신뢰도 ↑

---

## 사장님 안내 문구 (복붙용)

```
[꿀스테이 PMS 홈화면 추가 안내]

📱 아이폰 (Safari로 열어주세요)
1. 아래 링크 접속 → https://[배포URL]
2. 화면 하단 [공유 ⬆️] 버튼
3. "홈 화면에 추가" 선택
4. 홈화면에 생긴 [꿀스테이 PMS] 아이콘 누르면 바로 로그인 페이지!

🤖 안드로이드 (Chrome으로 열어주세요)
1. 아래 링크 접속 → https://[배포URL]
2. 우측 상단 [⋮ 메뉴]
3. "홈 화면에 추가" 또는 "앱 설치" 선택
4. 홈화면에 생긴 [꿀스테이 PMS] 아이콘 누르면 바로 로그인 페이지!
```

---

## 아이콘 변경하고 싶을 때

`_make_icons.py` 안의 색상/텍스트 수정 후 실행:

```powershell
& "C:\Users\huny3\AppData\Local\Programs\Python\Python314\python.exe" _make_icons.py
```

또는 직접 만든 PNG를 `icon-192.png`, `icon-512.png` 파일명으로 덮어쓰기.

---

## 한계

- iOS Safari는 PWA를 정식 앱처럼 지원하긴 하지만, **로그인 세션이 Safari와 분리**됩니다.
  (홈화면 앱에서 별도로 로그인 필요. 한 번 로그인하면 자동 로그인 유지됨)
- 안드로이드 Chrome은 더 매끄러움 — 사실상 네이티브 앱처럼 동작.
- PMS 사이트 자체에 푸시 알림이나 오프라인 기능은 없으므로, 이 런처는 **"홈화면 바로가기 + 풀스크린 실행"** 까지가 역할.
