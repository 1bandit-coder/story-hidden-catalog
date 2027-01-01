# 스토리 숨은그림 — 원격 테마 카탈로그

`스토리 숨은그림`(Android, `kr.story.hiddenobject`) 앱이 실행될 때마다 읽어 가는 이야기 목록입니다.
**앱을 다시 올리지 않고** 이 저장소에 이야기를 더하면 다음 실행부터 앱 책장에 새 책이 꽂힙니다.

- 카탈로그: `https://raw.githubusercontent.com/1bandit-coder/story-hidden-catalog/main/catalog.json`
- 그림 주소 규칙: `https://raw.githubusercontent.com/1bandit-coder/story-hidden-catalog/main/<catalog.json 의 image 값>`

## 폴더 구조

```
catalog.json                          ← 앱이 읽는 유일한 목록 파일
themes/<테마 id>/p1.jpg               ← 쪽 그림 (테마 폴더 안에 1장 이상)
themes/<테마 id>/p2.jpg
themes/<테마 id>/audio/f/p1.mp3       ← 여성 성우 쪽 내레이션
themes/<테마 id>/audio/m/p1.mp3       ← 남성 성우 쪽 내레이션
themes/<테마 id>/audio/f/p1_watch.mp3 ← 여성 성우 소품 대사 (p<쪽>_<key>.mp3)
themes/<테마 id>/audio/f/intro.mp3     ← 여성 성우 책 소개 (intro 전체)
themes/<테마 id>/audio/m/ending.mp3    ← 남성 성우 엔딩 (완독 화면)
themes/<테마 id>/audio/f/p1_watch_hint.mp3 ← 여성 성우 힌트 (p<쪽>_<key>_hint.mp3)
make_audio.py                         ← 위 mp3 를 edge-tts 로 만드는 스크립트
validate_catalog.py
README.md
```

## catalog.json 형식 (schema 1)

```json
{
  "schema": 1,
  "updatedAt": "2026-12-12T23:59:00+09:00",
  "themes": [
    {
      "id": "alice",
      "title": "이상한 나라의 앨리스",
      "subtitle": "토끼굴로 떨어진 오후의 모험",
      "accent": "#6b3f8f",
      "shelf": "환상 모험",
      "disabled": false,
      "disabledReason": "",
      "coverFocus": [50, 55],
      "intro": ["첫 줄", "둘째 줄"],
      "introAudio": { "f": "themes/alice/audio/f/intro.mp3", "m": "themes/alice/audio/m/intro.mp3" },
      "ending": "완독 화면에 나오는 마지막 문장",
      "endingAudio": { "f": "themes/alice/audio/f/ending.mp3", "m": "themes/alice/audio/m/ending.mp3" },
      "pages": [
        {
          "id": "alice_p1",
          "title": "토끼굴 앞",
          "image": "themes/alice/p1.jpg",
          "aspect": [1280, 853],
          "hero": { "name": "앨리스", "cx": 27, "cy": 20 },
          "story": ["쪽을 열 때 읽어 주는 첫 문장", "둘째 문장"],
          "congrats": "소품을 다 찾았을 때 하는 말",
          "audio": { "f": "themes/alice/audio/f/p1.mp3", "m": "themes/alice/audio/m/p1.mp3" },
          "items": [
            { "key": "watch", "name": "회중시계", "x": 20.8, "y": 28.5, "r": 4.0,
              "hint": "힌트 버튼을 눌렀을 때 나오는 안내",
              "line": "소품을 찾았을 때 읽어 주는 대사",
              "audio": { "f": "themes/alice/audio/f/p1_watch.mp3", "m": "themes/alice/audio/m/p1_watch.mp3" },
              "hintAudio": { "f": "themes/alice/audio/f/p1_watch_hint.mp3", "m": "themes/alice/audio/m/p1_watch_hint.mp3" } }
          ]
        }
      ]
    }
  ]
}
```

### 필드 규칙

