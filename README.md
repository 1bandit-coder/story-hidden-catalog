# 스토리 숨은그림 — 원격 테마 카탈로그

`스토리 숨은그림`(Android, `kr.story.hiddenobject`) 앱이 실행될 때마다 읽어 가는 이야기 목록입니다.
**앱을 다시 올리지 않고** 이 저장소에 이야기를 더하면 다음 실행부터 앱 책장에 새 책이 꽂힙니다.

- 카탈로그: `https://raw.githubusercontent.com/1bandit-coder/story-hidden-catalog/main/catalog.json`
- 그림 주소 규칙: `https://raw.githubusercontent.com/1bandit-coder/story-hidden-catalog/main/<catalog.json 의 image 값>`

## 폴더 구조

```
catalog.json                     ← 앱이 읽는 유일한 목록 파일
themes/<테마 id>/p1.jpg          ← 쪽 그림 (테마 폴더 안에 1장 이상)
themes/<테마 id>/p2.jpg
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
      "coverFocus": [50, 55],
      "intro": ["첫 줄", "둘째 줄"],
      "ending": "완독 화면에 나오는 마지막 문장",
      "pages": [
        {
          "id": "alice_p1",
          "title": "토끼굴 앞",
          "image": "themes/alice/p1.jpg",
          "aspect": [1280, 853],
          "hero": { "name": "앨리스", "cx": 27, "cy": 20 },
          "story": ["쪽을 열 때 읽어 주는 첫 문장", "둘째 문장"],
          "congrats": "소품을 다 찾았을 때 하는 말",
          "items": [
            { "key": "watch", "name": "회중시계", "x": 16.8, "y": 27.2, "r": 4.0,
              "hint": "힌트 버튼을 눌렀을 때 나오는 안내",
              "line": "소품을 찾았을 때 읽어 주는 대사" }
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
| `themes` | 예 | 최대 40편. 앱은 배열 순서대로 책장에 꽂습니다. |
| `themes[].id` | 예 | `^[a-z0-9][a-z0-9_]{1,31}$` (소문자·숫자·`_`, 2~32자). **한 번 정하면 바꾸지 마세요.** 진행도 저장 키입니다. |
| `themes[].title` | 예 | 60자 이하. |
| `themes[].subtitle` | 아니오 | 120자 이하. |
| `themes[].accent` | 아니오 | `#rrggbb`. 책등·표지 색. 없으면 `#5a3a22`. |
| `themes[].cover` | 아니오 | 표지 그림 경로. 없으면 첫 쪽 그림을 씁니다. |
| `themes[].coverFocus` | 아니오 | `[x, y]` 0~100 (표지 자르기 중심). 기본 `[50, 60]`. |
| `themes[].intro` | 아니오 | 문자열 배열, 최대 4줄·각 200자. 책 소개 화면에서 읽어 줍니다. |
| `themes[].ending` | 아니오 | 완독 화면 문장, 400자 이하. |
| `themes[].pages` | 예 | 1~8쪽. |
| `pages[].image` | 예 | `themes/<테마 id>/<파일>.jpg` 처럼 **catalog.json 기준 상대 경로**. 확장자 `jpg`·`jpeg`·`png`·`webp`. `..`·`/`로 시작 금지. |
| `pages[].aspect` | 아니오 | `[가로, 세로]` 픽셀. 기본 `[1280, 853]`. 그림 실제 비율과 같게 두세요. |
| `pages[].id` | 아니오 | 정규화 키. 없으면 `<테마 id>_p<번호>`. |
| `pages[].hero` | 아니오 | `{ "name": "...", "cx": 0~100, "cy": 0~100 }` — 도입 카드의 주인공 이름·위치. |
| `pages[].story` | 아니오 | 최대 5줄·각 300자. 쪽을 열 때 낭독합니다. |
| `pages[].congrats` | 아니오 | 소품을 모두 찾았을 때 하는 말. |
| `pages[].items` | 예 | 1~6개. 소품이 하나도 유효하지 않으면 그 쪽은 버려집니다. |
| `items[].key` | 예 | `^[a-z0-9][a-z0-9_]{1,31}$`, 쪽 안에서 유일. 진행도 키입니다. |
| `items[].name` | 예 | 24자 이하. 찾기 칩에 표시. |
| `items[].x`, `y` | 예 | **그림 크기에 대한 백분율 0~100** (좌상단 0,0 / 우하단 100,100). |
| `items[].r` | 예 | 판정 반지름. **그림 가로 길이에 대한 백분율** 0.5~20. |
| `items[].hint` | 아니오 | 힌트 문구 200자 이하. |
| `items[].line` | 아니오 | 찾았을 때 낭독할 대사 200자 이하. |

### 앱이 하는 일

1. 실행할 때마다 `catalog.json` 을 새로 받아 검증합니다. 잘못된 테마·쪽·소품은 조용히 건너뜁니다.
2. 쪽 그림을 `filesDir/themes/img/<테마 id>/<파일>` 에 받아 두고 다음부터는 그 파일을 씁니다(오프라인에서도 표시).
3. 새로 생긴 테마에는 책장에 `NEW` 배지가 붙고, 한 번 열어 보면 사라집니다.
4. 인터넷이 없거나 이 파일이 깨져 있어도 저장해 둔 목록과 내장 스토리로 그대로 동작합니다.

## 새 이야기 올리기 (하루 1편)

1. 그림을 1280×853(3:2) JPEG 로 만들어 `themes/<새 테마 id>/p1.jpg`, `p2.jpg` … 에 넣습니다.
2. `catalog.json` 의 `themes` 배열 **끝에** 새 테마 객체를 추가하고 `updatedAt` 을 고칩니다.
3. `python3 validate_catalog.py` — 형식·좌표·그림 파일을 앱과 같은 규칙으로 검사합니다(통과해야 올립니다).
4. `git add -A && git commit -m "테마 추가: <제목>" && git push`.
5. `https://raw.githubusercontent.com/1bandit-coder/story-hidden-catalog/main/catalog.json` 이 200 인지 확인합니다.

앱은 업데이트 없이 다음 실행에서 새 이야기를 받아 갑니다.
