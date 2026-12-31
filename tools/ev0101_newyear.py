# 🎊 새해 이벤트 (2027-01-01 하루) : python3 ev0101_newyear.py <src dir> <dst dir> [one = 고2A index.html 하나]  — ev1225 크리스마스 이벤트가 이미 들어 있는 판에 얹음. 2배 규칙은 크리스마스와 똑같음
import sys,re,hashlib
src,dst=sys.argv[1:3]; ONE=len(sys.argv)>3
g=open(src+('/index.html' if ONE else '/game.js'),encoding='utf-8').read(); assert 'ev0101' not in g and g.count('===== ev1225')==1
assert g.count("window.__evOn()?700:500")==1 and g.count("window.__evNo=ZT;")==2 and g.count("(zt==='zg'?340:zt?700:200)")==1
i=g.index("/* ===== 🎄 크리스마스 이벤트 (2026-12-25"); a="/* 마을에서 폰 뒤로가기 → 바로 칠판"; assert g.count(a)==1; j=g.index(a); ev=g[i:j]
for x,y,n in [("🎄 크리스마스 이벤트 (2026-12-25 하루만 · 12-24 20:11 선생님 지시 · 12-17 이벤트와 같은 방식)","🎊 새해 이벤트 (2027-01-01 하루만 · 12-31 16:03 선생님 지시 · 크리스마스 이벤트와 같은 규칙)",1),
 ("2026-12-26 0시(한국 시간)","2027-01-02 0시(한국 시간)",1),("2026-12-25T00:00:00+09:00","2027-01-01T00:00:00+09:00",1),("2026-12-26T00:00:00+09:00","2027-01-02T00:00:00+09:00",1),
 ("window.__evIc='🎄'","window.__evIc='🎊'",1),("🎄 메리 크리스마스! 오늘","🎊 새해 복 많이 받으세요! 오늘",1),("🎄 크리스마스 이벤트 · ","🎊 2027 새해 이벤트 · ",1),
 ("linear-gradient(#d8404a,#a81e2c)","linear-gradient(#3a5fb8,#23356f)",1)]:
    assert ev.count(x)==n,(x,ev.count(x)); ev=ev.replace(x,y)
ev=ev.replace('ev1225','ev0101'); assert '크리스마스' not in ev.split('\n',1)[1] and '12-25' not in ev
g=g[:j]+ev+g[j:]
if ONE: open(dst+'/index.html','w',encoding='utf-8').write(g); print('ok h2a'); sys.exit()
hv=hashlib.sha256(g.encode()).hexdigest()[:10]
h=open(src+'/index.html',encoding='utf-8').read(); m=re.findall(r'game\.js\?v=[0-9a-f]+',h); assert len(m)==1
open(dst+'/game.js','w',encoding='utf-8').write(g); open(dst+'/index.html','w',encoding='utf-8').write(h.replace(m[0],'game.js?v='+hv)); print('ok',hv)