| 필드 | 필수 | 규칙 |
|---|---|---|
| `schema` | 아니오 | `1` 만 지원. 없으면 1로 봅니다. |
| `themes` | 예 | 최대 9999편(2026-12-23: 40 → 100 → 9999). 앱은 배열 순서대로 책장에 꽂습니다. |
| `themes[].id` | 예 | `^[a-z0-9][a-z0-9_]{1,31}$` (소문자·숫자·`_`, 2~32자). **한 번 정하면 바꾸지 마세요.** 진행도 저장 키입니다. |
| `themes[].title` | 예 | 60자 이하. |
| `themes[].subtitle` | 아니오 | 120자 이하. |
| `themes[].accent` | 아니오 | `#rrggbb`. 책등·표지 색. 없으면 `#5a3a22`. |
| `themes[].cover` | 아니오 | 표지 그림 경로. 없으면 첫 쪽 그림을 씁니다. |
| `themes[].coverFocus` | 아니오 | `[x, y]` 0~100 (표지 자르기 중심). 기본 `[50, 60]`. |
| `themes[].intro` | 아니오 | 문자열 배열, 최대 4줄·각 200자. 책 소개 화면에서 읽어 줍니다. |
| `themes[].ending` | 아니오 | 완독 화면 문장, 400자 이하. |
| `themes[].shelf` | 아니오 | 책꽂이(분류) 이름 20자 이하. 같은 이름끼리 책장에서 한 줄로 묶입니다. 없으면 `내 책장`. |
| `themes[].disabled` | 아니오 | `true` 면 책장에 `🔒 준비 중` 으로 남고 열리지 않습니다(캐시된 경우에도 반영). |
| `themes[].disabledReason` | 아니오 | 잠긴 이유 200자 이하. 눌렀을 때 화면에 띄우고 읽어 줍니다. |
| `themes[].premium` | 아니오 | `true` 면 **장편 스페셜**. 책장에 `🎬 장편 스페셜`·`🔓 광고 보고 열기` 배지가 붙고, 앱 v1.0.3부터 짧은 보상형 광고 1편을 보면 4·6쪽 전체가 열립니다(해금은 기기에 영구 저장). |
| `themes[].unlockMode` | 아니오 | `"rewarded"`(보상형 광고로 열기, `premium`과 같음) 또는 `"free"`(잠금 없이 무료). 없으면 보통 책입니다. |
| `themes[].pages` | 예 | 1~8쪽. |
| `pages[].image` | 예 | `themes/<테마 id>/<파일>.jpg` 처럼 **catalog.json 기준 상대 경로**. 확장자 `jpg`·`jpeg`·`png`·`webp`. `..`·`/`로 시작 금지. |
| `pages[].aspect` | 아니오 | `[가로, 세로]` 픽셀. 기본 `[1280, 853]`. 그림 실제 비율과 같게 두세요. |
| `pages[].id` | 아니오 | 정규화 키. 없으면 `<테마 id>_p<번호>`. |
| `pages[].hero` | 아니오 | `{ "name": "...", "cx": 0~100, "cy": 0~100 }` — 도입 카드의 주인공 이름·위치. |
| `pages[].story` | 아니오 | 최대 5줄·각 300자. 쪽을 열 때 낭독합니다. |
| `pages[].congrats` | 아니오 | 소품을 모두 찾았을 때 하는 말. |
| `pages[].audio` | 아니오 | `{ "f": …, "m": … }` — 여성·남성 성우의 쪽 내레이션 mp3 경로(`story` 를 이어 붙인 문장). 없으면 앱 TTS 로 읽습니다. |
| `pages[].items` | 예 | 1~6개. 소품이 하나도 유효하지 않으면 그 쪽은 버려집니다. |
| `items[].key` | 예 | `^[a-z0-9][a-z0-9_]{1,31}$`, 쪽 안에서 유일. 진행도 키입니다. |
| `items[].name` | 예 | 24자 이하. 찾기 칩에 표시. |
| `items[].x`, `y` | 예 | **그림 크기에 대한 백분율 0~100** (좌상단 0,0 / 우하단 100,100). |
| `items[].r` | 예 | 판정 반지름. **그림 가로 길이에 대한 백분율** 0.5~20. |
| `items[].hint` | 아니오 | 힌트 문구 200자 이하. |
| `items[].line` | 아니오 | 찾았을 때 낭독할 대사 200자 이하. |
| `items[].audio` | 아니오 | `{ "f": …, "m": … }` — 소품 대사 mp3. 파일 이름은 `p<쪽번호>_<key>.mp3`. |
| `themes[].introAudio` | 아니오 | `{ "f": …, "m": … }` — 책 소개(`intro` 전체) mp3. 없으면 앱 TTS(여성 모드만). |
| `themes[].endingAudio` | 아니오 | `{ "f": …, "m": … }` — 엔딩(`ending`) mp3. |
| `items[].hintAudio` | 아니오 | `{ "f": …, "m": … }` — 힌트 멘트 mp3. 파일 이름은 `p<쪽번호>_<key>_hint.mp3`. |
| `case.leadAudio` | 아니오 | `{ "f": …, "m": … }` — 사건 해설(`culprit.name + " 님이 범인이에요. " + lead`) mp3. 없으면 앱 TTS(여성 모드만). 파일 이름은 `case_lead.mp3`. |
| `case.suspects[].wrongAudio` | 아니오 | `{ "f": …, "m": … }` — 그 용의자를 골랐는데 틀렸을 때 읽는 `wrong` 멘트 mp3. 없으면 앱 기본 멘트(`csi_wrong.mp3`). 파일 이름은 `case_wrong_<용의자 id>.mp3`. |

