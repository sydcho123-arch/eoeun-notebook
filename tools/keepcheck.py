#!/usr/bin/env python3
# 올리기 전 「섞임 검사」 — 다른 대화에서 고친 것이 지워지지 않았는지 본다 (2026-12-22 선생님)
# 쓰는 법: python3 keepcheck.py <반> <올릴 폴더>
#   반: h2a e5a e5b e6a e6b m1a m1b m1c  (m2 중2반은 2026-12-29 종강·제외)   폴더: index.html play.html game.js sets.js data.js 가 있는 곳
#   올릴 파일만 있어도 된다. 없는 파일은 「안 봄」으로 표시한다.
#   2027-01-01부터 모든 반: 앱 본체(옛 index.html)는 play.html. index.html 은 가로로 돌려 주는 얇은 틀 — 고치거나 옛 index.html 로 덮지 말 것
#   고2A(h2a)는 play.html 하나에 게임이 다 들어 있다.
#   판 번호와 바뀐 내용은 이 저장소의 「판기록.md」. 올린 대화가 KEEP 과 판기록에 직접 적는다(선생님이 옮기지 않으시게, 2027-01-02)
# 새로 고친 것이 있으면 KEEP에 한 줄을 더한다. 일부러 없앤 것이면 그 줄을 지우고 문서에 적는다.
import sys, os, re, hashlib
STU = ['e5a', 'e5b', 'e6a', 'e6b', 'm1a', 'm1b', 'm1c']
ALL = ['h2a'] + STU
KEEP = [  # (반 목록, 파일, 있어야 하는 글자, 설명)
 (ALL, 'game.js', 'function keepIn(){', '01-02 긴 안내 글이 화면 밖으로 잘리지 않게'),
 (ALL, 'play.html', 'var on=0,off=0,oc=0;', '01-02 느린 기기에서 전체화면이 풀렸다 켜지지 않게'),
 (ALL, 'game.js', '/* 2027-01-02 14:48 선생님: 스킬을 올릴 때도 행동력 1 */', '01-02 스킬 올릴 때도 행동력 1'),
 (STU, 'sets.js', 'NS0101', '2027-01-01 서술형 채점: 이름·명사+\'s 줄임말 정답, 줄여 쓰세요는 줄인 답만'),
 (ALL, 'game.js', 'function sgScene(', '12-31 21:03 첫돌 잔치 밤의 노래(맥주집 악단)'),
 (ALL, 'game.js', 'function sgHat(', '12-31 모자 쓴 아저씨를 마을 식당과 같은 모습으로'),
 (ALL, 'game.js', 'function enhCost(id,n){return ENHGC', '12-31 20:28 장비별 강화 비용 · 4강 1.5배 · 4·5강 수치 내림'),
 (ALL, 'game.js', '강화하는 방법과 비용', '12-31 설명서 강화 3쪽'),
 (ALL, '!index.html', 'rotate(90deg)', '01-01 가로 틀'),
 (ALL, '!index.html', "fr.src='play.html'", '01-01 틀이 본체를 엶'),
 (ALL, 'play.html', 'window.__SH=P', '01-01 전체화면·우편함을 틀에 부탁'),
 (ALL, 'play.html', 'id="wide39"', '01-01 가로용 창 모양'),
 (ALL, 'play.html', 'mnturn', '01-01 세로·가로 바꾸기 단추'),
 (ALL, 'play.html', '.sgskip{display:none!important}', '01-01 22:13 모든 씬 건너뛰기 없음'),
 (ALL, 'play.html', '/* mnturn2 01-01', '01-01 23:43 메뉴 「세로로 하기」 단추를 눈에 잘 띄게'),
 (ALL, 'play.html', "'세로로 하기':'가로로 하기'", '01-01 23:43 「세로로 하기」 글씨'),
 (ALL, 'play.html', "if(!c._ox)c._ox=", '01-02 00:08 돌린 화면에서 스킬 트리·전투 기술 목록·순서표 밀기'),
 (['h2a'], 'play.html', "EPMUS='f:danbi'", '01-01 23:43 고2A 마지막 장면 음악'),
 (['h2a'], 'play.html', 'html body .epi .epimg img{', '01-01 23:43 고2A 가로에서 사진 아래 글 안 잘림'),
 (['h2a'], 'play.html', 'function card(p){', '01-02 00:23 고2A 장면 사이 이름 화면'),
 (ALL, 'index.html', '#vgeq .evi i.emo', '12-22 창고 빈칸 아이템 그림·등급표 위치'),
 (ALL, 'game.js', 'T(Math.round(c0),Math.round(c0)).h=2;', '12-22 고대 골렘전 가운데 3층 칸'),
 (ALL, 'game.js', 'T(7,7).h=2;/* 12-22 20:39', '12-22 이끼 낀 유적 가운데 3층 칸'),
 (ALL, 'game.js', 'function og2(){', '12-23 두 번째가 끝인 스킬 120 (12-23 전에 찍은 학생은 45로 환불)'),
 (ALL, 'game.js', "slot:'ac',hp:50,int:5,rgn:1", '12-23 첫돌 등불 체력 +50·지능 +5·매 턴 1%'),
 (ALL, 'game.js', "'천 개의 화살':10/* 12-23", '12-23 천 개의 화살 쉬는 턴 10'),
 (ALL, 'game.js', "r:[4,4,4,5],min:2,mul:[1.5,1.65,1.8,2.4],mark:[10,15,20,35]", '12-23 조준 사격 Lv.4'),
 (ALL, 'game.js', '===== ev0101', '2027-01-01 하루 새해 2배 이벤트 (1/2부터 이 줄을 빼도 됨)'),
 (ALL, 'game.js', 'ev1225', '12-25 하루 크리스마스 이벤트 (12-26부터 이 줄을 빼도 됨)'),
 (ALL, 'game.js', 'hpfx1224', '12-24 유령이 아닌데 체력 0으로 남던 오류'),
 (ALL, 'game.js', 'window.__pzNo=lock', '12-30 석상 소문 뒤 축제 광장 못 감'),
 (['m1a', 'e6b'], 'sets.js', 'function mkShow(it,h,r,nx)', '12-31 문장 만들기(문법마다 150문제)'),
 (STU, 'sets.js', 'function onCommit(S)', '12-31 오답노트(틀린 문제 200개부터 섹터)'),
 (STU, 'game.js', "LVH.open=function(n){if(n>=20){try{X.toast('🔒 다음 이야기는 준비 중", '🔴 Lv.20 잠금 — 선생님이 풀라고 할 때까지 절대 지우지 말 것 (12-31 다시 확인)'),
 (STU, 'game.js', 'function gcap(l){return l.lv===19?100:150}', '12-31 레벨 19 게이지 100 고정'),
 (STU, 'game.js', '12-31 오답노트 스킬 포인트', '12-31 오답노트 스킬 포인트 섹터 3까지'),
 (['m1a'], 'sets.js', 'gift1230out', '12-30 정시윤 광장에서 꺼내기'),
 (['m1a'], 'sets.js', 'gift1224ap', '12-24 중1A 정시윤 크라운 200·행동력 6'),
 (['e6a'], 'sets.js', 'e6a-1224-18', '12-24 초6A 문제 145문항'),
 (['e6a'], 'sets.js', 'e6a-1231-20', '12-31 초6A 문제 145문항'),
 (['e6a'], 'data.js', '"title":"<의무의 m.v - must>"', '12-31 초6A 필기장'),
 (['e6a'], 'sets.js', 'e6a-1229-19', '12-29 초6A 문제 145문항'),
 (['e5a'], 'sets.js', 'e5a-1228-15', '12-28 초5A 문제 145문항'),
 (['e5a'], 'sets.js', 'e5a-1230-16', '12-30 초5A 문제 145문항'),
 (['e5a'], 'data.js', '"title":"<R.P - ⓞ>"', '12-30 초5A <R.P - ⓞ> 필기장'),
 (['e6a'], 'data.js', '"title":"<used to + v>"', '12-29 초6A <used to + v> 필기장'),
 (['m1a'], 'sets.js', 'm1a-1223-1', '12-23 중1A 문제 205문항'),
 (['m1a'], 'sets.js', 'm1a-1230-1', '12-30 중1A 문제 205문항'),
 (['m1a'], 'data.js', '"title":"<ⓝ을 수식할 때>"', '12-30 중1A 필기장'),
 (['m1a'], 'sets.js', 'm1a-1230-2', '12-30 중1A 둘째 문제 205문항'),
 (['m1a'], 'data.js', '"title":"<행동을 기반으로 사용하는 ⓥ>"', '12-30 중1A 둘째 필기장'),
 (['e6b'], 'sets.js', 'ZTEND={"4":7}', '12-28 초6B 4블록 7회차 종료 종합테스트'),
 (['e5b', 'e6a', 'e6b', 'm1a', 'm1b', 'm1c'], 'sets.js', 'var __FA=', '12-28 서술형 문장 전체·다른 시제 정답'),
 (ALL, 'game.js', '12-28 21:47 선생님: Lv.10 전에는 스킬 포인트', '12-28 Lv.10 전 스킬 포인트 안내 숨김'),
 (ALL, 'game.js', 'n+=(k>=30&&k<40?250:k>=20&&k<30?200:', '12-28 레벨 업 보상 20~29 200 · 30~39 250'),
 (ALL, 'game.js', 'function apHush(){', '12-28 Lv.10 전 행동력 안내 숨김'),
 (['e6a'], 'sets.js', '→ He ( ) touch a cat.', "12-28 초6A won't 문제 고침"),
 (['e6b'], 'sets.js', 'e6b-1228-24', '12-28 초6B 문제 145문항'),
 (['e6b'], 'data.js', '"date":"2026-12-28","title":"<to + ⓥ (ⓐ)> (3)"', '12-28 초6B 필기장'),
 (ALL, 'game.js', 'function winMark()', '12-29 마지막 적이 쓰러지는 순간 이긴 것으로 저장'),
 (ALL, 'game.js', 'q.winL;if(!L||BT)return;', '12-29 못 받은 전리품 다시 켤 때'),
 (ALL, 'game.js', 'if(first&&i>0)return pg;', '12-29 대사가 끝줄로 건너뛰던 것'),
 (ALL, 'game.js', 'if(w._mg!==7){w._mg=7;', '12-29 창고 한 칸에 99개'),
 (ALL, 'game.js', 'function one1(id)', '12-29 장비·강화 물약·보스 아이템은 1개씩'),
 (ALL, 'game.js', 'Object.keys(d).filter(function(k){return DEXZ[k]}).length', '12-29 몬스터 도감에서 안 나오는 황소개구리(Lv.3) 뺌 · 29종'),
 (STU, 'game.js', 'function dieMark(sp0,why)', '12-28 물·벼랑에 떨어지는 순간 바로 저장 (나가도 유령)'),
 (STU, 'game.js', 'qbl.nLive=Date.now()', '12-28 일반 전투에서 쓰러지는 순간 앱을 꺼도 유령'),
 (['m1a'], 'sets.js', 'gift1228bug', '12-28 정시윤 크라운 400'),
 (['m1a'], 'sets.js', 'gift1229c4', '12-29 정시윤 크라운 400'),
 (['m1a'], 'sets.js', 'gift1229s2', '12-29 정시윤 크라운 400 · 스킬 포인트 2'),
 (['m1a'], 'sets.js', 'gift1229dw', '12-29 정시윤 다이어 울프 이긴 것으로'),
 (['m1a'], 'sets.js', 'gift1228b2', '12-28 정시윤 크라운 200 더'),
 (['m1a'], 'sets.js', 'm1a-1228-2', '12-28 중1A 두 번째 문제 205문항'),
 (['m1a'], 'data.js', '<v-ing (a) 현재분사>', '12-28 중1A 현재분사 필기장'),
 (['m1a'], 'sets.js', 'm1a-1228-1', '12-28 중1A 문제 205문항'),
 (['m1a'], 'data.js', '"date":"2026-12-28","title":"<v-ing (n) 동명사>"', '12-28 중1A 동명사 필기장'),
 (['m1b'], 'sets.js', 'm1b-1228-1', '12-28 중1B 문제 205문항'),
 (['m1b'], 'data.js', '"date":"2026-12-28","title":"<F.ad>"', '12-28 중1B <F.ad> 필기장'),
 (['m1c'], 'sets.js', 'm1c-1230-1', '12-30 중1C 문제 205문항'),
 (['m1c'], 'data.js', '"title":"<be ⓥ + able + to + ⓥ>"', '12-30 중1C 필기장'),
 (['m1c'], 'sets.js', 'm1c-1228-1', '12-28 중1C 문제 205문항'),
 (['m1c'], 'data.js', '"date":"2026-12-28","title":"<m.v>"', '12-28 중1C <m.v> 필기장'),
 (['m1c'], 'sets.js', 'm1c-1223-1', '12-23 중1C 문제 205문항'),
 (['e6a', 'm1b', 'm1c'], 'sets.js', 'window.ZGCFG=[', '12-26 문법별 종합테스트 (초6A 4·중1B 3·중1C 2)'),
 (['e6a', 'e6b', 'm1a', 'm1b', 'm1c'], 'game.js', 'PQG=[0,20,30,45]', '문법별 종합테스트 보상 (크라운 20·30·45 / 170)'),
 (STU, 'sets.js', 'var __QX=', '12-22 문제 오류 점검'),
 (['m1a', 'm1b', 'm1c'], 'sets.js', 'var __ZX=', '12-22 종합테스트 서술형 다른 정답'),
 (['e5b'], 'data.js', '"seq":8,"date":"2026-12-22"', '12-22 초5B 4블록 8회차(종합테스트 열림)'),
 (['e6a'], 'data.js', '"title":"<m.v>"', '12-22 초6A <m.v> 필기장'),
 (['e6a'], 'sets.js', 'e6a-1222-17', '12-22 초6A 문제 145문항'),
]
# 🔴 학생 반에 있으면 안 되는 글자 (12-31 선생님: 단어 문제는 레벨 20~29가 다 끝날 때까지 아이들이 못 보게)
BAN = [(STU, k, '단어 문제 — 선생님이 열라고 할 때까지 학생 반 금지') for k in ('VOCAB31', 'zg-vo', 'zv-')]
def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ALL: sys.exit('쓰는 법: keepcheck.py <반> <폴더>')
    c, d = sys.argv[1:]; bad = skip = 0; T = {}
    for who, f, key, why in KEEP:
        if c not in who: continue
        if f[:1] == '!': f = f[1:]
        elif os.path.exists(os.path.join(d, 'play.html')) and (c == 'h2a' or f == 'index.html'): f = 'play.html'  # 2027-01-01: 게임 본체가 play.html, index.html 은 가로 틀
        else: f = 'index.html' if c == 'h2a' else f
        p = os.path.join(d, f)
        if not os.path.exists(p): print(f'  안 봄  {f}: {why}'); skip += 1; continue
        t = T.setdefault(p, open(p, encoding='utf-8').read())
        nz = lambda x: x.replace('": ', '":').replace(', "', ',"')  # 12-28 자동 갱신은 띄어쓰기를 넣어 저장함
        if key in t or (f == 'data.js' and nz(key) in nz(t)): print(f'  있음   {f}: {why}')
        else: print(f'  ✗ 없음 {f}: {why}'); bad += 1
    for who, k, why in BAN:
        if c not in who: continue
        for p in os.listdir(d):
            if p.endswith(('.js', '.html')) and k in open(os.path.join(d, p), encoding='utf-8', errors='ignore').read(): print(f'  ✗ 금지 {p}: {k} {why}'); bad += 1
    # 01-02: play.html 의 game.js?v= 는 game.js sha256 앞 10자리와 같아야 함(다르면 학생 기기가 옛 game.js 를 계속 씀)
    gp, pp = os.path.join(d, 'game.js'), os.path.join(d, 'play.html')
    if c != 'h2a' and os.path.exists(gp) and os.path.exists(pp):
        h = hashlib.sha256(open(gp, 'rb').read()).hexdigest()[:10]; v = re.findall(r'game\.js\?v=(\w+)', open(pp, encoding='utf-8').read())
        if v and all(x == h for x in v): print('  있음   play.html: game.js?v= 짝')
        else: print(f'  ✗ 짝 안 맞음 play.html 의 game.js?v={v} ≠ {h}'); bad += 1
    if len(T) == 0: print('올릴 폴더에 볼 파일이 없음'); sys.exit(2)
    print(f'{c}: ' + ('올리기 금지 — 최신판을 다시 받아 그 위에 고칠 것' if bad else '통과') + (f' (안 본 것 {skip}개)' if skip else ''))
    sys.exit(1 if bad else 0)
main()
