import sys;sys.path.insert(0,'/home/claude/hp')
from lib import *
with sync_playwright() as p:
    g=mk(p,9921,'/home/claude/v1229/t/m1c_new');boot(g);ev(g,"(function(){W().n=12;QS().winL=[['dwfang',1],['enh',1]];X.sv()})()");g.goto(g.U)
    for i in range(12):
        g.wait_for_timeout(500);t=g.evaluate("()=>[...document.querySelectorAll('.gfx')].map(e=>e.innerText.replace(/\\s+/g,' '))")
        if t: g.wait_for_timeout(700);g.screenshot(path='pop.png');print(i*.5+.5,t);break
    g.b.close()