### 앱이 하는 일

1. 실행할 때마다 `catalog.json` 을 새로 받아 검증합니다. 잘못된 테마·쪽·소품은 조용히 건너뜁니다.
2. 쪽 그림을 `filesDir/themes/img/<테마 id>/<파일>` 에 받아 두고 다음부터는 그 파일을 씁니다(오프라인에서도 표시).
3. 새로 생긴 테마에는 책장에 `NEW` 배지가 붙고, 한 번 열어 보면 사라집니다.
4. 인터넷이 없거나 이 파일이 깨져 있어도 저장해 둔 목록과 내장 스토리로 그대로 동작합니다.

## 장편 스페셜 (v1.0.3)

- `"premium": true`, `"unlockMode": "rewarded"` 인 책은 **앱 v1.0.3부터** 책장에서 잠긴 채로 보이고,
  `🎬 광고 보고 4쪽 전체 열기`(6쪽은 6쪽) 버튼으로 보상형 광고를 한 편 보면 열립니다.
- 한 번 열면 `SharedPreferences`(`fth3_unlock`)·`localStorage`(`fth3_unlocked`)에 남아 다음부터는 바로 열립니다.
- 광고를 불러오지 못하면(오프라인·재고 없음) 앱이 그냥 열어 줍니다 — 사용자가 막히지 않게.
- 지금 장편 두 편: `alice_special`(4쪽 16소품, 2026-12-13) · `oz_special`(6쪽 24소품, 2026-12-13).
- **v1.0.2 앱은 `premium` 필드를 모르므로** 이 두 책을 잠금 없이 보여 줍니다. 잠금은 v1.0.3부터입니다.

## 성우 음원 만들기 (mp3)

`edge-tts` 의 한국어 성우 두 명을 씁니다(여성 `ko-KR-SunHiNeural`, 남성 `ko-KR-InJoonNeural`, 속도 -4%).

```bash
pip install edge-tts
python3 make_audio.py                 # catalog.json 의 모든 테마·쪽·소품 대사
python3 make_audio.py --theme alice   # 한 편만
python3 make_audio.py --write-catalog # catalog.json 의 audio 필드를 규칙대로 채움
```

- 책 소개 = `intro` 문장을 공백으로 이어 붙인 것 → `audio/{f,m}/intro.mp3`
- 엔딩 = `ending` → `audio/{f,m}/ending.mp3`
- 쪽 내레이션 = `story` 문장을 공백으로 이어 붙인 것 → `audio/{f,m}/p<쪽번호>.mp3`
- 축하 인사 = `congrats` → `audio/{f,m}/p<쪽번호>_congrats.mp3`
- 소품 대사 = `line` → `audio/{f,m}/p<쪽번호>_<key>.mp3`
- 힌트 = `hint` → `audio/{f,m}/p<쪽번호>_<key>_hint.mp3`
- 이미 있는 파일은 건너뜁니다(`--force` 로 다시 만듦). `--concurrency 6` 으로 여러 개를 동시에 만듭니다.
- **v1.0.7부터 남성 성우를 고르면 시스템 TTS(여성 음성)로 넘어가지 않습니다.** 음원이 없는 멘트는 그냥 조용히 지나가므로, 안내 멘트까지 모두 mp3 로 채워 두세요(공통 안내는 앱 `assets/voice/` 에 내장).

