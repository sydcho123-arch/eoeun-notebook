s0=open('/home/claude/work/note8/build_e5a_rps1228.py').read(); exec(s0[:s0.index('def EX(')])
# 2026-12-30 초5A 판서 <R.P - ⓞ> (판서에 있는 것만)
HR='<div style="border-top:4px solid var(--ink-soft);margin:24px 0 4px 10px"></div>'
T=f'R.P - {C("O")}'; O_=C("O"); n_=C("n")
RO=lambda:f'<span style="display:inline-flex;align-items:center">R.P{O_}</span>'
gp=lambda px:f'<span style="display:inline-block;width:{px}px"></span>'
def side(n): return f'<div style="border-left:4px solid #C0392B;padding:14px 0 14px 18px;margin-left:26px;align-self:center;color:#C0392B;font-weight:700;font-size:23px;white-space:nowrap;line-height:1.9"><div style="display:flex;align-items:center">선행{RCc("n")}</div><div>{n}</div></div>'
WO=lambda w:tg(W(w),'O')
def EX(n,mr,sub,v,nl,rp,nat,fs,ml=0):
    h=f'<div class="mvx" style="margin:20px 0 0 {38-ml}px;position:relative">'
    h+='<div style="display:flex;align-items:stretch;margin-bottom:42px"><div style="border-left:3px solid var(--ink-soft);padding:4px 0 0 18px;font-size:25px;font-weight:500;line-height:1.5;white-space:nowrap">'
    h+=f'<div style="margin-bottom:62px"><span class="mS">{S(n)}</span> <span class="mV">{mv(mr[0])}</span> {mr[1]}.{gp(24)}{RD("– main")}</div>'
    h+=f'<div class="rr" style="margin-bottom:38px">{LB("[")}{ms(sub[0].upper()+sub[1:])} {mv(v)} {WO(nl)}{LB("]")}.{gp(24)}{RD("– R.P")}</div></div>{side(n)}</div>'
    h+=f'<div style="white-space:nowrap;font-size:{fs}px;font-weight:500;line-height:1.5;margin:0 0 92px">{A}<span class="an">{ms(n)}</span> <span class="b1">{LB("[")}</span><span class="cl">{ms(sub)} {mv(v)}</span> {RD("(")}<span class="src" style="position:relative;display:inline-block">{W(nl)}<span class="rpw" style="position:absolute;left:50%;transform:translateX(-50%);top:44px;color:#C0392B;font-weight:700">{rp}</span></span>{RD(")")}{LB("]")} {mv(mr[0])} {mr[1]}.</div>'
    h+=f'<div style="white-space:nowrap;font-size:{fs}px;font-weight:500;line-height:1.5">{A}{ae(S(n),LB("["),RBX(tg(rp,"R.P-O")),"수식")} {ms(sub)} {mv(v)}{LB("]")} {V(mr[0])} {mr[1]}.</div>'
    h+=f'<div style="margin:98px 0 0 46px;white-space:nowrap;color:var(--ink-soft);font-weight:700;font-size:20px"><span style="color:#8A6A2F">⇒</span> {nat}</div></div>'
    return h
