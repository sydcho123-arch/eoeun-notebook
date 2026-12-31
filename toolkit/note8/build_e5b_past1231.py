src=open('/home/claude/work/note8/build_m1c_mv1228.py').read(); exec(src[:src.index("p=frm((")].replace("open('/home/claude/work/note8/m1c_1228.html'","#"))
# 2026-12-31 초5B 판서 <past time - 과거시제> (판서에 있는 것만)
T='past time - 과거시제'
IK='var(--ink-soft)'
ln=lambda h,mb=26,fs=26: f'<div style="display:flex;align-items:center;font-size:{fs}px;font-weight:600;white-space:nowrap;margin:0 0 {mb}px">{h}</div>'
gp=lambda px:f'<span style="display:inline-block;width:{px}px;flex:none"></span>'
V3=[f'{V_}<span>ed</span>',f'{V_}<span>&middot;ied</span>',f'{V_}{gp(8)}<span>(불규칙)</span>']
def tick(rows,mt=0): return f'<div style="border-left:3px solid {IK};padding:6px 0 6px 0">'+''.join(f'<div style="display:flex;align-items:center;height:74px"><div style="width:16px;border-top:3px solid {IK};margin-right:14px;flex:none"></div>{r}</div>' for r in rows)+'</div>'
G=f'''<svg width="330" height="250" viewBox="0 0 330 250" fill="none" stroke="#4A3B28" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round" style="overflow:visible">
<path d="M170 222 V14 M159 27 L170 13 L181 27"/><path d="M22 132 H312 M299 121 L313 132 L299 143"/>
<g stroke-width="2.4">{"".join(f'<path d="M{x} 121 L{x+17} 143 M{x+17} 121 L{x} 143"/>' for x in (34,58,82,106,130))}</g>
<g fill="#3A2D1E" stroke="none" font-size="22" font-weight="700" font-family="Gaegu"><text x="6" y="172">past</text><text x="182" y="172">now</text><text x="268" y="172">future</text></g></svg>'''
p=f'<div style="margin:26px 0 0 30px">'+ln(f'과거시제{gp(14)}⇒{gp(14)}예전의 끝난 사건 {gp(10)}{RD("( 현재에 영향이 X )")}',44)
p+=f'<div style="display:flex;align-items:center"><div style="display:flex;align-items:center;font-size:27px;font-weight:600;white-space:nowrap">{S_}{gp(14)}+{gp(18)}{tick(V3)}</div><div style="margin-left:26px;margin-top:6px">{G}</div></div></div>'
uy=lambda w: w[:-1]+f'<span style="border-bottom:3px solid #C0392B;padding-bottom:1px">{w[-1]}</span>'
ue=lambda w,k: w[:-k]+f'<span class="wave" style="text-decoration-color:#C0392B">{w[-k:]}</span>'
def pr2(a,b,k): return f'<div style="border-left:3px solid {IK};padding:2px 0 2px 13px;width:125px;flex:none;font-size:26px;font-weight:600;line-height:1.5"><div>{uy(a)}</div><div style="margin-top:14px;display:inline-block;text-align:center">{ue(b,k)}<div style="color:#C0392B;font-size:19px;font-weight:700;margin-top:8px">과거</div></div></div>'
def row3(h,prs): return f'<div style="display:flex;align-items:flex-start;margin:0 0 44px"><div style="width:97px;font-size:25px;font-weight:600;white-space:nowrap;flex:none"><div style="display:flex;align-items:center">{h}</div><div style="margin-top:10px;font-size:22px">(y 끝)</div></div><div style="width:35px;font-size:26px;font-weight:700;margin-top:4px;flex:none">⇒</div>{"".join(pr2(*x) for x in prs)}</div>'
q=f'<div style="display:flex;align-items:center;margin:30px 0 0 2px"><div style="font-size:26px;font-weight:700;white-space:nowrap;margin-right:11px">불규칙</div><div style="border-left:3px solid {IK};padding:10px 0 0 13px">'
q+=row3(f'{V_}ed',[('play','played',2),('stay','stayed',2),('enjoy','enjoyed',2)])+row3(f'{V_}ied',[('study','studied',3),('try','tried',3),('cry','cried',3)])+row3(V_,[('say','said',2),('pay','paid',2)]).replace('margin:0 0 44px','margin:0 0 6px')+'</div></div>'
Y=lambda en,nat: f'<div style="margin-bottom:2px">{exn(en,nat,46,6)}</div>'
r='<div class="eg" style="margin-top:22px;border-right:0 !important">'+''.join((Y(f'{S("I")} {V("did")} {O("my homework")}.','나는 나의 숙제를 했다.'),Y(f'{S("Syd")} {V("went")} to school.','Syd는 학교에 갔다.'),Y(f'{S("She")} {V("enjoyed")} {O("eating pizza")}.','그녀는 피자 먹는 것을 즐겼다.'),Y(f'{S("The baby")} {V("cried")} out.','그 아기는 크게 울었다.'),Y(f'{S("He")} {V("studied")} {O("history")}.','그는 역사를 공부했다.'),Y(f'{S("The man")} {V("stayed")} at home.','그 남자는 집에 머물렀다.')))+'</div>'
open('/home/claude/work/note8/e5b_1231.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r))+ARRJS+js)
