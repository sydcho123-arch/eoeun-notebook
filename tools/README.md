# 아이폰 반 GitHub 미러 동기화 도구

대상 5개 반 (아티팩트 slug → 저장소)
- e6a 초6 A반 (짧은이름 초6A): 101079e9-829e-447c-9fd4-f312c03f560b → sydcho123-arch/eoeun-e6a
- e6b 초6 B반 (초6B): 0ab0a41d-0de8-4898-9d01-0e23d32beb2d → sydcho123-arch/eoeun-e6b (11/23 추가)
- m1a 중1 A반 (중1A): 2045cdbb-c5c5-4a9d-8601-1fa0cf55bba2 → sydcho123-arch/eoeun-m1a
- m1c 중1 C반 (중1C): ec269d2d-a4eb-4af4-84ac-ba854f4db771 → sydcho123-arch/eoeun-m1c
- (m2 중2반: 2026-12-29 종강, 앱 삭제. eoeun-m2 저장소는 게임용 eoeun-game-lv30으로 바뀜 — 여기에 아무것도 올리지 말 것)

순서 (반마다)
1. add_repo(owner=sydcho123-arch, repo=eoeun-<code>, access=push) 후 git clone --depth 1
2. read_file(slug, paths=["index.html"]) 로 라이브 HTML 받기 (저장된 파일 경로 사용)
3. `python3 sync.py need <code> "<반 이름>" "<짧은이름>" <html> <repo>` → 빠진 blob id 목록
4. 빠진 id마다 read_asset(slug, id, max_bytes=4194304) → 저장된 파일을 `<repo>/a/<id>.<확장자>` 로 복사 (png/jpg/mp4/pdf/mp3 등 content_type 기준)
5. `python3 sync.py build ...` → "ok N assets"
6. git add -A, commit, `git -c push.negotiate=true push origin main`

## 밤 자동 갱신 비교 도구 (nightly.py, 2026-12-03)
- `python3 nightly.py check <code> <app.html> <journal_dir>` → 빠진 회차·문구 차이·중복·빠진 필기장·교재 차이·대기 교재를 JSON으로 보여 줌
- `python3 nightly.py patch <code> <app.html> <journal_dir> <out.html>` → 빠진 회차(진도·숙제)만 채운 새 HTML. 바뀐 게 없으면 NOCHANGE
- journal_dir: ArtifactData list(out_dir=...)로 받은 classSessions / classNotebooks / classes 폴더
- 중3 A반은 없어진 반(2026-12-03 선생님 확인) — 대상 아님
