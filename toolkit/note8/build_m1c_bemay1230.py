src=open('/home/claude/work/note8/build_m1c_mv1228.py').read(); exec(src[:src.index("p=frm((")].replace("open('/home/claude/work/note8/m1c_1228.html'","#"))
# 2026-12-30 중1C 판서 <beⓥ + able + to + ⓥ> ② be able to  ③ May (판서에 있는 것만)
B_=lambda t: f'<span style="display:inline-flex;align-items:center;white-space:nowrap">{t}{V_}</span>'
be=B_('be'); Be=B_('Be'); W=RD('(원형)')
T=f'<span style="display:inline-flex;align-items:center;gap:6px;zoom:.86;white-space:nowrap">be{V_} + able + to + {V_}</span>'
head=head.replace('</head>','<style>.agr{position:relative;display:inline}.agr svg{position:absolute;overflow:visible;left:0;top:0;pointer-events:none}.wvr{text-decoration:underline wavy #C0392B 2.2px !important;text-underline-offset:6px !important}</style></head>',1)
AG='''<script>(function(){const o=window.drawArr;window.drawArr=function(){o&&o();document.querySelectorAll(".agr svg").forEach(e=>e.remove());document.querySelectorAll(".agr").forEach(a=>{a.style.display="inline-block";const R=a.getBoundingClientRect(),t=[...a.querySelectorAll(".tag")].map(e=>e.getBoundingClientRect());const p=t[0],q=t[t.length-1],y=Math.max(p.bottom,q.bottom)-R.top+3,x1=p.left+p.width/2-R.left,x2=q.left+q.width/2-R.left;a.insertAdjacentHTML("beforeend",`<svg width="${R.width}" height="${R.height+30}"><path d="M${x1} ${y} C${x1+(x2-x1)*.2} ${y+19} ${x2-(x2-x1)*.2} ${y+19} ${x2} ${y}" fill="none" stroke="#C0392B" stroke-width="2.3" stroke-linecap="round"/></svg>`)})}})();</script>'''
wr=lambda h: h.replace('class="msubj"','class="msubj wvr"').replace('class="mverb"','class="mverb wvr"')
def agr(a,b): return f'<span class="agr">{wr(a)} {wr(b)}</span>'
VB=lambda w: V(w,'V(원형)')
bV=lambda w: V(w,'be V')
def pr(lab,rows): return f'<div class="eg" style="margin-bottom:30px !important">{"".join(rows)}<span class="gl" style="width:auto;border-radius:17px;padding:0 9px;right:-74px;color:#C0392B;white-space:nowrap">{lab}</span></div>'
yy=lambda en,nat: exn(en,nat,56,8)
# 1쪽
row=lambda a,b: f'<div style="display:flex;align-items:center;font-size:22px;font-weight:600;white-space:nowrap;margin:12px 0"><div style="width:275px;flex:none"><span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap;flex:none">{a}</span></div><div style="width:40px;flex:none">⇒</div><div>{b}</div></div>'
p=f'<div style="display:flex;align-items:center;margin:14px 0 22px 14px"><div style="border:2px solid var(--ink);border-right:0;border-radius:3px;width:9px;align-self:stretch"></div><div style="padding:0 14px">{row("Can","informal")}{row(f"be{V_} + able + to + {V_}","formal")}</div><div style="border:2px solid var(--ink);border-left:0;border-radius:3px;width:9px;align-self:stretch"></div><div style="font-size:21px;font-weight:700;margin-left:10px;white-space:nowrap">의미상 차이는 X</div></div>'
it2=item('2',f'<span style="display:inline-flex;align-items:center;gap:6px;white-space:nowrap">be{V_} + able + to + {V_}</span>',f'<span style="font-size:23px;color:#C0392B">‘능력’</span>')
p+=DIV+it2
AM=lambda *w: RD('<br>'.join(w))
Z=lambda c: [(x,y) for x,y in c]
sq=[(P,''),('able',''),(P,''),('to',''),(P,''),(V_,W)]
p+=f'<div style="margin-left:20px">{tree([frow("평서",[(S_,""),(P,""),(be,AM("am","are","is"))]+sq,62,9),frow("의문",[(be,AM("am","are","is")),(P,""),(S_,"")]+sq+[(P,""),("?","")],62,9),frow("부정",[(S_,""),(P,""),(f"<span style='display:inline-flex;align-items:center;gap:9px'>{be}+<span>not</span></span>",AM("am not","aren&#39;t","isn&#39;t"))]+sq,62,9)])}</div>'
# 2·3쪽
q=it2+pr('평서',[yy(f'{agr(S("I")+'&nbsp;',bV("am"))} able to {VB("drive")} {O("my bus")}.','나는 나의 버스를 운전할 수 있다.'),yy(f'{agr(S("We"),bV("are"))} able to {VB("throw")} {O("a basketball")}.','우리는 농구공을 던질 수 있다.')])
q+=pr('의문',[yy(f'{agr(bV("Are"),S("you"))} able to {VB("make")} {O("a table")}?','너는 탁자를 만들 수 있니?'),yy(f'{agr(bV("Is"),S("Syd"))} able to {VB("find")} {O("treasures")}?','Syd는 보물을 찾을 수 있니?')])
r=it2+pr('부정',[yy(f'{agr(S("She"),bV("isn&#39;t"))} able to&nbsp; {VB("use")}&nbsp; {O("this tool")}.','그녀는 이 도구를 사용할 수 없다.'),yy(f'{agr(S("The people"),bV("aren&#39;t"))} able to {VB("break")} {O("stones")}.','그 사람들은 돌을 깰 수 없다.')])
# 4쪽 May
s=item('3','May')
s+=branch('허가',[frow('평서',[('You',''),(P,''),('may',''),(P,''),(V_,W)]),frow('의문',[('May',''),(P,''),('I',''),(P,''),(V_,W),(P,''),('?','')]),frow('부정',[('You',''),(P,''),('may',''),(P,''),('not',''),(P,''),(V_,W)])],30,120)
s+=branch('추측',[frow('평서',[(S_,''),(P,''),('may',''),(P,''),(V_,W)]),frow('부정',[(S_,''),(P,''),('may',''),(P,''),('not',''),(P,''),(V_,W)])],30,120).replace('추측 &nbsp;⇒','<span style="display:inline-block;text-align:center;vertical-align:middle;line-height:1.35">추측<br><span style="font-size:.86em">‘~아마’</span></span> &nbsp;⇒')
# 5·6쪽
SB=lambda w: RBX(S(w)); M=lambda w: tg(w,'m.v')
t=item('3','May')+g('허가',[yy(f'{SB("You")} {M("may")} {VB("study")} {O("math")} here.','너는 여기에서 수학을 공부해도 된다.'),yy(f'{M("May")} {SB("I")} {VB("speak")} {O("English")}?','제가 영어를 말해도 되나요?'),yy(f'{SB("You")} {M("may")} not {VB("clean")} {O("the robots")}.','너는 그 로봇들을 청소하면 안 된다.')])
u=g('추측',[yy(f'{SB("Syd")} {M("may")}&nbsp; {VB("be")}&nbsp; {tg("kind","C(a)")}.','Syd는 아마 친절할 것이다.'),yy(f'{SB("The girl")} {M("may")} not {VB("work")} hard.','그 소녀는 아마 열심히 일하지 않을 것이다.')])
open('/home/claude/work/note8/m1c_1230.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r,s,t+u))+ARRJS+AG+js)
