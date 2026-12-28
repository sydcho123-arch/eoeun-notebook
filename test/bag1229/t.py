import sys;sys.path.insert(0,'/home/claude/d1228')
from t1 import *
def rel(g): g.goto(g.U);g.wait_for_timeout(5500)
W="(function(){return JSON.stringify((W().items||[]).map(function(x){return x.id+'×'+x.n}))})()"
CNT="(function(){var o={};(W().items||[]).forEach(function(x){o[x.id]=(o[x.id]||0)+x.n});return JSON.stringify(o)})()"
with sync_playwright() as p:
    c,tag,port=sys.argv[1],sys.argv[2],int(sys.argv[3]);g=mk(p,port,f'/home/claude/w1229/t/{c}_{tag}');(g.goto(g.U),g.wait_for_timeout(9000)) if c=='h2a' else 0;boot(g)
    P=lambda n,*a:print(c,tag,'|',n,*a,'| 오류',g.er[:2],flush=True)
    sl=ev(g,"Object.keys(CH.ITEMDB).filter(function(k){var d=CH.ITEMDB[k];return d.slot==='wp'&&!d.nosell})[0]")
    # 예전에 여러 칸으로 나뉘어 저장된 창고
    ev(g,"(function(){var w=W();w.n=12;w._mg=6;w.items=[];[['potion4',10],['potion4',10],['potion4',7],['potion3',10],['potion3',2],['protein',5],['%s',5],['%s',2],['enh50',3],['gst1',40]].forEach(function(a){var d=CH.ITEMDB[a[0]];w.items.push({id:a[0],ic:d.ic,nm:d.nm,n:a[1],t:1})});X.sv()})()"%(sl,sl))
    a=ev(g,CNT);rel(g);ev(g,"CH.freeSlots()");P('예전 창고',a==ev(g,CNT),ev(g,W),ev(g,"CH.freeSlots()"))
    P('약초 80개 더',ev(g,"CH.addItem('potion4',80)"),ev(g,W));P('남은 자리',ev(g,"[CH.room('potion4'),CH.freeSlots()]"))
    P('장비 1개 더',ev(g,"CH.addItem('%s',1)"%sl),'빼기',ev(g,"CH.takeItem('%s',1)"%sl),ev(g,"CH.itemCount('%s')"%sl))
    ev(g,"CH.openStore()");g.wait_for_timeout(700)
    P('창고 화면',g.evaluate("()=>[...document.querySelectorAll('.chslot.on')].map(e=>e.innerText.replace(/\\s+/g,' '))"))
    for k in ('potion4',sl,'enh50'):
        i=ev(g,"(W().items).findIndex(function(x){return x.id==='%s'})"%k);g.evaluate("i=>document.querySelector('[data-wi=\"'+i+'\"]').click()",i);g.wait_for_timeout(200);P(k,'누름',g.evaluate("()=>[...document.querySelectorAll('.chwab button,.chwab em')].map(e=>e.innerText)"))
    if len(sys.argv)>4: g.screenshot(path=f'{c}_{tag}_store.png')
    g.evaluate("()=>document.querySelector(\".chpx\").click()")
    try:
        ev(g,"(function(){SMODE='shop'})()")
    except Exception: pass
    ev(g,"(function(){try{openShop&&openShop()}catch(e){}})()");g.wait_for_timeout(2500)
    try:
        ev(g,"sellPanel()");g.wait_for_timeout(400);g.evaluate("()=>{var a=document.querySelector('#slAll');a.checked=true;a.onchange()}");P('전부 선택',ev(g,"JSON.stringify(SELL)"));ev(g,"document.querySelector('#slMax').onclick()");P('최대로',ev(g,"JSON.stringify(SELL)"),g.evaluate("()=>[...document.querySelectorAll('[data-gall]')].map(e=>e.dataset.gall)"))
        b=ev(g,"ST().pt");ev(g,"document.querySelector('.slgo').onclick()");g.wait_for_timeout(500);g.evaluate("()=>{var b=[...document.querySelectorAll('button')].filter(e=>e.offsetParent&&/^팔기/.test(e.innerText.trim()));b.length&&b[b.length-1].click()}");g.wait_for_timeout(700);P('판 뒤',ev(g,W),b,'→',ev(g,"ST().pt"))
    except Exception as e: P('판매 창',str(e)[:200])
    b=ev(g,CNT);ev(g,"(function(){SEL={id:'%s'};CH.addItem('%s',2);equip('%s')})()"%(sl,sl,sl));g.wait_for_timeout(500);P('장비 2개 넣고 입음',b,'→',ev(g,CNT),ev(g,"EQ().wp"));rel(g);P('다시 켬',ev(g,W))
    g.b.close()