## 🔍 매칭 에피소드 (추리 · 성향 · 짝 · 순서)

`catalog.json` 에는 그림책 말고 **놀이형 에피소드**도 담을 수 있다(앱 v1.0.12부터).
모드는 테마나 쪽에 `"mode"` 로 적고, 값은 `csi`(추리) · `psy`(성향 4가지) · `mbti`(성향 16유형) · `pair`(짝) · `order`(순서) 다섯이다.

> **앱 v1.0.14부터 앱 안에는 책이 하나도 없다.** 앱은 엔진(플레이어)일 뿐이고, 책장은 이 `catalog.json` 이 채운다.
> 한 번 받은 책은 기기에 저장되어 인터넷이 없어도 열린다. 공개 전 책은 `"preview": true` 로 두면
> **스찾 관리자**(관리자 모드가 켜진 기기)에서만 책장에 꽂힌다.

```jsonc
{
  "id": "museum_crown",
  "mode": "csi",
  "category": "🔍 과학수사 추리",       // 책장 위 장르 탭 이름(shelf 보다 우선)
  "case": {                          // mode:"csi" 일 때만
    "suspects": [ { "id": "dohyun", "name": "박도현", "role": "전시 기획자 · 46",
                    "av": "data:image/svg+xml,…",   // 초상 그림(선택)
                    "alibi": "용의자의 말", "wrong": "틀렸을 때 보여 줄 힌트",
                    "wrongAudio": { "f": "themes/x/audio/f/case_wrong_a.mp3", "m": "themes/x/audio/m/case_wrong_a.mp3" },
                    "right": true } ],
    "culprit": "dohyun", "proof": ["case_lock", "shoe_print"],
    "lead": "한 줄 요약", "leadAudio": { "f": "themes/x/audio/f/case_lead.mp3", "m": "themes/x/audio/m/case_lead.mp3" },
    "steps": ["단서를 잇는 해설 1", "…"], "last": "마지막 문장"
  },
  "pages": [{ "items": [{ "key": "case_lock", "name": "열린 진열장 자물쇠", "icon": "🔓",
                           "x": 50.0, "y": 54.2, "r": 4.2, "hint": "…", "line": "단서 한 줄" }] }]
}
```

- `case.proof` 에 적은 `key` 는 그 책 안 소품 key 와 같아야 사건 해설에 「단서 이름」으로 인용된다.
- `mode:"pair"` 는 소품에 `pairId`, `mode:"order"` 는 `orderIndex`(1,2,3…)를 준다. `psy` 는 `type`(A/E/P/L).
- `mode:"mbti"` 는 소품에 `trait` — `E`/`I` · `S`/`N` · `T`/`F` · `J`/`P` 중 한 글자를 준다.
  쪽마다 `pick: true`(하나만 고르기)로 두고, **장면 4개**를 E/I · S/N · T/F · J/P 순서로 놓으면
  네 글자가 모여 16유형 카드가 그려진다(예: `themes/mbti_four`). 한 축에 두 글자를 2개씩 두면
  양쪽 다 고를 수 있어 결과가 치우치지 않는다. 유형 문구(별명·세 문장·강점·팁)는 앱 엔진 `MX_MBTI_TYPES` 에 있다.
- 용의자 초상 `case.suspects[].av` 는 **상대 경로**(`themes/<id>/suspect_a.jpg`)와
  **이 저장소의 https 주소**(`https://raw.githubusercontent.com/1bandit-coder/story-hidden-catalog/main/…jpg`)를
  모두 받는다(앱 v1.0.14부터). 다른 사이트 주소는 버려진다.
