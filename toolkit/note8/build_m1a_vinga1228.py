src=open('/home/claude/work/note8/build_e6a_mv1222.py').read(); exec(src[:src.index('# 1쪽 : 뜻')])
# 2026-12-28 중1A 두 번째 판서 <ⓥ-ing (ⓐ)> 현재분사 (판서에 있는 것만)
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
def F(h,pb=10,fs=24): return f'<div class="frm"><div class="fr" style="font-size:{fs}px;white-space:nowrap;padding-bottom:{pb}px !important">{h}</div></div>'
sp=lambda c: f'<span style="white-space:nowrap">{RD(RCc(c)+" 자리")}</span>'
xx=lambda en,nat: f'<div style="margin-bottom:18px">{exn(en,nat,84,10)}</div>'

def item(n,w,mt=10): return f'<div style="display:flex;align-items:center;gap:12px;margin:{mt}px 0 6px 0;font-weight:700;white-space:nowrap;font-size:26px">{C(n)}<span style="display:inline-flex;align-items:center;gap:4px">{w}</span></div>'
T=f'{V_}-ing ({a_})'; WV=lambda w,lab:under(w,RD(lab)); ra='( '+RCc("a")+' )'
par=lambda w:f'{RD("(")}{w}{RD(")")}'; RP=f'<span style="display:inline-flex;align-items:center">R.P{C("S")}</span>'
SB=lambda w:RD(f'<span style="font-size:1.25em;font-weight:400">{w}</span>')
box=lambda w:RBX(tg(w,"a"))
def note(rows,fs=23): return f'<div class="frm"><div class="fr" style="font-size:{fs}px;white-space:nowrap;padding-bottom:6px !important;line-height:2.05">'+'<br>'.join(rows)+'</div></div>'
def XX(en,nat,extra='',pad=20,fs=None): return f'<div style="margin-bottom:14px;{f"font-size:{fs}" if fs else ""}">{exn(en,nat,pad,10)}{extra}</div>'
# ①
p=f'<div class="sec-title" style="margin:10px 0 6px;display:flex;align-items:center;white-space:nowrap">⇒&nbsp; 현재분사 &nbsp;(&nbsp;{n_}&nbsp;수식 ).</div>'
p+=item('1','진행형 &nbsp;⇒')
p+=F(cell(S_)+plus+under(f'<span style="display:inline-flex;align-items:flex-start">{BV}&nbsp;+&nbsp;<span style="display:inline-flex;flex-direction:column;align-items:center">{VG}<span style="font-size:.8em">({a_})</span></span></span>',RCc("v"))+plus+cell(C("O")),6)
p+=note([f'be{V_} ⇒ 수일치, 시제 결정','지금 하는 행동 (현재진행형)'])
p+='<div style="height:8px"></div>'
p+=XX(f'{S("I")} {V("am","be V")} {box("studying")} history.','나는 역사를 공부하고 있다.')
p+=XX(f'{S("They")} {V("are","be V")} {box("driving")} a car.','그들은 차를 운전하고 있다.')
# ②
q=item('2',f'R.P{C("S")} 의 생략 &nbsp;⇒')
q+=F(cell(n_)+plus+stk(f'{par(f"{RP}&nbsp;+&nbsp;{BV}")}',RD('동시 생략'))+plus+WV(VG,ra),6)
q+=note([RD(f'R.P, be{RCc("v")} 는 뜻이 없음 ⇒ 생략 가능'),RD(f'{RCc("n")} 는 {RCc("v")}-ing 의 행동을 한다.')])
q+='<div style="height:8px"></div>'
rr=lambda w:f'<div style="margin:-14px 0 18px 46px;font-size:22px">{RD(f"⇒ {w} &nbsp; 현재분사 {ra}")}</div>'
q+=XX(f'{S("Syd")} {V("has")} {ae(tg("a friend","O"),SB("[")+par(tg("who is","R.P + be V")),tg(f"<u style={chr(34)}text-decoration-color:{R_};text-underline-offset:6px{chr(34)}>working</u>","a"))} at LG.{SB("]")}','Syd는 LG에서 일하고 있는 친구가 있다.',rr('working'),76)
q+=XX(f'{ae(S("The man"),SB("[")+par(tg("who is","R.P + be V")),tg(f"<u style={chr(34)}text-decoration-color:{R_};text-underline-offset:6px{chr(34)}>climbing</u>","a"))} a tree{SB("]")} {V("is")} so kind.','나무에 올라가고 있는 그 남자는 매우 친절하다.',rr('climbing'),76)
# ③
r=item('3',f'지각{V_} &nbsp;⇒')
r+=F(cell(S_)+plus+stk(V_,RD('( 지각 / 관찰 )'))+plus+stk(C("O"),RD('( alive )'))+plus+WV(VG,ra),6)
r+=note([f'{V_}의 종류 : see, watch, hear, observe, notice …',f'⇒ main{V_} 를 과거를 기준으로 사용.'])
r+='<div style="height:8px"></div>'
r+=XX(f'{S("Syd")} {V("saw")} {tg("Jane","O")} {box("running")} to school.','Syd는 Jane이 학교로 달려가고 있는 것을 보았다.')
r+=XX(f'{S("I")} {V("watched")} {tg("my friend","O")} {box("making")} some boxes.','나는 나의 친구가 몇 개의 상자를 만들고 있는 것을 보았다.',f'<div style="margin:-14px 0 18px 46px;font-size:22px">{RD(f"⇒ {RCc(chr(118))}-ing &nbsp; 현재분사")}</div>')
# ④
CO=C("Con"); s4=item('4','분사구문의 생략')
s4+=F('⇒ 같은 대상은 생략 가능.',4)
s4+=f'<div class="eqw" style="position:relative;padding-top:44px;margin:2px 0 4px">'+F(cell('*&nbsp;')+under(f'<span style="display:inline-flex;align-items:center">{CO}&nbsp;+&nbsp;<span class="t1">{S_}</span>&nbsp;+&nbsp;{V_}</span>',RCc("Con"))+cell(' ,&nbsp;')+under(f'<span style="display:inline-flex;align-items:center"><span class="t2">{S_}</span>&nbsp;+&nbsp;{V_}</span>',RD('main')),6)+'</div>'
s4+=note([f'⇒ {S_} = {S_} (같은 대상)',f'⇒ {V_} = {V_} (같은 시제)',f'⇒ {CO} 는 생략',f'⇒ {S_} 가 → {V_} 의 행동을 직접 한다. &nbsp;( {V_}-ing )'])
s5='<div class="eqb" style="position:relative">'+XX(f'{par("Because")} {par(f"<span class=b1>{S('Syd')}</span>")} <span class=c1>{V("liked")}</span> an animal, <span class=b2>{S("he")}</span> <span class=c2>{V("bought")}</span> a dog.','Syd는 동물을 좋아했기 때문에, 그는 개를 샀다.','',104)+'</div>'
n1=lambda n,t:f'<span style="display:inline-flex;align-items:center;gap:8px">{C(n)} {t}</span>'
s5+=note([n1('1','Syd 생략'),n1('2','시제는 둘 다 과거'),n1('3','Because 는 생략 가능.'),n1('4','Syd → like (행동을 한다) ⇒ liking.')])
s5+='<div style="height:10px"></div>'
s5+=XX(f'{RD("=")} &nbsp;{RBX(tg("Liking","a"))} an animal, {S("he")} {V("bought")} a dog.','동물을 좋아했기 때문에, 그는 개를 샀다.',f'<div style="margin:-14px 0 18px 46px;font-size:22px">{RD(f"{ra} ⇒ 현재분사.")}</div>')
EQ="""<script>function eqd(){document.querySelectorAll('.eqs').forEach(e=>e.remove());
function ln(w,a,b,y,up){var R=w.getBoundingClientRect(),A=w.querySelector(a).getBoundingClientRect(),B=w.querySelector(b).getBoundingClientRect(),z=R.width/w.offsetWidth||1,x1=((A.left+A.right)/2-R.left)/z,x2=((B.left+B.right)/2-R.left)/z,t=up?(A.top-R.top)/z:(A.bottom-R.top)/z+(w.classList.contains('eqb')?24:0),yy=up?t-y:t+y;
var s='<svg class="eqs" style="position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible" fill="none" stroke="#C0392B" stroke-width="2.4">'+(up?'<path d="M'+x1+' '+(t-3)+' Q'+(x1+x2)/2+' '+(yy-26)+' '+x2+' '+(t-3)+'"/>':'<path d="M'+x1+' '+(t+3)+' V'+yy+' H'+x2+' V'+(t+3)+'"/>')+'<text x="'+((x1+x2)/2-7)+'" y="'+(up?yy-14:yy+(-5))+'" fill="#C0392B" stroke="none" font-size="24" font-weight="700">=</text></svg>';w.insertAdjacentHTML('beforeend',s)}
document.querySelectorAll('.eqw').forEach(w=>ln(w,'.t1','.t2',14,1));document.querySelectorAll('.eqb').forEach(w=>{ln(w,'.b1','.b2',24,0);ln(w,'.c1','.c2',50,0)})}
document.fonts.ready.then(eqd);addEventListener('load',eqd);setTimeout(eqd,300);setTimeout(eqd,900);</script>"""
open('/home/claude/work/note8/m1a_1228b.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r,s4,s5))+ARRJS+js+EQ)
