exec(open('d2.py').read().split("with sync_playwright()")[0])
with sync_playwright() as p:
    g=mk(p,port,site);boot(g)
    for w in (500,2500):
        ev(g,"(function(){var q=QS();ST().nm='전예원';q.boss_qs15=1;q.sDwPre=1;q.reunion=1;delete q.boss_dw;q.ghost=0;q.hp=null;W().n=12;W().items=[];ST().ap.n=20;X.sv()})()");g.goto(g.U);g.wait_for_timeout(6000)
        ev(g,"openForest([0,-3.6],'1-4')");g.wait_for_timeout(6000);ev(g,"bossFight(false)")
        for i in range(60):
            g.wait_for_timeout(1000)
            if ev(g,"!!(BT&&BT.units&&BT.phase==='player')"): break
        ev(g,"(function(){var b=BT;b.units.filter(function(u){return !u.hero&&!u.boss}).forEach(function(u){u.hp=0;b._kill(u)});var u=b.units.filter(function(u){return u.boss})[0];u.hp=0;b._kill(u)})()");g.wait_for_timeout(w);over=ev(g,"!!BT.over");g.goto(g.U);g.wait_for_timeout(6500);print('마지막 한 마리까지 잡고',w/1000,'초 뒤 꺼짐 · 승리창',over,'→ 다시 켬',ev(g,ST9)['ghost'],'이긴 기록',ev(g,ST9)['dw'],g.evaluate(SEEN),flush=True)
    g.b.close()
