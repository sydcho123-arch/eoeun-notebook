#!/usr/bin/env python3
# 단어 칸 붙이기: python3 patch.py <폴더> <단어표 json>   (단어표 = [{g,l,t,src}…])
# 🔴 고2A(선생님 전용)만. 학생 반은 선생님이 열라고 할 때까지 금지 — 그때 --open 을 붙임
import sys,re,os,hashlib,json,subprocess
H=os.path.dirname(os.path.abspath(__file__));d=sys.argv[1];VL=json.load(open(sys.argv[2]))
subprocess.run([sys.executable,H+'/mkvo.py'],check=True,stdout=subprocess.DEVNULL)
one=not os.path.exists(d+'/sets.js');F={k:open(d+'/'+k,encoding='utf-8',newline='').read() for k in (['index.html'] if one else ['index.html','sets.js','game.js'])}
if '"고2 A반"' not in F['index.html'] and '--open' not in sys.argv:sys.exit('🔴 학생 반에는 아직 넣으면 안 됩니다')
S='index.html' if one else 'sets.js';G='index.html' if one else 'game.js'
def R(k,a,b,n=1):
    assert F[k].count(a)==n,(k,F[k].count(a),a[:80]);F[k]=F[k].replace(a,b)
J=open(H+'/vo.js',encoding='utf-8').read();J=re.sub(r'/\*VOL\*/.*?/\*END\*/',lambda m:'/*VOL*/'+json.dumps(VL,ensure_ascii=False,separators=(',',':'))+'/*END*/',J)
if 'VOCAB31' in F[S]:
    i=F[S].index('/* ===== VOCAB31');j=F[S].index('window.__qzTabRender=function(){tabRender();voRender()}');F[S]=F[S][:i]+J+F[S][j:]
else:
    R(S,"window.__qzTabRender=tabRender;tabRender();",J+"window.__qzTabRender=function(){tabRender();voRender()};window.__qzTabRender();")
    R(S,"var S=S0.__src||S0;","var S=S0.__src||S0;if(S.vn)return vnDraw(S);if(S.vo)return voDraw(S);")
    R(S,"if(it.w){showW(S,it,h,q,r,nx);return}","if(it.vo){voShow(it,h,r,nx);return}if(it.w){showW(S,it,h,q,r,nx);return}")
    R(S,"window.__chQuiz&&window.__chQuiz(S.id,g0,S.title)}catch(e){}","window.__chQuiz&&window.__chQuiz(S.id,g0,S.title)}catch(e){}try{vnCommit(S)}catch(e){console.warn('vn',e)}")
    if 'if(!S||S.sm)return;' in F[S]:R(S,'if(!S||S.sm)return;','if(!S||S.sm||S.vo||S.vn)return;')
    if 'S.__gone' not in F[S].replace(J,''):
        R(S,"B.append(sc,m);if(ELAP!=null)","B.append(sc,m);if(S.__gone){var gm=document.createElement(\"div\");gm.className=\"qmsg\";gm.style.cssText=\"font-weight:800;color:#8a5a0a\";gm.textContent=\"📕 \"+S.title+\"을(를) 모두 끝냈어요! 이 문제들은 오답노트에서 사라져요 🎉\";B.appendChild(gm)}if(ELAP!=null)")
        R(S,"bs.appendChild(b2);bs.appendChild(b3);","if(!S.__gone)bs.appendChild(b2);bs.appendChild(b3);")
    if '/^zg-on([4-9]' in F[G]:R(G,'/^zg-on([4-9]','/^zg-(?:on|vo)([4-9]')
    else:R(G,"if(!(ST.u||{})[id]){ST.ub=ST.ub+1;","if(!(ST.u||{})[id]&&!/^zg-vo([4-9]|\\d\\d)/.test(id||'')){ST.ub=ST.ub+1;")
    R('index.html','id="tab-q" aria-selected="false" type="button">문제 풀기</button>','id="tab-q" aria-selected="false" type="button">문제 풀기</button>\n    <button class="tab" role="tab" id="tab-v" aria-selected="false" type="button">단어</button>')
    R('index.html','["s","n","r","q"].forEach','["s","n","r","q","v"].forEach')
    R('index.html','$("tab-q").addEventListener','$("tab-v").addEventListener("click",()=>{setTab("v");if(window.__qzTabRender)window.__qzTabRender()});\n$("tab-q").addEventListener')
    CS=[x for x in re.findall(r'(?m)^[^{}\n]*#qtabbox[^{}\n]*\{[^}\n]*\}',F['index.html'])]+re.findall(r'#qtabbox [^{}"\']*\{[^}"\']*\}',F[S].replace(J,'') if not one else '')
    CS='\n'.join(dict.fromkeys(re.sub(r',#qz [^{]*','',x).replace('#qtabbox','#vobox') for x in CS))
    CS+='\n#vobox .ztinfo{font-size:14px;color:var(--muted);line-height:1.7;margin:0 0 12px}#vobox .ztinfo b{color:var(--ink)}#qz .qq u.vou{min-width:0;padding:0 2px;font-weight:800}#qz .qo u.vou{text-decoration-thickness:2px;text-underline-offset:4px;text-decoration-color:var(--accent)}#qz .qo button.vox{text-align:left}#qz .qo button.vox b{display:block;font-size:17px;line-height:1.35;color:var(--accent)}#qz .qo button.vox span{display:block;font-size:14.5px;font-weight:500;line-height:1.45;margin-top:1px}@media(max-width:400px){.tab{font-size:12px;letter-spacing:-.5px}}'
    R('index.html','<div id="pane-q" hidden>','<style id="vostyle">\n'+CS+'\n</style>\n<div id="pane-v" hidden><div id="vobox"></div></div>\n<div id="pane-q" hidden>')
for k,v in F.items():
    if k!='index.html':open(d+'/'+k,'w',encoding='utf-8',newline='').write(v)
if not one:
    for f in ('sets.js','game.js'):F['index.html'],n=re.subn(re.escape(f)+r'\?v=\w+',f+'?v='+hashlib.sha256(F[f].encode()).hexdigest()[:10],F['index.html']);assert n==1
open(d+'/index.html','w',encoding='utf-8',newline='').write(F['index.html']);print('ok',d,len(VL),'과')
