import sys;sys.path.insert(0,'/home/claude/hp')
from lib import *
D=sys.argv[1];port=int(sys.argv[2]);out=sys.argv[3];arch=len(sys.argv)<5
def pages(g,tag):
    ev(g,"openManual()");g.wait_for_timeout(500);R=[]
    for k in range(60):
        t=g.evaluate("()=>document.querySelector('.mnbook .mnt').innerText")
        if '강화' in t:
            n='A' if '얼마나' in t else 'B'
            ov=g.evaluate("()=>{const w=document.querySelector('.mnbook .mnpg'),W=w.getBoundingClientRect();return [w.scrollWidth-w.clientWidth,[...w.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>W.right+1}).length,w.scrollHeight,w.clientHeight]}")
            g.screenshot(path=f'{out}_{tag}{n}1.png');g.evaluate("()=>{const w=document.querySelector('.mnbook .mnpg');w.scrollTop=w.clientHeight-40}");g.wait_for_timeout(200);g.screenshot(path=f'{out}_{tag}{n}2.png');g.evaluate("()=>{const w=document.querySelector('.mnbook .mnpg');w.scrollTop=99999}");g.wait_for_timeout(200);g.screenshot(path=f'{out}_{tag}{n}3.png')
            R.append((t,ov,g.evaluate("()=>document.querySelector('.mnbook .mnb').innerText").replace('\n',' | ')))
        if '모험 시작' in g.evaluate("()=>document.querySelector('.mnn').innerText"): break
        g.evaluate("()=>document.querySelector('.mnn').click()");g.wait_for_timeout(60)
    g.evaluate("()=>document.querySelector('.mnx').click()");return k+1,R
with sync_playwright() as p:
    g=mk(p,port,D);g.goto(g.U);g.wait_for_timeout(15000)
    for t in range(6):
        try: g.evaluate(SEED);break
        except Exception: g.wait_for_timeout(5000)
    g.goto(g.U);g.wait_for_timeout(20000)
    ev(g,"(function(){try{archJoin('아저씨')}catch(e){return String(e)}X.sv()})()");g.goto(g.U);g.wait_for_timeout(15000)
    print('궁수 글',[k for k in ('장궁','대궁','명궁') if k in str(1)]);print(json.dumps(pages(g,'n'),ensure_ascii=False,indent=0))
    # 장비를 끼고 여러 강화 단계
    ev(g,"(function(){inCtx('hero',function(){var e=EQ();e.wp='wp2';e.hd='hd2';e.bd='bd2';e.gl='gl2';e.bt='bt2';e.sh='sh2'});var x=ENHS();x.wp2=1;x.hd2=2;x.gl2=3;x.bt2=4;x.sh2=5;x.ab2=2;FXON().wp2=1;FXON().gl2=1;X.sv()})()")
    r=pages(g,'e');print(r[1][0])
    # 화면 숫자 = 실제 게임 능력치인지: 강화 단계를 바꿔 CH.stats() 와 비교
    print('실제',ev(g,"(function(){var x=ENHS(),o=[];[0,1,2,3,4,5].forEach(function(n){x.wp2=n;x.bd2=n;var s=inCtx('hero',function(){return CH.stats()});o.push([n,s.atk,s.def])});x.wp2=2;x.bd2=2;return o})()"))
    ev(g,"(function(){W().items=[{id:'wp4',n:1}].concat(Object.keys(CH.ITEMDB).filter(function(id){var d=CH.ITEMDB[id];return d.mat&&d.tier===3}).map(function(id){return{id:id,n:9}}));QS().enhGd=1;enhPanel()})()");g.wait_for_timeout(700);g.screenshot(path=f'{out}_enh.png')
    print([x.replace('\n',' / ') for x in g.evaluate("()=>[...document.querySelectorAll('#enhp .ehn')].map(e=>e.innerText)")])
    ev(g,"enhAsk('wp2')");g.wait_for_timeout(500);g.screenshot(path=f'{out}_ask.png');print(g.evaluate("()=>{const e=document.querySelector('.enhask');return e?e.innerText.replace(/\\n/g,' / ').slice(0,300):'없음'}"))
    print('오류',g.er[:4]);g.b.close()