c=lambda k,cls='':f'<span class="{cls}">{C(k)}</span>'
p='<div class="fmx" style="position:relative;margin:26px 0 0 38px;border-left:3px solid var(--ink-soft);padding:4px 0 4px 18px;font-size:27px;font-weight:500">'
p+=f'<div style="display:flex;align-items:center;gap:14px;margin-bottom:104px">{c("S","fs")} + {c("v")} + {c("O","fo")}{gp(30)}{RD("– main")}</div>'
p+=f'<div style="display:flex;align-items:center;gap:14px">{c("S")} + {c("v")} + <span style="display:inline-flex;align-items:center" class="ft">{RD("(")}<span style="padding-bottom:10px;{WAVE}">{C("O")}</span>{RD(")")}</span>{gp(12)}{RD("– R.P")}</div></div>'
p+=f'<div class="frm" style="margin-top:56px !important"><div class="fr" style="font-size:25px;white-space:nowrap;display:flex;align-items:center">선행{n_}는&nbsp;<span class="circ" style="font-size:.95em">P.n</span>&nbsp;(대명사)로 사용이 불가하다.</div></div>'
hd=f'<div class="sec-title" style="margin:14px 0 6px;display:flex;align-items:center;white-space:nowrap">{RO()}&nbsp;의 앞쪽.</div>'
q=hd+EX('Syd',('drove','a big truck'),'we','hated','Syd','whom','우리가 미워했던 Syd는 큰 트럭을 운전했다.',24.5,20)
r=hd+EX('The people',('lived','in Daejeon'),'Syd','helped','the people','whom','Syd가 도와준 그 사람들은 대전에 살았다.',21.8,30)
t=hd+EX('A dog',('was','so smart'),'Syd','raised','a dog','which','Syd가 기른 개는 매우 똑똑했다.',25,10)+HR+f'<div style="margin:22px 0 0 30px;font-size:27px">{RD("★ R.P는 that 변경가능.")}</div>'
JS2="""<script>function mvd(){document.querySelectorAll('.mvs').forEach(e=>e.remove());
const add=(w,s)=>w.insertAdjacentHTML('beforeend','<svg class="mvs" style="position:absolute;left:0;top:0;width:100%;height:100%;overflow:visible" fill="none" stroke="#C0392B" stroke-width="2.6" stroke-linecap="round">'+s+'</svg>');
const bx=(w,e)=>{const R=w.getBoundingClientRect(),z=R.width/w.offsetWidth||1,b=e.getBoundingClientRect();return {l:(b.left-R.left)/z,r:(b.right-R.left)/z,t:(b.top-R.top)/z,b:(b.bottom-R.top)/z,x:((b.left+b.right)/2-R.left)/z}};
document.querySelectorAll('.mvx').forEach(w=>{const g=c=>bx(w,w.querySelector(c));let s='';
 const a=g('.rpw'),b=g('.b1'),bb=g('.src');const y1=a.b-2,ye=bb.b+12;s+='<path d="M'+(a.l-4)+' '+(y1-14)+' C'+(a.l-60)+' '+(y1+16)+' '+(b.x+4)+' '+(y1+18)+' '+(b.x+2)+' '+ye+' M'+(b.x-6)+' '+(ye+11)+' L'+(b.x+2)+' '+ye+' L'+(b.x+12)+' '+(ye+9)+'"/>';
 const c=g('.cl'),n=g('.an');const yt=n.t-1;s+='<path d="M'+c.x+' '+(yt-1)+' C'+(c.x-10)+' '+(yt-30)+' '+(n.x+14)+' '+(yt-30)+' '+n.x+' '+(yt-1)+' M'+(n.x-3)+' '+(yt-13)+' L'+n.x+' '+(yt-1)+' L'+(n.x+13)+' '+(yt-5)+'"/><text x="'+(n.x-46)+'" y="'+(yt-10)+'" fill="#C0392B" stroke="none" font-size="18" font-weight="700" font-family="Gaegu">수식</text>';
 const m=g('.mS'),v=g('.mV'),rr=g('.rr');const x=(m.r+v.l)/2,y2=rr.t+2,y3=v.b+8;s+='<path d="M'+x+' '+y2+' V'+y3+' M'+(x-7)+' '+(y3+9)+' L'+x+' '+y3+' L'+(x+7)+' '+(y3+9)+'"/>';add(w,s)});
document.querySelectorAll('.fmx').forEach(w=>{const a=bx(w,w.querySelector('.fs')),o=bx(w,w.querySelector('.fo')),t=bx(w,w.querySelector('.ft'));
 add(w,'<path d="M'+a.x+' '+(a.b+8)+' C'+(a.x+60)+' '+(a.b+14)+' '+(t.x-60)+' '+(t.t-60)+' '+(t.x-10)+' '+(t.t-4)+' M'+(o.x+2)+' '+(o.b+8)+' C'+(o.x-12)+' '+(o.b+40)+' '+(t.x+8)+' '+(t.t-40)+' '+(t.x+6)+' '+(t.t-4)+'"/><text x="'+(a.x+52)+'" y="'+(a.b+66)+'" fill="#C0392B" stroke="none" font-size="25" font-weight="700">=</text><text x="'+(o.x+14)+'" y="'+(o.b+54)+'" fill="#C0392B" stroke="none" font-size="25" font-weight="700">=</text>')})}
document.fonts.ready.then(mvd);addEventListener('load',mvd);setTimeout(mvd,300);setTimeout(mvd,900);</script>"""
open('/home/claude/work/note8/e5a_1230.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r,t))+ARRJS+js+JS2)
