> **반 앱을 고치거나 올리기 전에 먼저 `판기록.md` 를 읽으세요.** (지금 판 번호, 올리는 순서, 지울 수 없는 것)

# eoeun-notebook
## 반 필기장 앱 구조 (2026-12-09부터)

- 회차·교재·필기장 자료는 각 반 앱의 **data.js** 파일에 있습니다 (`window.NB_DATA = {...};`).
- **2027-01-01부터 앱 본체는 play.html**(아래의 index.html 은 모두 play.html 로 읽을 것). 새 index.html 은 가로 화면 틀이라 고치지 않습니다.
- index.html에는 게임·화면 코드만 있고, `const DATA = window.NB_DATA ...` 한 줄로 data.js를 씁니다.
- 자료를 고칠 때는 data.js만 받아서 고치고 data.js만 올립니다. index.html(4MB 넘음)은 건드리지 않습니다.
- 아이폰 GitHub 사이트도 같은 구조: 저장소의 data.js만 바꾸면 됩니다 (`tools/sync.py ... <data.js> <저장소>`).
- 바꾸기 전 원본은 `backup/2026-12-09-data-split/`에 있습니다.

### 도구
- `tools/nightly.py check|patch <code> <data.js> <저널 폴더> [out/data.js]`
- `tools/sync.py need|build <code> "<반 이름>" "<짧은이름>" <data.js 또는 index.html> <저장소>`
- `tools/keepcheck.py <반> <올릴 폴더>` : 올리기 전 「섞임 검사」 — 다른 대화에서 고친 것이 지워지지 않았는지 확인, 「통과」여야 올림 (2026-12-22)
