from playwright.sync_api import sync_playwright
import http.server,threading,functools,json,sys,time
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def handle(s):
        try: super().handle()
        except Exception: pass
def srv(d,p):
    S=http.server.ThreadingHTTPServer(('127.0.0.1',p),functools.partial(H,directory=d));threading.Thread(target=S.serve_forever,daemon=True).start()
def mk(p,port,d='/home/claude/hp/site'):
    srv(d,port);b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);c=b.new_context(viewport={'width':390,'height':844});g=c.new_page();g.er=[]
    g.on('pageerror',lambda e:g.er.append((e.stack or str(e))[:250]));g.route('**/three*.js',lambda r:r.fulfill(path='/home/claude/gift/package/build/three.min.js',content_type='text/javascript'))
    g.U=f'http://127.0.0.1:{port}/index.html';g.b=b
    return g
ev=lambda g,s:g.evaluate("s=>{const r=__ev(s);return r===undefined?null:JSON.parse(JSON.stringify(r))}",s)
SEED="""()=>{const X=__CHX,s=X.st();s.ch={t:'h',g:'m',sk:1,p:CH.hdef('m')};s.nm='정시윤';s.pt=3000;s.lv.lv=13;s.lv.g=59;s.ap={n:20,d:'x',tm:0,sh:0,sc:0,g:0};['gift1206pf','gift1208pf','gift1209nb','gift1216key3','gift1218rv','gift1224ap'].forEach(k=>localStorage.setItem(k,'1'));X.sv()}"""
S="(function(){var q=QS(),a=q.arch||{};return {ctx:CTX,ghost:q.ghost||0,hp:q.hp,arch:a.hp,joined:!!a.joined,bLive:q.bLive||0,hs:inCtx('hero',function(){var o=CH.stats();return [o.cur,o.hp]}),as:a.joined?inCtx('arch',function(){var o=CH.stats();return [o.cur,o.hp]}):0}})()"
def boot(g,arch=True):
    g.goto(g.U);g.wait_for_timeout(2500);g.evaluate(SEED);g.goto(g.U);g.wait_for_timeout(9000);g.goto(g.U);g.wait_for_timeout(5000)
    if arch: ev(g,"(function(){try{archJoin('아저씨')}catch(e){return String(e)}X.sv()})()")
    g.goto(g.U);g.wait_for_timeout(5000)
def revive(g):
    g.evaluate("()=>{const t=document.querySelector('.ghtag');t&&t.click()}");g.wait_for_timeout(500)
    return g.evaluate("()=>{const b=[...document.querySelectorAll('button')].filter(b=>b.innerText.trim()=='부활하기'&&b.offsetParent)[0];if(b){b.click();return 1}return 0}")
B="(function(){var b=BT;return b?{over:!!b.over,phase:b.phase,pt:(b.party||[b.H]).map(function(p){return [p.nm,p.hp,p.max,!!p.dead]}),t:b.turn}:null})()"
END="()=>{const b=[...document.querySelectorAll('button')].filter(b=>b.offsetParent&&/턴\\s*끝/.test(b.innerText))[0];if(b){b.click();return 1}return 0}"
def forest(g): r=ev(g,"(function(){try{openForest([0,40]);return 1}catch(e){return String(e)}})()");g.wait_for_timeout(5000);return r
def battle(g,o="{pos:[0,40],lead:'r1'}"): r=ev(g,"(function(){try{startBattle(%s);return 1}catch(e){return String(e)}})()"%o);g.wait_for_timeout(8000);return r
def die(g,n=60):
    ev(g,"(function(){BT.turn=99;BT.units.forEach(function(u){if(!u.hero)u.stun=9})})()")
    for i in range(n):
        g.evaluate(END);g.wait_for_timeout(700);s=ev(g,B)
        if not s or s['over']: return i
    return -1
