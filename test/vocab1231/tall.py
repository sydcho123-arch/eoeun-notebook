src=open('/home/claude/vo/tv.py').read().split('\nwith sync_playwright')[0];exec(src)
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/vo/VT/h2a');g.goto(g.U);g.wait_for_timeout(14000)
  for _ in range(5):
    try:OFF(g);break
    except Exception:g.wait_for_timeout(5000)
  g.evaluate(SEED.replace('정시윤','시험이'));g.goto(g.U);g.wait_for_timeout(14000);OFF(g)
  g.evaluate("()=>{document.getElementById('tab-v').click()}");g.wait_for_timeout(1500)
  print(g.evaluate("()=>document.getElementById('vobox').innerText").replace('\n',' | ')[:900])
  g.evaluate("()=>{[...document.querySelectorAll('#vobox .chip')][1].click()}");print(g.evaluate("()=>document.getElementById('vobox').innerText").replace('\n',' | ')[:900])
  r=E2(g,"""(function(){var out=[];VO_L.forEach(function(L){var S=voSet(L),B=voBank(S.id),bad=[],ov=0,cnt={},qs={};openQz(S);B.forEach(function(it,i){cnt[it.x]=(cnt[it.x]||0)+1;qs[it.q+(it.o||[]).slice().sort().join()]=1;
   cur.items=[it];items=[0];idx=0;score=0;wrong=[];show();var b=document.getElementById('qzbody');if(b.scrollWidth>b.clientWidth+1)ov++;if(/undefined|\\{\\{|null/.test(b.innerText))bad.push([i,'글자']);
   if(it.w){it.ans.forEach(function(a){if(!voOk(it,a))bad.push([i,a])});if(voOk(it,'zzz'))bad.push([i,'zzz'])}else{if(it.o.length!==5||new Set(it.o).size!==5)bad.push([i,'보기']);var t=(it.x==='X'?it.o[it.a].replace(' : ',''):it.o[it.a]).replace(/[‘’]/g,''),k=[].slice.call(b.querySelectorAll('.qo button')).filter(function(x){return x.textContent===t});if(k.length!==1)bad.push([i,t,k.length]);else{k[0].click();if(!/정답입니다/.test(b.querySelector('.qr').innerText))bad.push([i,'채점'])}}tmStop()});
   closeRaw();out.push([L.g+'-'+L.l,B.length,Object.keys(qs).length,cnt,'가로 넘침 '+ov,bad.slice(0,5)])});return out})()""")
  for x in r:print(x)
  print('오류',g.er[:3]);g.b.close()
