import sys;sys.path.insert(0,'/home/claude/hp')
from lib import *
HOOK='''(()=>{const N=window.__N={link:0,tex:0,texB:0,buf:0,bufB:0,ctx:0,lost:0,long:[]};for(const C of [window.WebGL2RenderingContext,window.WebGLRenderingContext])if(C){const P=C.prototype,w=(k,f)=>{const o=P[k];P[k]=function(...a){f(a);return o.apply(this,a)}};w('linkProgram',()=>N.link++);w('texImage2D',a=>{N.tex++;const im=a[a.length-1];try{N.texB+=(im&&im.width?im.width*im.height*4:(a.length>6?a[3]*a[4]*4:0))}catch(e){}});w('bufferData',a=>{N.buf++;try{N.bufB+=a[1].byteLength||0}catch(e){}})}
const g=HTMLCanvasElement.prototype.getContext;HTMLCanvasElement.prototype.getContext=function(t,...r){const c=g.call(this,t,...r);if(/webgl/.test(t)&&c&&!this.__c){this.__c=1;N.ctx++;this.addEventListener('webglcontextlost',()=>N.lost++)}return c};
new PerformanceObserver(l=>l.getEntries().forEach(e=>N.long.push(Math.round(e.duration)))).observe({entryTypes:['longtask']})})()'''
NN="()=>{const n=Object.assign({},__N);n.texMB=Math.round(n.texB/1e6);n.bufMB=Math.round(n.bufB/1e6);n.maxlong=Math.max(0,...n.long);__N.long=[];delete n.long;delete n.texB;delete n.bufB;n.heap=Math.round(performance.memory.usedJSHeapSize/1e6);n.scr=[...document.querySelectorAll('.vgscr.on')].map(e=>e.id).join();return n}"
site,port=sys.argv[1],int(sys.argv[2])
with sync_playwright() as p:
    g=mk(p,port,site);g.add_init_script(HOOK);boot(g)
    P=lambda n,*a:print(n,*a,'| 오류',g.er[:3],flush=True)
    ev(g,"(function(){var q=QS();q.boss_qs15=1;q.sDwPre=1;q.reunion=1;q.ghost=0;q.hp=null;W().n=12;ST().ap={n:20,d:'x',tm:0,sh:0,sc:0,g:0};X.sv()})()")
    P('처음',g.evaluate(NN));ev(g,"openForest([0,-3.6],'1-4')");g.wait_for_timeout(9000);P('숲 1-4',g.evaluate(NN))
    ev(g,"bossFight(false)")
    for i in range(60):
        g.wait_for_timeout(1000)
        if ev(g,"!!(BT&&BT.units&&BT.phase==='player')"): break
    P('보스전',g.evaluate(NN),ev(g,"[BT.units.length,BT.phase,!!QS().bLive]"));g.wait_for_timeout(4000);P('4초 뒤',g.evaluate(NN))
    ev(g,"(function(){var b=BT,L=b.units.filter(function(u){return !u.hero&&!u.boss&&!u.dead});L.forEach(function(u){u.hp=0;b._kill(u)})})()");g.wait_for_timeout(3000);P('늑대 다 쓰러짐',g.evaluate(NN))
    ev(g,"(function(){var b=BT,u=b.units.filter(function(u){return u.boss})[0];u.hp=0;b._kill(u)})()")
    for t in (400,1200,1500): g.wait_for_timeout(t);P('보스 쓰러지는 중',ev(g,"[BT&&BT.over,QS().bLive?1:0,QS().boss_dw||0]"),g.evaluate(NN))
    for i in range(12):
        g.wait_for_timeout(1000)
        if g.evaluate("()=>!!document.querySelector('.bwb')"): break
    P('승리 창',i,ev(g,"[QS().bLive?1:0,QS().boss_dw||0]"),g.evaluate(NN));g.screenshot(path='win.png')
    g.evaluate("()=>document.querySelector('.bwb').click()");g.wait_for_timeout(1500);P('받기 뒤',g.evaluate(NN),ev(g,"[CH.itemCount('dwfang'),(W().items||[]).map(function(x){return x.id+x.n}).join()]"),g.evaluate("()=>[...document.querySelectorAll('.vgdlg.on,#chA.on')].map(e=>e.innerText.slice(0,120))"))
    for i in range(10): g.wait_for_timeout(1500);P('숲 돌아옴',g.evaluate(NN),g.evaluate("()=>[...document.querySelectorAll('.vgdlg.on')].map(e=>e.innerText.slice(0,60))"),ev(g,"LY.map(function(x){return x.n})"))
    g.screenshot(path='after.png');g.b.close()
