import sys;src=open('/home/claude/o1231/t1.py').read().split('with sync_playwright')[0];exec(src)
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/o1231/T/'+c);load(g);g.evaluate(SEED.replace('정시윤','시험이'));load(g,6000)
  st=lambda:g.evaluate("()=>{const s=__CHX.st();return [s.pt,s.lv.lv,s.lv.g,s.ub||0,s.ap.n]}")
  for T in (['zg-to','zt-b2']):
    a=st();E2(g,"openQz(ztBuild().filter(t=>t.id==='%s')[0])"%T);play(g,18);x=cnt(W(g));print(T,'18/25',a,'→',st(),'모인',x);E2(g,"closeRaw()")
    E2(g,"openQz(ztBuild().filter(t=>t.id==='%s')[0])"%T);play(g,22);print('  22',st());E2(g,"closeRaw()")
    for k in range(5): E2(g,"openQz(ztBuild().filter(t=>t.id==='%s')[0])"%T);play(g,25);print('  25',st());E2(g,"closeRaw()")
  print('종합에서 온 번호 다 찾음',E2(g,"onParse(onSt().w).every(r=>!!onItem(r))"),W(g)['w'][:200])
  # 복수정답 문제도 모이고 섹터에서 풀림
  print(E2(g,"(function(){var n=0,W=onSt();W.w='';SETS.forEach(S=>S.items.forEach((it,i)=>{if(it.m&&n<100)n++}));var A=[],B=[],H={};SETS.forEach(S=>S.items.forEach((it,i)=>{var r=onRef(it,S);if(H[r])return;H[r]=1;(it.m?A:B).push(r)}));A=A.slice(0,40);W.w=onSer(A.concat(shuf(B).slice(0,205-A.length)));onGrow(W);onSave();onBtn();return [A.length,W.s.length,onParse(W.w).length]})()"))
  E2(g,"openQz(onSet(onSt().s[0]))");print('판에 든 복수정답',E2(g,"cur.items.filter(i=>i.m).length"));play(g,16);print(E2(g,"score"));g.evaluate("()=>document.querySelector('.ztsheet summary').click()");print('해설지 undefined?',g.evaluate("()=>/undefined/.test(document.querySelector('.ztsheet').innerText)"));E2(g,"closeRaw()")
  load(g,6000);TAB(g);g.evaluate("()=>document.getElementById('qm5').click()");g.wait_for_timeout(600);g.screenshot(path=c+'_list.png');g.set_viewport_size({'width':1280,'height':800});g.wait_for_timeout(500);g.screenshot(path=c+'_pc.png')
  print(g.er);g.b.close()
