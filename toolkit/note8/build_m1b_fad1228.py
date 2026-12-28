src=open('/home/claude/work/note8/build_e6a_mv1222.py').read(); exec(src[:src.index('# 1쪽 : 뜻')])
# 2026-12-28 중1B 판서 <F.ad> 빈도부사 (판서에 있는 것만)
W='(원형)'
_fr=frow
MB=lambda w: RBX(tg(w,"m.v"))
RW='text-decoration-line:underline;text-decoration-style:wavy;text-decoration-color:#C0392B;text-decoration-thickness:2px;text-underline-offset:7px'
F=lambda w: tg(f'<span style="{RW}">{w}</span>','F.ad')
FC_=lambda wav=True: f'<span style="display:inline-block;padding-bottom:3px;{"text-decoration-line:none;border-bottom:3px solid #C0392B" if wav else ""}"><span class="circ" style="width:auto !important;padding:0 12px !important;border-radius:22px !important;font-size:.92em">F.ad</span></span>'
BV='<span style="display:inline-flex;align-items:center">be'+V_+'</span>'
Va=lambda a,b='': V(a+(f'<span style="color:#C0392B">{b}</span>' if b else ''))
CA=lambda w: tg(w,"C(a)")
def ar(a,mid,b,lab=''): return f'<span class="ar" data-d="f"><span class="pt">{a}</span> {mid}<span class="nw">{b}{f"<span class=lab>{lab}</span>" if lab else ""}</span></span>'
def item(n,w): return f'<div style="display:flex;align-items:center;gap:14px;margin:10px 0 6px 0;font-weight:700;white-space:nowrap"><span style="font-size:27px;display:inline-flex;align-items:center;gap:8px">{C(n)} {w}</span></div>'
def g(rows): return f'<div class="eg" style="margin-bottom:26px !important">{"".join(rows)}</div>'
xx=lambda en,nat: exn(en,nat,64,10)
T='F.ad'
p=frm(('Frequency adverb &nbsp;⇒&nbsp; 빈도부사',25))
p+=f'<div class="frm"><div class="fr" style="font-size:23px;line-height:1.7">* {S_}가 {V_}의 행동을 주관적으로 얼마나 자주 하는지<br>&nbsp;&nbsp;말할 때 사용.</div></div>'
br=lambda ws,t: f'<div style="display:flex;align-items:center;gap:12px;margin:14px 0"><div style="border:2.5px solid var(--ink-soft);border-left:0;padding:2px 14px 2px 0;line-height:1.75">{"<br>".join(ws)}</div><div style="white-space:nowrap;font-size:20px;font-weight:600">⇒ {t}</div></div>'
rows=''.join(f'<div style="display:grid;grid-template-columns:142px 20px auto;line-height:2.25;white-space:nowrap"><span>{a}</span><span>-</span><span>{b}</span></div>' for a,b in [('always','항상'),('usually','보통'),('often','자주'),('frequently','빈번히'),('sometimes','가끔'),('occasionally','아주 가끔')])
p+=f'<div class="tbl" style="margin-top:18px"><div class="th">Positive</div><div class="th">Negative <span style="color:#C0392B;font-size:.82em">(+ not이 포함)</span></div><div style="font-size:22px;font-weight:500">{rows}</div><div style="font-size:22px;font-weight:500">{br(["hardly","seldom","rarely","barely"],"거의 "+V_+" 안 한다.")}{br(["never","not ever"],"절대 안 함")}<div style="margin:18px 0 6px;font-size:22px">{RD("⇒ not을 같이 사용 불가")}</div></div></div>'
q=item('1',BV.replace('>be<','>Be<')+'&nbsp;⇒')
q+=f'<div class="frm"><div class="fr" style="font-size:25px">{S_} + {BV} + {FC_()} + {C("C")} ({C("a")})</div></div>'
q+=g([xx(f'{S("Syd")} {V("is","be V")} {ar(F("always"),"",CA("sick"))}.','Syd는 항상 아프다.'),xx(f'{S("I")}&nbsp; {V("am","be V")} {ar(F("hardly"),"",CA("foolish"))}.','나는 거의 어리석지 않다.'),xx(f'{S("We")} {V("are","be V")} {ar(F("sometimes"),"",CA("happy"))}.','우리는 가끔 행복하다.')])
r=item('2',f'<span style="display:inline-flex;align-items:center">일반{V_}</span>&nbsp;⇒')
r+=f'<div class="frm"><div class="fr" style="font-size:25px;padding-bottom:66px !important">{ar(S_,"+ "+FC_()+" + ",V_,"(수일치)")} + {C("O")}</div></div>'
r+=g([xx(f'{ar(S("He"),F("seldom")+" ",Va("stud","ies"))} {O("math")}.','그는 수학을 거의 공부하지 않는다.'),xx(f'{ar(S("The girl"),F("often")+" ",Va("meet","s"))} {O("her friend")}.','그 소녀는 자주 그녀의 친구를 만난다.'),xx(f'{ar(S("My friends"),F("never")+" ",Va("learn"))} {O("science")}.','나의 친구들은 절대 과학을 배우지 않는다.')])
s=item('3',f'{MV()}&nbsp;⇒')
s+=f'<div class="frm"><div class="fr" style="font-size:25px">{S_} + {MV(".95em")} + {FC_(False)} + {V_} {sg("(원형)")}</div></div>'
s+=g([xx(f'{S("I")}&nbsp; {ar(MB("can"),"",F("occasionally"))} {V("climb")} {O("a tree")}.','나는 아주 가끔 나무에 올라갈 수 있다.'),xx(f'{S("She")} {ar(MB("should"),"",F("rarely"))} {V("read")} {O("comic books")}.','그녀는 만화책을 거의 읽지 않아야 한다.'),xx(f'{S("Syd")} {ar(MB("must"),"",F("always"))} {V("teach")} {O("students")} well.','Syd는 항상 학생들을 잘 가르쳐야 한다.')])
open('/home/claude/work/note8/m1b_1228.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r,s))+ARRJS+js)
