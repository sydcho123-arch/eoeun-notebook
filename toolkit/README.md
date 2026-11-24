# 필기장 · 복습 쇼츠 · 문제 풀기 도구 (새 대화방 복원용)

새 대화에서: `git clone --depth 1 https://github.com/sydcho123-arch/eoeun-notebook && bash eoeun-notebook/toolkit/setup.sh`

- note8/ : 필기장 (gen2.py 도우미, render3.py → `python3 render3.py <이름>` 로 HTML→PDF, build_*.py 반별 예시)
- shorts/ : 복습 쇼츠 (mk12.py 기본, mk37.py 최신 예시, render.py s/<키>.json out/<키>.mp4 <bgm번호>, edge2.py 화면 잘림 검사)
- bgm/newbgm.py : 신나는 BGM 입히기 `python3 newbgm.py 입력.mp4 출력.mp4 <funk|swing|bossa|pop> <seed>`
- quiz/ : 문제 생성기 (초등 145문항 gen_e6b_*.py / gen_e5a_so.py, 중등 205문항 qlib.py+lib2.py+gen_*.py)
- logofix/ : 필기장 로고 규칙

## 쇼츠 BGM 규칙 (2026-11-21 결정)
기존 잔잔한 음악만 쓰지 않는다. 새 쇼츠는 약 절반을 신나는 음악(funk / swing / bossa / pop 돌아가며)으로, 나머지는 기존 잔잔한 음악으로 섞는다. 같은 날 쇼츠가 여러 개면 서로 다른 스타일.

## 문제 규칙 (2026-11-23 오류에서)
- 일반 보기를 "O "로 시작하지 않기 (앱이 O/X 문제로 보고 보기 2개만 보여 줌)
- 대소문자만 다른 보기 금지
