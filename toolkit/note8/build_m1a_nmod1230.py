s0=open('/home/claude/work/note8/build_m1a_vinga1228.py').read(); exec(s0[:s0.index('# ①')])
# 2026-12-30 중1A 판서 <ⓝ을 수식할 때> (판서에 있는 것만 · Making the troubles → Making trouble)
T=f'{n_}을 수식할 때'
STAR='<span style="position:absolute;left:50%;transform:translateX(-50%);top:-30px;color:#C0392B;font-size:20px">★</span>'
k=lambda w,c='':f'<span class="{c}" style="position:relative;display:inline-flex;align-items:center">{w}</span>'
def FX(h,links,pb): return f'<div class="lx" data-l="{links}" style="position:relative;border-left:3px solid var(--ink-soft);margin:22px 0 0 38px;padding:4px 0 {pb}px 18px;font-size:25px;font-weight:500;white-space:nowrap;display:flex;align-items:flex-start;gap:10px">{h}</div>'
pl='<span style="line-height:46px">+</span>'; tx=lambda w:f'<span style="line-height:46px">{w}</span>'
def dn(up,low,c=''): return f'<span style="display:inline-flex;flex-direction:column;align-items:center"><span style="display:inline-flex;align-items:center;height:46px;position:relative">{up}</span><span class="{c}" style="display:inline-flex;align-items:center;margin-top:4px;white-space:nowrap">{low}</span></span>'
vs=lambda c,s:f'<span class="{c}" style="display:inline-flex;align-items:center;height:46px">{V_}{RD(s)}</span>'
nn=lambda c,st='':f'<span class="{c}" style="display:inline-flex;align-items:center;height:46px;position:relative">{n_}{st}</span>'
def NT(rows): return f'<div style="border-left:3px solid var(--ink-soft);margin:16px 0 16px 38px;padding:2px 0 2px 18px;font-size:23px;font-weight:500;white-space:nowrap;line-height:2.05">{"".join(rows)}</div>'
ln=lambda h:f'<div style="display:flex;align-items:center;gap:6px">{h}</div>'
def X(en,nat,pad): return f'<div style="margin-bottom:-4px">{exn(en,nat,pad,10)}</div>'
def END(c,w): return f'<div style="margin:14px 0 0 46px;font-size:25px;display:flex;align-items:center;color:#C0392B;font-weight:700">⇒&nbsp;{RCc("v")}-ing (&nbsp;{RCc(c)}&nbsp;) – {w}</div>'
ing=lambda w,t:tg(ms(wavy(w)),t)
def nv(n,v,lab=''): return ae(tg(ms(n),'n'),'',V(v,'be V'),lab)
P=54
p=item('1','')+FX(tx('A / the')+pl+dn(VG,f'( {a_} )','la')+pl+nn('ln',STAR)+pl+vs('lv',' (s)'),'la,ln,수식,;ln,lv,,1',54)
p=p.replace(item('1',''),f'<div style="margin-top:8px">{item("1","A / the + "+VG+" + "+n_+" + "+V_)}</div>') if 0 else p
p+=NT([ln(f'* 수일치는 {n_}가 함.'),ln(f'&nbsp;&nbsp;{n_}{RD("s")} &nbsp;→&nbsp; {V_} &nbsp;&nbsp;&nbsp;/&nbsp;&nbsp;&nbsp; {n_} &nbsp;→&nbsp; {V_}{RD("s")}')])
p+=X(f'{ms("The")} {ing("cooking","a")} {nv("boy","is")} smart.','요리하고 있는 그 소년은 똑똑하다.',P)
p+=X(f'{ms("A")} {ing("flying","a")} {nv("bird","is")} cute.','날고 있는 새는 귀엽다.',P)
p+=X(f'{ms("The")} {ing("crying","a")} {nv("babies","are")} pretty.','울고 있는 그 아기들은 예쁘다.',P)+END('a','현재분사.')
q=item('2','')+FX(dn(f'{VG}{STAR.replace("50%;t","22%;t")}',f'{C("S")}&nbsp;( {n_} )','la')+pl+tx('a / the')+pl+nn('lz')+pl+vs('lv',' s'),'la,lv,,1',72)
q+=NT([ln(f'* 수일치는 {V_}-ing ({n_}) 는 셀 수 없는 &nbsp;→&nbsp; {V_}{RD("s")}')])
gv=lambda a,mid,v='is':f'{ae(tg(ms(wavy(a)),"n"),ms(mid)+" " if mid else "",V(v,"be V"))}'
q+=X(f'{gv("Meeting","Syd")} important.','Syd를 만나는 것은 중요하다.',P)
q+=X(f'{gv("Helping","the people")} nice.','그 사람들을 돕는 것은 좋다.',P)
q+=X(f'{gv("Making","trouble")} not good for you.','사고를 치는 것은 너에게 좋지 않다.',P)+END('n','동명사.')
r=item('3','')+FX(tx('A / the')+pl+dn(VG,f'( {n_} )','la')+pl+nn('ln')+pl+vs('lv',' (s)'),'ln,lv,수일치,1',34)
LS=['The running shoes','A walking stick','The sleeping bag','The living room','A swimming pool','The parking lot']
r+=f'<div style="display:flex;align-items:center;margin:16px 0 16px 40px;font-size:24px;font-weight:500;white-space:nowrap"><span style="font-weight:700;margin-right:16px">⇒ 명칭</span><div style="border-left:3px solid var(--ink-soft);padding:2px 0 2px 18px;line-height:1.75;display:grid;grid-template-columns:auto auto;column-gap:56px;grid-auto-flow:column;grid-template-rows:auto auto auto">{"".join(f"<div>{x}</div>" for x in LS)}</div></div>'
r+=X(f'{ms("The")} {ing("running","n")} {nv("shoes","are","수일치")} dirty.','그 운동화는 더럽다.',P+4)
r+=X(f'{ms("The")} {ing("sleeping","n")} {nv("bag","is","수일치")} expensive.','그 침낭은 비싸다.',P+4)
r+=X(f'{ms("The")} {ing("living","n")} {nv("room","is","수일치")} here.','그 거실은 여기에 있다.',P+4)+END('n','동명사.')
JL="""<script>function lxd(){document.querySelectorAll('.lxs').forEach(e=>e.remove());
document.querySelectorAll('.lx').forEach(w=>{const R=w.getBoundingClientRect(),z=R.width/w.offsetWidth||1,bx=c=>{const b=w.querySelector('.'+c).getBoundingClientRect();return {x:((b.left+b.right)/2-R.left)/z,b:(b.bottom-R.top)/z}};let s='';
w.dataset.l.split(';').forEach((l,i)=>{const [a,b,t,red]=l.split(','),A=bx(a),B=bx(b),c=red?'#C0392B':'#2B2622',x1=A.x+(i?10:4),x2=B.x-(red?8:4),y1=A.b+6,y2=B.b+8,m=Math.max(y1,y2)+30;
s+='<g stroke="'+c+'"><path d="M'+x1+' '+y1+' C'+(x1+8)+' '+m+' '+(x2-14)+' '+m+' '+x2+' '+y2+'"/><path d="M'+(x2-13)+' '+(y2+6)+' L'+x2+' '+y2+' L'+(x2+2)+' '+(y2+14)+'"/></g>';if(t)s+='<text x="'+((x1+x2)/2-14)+'" y="'+(m+16)+'" fill="'+c+'" font-size="20" font-weight="700" font-family="Gaegu">'+t+'</text>'});
w.insertAdjacentHTML('beforeend','<svg class="lxs" style="position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible" fill="none" stroke-width="2.6" stroke-linecap="round">'+s+'</svg>')})}
document.fonts.ready.then(lxd);addEventListener('load',lxd);setTimeout(lxd,300);setTimeout(lxd,900);</script>"""
open('/home/claude/work/note8/m1a_1230.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r))+ARRJS+js+JL)
