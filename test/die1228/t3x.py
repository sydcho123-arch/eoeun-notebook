from t1 import *
from t2f import yes
def one(p,c,port):
    g=mk(p,port,f'/home/claude/d1228/t/{c}_new');g.goto(g.U);g.wait_for_timeout(7000);boot(g);reset(g);R=[]
    river(g);reload(g);R.append(('강-앱끔',ev(g,GH)[0]));reset(g);reload(g)
    river(g);g.evaluate("()=>document.querySelector('#vgv .vgback').click()");g.wait_for_timeout(500);yes(g);g.wait_for_timeout(1500);s=ev(g,GH);R.append(('강-나감',s[0],s[2]));reset(g);reload(g)
    pit(g);reload(g);R.append(('벼랑-앱끔',ev(g,GH)[0]));reset(g);reload(g)
    forest(g);battle(g);ev(g,"(function(){var b=BT,u=b.units.filter(function(q){return !q.hero})[0];(b.party||[1]).forEach(function(p){if(b.party)b._setH(p);b._hurtH(u,99999,'','hurt',true)})})()");reload(g);R.append(('전투쓰러짐-앱끔',ev(g,GH)[0]));reset(g);reload(g)
    forest(g);battle(g);a=ev(g,"QS().nLive?1:0")
    g.evaluate("()=>document.querySelector('#vgb [data-b=flee]').click()");g.wait_for_timeout(600)
    g.evaluate("()=>{const b=[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&/도망치기/.test(b.innerText.trim()))[0];b&&b.click()}");g.wait_for_timeout(6000);R.append(('도망 뒤',a,ev(g,"[QS().nLive?1:0,QS().ghost||0,!!BT]")))
    print(c,R,'오류',g.er[:2],flush=True);g.b.close()