- 그림은 **jpg·png·webp 파일**이어야 한다(앱이 기기에 받아 캐시한다). `data:image/svg+xml` 은 네이티브 검증에서 쪽이 버려지므로 쓰지 않는다.
- 앱 v1.0.13부터 `ThemeCatalog.kt` 가 `mode`·`category`·`case`·`icon`·`type`·`trait`·`pairId`·`orderIndex` 를
  그대로 WebView 에 넘긴다. 그래서 이 카탈로그에만 올리면 앱을 다시 올리지 않아도 놀이형이 동작한다(v1.0.12 이하 앱은 보통 그림책으로 보인다).

### 드래그 미션 · 차례 · 요리 타이머 (앱 v2.0.0·v2.0.1)
```json
"pages": [{ "id": "x_p2", "timerSeconds": 30, "timerLabel": "소스 30초 볶기",
            "items": [
              { "key": "chili_oil", "name": "고추기름 병", "x": 91.1, "y": 41.0, "r": 9.0,
                "dragOrder": 1,
                "dragTarget": { "x": 52.0, "y": 56.0, "r": 14.0, "label": "프라이팬에 고추기름 두르기" } } ] }]
```
- `dragTarget`(v2.0.0·선택) — 소품을 찾은 뒤 그림 위 `x`·`y`(0~100%) 목표로 끌어다 놓아야 찾은 것으로 친다.
  `r`(0.5~30, 그림 가로 %)은 목표 링 반지름, `label`(30자까지)은 링 아래 안내. 없으면 한 번 눌러 바로 찾는다.
- `dragOrder`(v2.0.1·선택) — 같은 쪽에서 **1부터의 차례**. 앞 차례(더 작은 값)를 끝내기 전에 이 소품을 누르면
  앱이 칩을 흔들며 `먼저 '{앞 소품/라벨}'부터 완료해 주세요!` 라고 알려 준다. 칩에는 ① ② 번호가 붙는다.
- 쪽의 `timerSeconds`(1~3600초)·`timerLabel`(30자까지) — 있으면 앱 게임 화면 `[🔊 다시 읽기]` 옆에
  `[⏱️ 0:30]` 버튼이 생긴다. 누르면 세기 시작(다시 누르면 멈춤/이어서), 0초에 띠리링·진동·완료 배너.
- 셋 다 없으면 예전 그대로(하위 호환). `python3 validate_catalog.py` 가 형식과 같은 쪽 `dragOrder` 중복까지 본다.

### 포격 연출 · 완독 엔딩 영상 (앱 v2.0.2)
```json
{ "id": "hansando_battle", "endingVideo": "themes/hansando_battle/ending.mp4",
  "pages": [ … { "items": [
      { "key": "geobukseon", "name": "거북선", "x": 21.0, "y": 58.5, "r": 9.5, "dragOrder": 1,
        "dragTarget": { "x": 51.0, "y": 33.0, "r": 12.0, "label": "거북선 선봉 돌파!", "impact": "cannon" } } ] } ] }
```
- `dragTarget.impact`(v2.0.2·선택) — 지금은 **`"cannon"` 하나**. 목표에 놓으면 소품이 그 자리에서 목표까지
  날아가 **화염 폭발·하얀 물기둥·나무 파편·연기·화면 흔들림·폭음**이 터진다. 없으면 금빛 링·지글(요리·바둑).
  (앱 v2.0.2부터 `impact` 가 없어도 드래그한 소품은 **놓은 자리에서 목표까지 날아가 착지**한다.)
- `endingVideo`(v2.0.2·선택) — 완독 화면 카드 맨 위에서 자동 재생할 **mp4**(경로 또는 https 주소).
  웹뷰가 그대로 스트리밍하므로 **H.264 + AAC · faststart · 720p · 2MB 안팎**을 권한다(4초면 1.5MB 정도).
  없으면 지금처럼 글·낭독으로 마무리하고, 불러오지 못하면 앱이 표지 그림으로 대신한다.
- `python3 validate_catalog.py` 가 `endingVideo`(형식·파일 존재·3MB 참고)와 `impact`(아는 이름만)를 함께 본다.

