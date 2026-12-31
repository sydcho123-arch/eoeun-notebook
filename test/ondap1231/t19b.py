src=open('/home/claude/o1231/t1.py').read().split('with sync_playwright')[0];exec(src)
SET="()=>{const s=__CHX.st();s.lv.lv=%d;s.lv.g=%d;s.lv.un=%s;s.lv.keys={10:1};s.lv.b10={app:0,nb:0,sv:0};s.lv.tot={app:90000,nb:90000,sv:300};s.lv.capN=0;s.lv.capT=0;delete s.lv.capW;delete s.lv.capW19;__CHX.sv()}"
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/o1231/T/'+c);load(g);g.evaluate(SEED.replace('정시윤','시험이'));load(g,5000)
  st=lambda:g.evaluate("()=>{const s=__CHX.st(),a=__ev('hasArch()')?__ev('ARC()'):null;return [s.lv.lv,s.lv.g,s.pt,!!(s.lv.un||{})[20],a&&a.lv,a&&a.g]}")
  ids=E2(g,"SETS.filter(S=>S.items.length>=20).map(S=>S.id)");k=[0]
  def quiz(n):
    for _ in range(n):
      E2(g,"openQz(SETS.filter(S=>S.id==='%s')[0])"%ids[k[0]%len(ids)]);k[0]+=1;play(g,20);E2(g,"closeRaw()")
  R=[]
  for arch in (0,1):
    if arch: ev(g,"(function(){archJoin('아저씨');X.sv()})()")
    k[0]=0 if not arch else 6
    g.evaluate(SET%(19,90,'{10:1}'));a=st();quiz(1);b=st();quiz(4);d=st();ok=b[0]==19 and d[0]==19 and d[1]==100 and d[2]>b[2]>=a[2] and not d[3] and (not arch or (d[4]==19 and d[5]==100))
    print(c,'게일 있음' if arch else '게일 없음',a,'→',b,'→',d,'OK' if ok else '!!!!')
  g.evaluate(SET%(19,140,'{10:1}'));print('  전에 140 쌓은 학생 →',st()[:3],end=' ');load(g,4500);print('켠 뒤',st()[:3])
  g.evaluate("()=>{try{__chLv.open(20)}catch(e){}}");print('  떠나기',st()[:4],'· 조건 첫 줄',g.evaluate("()=>__chLv.conds(20)[0].s"))
  g.evaluate(SET%(18,96,'{10:1}'));g.evaluate("()=>__chLv.add(300,'시험')");print('  18에서 한꺼번에',st()[:2])
  g.evaluate(SET%(9,96,'{}'));g.evaluate("()=>__chLv.add(300,'시험')");print('  레벨 9는 그대로 150까지',st()[:2])
  g.evaluate(SET%(19,100,'{10:1}'));load(g,4500);OFF(g);g.evaluate("()=>document.querySelector('.chlvb').click()");g.wait_for_timeout(900);g.screenshot(path=c+'_lv.png');print('  창 글',g.evaluate("()=>{const e=document.querySelector('.chnote2.warn');return e&&e.innerText}"),g.er[:2]);
  if c=='e6a':
    g.evaluate("()=>{[...document.querySelectorAll('.chpx')].forEach(b=>b.click())}");g.evaluate("()=>{const t=document.getElementById('tst');t&&t.remove();__chLv.add(8,'시험')}");g.wait_for_timeout(1300);g.screenshot(path='lv19win.png')
  g.b.close()
