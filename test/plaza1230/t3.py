import sys;sys.path[:0]=['/home/claude/hp','/home/claude/fz']
from t import *
MK="(function(){var q=QS(),X=__CHX,st=ST();st.nm='%s';st.lv.lv=18;['sFest','sGuard','sMen','sRuby','sClue','sHammer','sProph','sDwPre','reunion','boss_dw','boss_qs15','home','sDwEnd','sIntro','forest','stV'].forEach(function(k){q[k]=1});q.open=Date.now();q.dw29=3;setG(41*1440+10*60);q.feast0=dayN()-4;q.danJoin=1;q.pzIn=Date.now();q.pz={d0:dayN()-2,fdn:2,balc:1,zz1:1,zz2:1,cr1:1,cr2:1,lant:1,pl:{},fd:{}};q.stRumor=Date.now();%s;delete st.gift1230out;localStorage.removeItem('gift1230out');X.sv()})()"
with sync_playwright() as p:
    g=mk(p,int(sys.argv[1]),sys.argv[2]);boot(g)
    def enter():
        g.goto(g.U);g.wait_for_timeout(6500);g.evaluate("()=>{document.querySelectorAll('.gfx').forEach(e=>e.click());}");g.wait_for_timeout(300);g.evaluate("()=>document.querySelector('.chvgo').click()");g.wait_for_timeout(8000)
    def one(nm,name,ex):
        g.evaluate("()=>{window.__stop=1}");ev(g,MK%(name,ex));enter();L=[];talk(g,L,60,7);P('==',nm,'| 켠 뒤',ev(g,W),ev(g,"[WORLD.P.x|0,WORLD.P.z|0]"),len(L),L[:1])
    c=sys.argv[3]
    one(c+' 광장에서 껐다 켬','다른이',"q.danHome=1;q.last={map:'f',zone:'pz',x:5,z:8}")
    if c=='old':
        for how in ['goZone({to:"village",sp:[0,0],lb:"x"})','document.querySelector("#vgf .vgback").onclick()']:
            ev(g,"(function(){%s})()"%how);g.wait_for_timeout(8000);P('나가기',how,ev(g,W),g.evaluate("()=>[...document.querySelectorAll('.vgscr.on')].map(e=>e.id)"))
            ev(g,"(function(){try{CH.fest.go()}catch(e){}})()");g.wait_for_timeout(7000)
    else:
        L=[];P('왕궁 문',ev(g,"(function(){var t=WORLD.API.TRIG.filter(function(t){return /왕궁 큰 광장/.test(t.label||'')})[0];if(!t)return 0;t.fn();return t.label})()"));g.wait_for_timeout(700);talk(g,L,10,3);P(L,ev(g,W))
        one(c+' 소문 듣기 전(광장에 들어가야 함)','다른이',"delete q.stRumor;delete q.danHome;q.pz.fdn=1;q.last={map:'f',zone:'pz',x:5,z:8}")
    P('오류',g.er[:3]);g.b.close()
