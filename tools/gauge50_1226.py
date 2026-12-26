# 12-26 선생님: 블록 종합테스트 UNBELIEVABLE 창 글자 게이지 60% → 50% (실제 값은 50%) : <src> <dst> [one]
import sys,re,hashlib
src,dst=sys.argv[1:3];ONE=len(sys.argv)>3
g=open(src+('/index.html' if ONE else '/game.js'),encoding='utf-8').read()
def rep(a,b):
    global g
    assert g.count(a)==1,(a,g.count(a));g=g.replace(a,b)
if ONE: rep("lines.push('📈 레벨 게이지 +50%');","lines.push('📈 레벨 게이지 +'+(zt?50:30)+'%');")
else: rep(":zt?60:30)+'%');",":zt?50:30)+'%');")
rep("종합테스트 크라운 500 · 게이지 60% ·","종합테스트 크라운 500 · 게이지 50%(12-26 확인) ·")
if ONE: open(dst+'/index.html','w',encoding='utf-8').write(g);print('ok h2a');sys.exit()
hv=hashlib.sha256(g.encode()).hexdigest()[:10];h=open(src+'/index.html',encoding='utf-8').read();h,n=re.subn(r'game\.js\?v=[0-9a-f]+','game.js?v='+hv,h);assert n==1
open(dst+'/game.js','w',encoding='utf-8').write(g);open(dst+'/index.html','w',encoding='utf-8').write(h);print('ok',hv)
