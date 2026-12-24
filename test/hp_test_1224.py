from lib import *
with sync_playwright() as p:
    g=mk(p,9804,'/home/claude/hp/site2');boot(g);print('시작',ev(g,S))
    ev(g,"(function(){var q=QS();q.hp=0;q.arch.hp=1;delete q.hpfx1224;X.sv()})()");g.goto(g.U);g.wait_for_timeout(5500);print('① 이미 0인 학생',ev(g,S));g.screenshot(path='c1.png')
    forest(g);battle(g);print('죽음',die(g));print('② GAME OVER 창',ev(g,S));g.goto(g.U);g.wait_for_timeout(5500);print('② 끄고 다시 염',ev(g,S));g.screenshot(path='c2.png')
    print(revive(g));g.wait_for_timeout(800);print('③ 부활',ev(g,S));g.wait_for_timeout(9000);print('③ +9초',ev(g,S));g.screenshot(path='c3.png')
    g.goto(g.U);g.wait_for_timeout(5500);print('③ 다시 염',ev(g,S));forest(g);print('③ 숲',ev(g,S));g.screenshot(path='c4.png')
    battle(g);print('④ 전투',ev(g,B));die(g);g.wait_for_timeout(9500);print('④ 창 끝',ev(g,S));print(revive(g));g.wait_for_timeout(600);print('④ 부활',ev(g,S));g.evaluate("()=>document.querySelectorAll('.gfx').forEach(e=>e.click())");g.wait_for_timeout(5000);forest(g);print('④ 숲',ev(g,S));battle(g)
    ev(g,"(function(){var h=BT.party[0];h.hp=0;h.dead=1;QS().hp=0;X.sv()})()");g.wait_for_timeout(5000);print('⑤ 전투 중 탱커 쓰러짐(그대로여야 함)',ev(g,S));g.goto(g.U);g.wait_for_timeout(5500);print('⑤ 끄고 다시 염',ev(g,S))
    print('오류',g.er[:4]);g.b.close()