### 무소품 배경 · cleanBg (앱 v2.0.7)
```json
"pages": [{ "id": "x_p1", "image": "themes/x/p1.jpg", "cleanBg": "themes/x/p1_bg.jpg", … }]
```
- `cleanBg`(v2.0.7·선택) — 드래그한 소품이 떠난 **원래 자리를 덮어 지울 무소품 배경**. 원본(`image`)에서
  **드래그 소품만** 지운 같은 그림을 제미나이로 뽑아 쓴다(찾기만 하는 소품은 그대로 둔다).
- `image` 와 **같은 1280×853** 이어야 픽셀이 어긋나지 않는다. 구도가 1:1이라 `|image − cleanBg|`
  차분만으로 소품만 정확히 떼어낼 수 있다.
- 앱은 `cleanBg` 가 있으면 1순위로 쓰고, 없으면 예전처럼 주변 픽셀 보간으로 지운다(하위 호환).
- `python3 validate_catalog.py` 가 경로·파일 존재를 보고, 드래그 소품이 있는데 `cleanBg` 가 없으면 '참고'로 알린다.
- 지금 6쪽: 원팬 칠리새우 1·2쪽, 한산도 대첩 2쪽, 커튼콜 2쪽, 오페라의 유령 2쪽, 비 오는 밤의 앙코르 2쪽.

### 드래그 전용 누끼 · dragImage (제안 — 앱 지원 대기)
```json
{ "key": "anchovy_kelp", "name": "멸치와 다시마", "x": 38.5, "y": 87.5, "r": 8.2,
  "dragImage": "themes/tteokguk_newyear_morning/drag/anchovy_kelp.png",
  "dragTarget": { "x": 85.5, "y": 66.0, "r": 9.5, "label": "냄비에 멸치·다시마 넣고 육수 내기" } }
```
- `dragImage`(선택) — 소품을 끌 때 원본 쪽에서 `(x, y, r)` 원형으로 잘라 쓰지 않고 이 **투명 PNG(RGBA)** 를 그대로 끈다.
  받침(나무 쟁반)·접시·그릇을 뺀 **알맹이 음식만** 누끼 딴 그림. 없으면 앱이 예전처럼 원형 크롭으로 끈다.
- `r` 원형 크롭보다 넉넉하게 크롭해 알맹이가 잘리지 않게 한다. 원래 자리는 `cleanBg` 로 지우거나 그릇만 남긴다.
- 지금 `tteokguk_newyear_morning` 4종(anchovy_kelp·egg_jidan·mandu_plate·scallion_bowl)에만 있다.
- `python3 validate_catalog.py` 가 경로·파일 존재를 보고, `dragTarget` 없이 `dragImage` 만 있으면 '참고'로 알린다.
- **앱(뮤즈) 은 아직 `dragImage` 를 읽지 않는다** — 앱이 이 필드를 읽어 드래그 그림으로 쓰도록 지원을 더해야 실제 게임에 반영된다.

## 새 이야기 올리기 (하루 1편)

1. 그림을 1280×853(3:2) JPEG 로 만들어 `themes/<새 테마 id>/p1.jpg`, `p2.jpg` … 에 넣습니다.
2. `catalog.json` 의 `themes` 배열 **끝에** 새 테마 객체를 추가하고 `updatedAt` 을 고칩니다.
   (`shelf` 로 책꽂이를 정해 주면 책장이 분류됩니다.)
3. `python3 make_audio.py --theme <새 id> --write-catalog` — 성우 mp3 와 `audio` 필드를 만듭니다.
4. `python3 validate_catalog.py` — 형식·좌표·그림·음원을 앱과 같은 규칙으로 검사합니다(통과해야 올립니다).
   드래그 미션을 넣는 쪽은 소품만 지운 `p<n>_bg.jpg`(같은 1280×853)를 만들어 `cleanBg` 에 걸어 주면
   소품이 떠난 자리가 1픽셀도 안 깨집니다.
5. `git add -A && git commit -m "테마 추가: <제목>" && git push`.
6. `https://raw.githubusercontent.com/1bandit-coder/story-hidden-catalog/main/catalog.json` 이 200 인지 확인합니다.

앱은 업데이트 없이 다음 실행에서 새 이야기를 받아 갑니다.
