src=open('/home/claude/o1231/t1.py').read().split('with sync_playwright')[0];exec(src)
def vplay(g,n,stop=None,shot=None):
  N=E2(g,"items.length")
  for i in range(N):
    if stop is not None and i==stop:return
    it=E2(g,"cur.items[items[idx]]");good=i<n
    if shot and it['x'] in shot: g.wait_for_timeout(250);g.screenshot(path=f'sh_{it["x"]}.png');shot=shot.replace(it['x'],'')
    if it.get('w'):
      g.fill('#qzbody .qwta',(' '+it['ans'][-1].upper()+'. ') if good else 'zzz');g.evaluate("()=>document.querySelector('#qzbody .qsub').click()");g.wait_for_timeout(210)
    else:
      k=E2(g,"[...document.querySelectorAll('#qzbody .qo button')].map(b=>b.textContent)");strip=lambda t:t.replace('‘','').replace('’','').replace(' : ','')
      t=strip(it['o'][it['a']] if good else it['o'][(it['a']+1)%5]);g.evaluate("k=>document.querySelectorAll('#qzbody .qo button')[k].click()",k.index(t))
    tx=g.evaluate("()=>document.querySelector('#qzbody .qr').innerText");assert ('정답입니다!' in tx)==good,(it,tx)
    if shot=='' and i>=17 and not good: pass
    g.evaluate("()=>document.querySelector('#qzbody .qn').click()");g.wait_for_timeout(25)
VW=lambda g:g.evaluate("()=>JSON.parse(JSON.stringify(__CHX.st().vn||{}))")
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/vo/VT/'+c);load(g);g.evaluate(SEED.replace('정시윤','시험이'));load(g,5500)
  st=lambda:g.evaluate("()=>{const s=__CHX.st();return [s.pt,s.lv.lv,s.lv.g,s.ub||0,s.ap.n]}");C=lambda:E2(g,"closeRaw()")
  g.evaluate("()=>{document.getElementById('tab-v').click();document.querySelector('.tabs').scrollIntoView()}");g.wait_for_timeout(700);OFF(g);g.screenshot(path=f'v_tab_{c}.png');print(c,g.evaluate("()=>document.getElementById('vobox').innerText").replace('\n',' | '))
  op=lambda:E2(g,"openQz(voSet(VO_L[0]))")
  ORD=set();dup=0;cnt={}
  for k in range(60):
    x=E2(g,"voDraw(voSet(VO_L[0])).items.map(i=>[i.x,i.__r])");assert len(x)==20 and len(set(a[1] for a in x))==20;assert all(a[0] in 'PG' for a in x[:3]) and all(a[0]=='W' for a in x[18:]) and not any(a[0] in 'PGW' for a in x[3:18]),x
    for a in x:cnt[a[1]]=cnt.get(a[1],0)+1
  print('뽑기 60번 — 나온 문제',len(cnt),'/ 300 · 가장 많이',max(cnt.values()))
  R=[('처음',st())]
  for n in (9,16,18,20,20,20,20,20):
    op();vplay(g,n,shot='PGSARDEXTBW' if n==9 else None)
    if n==9:g.screenshot(path=f'v_res_{c}.png')
    C();R.append((n,st(),len([1 for q in (VW(g).get('w') or '').split(';') if q]) and E2(g,"vnParse(vnSt().w).length")))
  for r in R:print('  ',r)
  print('문법 오답노트로 안 섞임',W(g).get('w'))
  # 일반 문제는 단어 오답노트로 안 섞임
  a=E2(g,"vnParse(vnSt().w).length");i=E2(g,"SETS.filter(S=>S.items.length>=20)[0].id");E2(g,"openQz(SETS.filter(S=>S.id==='%s')[0])"%i);play(g,12);C();print('문법 문제 8개 틀림 → 단어',a,'→',E2(g,"vnParse(vnSt().w).length"),'문법',cnt and __import__('builtins').sum(len(q.split(':')[1].split('.')) for q in W(g)['w'].split(';')))
  # 199 → 200
  E2(g,"(function(){var W=vnSt(),A=[];for(var i=0;i<199;i++)A.push('vo-1-4:'+i);W.w=vnSer(A);vnSave()})()")
  for _ in range(12):
    op();vplay(g,15);C()
    if VW(g)['k']:break
  w=VW(g);print('200개 → 섹터',[(x[0],E2(g,"vnParse(vnSt().s[%d][1]).length"%j)) for j,x in enumerate(w['s'])],'남음',E2(g,"vnParse(vnSt().w).length"))
  load(g,5500);OFF(g);g.evaluate("()=>{document.getElementById('tab-v').click();[...document.querySelectorAll('#vobox .chip')].pop().click();document.querySelector('.tabs').scrollIntoView()}");g.wait_for_timeout(600);g.screenshot(path=f'v_on_{c}.png');print(g.evaluate("()=>document.getElementById('vobox').innerText").replace('\n',' | ')[:300])
  r=E2(g,"""(function(){var S=vnSet(vnSt().s[0]),L=vnParse(vnSt().s[0][1]),IN={},bad=0,mn=99,wd=0,w=0;L.forEach(r=>IN[r]=1);for(var k=0;k<60;k++){var D=vnDraw(S),q={};if(D.items.length!==25)bad++;var o=0,B={};D.items.forEach(it=>{if(IN[it.__r]){o++;B[vnWord(it)]=1}if(q[it.__r])bad++;q[it.__r]=1;if(it.w)w++});D.items.forEach(it=>{if(!IN[it.__r]&&B[vnWord(it)])wd++});mn=Math.min(mn,o)}return{bad:bad,틀렸던최소:mn,같은단어다른문제평균:wd/60,주관식평균:w/60}})()""");print('섹터 뽑기 60번',r)
  sec=lambda:E2(g,"openQz(vnSet(vnSt().s.filter(x=>x[0]===1)[0]))");R=[st()]
  for n in (17,18,22,25,25,25,25):sec();vplay(g,n);C();R.append((n,st()))
  sec();vplay(g,25);g.wait_for_timeout(400);print('  마지막 화면',g.evaluate("()=>document.getElementById('qzbody').innerText")[:150].replace('\n',' | '));C();R.append((25,st()))
  for r in R:print('  섹터',r)
  print('  남은 섹터',[x[0] for x in VW(g)['s']],'끝낸',VW(g)['c'])
  # 앱 꺼짐 → 이어 풀기
  op();vplay(g,3,stop=5);g.goto(g.U);g.wait_for_timeout(6000);print('이어풀기',g.evaluate("()=>{const w=document.getElementById('qzResumeW');return w&&w.innerText.slice(0,70)}"));g.evaluate("()=>document.querySelector('#qzResumeW [data-k=y]').click()");g.wait_for_timeout(500);print(E2(g,"[cur.id,cur.vo,idx,score]"));vplay2=E2(g,"cur.items[items[idx]].x");C()
  # 시간 초과
  op();E2(g,"(function(){for(var i=0;i<18;i++)idx=i;idx=18;show()})()");g.wait_for_timeout(300);g.screenshot(path='sh_W2.png');C()
  print('오류',g.er[:3]);g.b.close()
