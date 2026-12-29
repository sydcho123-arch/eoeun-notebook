import sys;sys.path.insert(0,'/home/claude/hp')
from lib import *
site,port=sys.argv[1],int(sys.argv[2])
ST9="(function(){var q=QS();return {ghost:q.ghost||0,hp:q.hp,b:q.bLive?1:0,dw:q.boss_dw?1:0,end:q.sDwEnd||0,s:q.dw29||0,it:(W().items||[]).map(function(x){return x.id+'×'+x.n}).join(),pend:q.pend||0,pt:ST().pt,ap:ST().ap.n,last:q.last}})()"
SEEN="()=>[...document.querySelectorAll('.vgdlg.on')].map(e=>e.innerText.replace(/\\s+/g,' ').slice(0,70)).concat([...document.querySelectorAll('body>*')].filter(e=>getComputedStyle(e).position=='fixed'&&e.offsetHeight>300&&e.innerText&&!/vgscr/.test(e.className)).map(e=>e.className+':'+e.innerText.replace(/\\s+/g,' ').slice(0,90)))"
def setup(g,nm,ghost,full=0,bl=0,ap=0):
    ev(g,"(function(){var s=ST(),q=QS();s.nm='%s';q.boss_qs15=1;q.sDwPre=1;q.reunion=1;delete q.boss_dw;delete q.sDwEnd;delete q.dw29;delete s.gift1229dw;localStorage.removeItem('gift1229dw');q.ghost=%d;q.hp=%d;q.last=null;%s;W().n=%d;W().items=%s;s.ap.n=%d;X.sv()})()"%(nm,ghost,0 if ghost else 50,'q.bLive={t:1}' if bl else 'delete q.bLive',2 if full else 12,"[{id:'potion',ic:'',nm:'a',n:3,t:1},{id:'stone',ic:'',nm:'a',n:3,t:1}]" if full else '[]',ap))
with sync_playwright() as p:
    g=mk(p,port,site);boot(g)
    P=lambda n,*a:print(n,*a,'| 오류',g.er[:3],flush=True)
    for tag,a in (('유령·행동력0',('정시윤',1,0,0,0)),('보스전 도중 꺼진 상태·창고 가득',('정시윤',0,1,1,5)),('다른 학생',('전예원',1,0,0,3))):
        setup(g,*a);g.goto(g.U);g.wait_for_timeout(8500);P('['+tag+'] 켬',ev(g,ST9),g.evaluate(SEEN))
        if tag[0]=='유': g.screenshot(path='s1.png')
        if a[0]!='정시윤': continue
        if tag[0]=='보': g.goto(g.U);g.wait_for_timeout(8500);P(' 마을 안 가고 다시 켬',ev(g,ST9),g.evaluate(SEEN))
        ev(g,"resumeVillage()")
        for i in range(5):
            g.wait_for_timeout(1500);P(' ',round((i+1)*1.5,1),g.evaluate(SEEN))
            if i==4 and tag[0]=='유': g.screenshot(path='s2.png')
        g.screenshot(path='s3.png');P(' 자리',ev(g,ST9),ev(g,"[FZ,WORLD&&WORLD.P&&[WORLD.P.x,WORLD.P.z]]"))
        LN=[]
        for i in range(30):
            if not g.evaluate("()=>{const d=document.querySelector('.vgdlg.on');if(d){d.click();return 1}return 0}"): break
            g.wait_for_timeout(350);LN.append(g.evaluate("()=>(document.querySelector('.vgdlg.on')||{innerText:''}).innerText.replace(/\\s+/g,' ').slice(0,26)"))
        g.wait_for_timeout(2500);P(' 대사',LN);P(' 장면 끝',ev(g,ST9),g.evaluate(SEEN));g.goto(g.U);g.wait_for_timeout(9000);P(' 다시 켬',ev(g,ST9))
    g.b.close()
