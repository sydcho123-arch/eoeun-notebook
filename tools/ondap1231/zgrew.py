import sys
# 12-31 초5A·초5B: 문법별(zg-) 보상 코드만 옮기기(오답노트 보상이 문법별과 같아지게) — zgport_1226.py 의 game.js 부분과 같은 고침. python3 zgrew.py <폴더> (patch.py 보다 먼저)
p=sys.argv[1]+'/game.js';g=open(p,encoding='utf-8').read()
if "ZG=/^zg-/" in g: sys.exit('이미 있음')
def rg(a,b):
    global g
    assert g.count(a)==1,(a[:70],g.count(a));g=g.replace(a,b)
rg("PQZ=[0,30,50,70];","PQZ=[0,30,50,70],ZG=/^zg-/.test(id||''),PQG=[0,20,30,45];/* 12-31 문법별(zg-) 보상 — 오답노트가 씀 · 중1A 와 같음 */")
rg("var add=(ZT?PQZ:PQ)[nw]-(ZT?PQZ:PQ)[cur];","var PT=ZT?PQZ:ZG?PQG:PQ,add=PT[nw]-PT[cur];")
rg("LVH.quiz(cur,nw,ZT)}catch","LVH.quiz(cur,nw,ZT,ZG)}catch")
rg("?700:500):100,'👑 UNBELIEVABLE","?700:500):ZG?170:100,'👑 UNBELIEVABLE")
rg("window.__ztU=ZT;if(ZT)LVH.add(50,'UNBELIEVABLE');else if(/^zg-/.test(id||''))LVH.add(35","window.__ztU=ZT?1:ZG?'zg':0;if(ZT)LVH.add(50,'UNBELIEVABLE');else if(ZG)LVH.add(35")
rg("ZT?1:/^zg-/.test(id||'')?'zg':0)}","ZT?1:ZG?'zg':0)}")
rg("LVH.quiz=function(cur,nw){LVH.add(PCT[nw]-PCT[cur],","LVH.quiz=function(cur,nw,zg){var P=zg?[0,5,8,10]:PCT;LVH.add(P[nw]-P[cur],")
rg(":(zt==='zg'?100:zt?500:100))+'개를",":(zt==='zg'?170:zt?500:100))+'개를")
rg("apGain(window.__ztU?10:5,'UNBELIEVABLE 👑')","apGain(window.__ztU==='zg'?6:window.__ztU?10:5,'UNBELIEVABLE 👑')")
rg("LVH.quiz=function(cur,nw,zt){_q(cur,nw);","LVH.quiz=function(cur,nw,zt,zg){_q(cur,nw,zg);")
open(p,'w',encoding='utf-8').write(g);print('문법별 보상 넣음')
