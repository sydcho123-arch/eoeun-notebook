src=open('/home/claude/vo/tv.py').read().split('\nwith sync_playwright')[0];exec(src)
with sync_playwright() as p:
  g=mk(p,port,'/home/claude/vo/VT/h2a');g.goto(g.U);g.wait_for_timeout(9000);OFF(g);g.evaluate(SEED.replace('정시윤','시험이'));g.goto(g.U);g.wait_for_timeout(9000);OFF(g)
  H="()=>{document.querySelectorAll('#chT,.chtoast,.cht,#chToast').forEach(e=>e.remove());[...document.body.children].forEach(e=>{if(getComputedStyle(e).position==='fixed'&&/기록 코드/.test(e.textContent)&&e.id!=='qz')e.style.display='none'})}"
  g.evaluate("()=>{document.getElementById('tab-v').click();document.querySelector('.tabs').scrollIntoView()}");g.wait_for_timeout(5000);g.evaluate(H);g.screenshot(path='z0.png')
  B=E2(g,"voBank('vo-1-4').length");print(B)
  n=1
  for x,q in (('S','explain'),('A','narrow'),('R',''),('D','cliff'),('T','lastly'),('B','brought'),('W','purchase')):
    i=E2(g,"voBank('vo-1-4').findIndex(i=>i.x==='%s'&&(i.q+(i.o||[]).join(' ')+(i.w?i.ans[0]:i.o[i.a])).toLowerCase().indexOf('%s')>=0)"%(x,q))
    E2(g,"openQz(voSet(VO_L[0]))");E2(g,"(function(){cur.items[%d]=voBank('vo-1-4')[%d];idx=%d;show()})()"%(n,max(i,0),n));g.wait_for_timeout(400);g.evaluate(H);g.screenshot(path=f'z{n}.png');E2(g,"closeRaw()");n+=1
  g.b.close()
from PIL import Image
b=Image.new('RGB',(1560,1400),'white')
for i in range(8):b.paste(Image.open(f'z{i}.png').crop((0,0,390,700)),(390*(i%4),700*(i//4)))
b.save('/home/claude/vo/단어 칸 화면.png')
