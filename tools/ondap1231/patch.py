import sys,hashlib,re
# 사용: patch.py <폴더>  (sets.js · game.js · index.html 를 그 자리에서 고침) — 12-31 오답노트
d=sys.argv[1];J=open(__file__.rsplit('/',1)[0]+'/on.js').read()
s=open(d+'/sets.js').read()
if 'function onCommit' in s: sys.exit('이미 있음')
def R(t,a,b,n=1):
    assert t.count(a)==n,(t.count(a),a[:80]);return t.replace(a,b)
s=R(s,"window.__qzTabRender=tabRender;tabRender();",J+"window.__qzTabRender=tabRender;tabRender();")
s=R(s,"var S=S0.__src||S0;if(S.zt)return drawZT(S);","var S=S0.__src||S0;if(S.on)return onDraw(S);if(S.zt)return drawZT(S);")
s=R(s,"window.__chQuiz&&window.__chQuiz(S.id,g0,S.title)}catch(e){}}function finish()","window.__chQuiz&&window.__chQuiz(S.id,g0,S.title)}catch(e){}try{onCommit(S)}catch(e){console.warn('on',e)}}function finish()")
s=R(s,"B.append(sc,m);if(ELAP!=null)","B.append(sc,m);if(S.__gone){var gm=document.createElement(\"div\");gm.className=\"qmsg\";gm.style.cssText=\"font-weight:800;color:#8a5a0a\";gm.textContent=\"📕 \"+S.title+\"을(를) 모두 끝냈어요! 이 문제들은 오답노트에서 사라져요 🎉\";B.appendChild(gm)}if(ELAP!=null)")
s=R(s,"bs.appendChild(b2);bs.appendChild(b3);","if(!S.__gone)bs.appendChild(b2);bs.appendChild(b3);")
s=R(s,"if(qMode===4){ztRender(box,row)}","if(qMode===5){onRender(box)}else if(qMode===4){ztRender(box,row)}")
s=R(s,'if(q4)q4.setAttribute("aria-pressed",String(qMode===4))}','if(q4)q4.setAttribute("aria-pressed",String(qMode===4));var q5=document.getElementById("qm5");if(q5)q5.setAttribute("aria-pressed",String(qMode===5))}')
s=R(s,'if(k===it.a)x.className="ok"','if(it.m?it.m.indexOf(k)>=0:k===it.a)x.className="ok"')
s=R(s,'(it.w?it.ans[0]:"①②③④⑤".charAt(it.a)+" "+it.o[it.a]);w.appendChild(a)','(it.w?it.ans[0]:it.m?ansTxt(it):"①②③④⑤".charAt(it.a)+" "+it.o[it.a]);w.appendChild(a)')
open(d+'/sets.js','w').write(s)
g=open(d+'/game.js').read()
g=R(g,"if(!(ST.u||{})[id]){ST.ub=ST.ub+1;","if(!(ST.u||{})[id]&&!/^zg-on([4-9]|\\d\\d)/.test(id||'')/* 12-31 오답노트 스킬 포인트는 섹터 3까지 */){ST.ub=ST.ub+1;")
open(d+'/game.js','w').write(g)
i=open(d+'/index.html').read()
for f,t in(('sets.js',s),('game.js',g)):
    h=hashlib.sha256(t.encode()).hexdigest()[:10];i,n=re.subn(re.escape(f)+r'\?v=[0-9a-f]{10}',f+'?v='+h,i);assert n>=1,f
open(d+'/index.html','w').write(i);print('ok',d)
