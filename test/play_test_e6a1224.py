from playwright.sync_api import sync_playwright
import json,re,http.server,threading,functools
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def guess_type(s,p): return 'video/mp4' if '5b7895d7' in p else ('image/png' if '/_blob/' in p else super().guess_type(p))
S=http.server.ThreadingHTTPServer(('127.0.0.1',9771),functools.partial(H,directory='/home/claude/e6a1224/sitea'));threading.Thread(target=S.serve_forever,daemon=True).start()
U='http://127.0.0.1:9771/index.html';bank=json.load(open('/home/claude/e6a1224/q/items.json'));nq=lambda s:re.sub(r'[_\s]','',s)
OFF="()=>{const e=document.getElementById('chA');e&&e.classList.remove('on')}"
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_context(viewport={'width':390,'height':844}).new_page();errs=[];pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    pg.route('**/three*.js',lambda r:r.fulfill(path='/home/claude/gift/package/build/three.min.js',content_type='text/javascript'))
    pg.goto(U);pg.wait_for_timeout(3000);pg.evaluate(OFF);pg.screenshot(path='home.png')
    n=json.loads(pg.evaluate("()=>JSON.stringify(NB_DATA.notebooks.filter(x=>x.date=='2026-12-24'))"));r=json.loads(pg.evaluate("()=>JSON.stringify(REVIEWS.find(x=>x.d=='2026-12-24'))"));print(n[0]['title'],r['title'])
    for x in n[0]['pages']+[r['video'],r['poster']]:
        q=pg.request.get('http://127.0.0.1:9771'+x);print(q.status,len(q.body()),end=' | ')
    pg.get_by_text('필기장 모음').first.evaluate('e=>e.click()');pg.wait_for_timeout(800)
    pg.evaluate("()=>{const c=[...document.querySelectorAll('#calbox-n button.cell')].find(b=>b.innerText.trim().startsWith('24'));c&&c.click()}");pg.wait_for_timeout(800)
    print('카드',pg.evaluate("()=>{const l=document.querySelector('#daybox-n');return l?l.innerText.replace(/\\n/g,' ').slice(0,120):'none'}"))
    pg.evaluate("()=>{document.querySelector('#daybox-n .list > *').click()}");pg.wait_for_timeout(2000);pg.screenshot(path='nb.png')
    print('video',pg.evaluate("async()=>{const v=document.createElement('video');v.src=REVIEWS.find(x=>x.d=='2026-12-24').video;v.muted=true;document.body.appendChild(v);await new Promise(r=>{v.onloadedmetadata=r;v.onerror=r;setTimeout(r,4000)});return [v.duration,v.videoWidth,v.error&&v.error.code]}"))
    seen=set();bad=0;shots=0
    for rep in range(12):
        pg.goto(U);pg.wait_for_timeout(1800);pg.evaluate(OFF)
        assert pg.evaluate("()=>window.__qzStart({d:'2026-12-24',title:'m.v — may / will / be going to'})");pg.wait_for_timeout(500)
        for i in range(20):
            q=pg.evaluate("()=>({w:!!document.querySelector('#qzbody .qwta'),q:document.querySelector('#qzbody .qq').innerText,ta:(document.querySelector('#qzbody .qwta')||{}).value,opts:[...document.querySelectorAll('#qzbody .qo > *')].map(e=>e.innerText.trim())})")
            c=[k for k,x in enumerate(bank) if (x.get('w') and q['w'] and (x['q']==q['ta'] or nq(x['q'])==nq(q['q']))) or (not x.get('w') and not q['w'] and nq(x['q'])==nq(q['q']) and sorted(map(nq,x['o']))==sorted(map(nq,q['opts'])))]
            if not c:print('못찾음',q);bad+=1;break
            it=bank[c[0]];seen.add(c[0])
            if '모두 몇' in it['q'] and shots<1: pg.screenshot(path='q.png');shots+=1
            if q['w']:pg.fill('#qzbody .qwta',it['ans'][-1]);pg.click('#qzbody .qsub')
            else:pg.evaluate("c=>[...document.querySelectorAll('#qzbody .qo > *')].find(e=>e.innerText.replace(/[_\\s]/g,'')===c).click()",nq(it['o'][it['a']]))
            pg.wait_for_timeout(260)
            if '정답입니다' not in pg.evaluate("()=>document.getElementById('qzbody').innerText"):bad+=1;print('✗',it['q'],it.get('ans'),pg.evaluate("()=>document.getElementById('qzbody').innerText")[-200:])
            pg.evaluate("()=>{const n=document.querySelector('#qzbody .qn');n&&n.click()}");pg.wait_for_timeout(110)
    print('나온 문제',len(seen),'/',len(bank),'채점 틀림',bad,re.search(r'\d+ / 20',pg.evaluate("()=>document.getElementById('qz').innerText"))[0],'오류',errs[:3]);b.close()
