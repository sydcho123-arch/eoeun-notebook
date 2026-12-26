# 12-26 13:10 선생님: 문법별 종합테스트(zg-) UNBELIEVABLE 게이지 30% → 35% : <src> <dst> [one]
import sys,re,hashlib
src,dst=sys.argv[1:3];ONE=len(sys.argv)>3
g=open(src+('/index.html' if ONE else '/game.js'),encoding='utf-8').read()
def rep(a,b):
    global g
    assert g.count(a)==1,(a,g.count(a));g=g.replace(a,b)
if "else if(ZG)LVH.add(30,'UNBELIEVABLE');" in g:      # 문법별 종합테스트가 있는 반
    rep("else if(ZG)LVH.add(30,'UNBELIEVABLE');","else if(ZG)LVH.add(35,'UNBELIEVABLE');/* 12-26 선생님: 문법별 30 → 35% */")
    rep("(zt==='zg'?30:zt?50:30)+'%'","(zt==='zg'?35:zt?50:30)+'%'")
else:                                                   # 아직 없는 반·고2A: 게이지만 미리
    rep("if(ZT)LVH.add(50,'UNBELIEVABLE');","if(ZT)LVH.add(50,'UNBELIEVABLE');else if(/^zg-/.test(id||''))LVH.add(35,'UNBELIEVABLE');/* 12-26 선생님: 문법별 35% */")
    rep("LVH.unbWin(title,i0,ZT)}","LVH.unbWin(title,i0,ZT?1:/^zg-/.test(id||'')?'zg':0)}")
    if ONE:
        rep("(zt?50:30)+'%'","(zt==='zg'?35:zt?50:30)+'%'"); rep(":(zt?500:100))+'개를",":(zt==='zg'?100:zt?500:100))+'개를")
    else:
        rep("(zt==='zg'?45:zt?50:30)+'%'","(zt==='zg'?35:zt?50:30)+'%'"); rep(":(zt==='zg'?250:zt?500:100))+'개를",":(zt==='zg'?100:zt?500:100))+'개를")
if ONE: open(dst+'/index.html','w',encoding='utf-8').write(g);print('ok h2a');sys.exit()
hv=hashlib.sha256(g.encode()).hexdigest()[:10];h=open(src+'/index.html',encoding='utf-8').read();h,n=re.subn(r'game\.js\?v=[0-9a-f]+','game.js?v='+hv,h);assert n==1
open(dst+'/game.js','w',encoding='utf-8').write(g);open(dst+'/index.html','w',encoding='utf-8').write(h);print('ok',hv)
