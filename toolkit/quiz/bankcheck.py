#!/usr/bin/env python3
"""필기장 앱 문제은행 검사 — 통과해야만 올린다 (2026-12-22 선생님: 「문제 규칙 안 어기게 기록 · 개수」)
사용: python3 bankcheck.py <items.json> <elem|mid>     elem = 초5·초6(145문항) · mid = 중1·중2(205문항)"""
import json,sys,re
from collections import Counter
STD={'elem':{'2':35,'3':35,'4':25,'5':25,'w':25},'mid':{'2':35,'3':35,'4':45,'5':45,'w':45}}
def check(L,kind):
    E=[];W=[];T=STD[kind];need=sum(T.values())
    c=Counter('w' if x.get('w') else str(len(x['o'])) for x in L)
    if len(L)!=need: E.append(f'개수 {len(L)}문항 — {need}문항이어야 합니다')
    for k in ('2','3','w'):
        if c[k]!=T[k]: E.append(f'{k}지/서술형 {c[k]} — {T[k]} 이어야 합니다')
    if c['4']+c['5']!=T['4']+T['5']: E.append(f"4지+5지 {c['4']+c['5']} — {T['4']+T['5']} 이어야 합니다")
    seen={}
    for i,x in enumerate(L):
        q=x['q']; t=f'{i}번 「{q[:40]}」 '
        if re.search(r'_{4,}',q): E.append(t+'빈칸 밑줄이 4개 이상 (___ 만)')
        if not x.get('e'): E.append(t+'해설 없음')
        if re.search(r'[①-⑤]\s*번|[1-5]\s*번(은|이|만|째|과|,)|선택지\s*[1-5]|첫 ?번째 (보기|선택지)',x.get('e','')): E.append(t+'해설에 보기 번호')
        if x.get('w'):
            A=x.get('ans') or []
            if not A: E.append(t+'서술형 정답 없음'); continue
            if q.split('\n')[0].strip() in [a.strip() for a in A]: E.append(t+'문제와 정답이 같음')
            if len(set(A))!=len(A): E.append(t+'정답 중복')
            fix='( )' not in q and '(   )' not in q and not x.get('H')
            if fix and '\n' in q: E.append(t+'고쳐쓰기 문제에 줄바꿈 (입력칸에 그대로 들어감)')
            if fix and len(A)==1 and re.search(r'\b(is|are|am|was|were|do|does|did)\b',A[0]): W.append(t+f'다른 정답(현재/과거) 확인 필요 → {A[0]}')
        else:
            o=x['o']
            if len({s.strip().lower() for s in o})!=len(o): E.append(t+'보기 중복(대소문자만 다른 것 포함)')
            for a in ([x['a']] if not x.get('m') else x['m']):
                if not 0<=a<len(o): E.append(t+'정답 번호 범위 밖')
            if len(o)>2 and any(s.startswith('O ') for s in o): E.append(t+"보기가 'O ' 로 시작")
            if '___' in q and not re.search('[가-힣]',re.sub('빈칸에 알맞은 [^\n]*','',q)) and any(re.fullmatch(r'(is|are|am|was|were|do|does|did|and|or|but|must|may|can)',s.strip()) for s in o): W.append(t+'우리말 뜻이 없는 빈칸 — 답이 둘인지 확인 필요')
            if '맞는 문장' in q or '틀린 문장' in q or '알맞은 문장' in q:
                for s in (z for z in o if re.search('[A-Za-z]{2}',z)): seen.setdefault(s.strip(),[]).append((i,o.index(s)==x['a'],'틀린' in q))
        k=(q,tuple(sorted(x.get('o') or [])))
        if k in seen and seen[k]=='dup': E.append(t+'똑같은 문제가 또 있음')
        seen[k]='dup'
    # 같은 문장이 한 곳에서는 맞고 다른 곳에서는 틀린 문장으로 쓰였는지
    for s,v in seen.items():
        if isinstance(v,list):
            r={(a!=w) for _,a,w in v}
            if len(r)>1: E.append(f'모순: 「{s}」 이 맞는 문장·틀린 문장 양쪽에 있음 {[n for n,_,_ in v]}')
    return E,W
if __name__=='__main__':
    L=json.load(open(sys.argv[1],encoding='utf-8')); E,W=check(L,sys.argv[2])
    for w in W: print('확인:',w)
    for e in E: print('오류:',e)
    print(f'문항 {len(L)} · 오류 {len(E)} · 확인할 것 {len(W)}'); print('올리기 금지' if E else '통과'); sys.exit(1 if E else 0)
