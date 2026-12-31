import sys,re,hashlib
# 사용: patch.py <폴더>  — 설명서 강화 2쪽 + 강화 창 「지금 → 강화하면」 (2026-12-31)
d=sys.argv[1];H=__file__.rsplit('/',1)[0]
import os
G=d+'/game.js' if os.path.exists(d+'/game.js') else d+'/index.html'   # 고2A는 index.html 한 파일
s=open(G,encoding='utf-8').read()
if 'function enhDiff' in s: sys.exit('이미 있음')
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:70]);s=s.replace(a,b)
R(" /* 9. 컴퓨터 조작 */",open(H+'/man.js',encoding='utf-8').read()+" /* 9. 컴퓨터 조작 */")
R("function enhPanel(){var s=ST()",open(H+'/diff.js',encoding='utf-8').read()+"function enhPanel(){var s=ST()")
R("""h+='<div class="ehn">+'+nx+' → '+enhTxt(it.d.slot,nx)+'</div>""","""h+='<div class="ehn">'+enhDiff(it.id,nx)+'</div>""")
R("""강화</b><p>'+enhTxt(d.slot,n)+'<br>성공 확률""","""강화</b><p class="ehn">'+enhDiff(id,n)+'<br>성공 확률""")
open(G,'w',encoding='utf-8').write(s)
if G.endswith('index.html'): print('ok',d,'한 파일');sys.exit()
i=open(d+'/index.html',encoding='utf-8').read();h=hashlib.sha256(s.encode()).hexdigest()[:10]
i,n=re.subn(r'game\.js\?v=[0-9a-f]{10}','game.js?v='+h,i);assert n>=1,'game.js?v= 없음';open(d+'/index.html','w',encoding='utf-8').write(i);print('ok',d,h)
