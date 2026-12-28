import sys;sys.path.insert(0,'/home/claude/hp')
from lib import *
GH="(function(){var q=QS();return [q.ghost||0,q.hp==null?'full':q.hp,DROWN,FALL,CH.spd(),q.dieW||0,q.nLive?1:0,q.bLive?1:0]})()"
def dlgs(g): return g.evaluate("()=>[...document.querySelectorAll('body *')].filter(e=>e.offsetParent&&e.children.length==0&&/쓰러|유령|벼랑|강물|보스전을/.test(e.innerText||'')).map(e=>e.innerText.slice(0,60)).slice(0,3)")
def reset(g): ev(g,"(function(){var q=QS();q.ghost=0;q.hp=null;q.last=null;delete q.dieW;delete q.nLive;delete q.bLive;if(q.arch)q.arch.hp=null;ST().pt=3000;X.sv()})()")
def river(g):
    ev(g,"(function(){darkF=function(){return 0};openVillage(true)})()");g.wait_for_timeout(6000)
    ev(g,"(function(){WORLD.P.x=RX;WORLD.P.z=8;WORLD.P.y=0})()");g.wait_for_timeout(1600);return ev(g,"[DROWN,WORLD?1:0]")
def pit(g):
    forest(g);ev(g,"(function(){fallDown(WORLD)})()");g.wait_for_timeout(500);return ev(g,"[FALL]")
def reload(g): g.goto(g.U);g.wait_for_timeout(5500)
def run(g,tag):
    def rep(n,*a): print(tag,'|',n,*a,'| 오류',g.er[:2],flush=True);g.er.clear()
    boot(g);reset(g)
    a=river(g);reload(g);rep('강 빠짐→앱 끔',a,ev(g,GH),dlgs(g));reset(g);reload(g)
    a=river(g);g.evaluate("()=>document.querySelector('#vgv .vgback').click()");g.wait_for_timeout(2500);rep('강 빠짐→나가기',a,ev(g,GH),dlgs(g));reset(g);reload(g)
    a=river(g);g.evaluate("()=>history.back()");g.wait_for_timeout(2500);rep('강 빠짐→뒤로가기',a,ev(g,GH),dlgs(g),ev(g,"LY.map(function(x){return x.n})"),g.url[-12:])
    if tag=='new':
        r=revive(g);g.wait_for_timeout(1500);rep('부활',r,ev(g,GH));a=ev(g,"(openVillage(true),1)");g.wait_for_timeout(5000);rep('부활 뒤 마을',ev(g,"[WORLD?1:0,DROWN,CH.spd()]"))
    reset(g);reload(g)
    a=river(g);g.wait_for_timeout(9000);over=g.evaluate("()=>{const b=document.querySelector('.bover');return b?b.innerText.replace(/\\n/g,'').slice(0,40):0}");g.evaluate("()=>{const b=document.querySelector('.bover .bob');b&&b.click()}");g.wait_for_timeout(1500);rep('끝까지 봄',over,ev(g,GH));reset(g);reload(g)
    a=pit(g);reload(g);rep('벼랑→앱 끔',a,ev(g,GH),dlgs(g));reset(g);reload(g)
    a=pit(g);g.evaluate("()=>document.querySelector('#vgf .vgback').click()");g.wait_for_timeout(6000);rep('벼랑→나가기',a,ev(g,GH),ev(g,"[...document.querySelectorAll('.vgscr.on')].map(function(e){return e.id})"));reset(g);reload(g)
    a=pit(g);g.wait_for_timeout(5000);over=g.evaluate("()=>{const b=document.querySelector('.bover');return b?b.innerText.replace(/\\n/g,'').slice(0,40):0}");rep('벼랑 끝까지',over,ev(g,GH));reset(g);reload(g)
    KILL="(function(){var b=BT,u=b.units.filter(function(q){return !q.hero})[0];(b.party||[1]).forEach(function(p){if(b.party)b._setH(p);b._hurtH(u,99999,'','hurt',true)});return (b.party||[]).map(function(p){return p.hp})})()"
    for nm,o in (('일반 전투',"{pos:[0,40],lead:'r1'}"),('보스전',"{pos:[0,40],lead:'qs15',boss:1,ids:['qs15']}")):
        try:
            forest(g);r=battle(g,o);bo=ev(g,"[!!BT,QS().bLive?1:0,QS().nLive?1:0,BT.units.some(function(u){return u.boss})]");k=ev(g,KILL);reload(g);rep(nm+' 쓰러지는 순간→앱 끔',r,bo,k,ev(g,GH),dlgs(g));reset(g);reload(g)
            forest(g);battle(g,o);reload(g);rep(nm+' 살아 있을 때→앱 끔',ev(g,GH),dlgs(g));reset(g);reload(g)
        except Exception as e: print(nm,'시험 오류',str(e)[:200]);reload(g);reset(g);reload(g)
if __name__=='__main__':
    with sync_playwright() as p:
        c,tag,port=sys.argv[1],sys.argv[2],int(sys.argv[3]);g=mk(p,port,f'/home/claude/d1228/t/{c}_{tag}');run(g,tag);g.b.close()
