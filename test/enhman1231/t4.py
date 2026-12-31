# 강화 12-31 20:28판 시험: t4.py <site> <port> <out> [h2a]
import sys;sys.path.insert(0,'/home/claude/hp')
from lib import *
D=sys.argv[1];port=int(sys.argv[2]);out=sys.argv[3];H=len(sys.argv)>4
GC=[0,[0,25,55,90,150,240],[0,35,70,120,200,320],[0,45,90,150,250,400],[0,55,110,180,300,480],[0,65,125,210,350,560]]
GR={'wp1':1,'ab1':1,'wp2':2,'ab2':2,'wp3':3,'ab3':3,'wp4':4,'ab4':4}
for a in('hd','bd','gl','bt','sh','ah','aa','ag'):
    for n,k in((1,1),(2,3),(3,4)): GR[a+str(n)]=k
def pages(g,tag,shot):
    ev(g,"openManual()");g.wait_for_timeout(700);R=[]
    for k in range(70):
        t=g.evaluate("()=>document.querySelector('.mnbook .mnt').innerText")
        if '강화' in t:
            n=str(len(R)+1)
            ov=g.evaluate("()=>{const w=document.querySelector('.mnbook .mnpg'),W=w.getBoundingClientRect();return [w.scrollWidth-w.clientWidth,[...w.querySelectorAll('*')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.right>W.right+1}).length,w.scrollHeight,w.clientHeight]}")
            if shot:
                for q in range(4):
                    g.evaluate("q=>{const w=document.querySelector('.mnbook .mnpg');w.scrollTop=q*(w.clientHeight-40)}",q);g.wait_for_timeout(200);g.screenshot(path=f'{out}_{tag}{n}{q}.png')
                    if ov[3]+q*(ov[3]-40)>=ov[2]: break
            R.append((t,ov,g.evaluate("()=>document.querySelector('.mnbook .mnb').innerText").replace('\n',' | ')))
        if '모험 시작' in g.evaluate("()=>document.querySelector('.mnn').innerText"): break
        g.evaluate("()=>document.querySelector('.mnn').click()");g.wait_for_timeout(60)
    g.evaluate("()=>document.querySelector('.mnx').click()");return R
with sync_playwright() as p:
    g=mk(p,port,D)
    if H:
        g.goto(g.U);g.wait_for_timeout(15000)
        for t in range(6):
            try: g.evaluate(SEED);break
            except Exception: g.wait_for_timeout(5000)
        g.goto(g.U);g.wait_for_timeout(20000);ev(g,"(function(){try{archJoin('아저씨')}catch(e){return String(e)}X.sv()})()");g.goto(g.U);g.wait_for_timeout(15000)
    else: boot(g,True)
    # 1) 모든 장비 × 1~5강: 강화 버튼을 실제로 눌러 빠진 크라운 확인
    ids=ev(g,"Object.keys(CH.ITEMDB).filter(function(i){var d=CH.ITEMDB[i];return d.slot&&ENH[d.slot]}).map(function(i){return [i,CH.ITEMDB[i].nm,CH.ITEMDB[i].p||0]})")
    bad=[];cnt=0;ok=0
    for i,nm,pr in ids:
        row=[]
        for n in range(1,6):
            r=ev(g,"(function(){var id='%s',n=%d;ENHS()[id]=n-1;delete (QS().enhPity||{})[id];ST().pt=5000;QS().ap&&0;try{ST().ap.n=20}catch(e){}var it=[];Object.keys(CH.ITEMDB).forEach(function(k){var d=CH.ITEMDB[k];if(d.mat&&d.tier===n)it.push({id:k,n:9})});W().items=it;[].forEach.call(document.querySelectorAll('.enhask,.enhfx'),function(e){e.remove()});enhAsk(id);var b=document.querySelector('.enhask');if(!b)return 'no';var t=b.innerText,m=/쓰는 것: ⭐(\\d+)/.exec(t);var p0=ST().pt;b.querySelector('.go').click();var r=[+(m||[])[1],p0-ST().pt,enhLv(id)];return r})()"%(i,n))
            g.evaluate("()=>document.querySelectorAll('.enhask,.enhfx').forEach(e=>e.remove())")
            w=GC[GR.get(i,5)][n];cnt+=1
            if r=='no' or r[0]!=w or r[1]!=w: bad.append((i,n,r,w))
            else: ok+=(r[2]==n)
            row.append(r[1] if r!='no' else r)
        print(i,nm,GR.get(i,5),row)
    print('비용 확인',cnt,'틀림',bad[:10],'성공',ok)
    g.wait_for_timeout(1500);g.goto(g.U);g.wait_for_timeout(20000 if H else 6000)
    # 2) 부여 효과 배수 (실제 능력치)
    print('배수',ev(g,"(function(){var o=[];[0,1,2,3,4,5].forEach(function(n){ENHS().wp2=n;o.push(CH.fxMul('wp2'))});return o})()"))
    print('기절',ev(g,"inCtx('hero',function(){var e=EQ();e.wp='wp2';e.gl='';e.hd='';e.bd='';e.bt='';e.sh='';FXON().wp2=1;return [0,1,2,3,4,5].map(function(n){ENHS().wp2=n;var s=CH.stats();return (s.fx||s).stunP})})"))
    print('표',json.dumps(ev(g,'ENH')))
    # 3) 설명서
    ev(g,"(function(){inCtx('hero',function(){var e=EQ();e.wp='wp2';e.hd='hd2';e.bd='bd3';e.gl='gl2';e.bt='bt1';e.sh='sh2'});inCtx('arch',function(){var e=EQ();e.wp='ab2'});var x=ENHS();Object.keys(x).forEach(function(k){delete x[k]});x.wp2=1;x.hd2=2;x.gl2=3;x.bt1=4;x.sh2=5;x.ab2=2;FXON().wp2=1;FXON().gl2=1;ST().pt=3000;X.sv()})()")
    R=pages(g,'p',True)
    for x in R: print(json.dumps(x,ensure_ascii=False))
    print('실제',ev(g,"(function(){var x=ENHS(),k0=Object.assign({},x),o=[];[0,1,2,3,4,5].forEach(function(n){['wp2','gl2','hd2','bd3','bt1','sh2'].forEach(function(k){x[k]=n});var s=inCtx('hero',function(){return CH.stats()});o.push([n,s.atk,s.def,s.agi,s.luk,(s.fx||{}).blk])});Object.assign(x,k0);return o})()"))
    # 4) 강화 창
    ev(g,"(function(){W().items=[{id:'wp4',n:1}].concat(Object.keys(CH.ITEMDB).filter(function(id){var d=CH.ITEMDB[id];return d.mat&&d.tier<5}).slice(0,20).map(function(id){return{id:id,n:9}}));QS().enhGd=1;enhPanel()})()");g.wait_for_timeout(900);g.screenshot(path=f'{out}_enh.png')
    print([x.replace('\n',' / ') for x in g.evaluate("()=>[...document.querySelectorAll('#enhp .ehw2,#enhp .ehn,#enhp .ehg')].map(e=>e.innerText)")])
    print(ev(g,"(function(){var d=document.createElement('div');d.innerHTML=enhGuide();return [].map.call(d.querySelectorAll('.ehgh'),function(e){return e.innerText})})()"))
    ev(g,"(function(){ENHS().gl2=3;enhAsk('gl2')})()");g.wait_for_timeout(500);g.screenshot(path=f'{out}_ask.png');print(g.evaluate("()=>{const e=document.querySelector('.enhask');return e?e.innerText.replace(/\\n/g,' / ').slice(0,300):'없음'}"))
    print('오류',g.er[:4]);g.b.close()
