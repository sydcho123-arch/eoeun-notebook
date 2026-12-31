import sys;src=open('/home/claude/o1231/t1.py').read().split('with sync_playwright')[0];exec(src)
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/o1231/T/'+c);load(g);g.evaluate(SEED.replace('정시윤','시험이'));load(g,6000)
  E2(g,"(function(){var W=onSt(),B=[],H={};SETS.forEach(S=>S.items.forEach(it=>{var r=onRef(it,S);if(!H[r]){H[r]=1;B.push(r)}}));W.w=onSer(shuf(B).slice(0,237));onGrow(W);onSave();onBtn()})()")
  for n in (19,25,25): E2(g,"openQz(onSet(onSt().s[0]))");play(g,n);E2(g,"closeRaw()")
  g.wait_for_timeout(9000);TAB(g);g.wait_for_timeout(500);g.evaluate("()=>{document.getElementById('qm5').click();document.querySelectorAll('.v10,.chbig').forEach(e=>e.remove());document.getElementById('qm1').scrollIntoView({block:'start'});scrollBy(0,-20)}");g.wait_for_timeout(700);g.screenshot(path=c+'_list.png')
  E2(g,"openQz(onSet(onSt().s[1]))");g.wait_for_timeout(300);g.screenshot(path=c+'_q.png');print(g.er);g.b.close()
