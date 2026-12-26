from lib import *
import shutil,os
J="""async(id)=>{const X=__CHX,s=X.st(),w=t=>new Promise(r=>setTimeout(r,t));document.querySelectorAll('button').forEach(b=>{if(b.offsetParent&&b.innerText.trim()=='확인')b.click()});await w(700);
 s.lv.lv=4;s.lv.g=0;for(let i=0;i<4;i++){__chQuiz(id,'perfect','시험');await w(300)}await w(1200);s.lv.g=0;s.lv.lv=4;const p=s.pt;__chQuiz(id,'unb','시험');await w(3500);
 const t=(document.body.innerText.match(/(별\\s*\\d+개를 얻|레벨\\s*게이지\\s*\\+\\d+%)/g)||[]);
 return {게이지:s.lv.g,레벨:s.lv.lv,별:s.pt-p,창:t}}"""
with sync_playwright() as p:
  for i,c in enumerate(sys.argv[2:]):
    port=int(sys.argv[1])+i;d=f'/home/claude/hp/s9_{c}';shutil.rmtree(d,ignore_errors=True);shutil.copytree('site',d,copy_function=os.link)
    for f in ('index.html','game.js','data.js'):
        src=f'y/{c}/{f}' if f!='data.js' else f'b/{c}/live/{f}'
        if not os.path.exists(src):continue
        t=open(src).read();t=t.replace('location.reload()','0') if c=='h2a' else t;os.remove(d+'/'+f);open(d+'/'+f,'w').write(t)
    srv(d,port);b=p.chromium.launch(args=['--use-gl=swiftshader']);cx=b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Seoul');g=cx.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]))
    g.route('**/three*.js',lambda r:r.fulfill(path='/home/claude/gift/package/build/three.min.js',content_type='text/javascript'));U=f'http://127.0.0.1:{port}/index.html'
    g.goto(U);g.wait_for_timeout(2500);g.evaluate(SEED.replace('s.lv.lv=13','s.lv.lv=4'));g.goto(U);g.wait_for_timeout(7000)
    print('==',c,flush=True)
    for nm,id in (('일반','q'),('블록','zt-b9'),('문법별','zg-9')):
        if nm=='문법별' and c not in('m1a','e6b','m2'):continue
        print('  ',nm,g.evaluate(J,id+'t'),flush=True)
        if nm=='블록':g.screenshot(path=f'g_{c}.png')
    print('  ',er[:2]);b.close();shutil.rmtree(d)
