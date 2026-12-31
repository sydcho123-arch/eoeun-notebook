from lib import *
import shutil,os,datetime
OFF="(()=>{const R=Date,o=%d;window.__off=o;class D extends R{constructor(...a){if(a.length)super(...a);else super(R.now()+window.__off)}static now(){return R.now()+window.__off}}window.Date=D})()"
def ms(s): return int(datetime.datetime.fromisoformat(s+'+09:00').timestamp()*1000)
QZ="""async()=>{const X=__CHX,s=X.st(),w=t=>new Promise(r=>setTimeout(r,t));const n0=s.log?s.log.length:0;const got=[];const T=document.createElement('i');
 const og=window.__ptMul;let last=null;const rec=[];const p0=[];
 const run=async(nm,f,t)=>{const L=()=>JSON.stringify(s.log||[]);const a=s.pt;window.__L=[];f();await w(t||60);rec.push([nm,window.__L.slice()])};
 window.__gl=1;
 await run('출석',()=>X.gain(10,'📅 출석체크'));await run('10일연속',()=>X.gain(300,'🔥 10일 연속 출석 보너스'));
 await run('필기장30분',()=>X.gain(10,'필기장 보기 30분'));await run('숏츠',()=>X.gain(3,'숏츠 끝까지 보기'));
 await run('앱30분(실제)',()=>{X.day().app=1799;X.day().ap=0},7000);
 const k='t'+Math.random();
 await run('문제GOOD',()=>__chQuiz(k,'good','a'));await run('문제PERFECT',()=>__chQuiz(k,'perfect','a'));await run('문제UNB',()=>__chQuiz(k,'unb','a'),500);
 const z='zt-'+k;await run('블록GOOD',()=>__chQuiz(z,'good','b'));await run('블록BETTER',()=>__chQuiz(z,'better','b'));await run('블록PERFECT',()=>__chQuiz(z,'perfect','b'));await run('블록UNB',()=>__chQuiz(z,'unb','b'),500);
 const win=[...document.querySelectorAll('*')].filter(e=>e.children.length==0&&/개를 얻었습니다/.test(e.textContent)).map(e=>e.textContent).filter(x=>x.length<60);
 const g='zg-'+k;await run('문법별GOOD',()=>__chQuiz(g,'good','c'));await run('문법별UNB',()=>__chQuiz(g,'unb','c'),1800);
 await run('판매',()=>X.gain(5,'💰 물건 1개 판매'));
 return {r:rec.map(([n,l])=>n+' '+l.filter(x=>!/레벨 업|열쇠|선물/.test(x[1])).map(x=>'+'+x[0]).join(',')).join(' | '),win}}"""
def one(p,c,port,times,lv):
    d='/home/claude/hp/s8_%s_%d'%(c,port); shutil.rmtree(d,ignore_errors=True); shutil.copytree('/home/claude/hp/site',d,copy_function=os.link)
    for f in ('index.html','game.js','data.js'):
        src=f'x/{c}/{f}' if f!='data.js' else f'b/{c}/live/{f}'
        if not os.path.exists(src): continue
        t=open(src).read()
        if c=='h2a': t=t.replace('location.reload()','0')
        assert f=='data.js' or c!='h2a' or 'logp(n,why);sv();upd();toast' in t
        t=t.replace("logp(n,why);sv();upd();toast","(window.__L||[]).push([n,why]);logp(n,why);sv();upd();toast"); os.remove(d+'/'+f); open(d+'/'+f,'w').write(t)
    srv(d,port);b=p.chromium.launch(args=['--use-gl=swiftshader'])
    for tm in times:
        cx=b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Seoul');g=cx.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:150]))
        g.route('**/three*.js',lambda r:r.fulfill(path='/home/claude/gift/package/build/three.min.js',content_type='text/javascript'))
        g.add_init_script("%s"%(OFF%(ms(tm)-int(time.time()*1000))));U=f'http://127.0.0.1:{port}/index.html'
        g.goto(U);g.wait_for_timeout(2500);g.evaluate(SEED.replace('s.lv.lv=13','s.lv.lv=%d'%lv));g.goto(U);toast=False
        for _ in range(26):
            g.wait_for_timeout(250);toast=toast or g.evaluate("()=>!!document.body&&document.body.textContent.includes('새해 복 많이 받으세요! 오늘 밤')&&[...document.querySelectorAll('div,span')].some(e=>e.children.length<3&&e.textContent.includes('새해 복 많이 받으세요! 오늘 밤'))")
        chip=lambda:g.evaluate("()=>[...document.querySelectorAll('.evchip')].map(e=>e.textContent+(e.offsetParent===null&&e.style.display=='none'?'(숨김)':''))")
        g.screenshot(path=f'e_{c}_{tm[8:10]}{tm[11:13]}_{lv}.png')
        r=g.evaluate(QZ);print(c,tm,'Lv',lv,chip(),'인사',toast,'\n   ',r['r'],'\n   창:',r['win'],er[:2],flush=True);cx.close()
    b.close();shutil.rmtree(d)
def cross(p,port):
    d='/home/claude/hp/s8_cross';shutil.rmtree(d,ignore_errors=True);shutil.copytree('/home/claude/hp/site',d,copy_function=os.link)
    for f in ('index.html','game.js'): os.remove(d+'/'+f);shutil.copy('x/m1a/'+f,d+'/'+f)
    srv(d,port);b=p.chromium.launch(args=['--use-gl=swiftshader']);cx=b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Seoul');g=cx.new_page()
    g.route('**/three*.js',lambda r:r.fulfill(path='/home/claude/gift/package/build/three.min.js',content_type='text/javascript'))
    g.add_init_script(OFF%(ms('2026-12-31T23:50:00')-int(time.time()*1000)));U=f'http://127.0.0.1:{port}/index.html'
    g.goto(U);g.wait_for_timeout(2500);g.evaluate(SEED);g.goto(U);g.wait_for_timeout(4000)
    for tm in ('2026-12-31T23:59:50','2027-01-01T00:00:01','2027-01-01T23:59:40','2027-01-02T00:00:01'):
        g.evaluate("o=>{window.__off=o}",ms(tm)-int(time.time()*1000));g.wait_for_timeout(5600)
        print('켜 둔 채로',tm,g.evaluate("()=>{const s=__CHX.st(),a=s.pt;__CHX.gain(10,'📅 출석체크');return [s.pt-a,[...document.querySelectorAll('.evchip')].length,__evOn(),!!s.ev0101]}"),flush=True)
    b.close();shutil.rmtree(d)
if __name__=='__main__':
    with sync_playwright() as p:
        a=sys.argv
        if a[2]=='cross': cross(p,int(a[1]));sys.exit()
        for i,c in enumerate(a[4:]): one(p,c,int(a[1])+i,a[2].split(','),int(a[3]))
