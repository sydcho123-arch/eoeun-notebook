# 필기장 앱 data.js 분리 전 백업 (2026-12-09)

회차·교재 데이터(const DATA 줄)를 data.js로 옮기기 직전의 상태입니다.

| 반 | 아티팩트 버전 | index.html sha256 | 백업 |
|---|---|---|---|
| 초5A e5a | 1796747246-ec81 | 568e0bb641d0e8e671bd9cce33aff920bafc99fffefd8e061bb75dc446acbecd | e5a/index.html (전체) |
| 초5B e5b | 1796747248-ea02 | 71a6eb8929372b4eb1b73f2e3ba4a84a65226e6450901233fce3e7aa6679ba28 | e5b/index.html (전체) |
| 초6A e6a | 1796747249-2aaa | f87f0f48c54b51010f61042a8910726f11f1a90659753245f8862eb3fd6ea380 | e6a/index.html (전체) |
| 초6B e6b | 1796747250-a816 | c8bf53005e146f0b9d4ee9e2814ad5872a6ffe80c14be653cde9e755a6476273 | e6b/index.html (전체) |
| 중1C m1c | 1796747254-28a4 | 81104701b3556a1f3db9c0a60150ff854d6d1c04eecbd88ffc9f587e6b47a0ac | m1c/index.html (전체) |
| 중1A m1a | 1796747252-1cdf | 598c4983c36a5c1a3c678fff2670ced61f9c2b2fcf6cdf3b103744669d364171 | m1a/DATA-line.txt (바뀐 줄) |
| 중1B m1b | 1796747253-1321 | 00bdadc18764384143091dad3c78f4e1571d6fbc57374695d5502244ca0ac5bb | m1b/DATA-line.txt (바뀐 줄) |
| 중2 m2 | 1796747255-3895 | 8341bd62e2fd8b73b970636e4b0a403f913156a3ea757e470affec496a11dd50 | m2/DATA-line.txt (바뀐 줄) |

중1A·중1B·중2는 index.html이 4MB를 넘어 전체를 받을 수 없어서, 바뀌는 부분만 보관합니다.
바뀌는 곳은 딱 두 군데이고 edits.json에 적혀 있습니다. 되돌릴 때는 edit_version으로 반대로(new_text → old_text) 바꾸면
위 sha256과 똑같은 파일이 됩니다. (DATA-line.txt는 edit_version이 정확히 한 번 일치해야만 적용되므로, 적용에 성공했다면 그 자체로 원본과 같다는 확인입니다.)

## 바뀌는 두 곳
1. `<script>\nconst CLASS_LABEL = "` 앞에 data.js를 불러오는 한 줄 추가
2. `const DATA = {...};` 줄 → `const DATA = (window.NB_DATA ...)?window.NB_DATA:{빈 자료};`

## 적용 결과 (2026-12-09)
| 반 | 적용 후 아티팩트 버전 | 방법 |
|---|---|---|
| 중1A | 1796775094-1971 | edit_version (원본 DATA 줄과 정확히 일치해야 적용 → 일치 확인됨) |
| 중1B | 1796775609-6ade | edit_version (같음) |
| 중2 | 1796775335-a1f7 | edit_version (같음) |
| 초5A | 1796775184-d43b | 백업한 판 위에 publish_files |
| 초5B | 1796775186-0e0b | 〃 |
| 초6A | 1796775189-2253 | 〃 |
| 초6B | 1796775191-1998 | 〃 |
| 중1C | 1796775193-b476 | 〃 |
