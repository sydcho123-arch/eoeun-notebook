import sys;sys.path.insert(0,'/home/claude/hp')
from lib import *
c,port=sys.argv[1],int(sys.argv[2])
NM="()=>{const X=__CHX,s=X.st();return {pt:s.pt,g:s.lv.g,lv:s.lv.lv,ap:s.ap&&s.ap.n,tb:s.ap&&s.ap.tb,ub:s.ub}}"
with sync_playwright() as p:
    srv(f'/home/claude/zg26/s/{c}',port);b=p.chromium.launch(args=['--use-gl=swiftshader']);cx=b.new_context(viewport={'width':390,'height':844},timezone_id='Asia/Seoul');g=cx.new_page();er=[];nf=[]
    g.on('pageerror',lambda e:er.append(str(e)[:160]));g.on('response',lambda r:nf.append(r.url[-60:]) if r.status>=400 else 0)
    g.route('**/three*.js',lambda r:r.fulfill(path='/home/claude/gift/package/build/three.min.js',content_type='text/javascript'))
    U=f'http://127.0.0.1:{port}/index.html'
    g.goto(U);g.wait_for_timeout(2500);g.evaluate(SEED.replace("'정시윤'","'시험'").replace('s.lv.lv=13','s.lv.lv=4').replace('s.lv.g=59','s.lv.g=0'));g.goto(U);g.wait_for_timeout(6000)
    L=g.evaluate("()=>__ztList()");
    for t in L: print(t['id'],t['n'],t['cnt'],t['nsets'],t['done'])
    # 문제은행 점검
    print(g.evaluate("""()=>{const out=[];for(const t of __ztList()){if(!/^zg/.test(t.id))continue;const B=__ztBank(t.id);let bad=[],seen={};let nw=0;B.forEach(x=>{if(String(x.__g)[0]=='n')nw++;if(!x.e)bad.push('해설없음 '+x.q);if(!x.w&&!(x.a>=0&&x.a<x.o.length))bad.push('정답범위 '+x.q);if(!x.w&&new Set(x.o).size!=x.o.length)bad.push('보기중복 '+x.q);if(!x.w&&/^O /.test(x.o[0]))bad.push('OX '+x.q)});
     let r=0,tot=0;for(let i=0;i<40;i++){const d=__ztDraw(t.id);r+=d.filter(x=>String(x.__g)[0]=='n').length;tot+=d.length;const k=[0,0,0];d.forEach(x=>k[x.w?2:x.o.length-4]++);if(k.join()!='10,10,5')bad.push('구성 '+k)}localStorage.removeItem('zts:'+t.id);out.push(t.id+' 새문제 '+nw+' · 출제 중 새 문제 비율 '+Math.round(r/tot*100)+'%'+(bad.length?' !! '+bad.slice(0,5).join(' | '):' · 이상 없음'))}return out.join('\\n')}"""))
    # 화면에서 실제로 풀기
    def play(id,wrongN):
        title=g.evaluate("id=>ZGCFG.find(c=>c.id===id).title",id)
        g.evaluate("()=>{document.querySelectorAll('button').forEach(b=>{if(b.offsetParent&&['확인','닫기'].includes(b.innerText.trim())&&!b.closest('#qz'))b.click()});document.getElementById('qm4').click()}")
        ok=g.evaluate("""t=>{const b=[...document.querySelectorAll('#qtabbox .qtrow.zt')].find(b=>b.innerText.includes(t));if(!b)return 0;b.click();return 1}""",title)
        assert ok,('버튼 없음',title)
        bank=g.evaluate("id=>__ztBank(id).map(x=>({q:x.q,o:x.o,a:x.a,w:x.w,ans:x.ans,H:x.H}))",id);bad=[]
        for n in range(25):
            g.wait_for_timeout(60)
            r=g.evaluate("""([bank,wrong])=>{const B=document.getElementById('qzbody'),ta=B.querySelector('.qwta');const run=JSON.parse(localStorage.getItem(Object.keys(localStorage).find(k=>k.startsWith('qzRun:')))||'null');const it=run.D.items[run.items[run.idx]];
              if(ta){ta.value=wrong?'zzz':it.ans[it.ans.length-1];B.querySelector('.qsub').click();return ['w',it.q,run.idx]}
              const bs=[...B.querySelectorAll('.qo button')];const t=it.o[it.a];const b=bs.find(b=>wrong?b.textContent!==t:b.textContent===t);if(!b)return ['?',it.q,run.idx];b.click();return [String(it.o.length),it.q,run.idx]}""",[0,n<wrongN])
            g.wait_for_timeout(230 if r[0]=='w' else 40)
            k=g.evaluate("()=>{const r=document.querySelector('#qzbody .qr');return r?r.className:''}")
            if ('ok' in k)!=(n>=wrongN): bad.append((r,k))
            if n==22 and wrongN==0 and id==ids[0] and not hasattr(play,'s'): play.s=1;g.screenshot(path=f'/home/claude/zg26/q_{c}.png')
            g.evaluate("()=>document.querySelector('#qzbody .qn').click()")
        g.wait_for_timeout(300);res=g.evaluate("()=>[document.querySelector('.qgbig')?.innerText,document.querySelector('.qsc')?.innerText]")
        g.wait_for_timeout(1800);g.evaluate("()=>{const x=document.getElementById('qzx');x&&x.click()}");g.wait_for_timeout(500)
        return res,bad
    ids=[t['id'] for t in L if t['id'].startswith('zg')]
    for id in ids:
        g.evaluate("()=>{const s=__CHX.st();s.lv.lv=4;s.lv.g=0;s.ap={n:0,d:s.ap.d,tm:0,sh:0,sc:0,g:0}}")
        prev=g.evaluate(NM);print('--',id)
        for w in ([7,3,0,0,0,0,0] if id==ids[0] else [8,7,0]):
            res,bad=play(id,w);now=g.evaluate(NM);print('  틀림',w,res,'크라운+%s 게이지+%s ⚡+%s'%(now['pt']-prev['pt'],(now['lv']-prev['lv'])*100+now['g']-prev['g'],(now['ap'] or 0)-(prev['ap'] or 0)),bad or '');prev=now
        if id==ids[0]:
            g.wait_for_timeout(2500);print('  창:',g.evaluate("()=>(document.body.innerText.match(/(별\\s*\\d+개를 얻|레벨\\s*게이지\\s*\\+\\d+%)/g)||[])"));g.screenshot(path=f'/home/claude/zg26/u_{c}.png')
    g.evaluate("()=>{document.querySelectorAll('button').forEach(b=>{if(b.offsetParent&&b.innerText.trim()=='확인')b.click()});document.getElementById('qm4').click();document.querySelectorAll('#qtabbox .kh')[1]?.scrollIntoView()}");g.wait_for_timeout(800);g.screenshot(path=f'/home/claude/zg26/l_{c}.png')
    print('오류',er[:4],'없는 파일',nf[:6]);b.close()
