from playwright.sync_api import sync_playwright
import http.server,threading,functools,json
JS=r'''()=>{const ch=__e('chkQ'),S=__e('SETS');const o=[],out=[];S.forEach(s=>s.items.forEach((it,n)=>{if(!it.w)return;const V=new Set();const ql=String(it.q).split('\n');ql.forEach(l=>V.add(l));
 it.ans.forEach(a=>{V.add(a);V.add(a.replace(/'s\b/g,' is'));V.add(a.replace(/'s\b/g,''));V.add(a.replace(/ is /,"'s "));V.add(a.replace(/\b(Syd|Mina|Jack|Jane|Tom|Ben|Mr\. \w+|(?:The|My|This|Your|His|Her) \w+) is\b/gi,"$1's"));V.add(a.replace(/ is /,' are '));V.add(a.replace(/ is /,' '));V.add(a.replace(/ not /,"n't "));V.add(a.replace(/n't/g,' not'));V.add(a.replace(/ would have/,"'d have"));V.add(a.replace(/ (\w+)s /,' $1 '));V.add('It is '+a)});
 V.forEach(v=>out.push([s.id||s.title,n,it.q,it.ans[0],v,ch(it,v)?1:0]))}));return JSON.stringify(out)}'''
T=[0]*4
with sync_playwright() as p:
    b=p.chromium.launch()
    for i,c in enumerate(('e5a','e5b','e6a','e6b','m1a','m1b','m1c')):
        class H(http.server.SimpleHTTPRequestHandler):
            def log_message(s,*a):pass
        S=http.server.ThreadingHTTPServer(('127.0.0.1',9930+i),functools.partial(H,directory=f'/home/claude/c0101/s/{c}'));threading.Thread(target=S.serve_forever,daemon=True).start()
        R=[]
        for w in('old','new'):
            pg=b.new_page();er=[];pg.on('pageerror',lambda e:er.append(str(e)[:100]))
            pg.route('**/three*.js',lambda r:r.fulfill(path='/home/claude/gift/package/build/three.min.js',content_type='text/javascript'))
            if w=='old': pg.route('**/sets.js*',lambda r,q,c=c:r.fulfill(path=f'/home/claude/c0101/s/{c}/old.js',content_type='text/javascript'))
            pg.goto(f'http://127.0.0.1:{9930+i}/index.html');pg.wait_for_timeout(2500);R.append(json.loads(pg.evaluate(JS)));pg.close()
        o,n=R;assert len(o)==len(n);up=[y for x,y in zip(o,n) if y[5]>x[5]];dn=[y for x,y in zip(o,n) if y[5]<x[5]]
        bad=[y for y in up if "'" not in y[4]]
        pos=[y for y in up if y[4].replace("'s",' is').replace("'d have",' would have').lower().replace(' ','').strip('.?!') not in [y[3].lower().replace(' ','').strip('.?!')]]
        print('##',c,'넣어 본 답',len(n),'새로 정답',len(up),'새로 오답',len(dn),'수상',len(bad),len(pos),'원래정답 통과 안됨',sum(1 for y in n if y[4]==y[3] and not y[5]),er)
        for y in dn: print('   오답으로',y[2][:90].replace('\n','/'),'|',y[4])
        for y in (bad+pos)[:6]: print('   ?',y[2][:70].replace('\n','/'),'|',y[3],'|',y[4])
    b.close()
