src=open('/home/claude/work/note8/build_m1c_mv1228.py').read(); exec(src[:src.index("p=frm((")].replace("open('/home/claude/work/note8/m1c_1228.html'","#"))
# 2026-12-31 중1B 판서 <Do / Does / Did> (판서에 있는 것만)
T='Do / Does / Did'
IK='var(--ink-soft)'; W=RD('(원형)')
D3=lambda w='do / does / did': f'<span style="white-space:nowrap">{w}</span>'
wvr=lambda t: f'<span style="text-decoration:underline wavy #C0392B 2.2px;text-underline-offset:7px;white-space:nowrap">{t}</span>'
low=lambda t,l,st='': f'<span style="display:inline-flex;flex-direction:column;align-items:center;align-self:flex-start;line-height:1.35"><span style="display:inline-flex;align-items:center;min-height:42px">{t}</span><span style="font-size:.78em;font-weight:700;color:#C0392B;white-space:nowrap;{st}">{l}</span></span>'
c=lambda t: f'<span style="display:inline-flex;align-items:center;min-height:42px;white-space:nowrap">{t}</span>'
line=lambda lab,cells,mt=0,extra='': f'<div style="display:flex;align-items:flex-start;gap:9px;font-size:23px;font-weight:600;white-space:nowrap;margin-top:{mt}px;{extra}">{c(lab)}{c("⇒")}{"".join(cells)}</div>'
br=lambda rows,ml=14: f'<div style="border-left:3px solid {IK};padding:8px 0 8px 18px;margin:16px 0 0 {ml}px">{"".join(rows)}</div>'
hd=lambda t,k: f'<div style="display:flex;align-items:center;gap:18px;font-size:27px;font-weight:700;margin:22px 0 0 6px;white-space:nowrap">{t}<span style="font-size:23px">{k}</span></div>'
mvv=f'<span style="display:inline-flex;align-items:center;gap:8px">{MV("1em")} + {V_}</span>'
nn=C("n")
h1=hd(mvv,'뜻이 X')
emp=f'<span class="ar" data-d="f" style="display:inline-flex;align-items:center;gap:9px;min-height:42px"><span class="pt">{wvr("do / does / did")}</span>{c("+")}<span class="nw">{V_}<span class="lab" style="font-size:20px !important;font-family:inherit;font-weight:700;white-space:nowrap">강조</span></span></span>'
p=h1+br([line('평서',[c(S_),c('+'),emp,c(f'<span style="font-size:.88em;margin-left:6px">( do 사용 X )</span>')]),
 line('의문',[c('Do / Does / Did'),c('+'),c(S_),c('+'),low(V_,'(원형)'),c('+'),c('?')],82),
 line('부정',[c(S_),c('+'),low('do / does / did + not',"don&#39;t<br>doesn&#39;t<br>didn&#39;t",'color:var(--ink);font-size:.92em;text-align:left;border-left:2.5px solid '+IK+';padding-left:9px;margin-top:4px'),c('+'),low(V_,'(원형)')],26)])
h2=hd(f'<span style="display:inline-flex;align-items:center;gap:4px">일반{V_}</span>',f'‘ {wvr(f"<span style=display:inline-flex;align-items:center>{nn}</span>를 하다")} ’ &nbsp;<span style="font-size:.88em">( 동작을 하다 )</span>')
q=h2+br([line('평서',[c(S_),c('+'),c('do / does / did'),c('+'),c(nn)]),
 line('의문',[c('Do / Does / Did'),c('+'),c(S_),c('+'),low('do','(원형)'),c('+'),c(nn),c('+'),c('?')],26),
 line('부정',[c(S_),c('+'),c('do / does / did + not'),c('+'),low('do','(원형)'),c('+'),c(nn)],22)])
q+=f'<div style="margin:40px 0 0 8px;font-size:24px;font-weight:600;display:flex;align-items:flex-start;gap:12px">{c(f"<span style=color:#C0392B>{RCc(chr(110))}</span>")}{c("⇒")}<div style="line-height:1.75;padding-top:1px">homework, &nbsp;job, &nbsp;dish,<br>소유격 + best, &nbsp;a play, &nbsp;duty …</div></div>'
yy=lambda en,nat: exn(en,nat,52,4)
pair=lambda *r: f'<div style="border-left:3px solid {IK};padding:4px 0 0 10px;margin:0 0 16px">{"".join(r)}</div>'
G=lambda lab,rows: f'<div class="eg" style="margin-top:14px">{"".join(rows)}<span class="gl" style="width:auto;border-radius:19px;padding:3px 11px;height:auto;right:-74px;color:#C0392B;white-space:nowrap;display:inline-flex;align-items:center">{lab}</span></div>'
r=G('m.v',[pair(yy(f'{S("Syd")} {MB("does")} {V("study")} {O("English")} hard.','Syd는 영어를 정말 열심히 공부한다.'),yy(f'{S("I")}&nbsp; {MB("did")} {V("clean")} {O("my table")}.','나는 나의 탁자를 정말 청소했다.')),
 pair(yy(f'{MB("Did")} {S("you")} {V("find")} {O("a key")}?','너는 열쇠를 찾았니?'),yy(f'{MB("Does")} {S("Syd")} {V("teach")} {O("students")}?','Syd는 학생들을 가르치니?')),
 pair(yy(f'{S("The man")} {MB("didn&#39;t")} {V("finish")} {O("the work")}.','그 남자는 그 일을 끝내지 않았다.'),yy(f'{S("She")} {MB("doesn&#39;t")} {V("kill")} {O("a cat")}.','그녀는 고양이를 죽이지 않는다.'))])
s=G(f'<span style="display:inline-block;text-align:center;line-height:1.3"><span style="display:inline-flex;align-items:center"><span style="zoom:.75">{RCc("n")}</span>를</span><br>하다</span>',[pair(yy(f'{S("I")} {V("did")} {O("my job")}.','나는 나의 일을 했다.'),yy(f'{S("Syd")} {V("does")} {O("his homework")}.','Syd는 그의 숙제를 한다.')),
 pair(yy(f'{MB("Does")} {S("she")} {V("do")} {O("her job")}?','그녀는 그녀의 일을 하니?'),yy(f'{MB("Did")} {S("you")} {V("do")} {O("your best")}?','너는 최선을 다했니?')),
 pair(yy(f'{S("Sara")} {MB("didn&#39;t")} {V("do")} {O("her work")}.','Sara는 그녀의 일을 하지 않았다.'),yy(f'{S("Jack")} {MB("doesn&#39;t")} {V("do")} {O("a play")}.','Jack은 연극을 하지 않는다.'))])
open('/home/claude/work/note8/m1b_1231.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r,s))+ARRJS+js)
