src=open('/home/claude/work/note8/build_e6a_mv1222.py').read(); exec(src[:src.index('# 1쪽 : 뜻')])
# 2026-12-28 중1A 판서 <ⓥ-ing (ⓝ)> 동명사 (판서에 있는 것만)
R_='#C0392B'; n_=C("n"); a_=C("a"); P_=C("P")
BV='<span style="display:inline-flex;align-items:center">be'+V_+'</span>'
VG=f'<span style="display:inline-flex;align-items:center;white-space:nowrap">{V_}-ing</span>'
NW=f'text-decoration-line:underline;text-decoration-style:wavy;text-decoration-color:{R_};text-decoration-thickness:2px;text-underline-offset:7px'
wavy=lambda w: f'<span style="{NW}">{w}</span>'
WAVE="background:url(&quot;data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='14' height='7'><path d='M0 3.5 Q3.5 0 7 3.5 T14 3.5' fill='none' stroke='%23C0392B' stroke-width='1.9'/></svg>&quot;) repeat-x left bottom"
def under(w,lab): return f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:top;line-height:1.35"><span style="padding-bottom:11px;{WAVE}">{w}</span><span style="font-size:.8em;margin-top:5px">{lab}</span></span>'
stk=lambda up,dn: f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:top;line-height:1.35"><span>{up}</span><span style="font-size:.8em;margin-top:9px">{dn}</span></span>'
cell=lambda w: f'<span style="display:inline-block;vertical-align:top;line-height:1.35">{w}</span>'
plus=cell('&nbsp;+&nbsp;')
def ar(a,mid,b,lab=''): return f'<span class="ar" data-d="f" style="vertical-align:top"><span class="pt" style="display:inline-block;vertical-align:top">{a}</span>{mid}<span class="nw" style="display:inline-block;vertical-align:top">{b}{f"<span class=lab>{lab}</span>" if lab else ""}</span></span>'
def ae(a,mid,b,lab=''): return f'<span class="ar" data-d="f"><span class="pt">{a}</span> {mid}<span class="nw">{b}{f"<span class=lab>{lab}</span>" if lab else ""}</span></span>'
def item(n,w,mt=10): return f'<div style="display:flex;align-items:center;gap:14px;margin:{mt}px 0 6px 0;font-weight:700;white-space:nowrap"><span style="font-size:26px;display:inline-flex;align-items:center;gap:8px">{C(n)} {w} 위치 &nbsp;⇒</span></div>'
def F(h,pb=10,fs=24): return f'<div class="frm"><div class="fr" style="font-size:{fs}px;white-space:nowrap;padding-bottom:{pb}px !important">{h}</div></div>'
sp=lambda c: f'<span style="white-space:nowrap">{RD(RCc(c)+" 자리")}</span>'
xx=lambda en,nat: f'<div style="margin-bottom:18px">{exn(en,nat,84,10)}</div>'
T=f'{V_}-ing ({n_})'
p=f'<div class="sec-title" style="margin:10px 0 6px">(동명사) &nbsp;⇒&nbsp; 이름.</div>'
p+=item('1',C("S"))
p+=F(ar(under(VG,sp("S")),plus+cell(n_)+plus,stk(BV,RD('단수')))+plus+cell(f'{C("C")} ({a_})'),58)
p+=F(f'⇒ Be{V_}는 단수 {RD("( "+RCc("v")+"-ing (행동)은 셀 수 X )")}',4,23)
p+=xx(f'{ae(S(wavy("Finding")+" Syd"),"",V("is","be V"),"단수")} {tg("hard","C(a)")}.','Syd를 찾는 것은 어렵다.')
q=item('2',C("O"))
q+=F(cell(S_)+plus+f'<span style="display:inline-block;vertical-align:top;border:2.5px solid {R_};border-radius:4px;padding:3px 5px;margin-top:-6px;line-height:1.35">{V_}</span>'+plus+under(VG,sp("O")),6)
q+=F(f'⇒ {V_}의 종류 : enjoy, finish, mind, avoid, deny,<br>&nbsp;&nbsp;&nbsp;postpone, put off, give up, keep, quit, suggest, stop …',6,22)
q=q.replace('white-space:nowrap;padding-bottom:6px !important">⇒','line-height:2.05;white-space:nowrap;padding-bottom:6px !important">⇒')
q+=xx(f'{S("Syd")} {ae(V("finished"),"",RBX(tg("eating","V-ing")))} hotdogs.','Syd는 핫도그 먹는 것을 끝냈다.')
r=item('3',C("C"))
r+=F(ar(stk(S_,RD("(추상 / 관념)")),plus+cell(BV)+plus,under(VG,sp("C")),'<span style="font-size:34px;line-height:.8">=</span>'),78)
r+=F(f'{n_} ⇒ vision, dream, schedule, hobby, fact, habit,<br>&nbsp;&nbsp;&nbsp;plan, opinion, news, way, idea …',6,22).replace('white-space:nowrap;','line-height:2.05;white-space:nowrap;')
r+=xx(f'{ae(S(wavy("My hobby")),V("is","be V")+" ",tg(f"<u style=&quot;text-decoration-color:{R_};text-underline-offset:6px;text-decoration-thickness:2.5px&quot;>playing</u>".replace("&quot;",chr(34)),"V-ing"),"<span style=font-size:30px;line-height:.8>=</span>")} games.','나의 취미는 게임을 하는 것이다.')
s=f'<div style="display:flex;align-items:center;gap:8px;margin:10px 0 6px 0;font-weight:700;white-space:nowrap;font-size:26px">{C("4")} {P_} + {V_}-ing ({n_}) 위치 &nbsp;⇒</div>'
L=''.join(f'<div style="display:flex;align-items:center;white-space:nowrap;margin:5px 0;font-size:24px;font-weight:500"><span style="display:inline-block;width:46px">{w}</span>+&nbsp;{V_}-ing</div>' for w in ('by','on','in','of'))
L+=f'<div style="display:flex;align-items:flex-start;white-space:nowrap;margin:5px 0 0;font-size:24px;font-weight:500"><span style="line-height:46px">look forward &nbsp;+&nbsp;</span><span style="display:inline-flex;flex-direction:column;align-items:center"><span style="line-height:46px">to</span><span style="font-size:.86em">{P_}</span></span><span style="display:inline-flex;align-items:center;height:46px">&nbsp;+&nbsp;{V_}-ing</span></div>'
s+=f'<div class="frm" style="border:3px solid var(--ink-soft);border-right:0;padding:2px 0 2px 20px">{L}</div>'
open('/home/claude/work/note8/m1a_1228.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r+s))+ARRJS+js)
