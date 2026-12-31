import sys;src=open('/home/claude/o1231/t1.py').read().split('with sync_playwright')[0];exec(src)
sys.path.insert(0,'/home/claude/eoeun-tools/rank');import qrtool,json
f=sys.argv[3]
LEN="""async(b)=>{const j=__rkBkPack(),K=__rkBk2,h=K.hsh(j+K.SALT);const l=async x=>__rkBkB45(await __rkBkZip(K.body(j,h,x))).length;return {full:await l(null),delta:b?await l(b):null,j:j,h:h}}"""
ADD="""(function(R){var W=onSt(),A=onParse(W.w),H={},n=0;A.concat.apply(A,W.s.map(x=>onParse(x[1]))).forEach(r=>H[r]=1);while(n<R){var S=SETS[Math.floor(Math.random()*SETS.length)],c=0,g=0;while(c<5&&n<R&&g++<50){var i=Math.floor(Math.random()*S.items.length),r=onRef(S.items[i],S);if(r&&!H[r]){H[r]=1;A.push(r);c++;n++}}}W.w=onSer(A);onGrow(W);__CHX.sv();return [W.s.length,onParse(W.w).length]})(%d)"""
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/o1231/T/'+c);load(g)
  o=json.load(open(f));code=qrtool.to_ee1(o);print(f.split('/')[-1],'복구',str(g.evaluate("(c)=>window.__chBk.parse(c).then(o=>window.__chBk.apply(o))",code))[:60]);load(g,6000)
  r=g.evaluate(LEN,None);print('지금: 전체',r['full']);prev=r;r2=g.evaluate(LEN,{'j':prev['j'],'h':prev['h']});print('   달라진 것 없음',r2['delta'])
  for wk in range(1,7):
    w=E2(g,ADD%100)
    if wk>3: E2(g,"(function(){var W=onSt();W.s.forEach(x=>{for(var i=0;i<60;i++)x[2]=onMark(x[2],Math.floor(Math.random()*100),100)});__CHX.sv()})()")
    r=g.evaluate(LEN,{'j':prev['j'],'h':prev['h']});print(f'{wk}주 뒤 (한 주 100개씩) 섹터·대기',w,'전체',r['full'],'달라진 것만',r['delta']);prev=r
  # 되살리기 왕복
  a=W(g);b=json.loads(r['j']);code=qrtool.to_ee1(b);g.evaluate("()=>localStorage.clear()");load(g,3000);g.evaluate("(c)=>window.__chBk.parse(c).then(o=>window.__chBk.apply(o))",code);load(g,6000);print('새 폰에 되살림 같은지',W(g)==a,'단추',g.evaluate("()=>!!document.getElementById('qm5')"),g.er);g.b.close()
