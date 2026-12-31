src=open('/home/claude/vo/tv.py').read().split('\nwith sync_playwright')[0];exec(src)
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/vo/VT/h2a');g.goto(g.U);g.wait_for_timeout(15000);OFF(g);g.evaluate(SEED.replace('정시윤','시험이'));g.goto(g.U);g.wait_for_timeout(15000);OFF(g)
  H="()=>{document.querySelectorAll('#chT,.chtoast,.cht,#chToast').forEach(e=>e.remove());[...document.body.children].forEach(e=>{if(getComputedStyle(e).position==='fixed'&&/기록 코드/.test(e.textContent)&&e.id!=='qz')e.style.display='none'})}"
  g.evaluate("()=>{document.getElementById('tab-v').click();document.querySelector('.tabs').scrollIntoView()}");g.wait_for_timeout(5000);g.evaluate(H);g.screenshot(path='z0.png')
  n=1
  for L,x,q,act in (('vo-2-4','X','budget',''),('vo-2-7','X','바르게','bad'),('vo-2-5','D','',''),('vo-2-2','S','apologize',''),('vo-2-8','T','butterfly',''),('vo-2-3','R','',''),('vo-2-6','W','gather','')):
    i=E2(g,"voBank('%s').findIndex(i=>i.x==='%s'&&(i.q+(i.o||[]).join(' ')+(i.w?i.ans[0]:i.o[i.a])).toLowerCase().indexOf('%s')>=0)"%(L,x,q))
    E2(g,"openQz(voSet(VO_L.filter(function(l){return 'vo-'+l.g+'-'+l.l==='%s'})[0]))"%L);E2(g,"(function(){cur.items[%d]=voBank('%s')[%d];idx=%d;show()})()"%(n,L,max(i,0),n));g.wait_for_timeout(400);g.evaluate(H)
    if act:E2(g,"(function(){var it=cur.items[%d],t=it.o[(it.a+1)%%5].replace(' : ','');[].slice.call(document.querySelectorAll('#qzbody .qo button')).filter(function(b){return b.textContent===t})[0].click()})()"%n);g.wait_for_timeout(300)
    g.screenshot(path=f'z{n}.png');E2(g,"closeRaw()");n+=1
  g.b.close()
from PIL import Image
b=Image.new('RGB',(1560,1560),'white')
for i in range(8):b.paste(Image.open(f'z{i}.png').crop((0,0,390,780)),(390*(i%4),780*(i//4)))
b.save('/home/claude/vo/단어 칸 화면.png')
