import sys;src=open('/home/claude/o1231/t1.py').read().split('with sync_playwright')[0];exec(src)
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/o1231/T/'+c);load(g);g.evaluate(SEED.replace('정시윤','시험이'));load(g,6000)
  print('보기 5개+번호',E2(g,"SETS.reduce((a,S)=>a+S.items.filter(i=>i.n&&i.o&&i.o.length>4).length,0)"),'번호문제',E2(g,"SETS.reduce((a,S)=>a+S.items.filter(i=>i.n).length,0)"),'해당',E2(g,"SETS.map(S=>[S.id,S.items.filter(i=>i.n&&i.o&&i.o.length>4).length]).filter(x=>x[1])"))
  print('전체 문제',E2(g,"SETS.reduce((a,S)=>a+S.items.length,0)"),'번호표 못 붙는 것(복수정답 빼고)',E2(g,"(function(){var n=0;SETS.forEach(S=>S.items.forEach(it=>{if(!it.m&&!onItem(onRef(it,S)||'x:0'))n++}));ztBuild().forEach(T=>T.items.forEach(it=>{var r=onRef(it,T),j=r&&onItem(r);if(!j||onKey(j)!==onKey(it))n++}));return n})()"),'종합 문제',E2(g,"ztBuild().map(T=>[T.id,T.items.length])"))
  E2(g,"(function(){var W=onSt(),A=[],H={};SETS.forEach(S=>S.items.forEach((it,i)=>{var r=onRef(it,S);if(A.length<199&&r&&!H[r]&&i%9==1&&S.id!==sorted()[2].id){H[r]=1;A.push(r)}}));W.w=onSer(A);__CHX.sv()})()")
  E2(g,"openQz(sorted()[2])");play(g,19)
  for k in range(8):
    g.wait_for_timeout(700);t=g.evaluate("()=>[...document.querySelectorAll('body *')].filter(e=>/오답노트가 열/.test(e.textContent)&&e.children.length<2&&e.tagName!='SCRIPT').map(e=>[e.className,e.id,getComputedStyle(e).opacity])")
    if t: print(k,t);g.screenshot(path='toast.png');break
  # 앱 꺼짐: 마지막 문제 답 고른 뒤 꺼짐 → 이어 풀기로 다시 기록 안 됨
  E2(g,"closeRaw()");E2(g,"openQz(sorted()[3])");play(g,20,stop=19)
  it=E2(g,"cur.items[items[idx]]");id=E2(g,"cur.id")
  E2(g,"(function(){score++;beep(true)})()");print('기록',E2(g,"hrec('%s').c"%id),'이어풀기 남음',E2(g,"localStorage.getItem(QSK)"))
  # 중간에 꺼졌다 이어 풀기 (오답노트 판)
  E2(g,"closeRaw()");E2(g,"openQz(onSet(onSt().s[0]))");play(g,3,stop=5);g.goto(g.U);g.wait_for_timeout(6000);print('이어풀기 창',g.evaluate("()=>{const w=document.getElementById('qzResumeW');return w&&w.innerText.slice(0,80)}"))
  g.evaluate("()=>document.querySelector('#qzResumeW [data-k=y]').click()");g.wait_for_timeout(400);print(E2(g,"[cur.id,cur.on,idx,score,wrong.length]"))
  n=E2(g,"items.length")
  print(g.er);g.b.close()
