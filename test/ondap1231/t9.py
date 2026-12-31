import sys,time,datetime
src=open('/home/claude/o1231/t1.py').read().split('with sync_playwright')[0];exec(src)
D=sys.argv[3]
L9=[l for l in open('/home/claude/ny/ev_test_0101.py').read().split('\n') if l.startswith('OFF=')][0].replace('OFF=','OFS=');exec(L9)
ms=lambda s:int(datetime.datetime.fromisoformat(s+'+09:00').timestamp()*1000)
ST="()=>{const s=__CHX.st();return [s.pt,s.lv.lv,s.lv.g,s.ub||0,s.ap.n]}"
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/o1231/'+D+'/'+c)
  if len(sys.argv)>4: g.add_init_script(OFS%(ms('2027-01-01T10:00:00')-int(time.time()*1000)))
  load(g);g.evaluate(SEED.replace('정시윤','시험이'));load(g,6000);st=lambda:g.evaluate(ST);R=[]
  ids=E2(g,"[sorted()[0].id,sorted()[3].id]");tt=E2(g,"ztBuild().filter(t=>t.done&&t.items.length>=25).map(t=>t.id)");zg=[t for t in tt if t.startswith('zg-')];zb=[t for t in tt if t.startswith('zt-b')];fx=[t for t in tt if t not in zg+zb]
  R.append(('종합',tt))
  for i in ids:
    for n in (12,16,20,20): 
      E2(g,"openQz(SETS.filter(S=>S.id==='%s')[0])"%i);play(g,n);E2(g,"closeRaw()");R.append((i,n,st()))
  for T in zb[-1:]+zg+fx:
    for n in (15,18,22,25,25,25,25,25):
      E2(g,"openQz(ztBuild().filter(t=>t.id==='%s')[0])"%T);play(g,n);E2(g,"closeRaw()");R.append((T,n,st()))
  for r in R:print(r)
  if D=='T':
    w=W(g);print('#모인',cnt(w),'다 찾음',E2(g,"onParse(onSt().w).every(r=>!!onItem(r))"))
    E2(g,"(function(){var W=onSt(),B=[],H={};SETS.forEach(S=>S.items.forEach(it=>{var r=onRef(it,S);if(r&&!H[r]){H[r]=1;B.push(r)}}));W.w=onSer(shuf(B).slice(0,240));onGrow(W);onSave();onBtn()})()")
    load(g,6000);TAB(g);g.evaluate("()=>document.getElementById('qm5').click()");g.evaluate("()=>document.getElementById('qtabbox').scrollIntoView()");g.wait_for_timeout(600);g.screenshot(path=c+'_list.png')
    g.evaluate("()=>document.querySelector('#qtabbox .qtrow').click()");g.wait_for_timeout(500);g.screenshot(path=c+'_q.png')
    play(g,3,stop=5);g.goto(g.U);g.wait_for_timeout(6000);print('#이어풀기',g.evaluate("()=>{const w=document.getElementById('qzResumeW');return w&&w.innerText.slice(0,60)}"));g.evaluate("()=>document.querySelector('#qzResumeW [data-k=y]').click()");g.wait_for_timeout(400);print('#',E2(g,"[cur.id,idx,score,wrong.length]"));E2(g,"closeRaw()")
    r=[]
    for n in (17,18,22,25,25,25,25,25): a=st();E2(g,"openQz(onSet(onSt().s[0]))");play(g,n);E2(g,"closeRaw()");g.wait_for_timeout(200);b=st();r.append((n,b[0]-a[0]))
    print('#오답노트',r)
  print('#오류',g.er[:3]);g.b.close()
