from playwright.sync_api import sync_playwright
import http.server,threading,functools,json
JS=r'''()=>{const e=__e,ch=e('chkQ'),S=e('SETS'),mo=e('mkOk'),mb=e('mkBank');
const PRO=[[/\b(I) am\b/g,"$1'm"],[/\b(you|we|they) are\b/gi,"$1're"],[/\b(it|he|she|that|there|here|what|who|where|how) is\b/gi,"$1's"],[/\b(I|you|he|she|it|we|they|that|there) will\b/gi,"$1'll"],[/\b(I|you|we|they) have\b/gi,"$1've"],[/\blet us\b/gi,"let's"]];
const NEG=[[/\bcan not\b|\bcannot\b/gi,"can't"],[/\bwill not\b/gi,"won't"],[/\b(is|are|was|were|do|does|did|have|has|had|could|would|should|must) not\b/gi,"$1n't"]];
const HAS=[[/\b(he|she|it) has( been| done| lived| seen| gone| finished| eaten| ever| never| just| already| not| \w+ed)\b/gi,"$1's$2"]],WD=[[/\b(I|you|he|she|it|we|they) (would|had better)\b/gi,(m,a,b)=>a+"'d"+(b=='would'?'':' better')]];
const NOUN=[[/\b(Syd|Mina|Jack|Jane|Tom|Ben|Mr\. \w+|(?:The|My|This|Your|His|Her) \w+) is\b/gi,"$1's"],[/\b(Who|What|Where|When|Why|How) (are)\b/g,"$1're"],[/\b(Syd|Mina|Jack|Jane|Tom|Ben) will\b/g,"$1'll"]];
const EXP=s=>s.replace(/won't/gi,'will not').replace(/can't/gi,'cannot').replace(/n't\b/gi,' not').replace(/'m\b/g,' am').replace(/'re\b/g,' are').replace(/'ve\b/g,' have').replace(/'ll\b/g,' will');
const ap=(s,L)=>L.reduce((x,[a,b])=>x.replace(a,b),s);
const G={'대명사':PRO,'not':NEG,'has':HAS,"'d":WD,'명사':NOUN},R={};const add=(k,ok,ex)=>{const r=R[k]=R[k]||[0,0,[]];r[ok?0:1]++;if(!ok&&r[2].length<9)r[2].push(ex)};
let W=0,emp=[],both=[],ask=[],all=[];
S.forEach(s=>{if(!s.items.length)emp.push(s.id||s.title);s.items.forEach(it=>{if(it.w){W++;all.push([it,it.ans,ch])}
 else if(it.o){const n=it.o.map(o=>EXP(String(o)).toLowerCase().replace(/can not/g,'cannot').replace(/\b(it|he|she|that|there|what|who)'s\b/g,'$1 is').replace(/[.?!,\s]+/g,' ').trim());const a=n[it.a];if(n.filter(x=>x===a).length>1)both.push([s.id||s.title,it.q,it.o])}
 if(/줄임|축약|줄여/.test(it.q))ask.push([s.id||s.title,it.q,it.ans||it.o])})});
const T=(it,ans,f,tag)=>{const seen=new Set();ans.forEach(a=>{for(const k in G){const v=ap(a,G[k]);if(v!==a&&!seen.has(v)){seen.add(v);add(tag+k,f(it,v)===true||f(it,v)===1,[String(it.q||it.k).slice(0,90),a,v])}}
 const c=ap(ap(a,NEG),[]);if(c!==a){const v=c.replace(/n't/g,'nt');add(tag+"' 빠짐",f(it,v)===true||f(it,v)===1,[String(it.q||it.k).slice(0,60),v])}
 const u=ap(ap(a,NEG),PRO);if(u!==a){const v=u.replace(/'/g,'\u2019');add(tag+'폰 따옴표',f(it,v)===true||f(it,v)===1,[v])}
 const x=EXP(a);if(x!==a)add(tag+'풀어 씀',f(it,x)===true||f(it,x)===1,[String(it.q||it.k).slice(0,90),a,x])})};
all.forEach(([it,a,f])=>T(it,a,f,'서술형·'));mb('mk-wh');const BK=e('MK_BANK')||{};let MK=0,base=0;Object.keys(BK).forEach(k=>BK[k].forEach(it=>{MK++;if(mo(it,it.z)===1)base++;T(it,[it.z],mo,'문장만들기·')}));
return JSON.stringify({MK,base,sets:S.length,W,emp,both:both.slice(0,15),nb:both.length,ask:ask.slice(0,12),na:ask.length,R})}'''
with sync_playwright() as p:
    b=p.chromium.launch()
    for i,c in enumerate(('e5a','e5b','e6a','e6b','m1a','m1b','m1c')):
        class H(http.server.SimpleHTTPRequestHandler):
            def log_message(s,*a):pass
        S=http.server.ThreadingHTTPServer(('127.0.0.1',9900+i),functools.partial(H,directory=f'/home/claude/c0101/s/{c}'));threading.Thread(target=S.serve_forever,daemon=True).start()
        pg=b.new_page();pg.route('**/three*.js',lambda r:r.fulfill(path='/home/claude/gift/package/build/three.min.js',content_type='text/javascript'));pg.goto(f'http://127.0.0.1:{9900+i}/index.html');pg.wait_for_timeout(2500)
        r=json.loads(pg.evaluate(JS));json.dump(r,open(f'{c}.json','w'),ensure_ascii=False)
        print('##',c,'세트',r['sets'],'서술형',r['W'],'빈 세트',r['emp'],'문장만들기',r['MK'],r['base']);print('  ',{k:(v[0],v[1]) for k,v in r['R'].items()})
        pg.close()
    b.close()
