import sys;sys.path.insert(0,'/home/claude/hp')
from lib import *
HOOK=open('/home/claude/k1229/d1.py').read().split("HOOK='''")[1].split("'''")[0]
c,tag,port,mode=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4]
S9="(function(){var q=QS();return {유령:q.ghost||0,이긴기록:q['boss_'+K9]?1:0,b:q.bLive?1:0,n:q.nLive?1:0,winL:q.winL?q.winL.length:0,창고:(W().items||[]).map(function(x){return x.id+'×'+x.n}).join(),남김:(q.pend||[]).map(String).join('/')}})()"
SEEN="()=>[...document.querySelectorAll('.vgdlg.on,.gfx,#chA.on')].map(e=>e.innerText.replace(/\\s+/g,' ').slice(0,60))"
KILL="(function(){var b=BT;b.units.filter(function(u){return !u.hero&&!u.boss}).forEach(function(u){u.hp=0;b._kill(u)});b.units.filter(function(u){return u.boss&&!u.dead}).forEach(function(u){u.hp=0;b._kill(u)})})()"
with sync_playwright() as p:
    g=mk(p,port,f'/home/claude/v1229/t/{c}_{tag}');g.add_init_script(HOOK)
    if c=='h2a': g.goto(g.U);g.wait_for_timeout(9000)
    boot(g)
    P=lambda n,*a:print(c,tag,'|',n,*a,'| 오류',g.er[:2],flush=True)
    K='dw'
    def s9(): return ev(g,"(function(){var K9='%s';return %s})()"%(K,S9))
    def fight(kind,full=0):
        global K
        K={'dw':'dw','queen':'qs15','norm':'x'}[kind]
        ev(g,"(function(){var q=QS();ST().nm='전예원';q.boss_qs15=1;q.sDwPre=1;q.reunion=1;delete q.boss_dw;delete q.winL;delete q.dlgP;delete q.sDwEnd;q.pend=[];if('%s'==='queen')delete q.boss_qs15;q.ghost=0;q.hp=null;q.last=null;delete q.bLive;delete q.nLive;W().n=%d;W().items=[];%s;ST().ap.n=20;X.sv()})()"%(kind,2 if full else 14,"['potion','stone'].forEach(function(k){W().items.push({id:k,nm:k,n:99,t:1})})" if full else ''))
        g.goto(g.U);g.wait_for_timeout(6000);ev(g,"openForest([0,-3.6],'1-4')");g.wait_for_timeout(5000)
        ev(g,{'dw':"bossFight(false)",'queen':"startBattle({pos:[0,-3.6],lead:'qs15',boss:1,ids:['qs15'],pool:['qs15','r1']})",'norm':"startBattle({pos:[0,-3.6],lead:'r1'})"}[kind])
        for i in range(60):
            g.wait_for_timeout(700)
            if ev(g,"!!(BT&&BT.units&&BT.phase==='player')"): break
    def off(): g.goto(g.U);g.wait_for_timeout(5500)
    fight('dw');a=g.evaluate("()=>{__N.long=[];return __N.link}");ev(g,KILL);g.wait_for_timeout(500);w=ev(g,"!!BT.over");off();P('다이어 울프 · 잡고 0.5초 뒤 꺼짐',w,s9(),g.evaluate(SEEN))
    if mode=='full':
        off();P('한 번 더 켬(두 번 안 받음)',s9())
        fight('dw');g.evaluate("()=>{__N.long=[]}");a=g.evaluate("()=>__N.link");ev(g,KILL);g.wait_for_timeout(2500);P('쓰러지는 순간 다시 만든 그림 계산기',g.evaluate("()=>__N.link")-a,'가장 긴 멈춤(ms)',g.evaluate("()=>Math.max(0,...__N.long)"));g.screenshot(path=f'{c}_{tag}_die.png')
        g.wait_for_timeout(4000);off();P('승리 창에서 꺼짐',s9())
        fight('dw');ev(g,KILL)
        for i in range(12):
            g.wait_for_timeout(700)
            if g.evaluate("()=>!!document.querySelector('.bwb')"): break
        g.evaluate("()=>document.querySelector('.bwb').click()");g.wait_for_timeout(1200);x=s9();LN=[]
        for i in range(8):
            g.wait_for_timeout(1000)
        for i in range(40):
            t=g.evaluate("()=>{const d=document.querySelector('.vgdlg.on');if(!d)return '';const t=d.innerText.replace(/\\s+/g,' ').slice(0,22);d.click();return t}")
            if not t: 
                g.wait_for_timeout(1500)
                if not g.evaluate("()=>!!document.querySelector('.vgdlg.on')"): break
                continue
            LN.append(t);g.wait_for_timeout(150)
        i0=[i for i,t in enumerate(LN) if '쓰러진 다이어' in t];P('끝까지 받음',x);P('마지막 장면 대사',LN[i0[0]:i0[0]+10] if i0 else LN);off();P('다시 켬(두 번 안 받음)',s9())
        fight('dw',1);ev(g,KILL);g.wait_for_timeout(900);off();P('창고 가득 · 잡고 꺼짐',s9(),g.evaluate(SEEN))
        fight('queen');ev(g,KILL);g.wait_for_timeout(500);off();P('여왕거미 · 잡고 꺼짐',s9())
        fight('norm');ev(g,KILL);g.wait_for_timeout(200);off();P('일반 전투 · 잡고 꺼짐',s9())
        fight('dw');off();P('보스전 살아 있을 때 끔(벌칙 그대로)',s9())
        fight('dw');ev(g,"(function(){var b=BT;(b.party||[1]).forEach(function(p){if(b.party)b._setH(p);b._hurtH(b.units.filter(function(q){return !q.hero})[0],99999,'','hurt',true)})})()");g.wait_for_timeout(400);off();P('보스전 쓰러짐(벌칙 그대로)',s9())
    g.b.close()
