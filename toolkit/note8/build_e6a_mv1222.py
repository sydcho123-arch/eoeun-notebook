exec(open('/home/claude/work/note8/gen2.py').read())
# 2026-12-22 초6A 판서 <m.v> ① can ② be able to (판서에 있는 것만)
head=head.replace('</head>','<style>.mvc .cg{font-size:1.45em !important}.main-title .mvc .cg{font-size:1.15em !important}.ar .lab{font-size:19px !important;font-weight:700}.circ.mvc{width:2.75em !important;height:2.75em !important;font-size:.69em !important}.main-title .circ.mvc{width:2.3em !important;height:2.3em !important;font-size:.63em !important}.wvv{text-decoration-line:underline !important;text-decoration-style:wavy !important;text-decoration-thickness:2.5px !important}</style></head>',1)
def MV(fs='1em'): return '<span class="circ mvc">m.v</span>'
S_=C("S"); V_=C("v")
RD=lambda t: f'<span style="color:#C0392B;font-weight:700;white-space:nowrap">{t}</span>'
RCc=lambda c: f'<span class="circ" style="color:#C0392B;border-color:#C0392B !important;font-size:.78em">{c}</span>'
sg=lambda t: f'<span class="sg" style="white-space:nowrap">{t}</span>'
wv_=lambda t: f'<span class="wave">{t}</span>'
O=lambda w: tg(w,"O"); M=lambda w: tg(w,"m.v"); A=lambda w: tg(w,"a")
def S(w): return tg(ms(w),"S")
def V(w,l="V"): return tg(mv(w),l)
T=MV()
# --- 공식 표: 칠판의 [ 평서 / 의문 / 부정 ] · 아래 줄 = 칠판에서 글자 밑에 쓴 말
def frow(lab,cells,w=62,gap=12):
    top=''.join(f'<div>{a}</div>' for a,b in cells); bot=''.join(f'<div style="font-size:.8em;line-height:1.3;min-height:1.1em">{b}</div>' for a,b in cells)
    return (f'<div style="display:flex;align-items:flex-start;font-size:22px;font-weight:500;white-space:nowrap;margin:12px 0"><div style="width:{w}px;flex:none;font-weight:700;line-height:42px">{lab}</div><div style="width:38px;flex:none;line-height:42px">⇒</div>'
            f'<div style="display:grid;grid-template-columns:repeat({len(cells)},auto);column-gap:{gap}px;row-gap:3px;align-items:center;justify-items:center"><div style="display:contents">{top}</div>{bot}</div></div>')
def tree(rows): return '<div class="frm" style="margin:4px 0 10px 0 !important;flex:1">'+''.join(rows)+'</div>'
def branch(lab,rows,ml=38,bw=112): return f'<div style="display:flex;align-items:center;margin:4px 0 4px {ml}px"><div style="width:{bw}px;flex:none;font-size:23px;font-weight:700;white-space:nowrap">{lab} &nbsp;⇒</div>{tree(rows)}</div>'
P='+'
def canset(a,b,c):
    return [frow('평서',[(S_,a),(P,''),('can',''),(P,''),(V_,'')]),
            frow('의문',[('Can',''),(P,''),(S_,b),(P,''),(V_,''),(P,''),('?','')]),
            frow('부정',[(S_,c),(P,''),("can't",'(⇒ cannot)'),(P,''),(V_,'')])]
free=RD(f'( {RCc("S")} 자유 )')
def item(n,w,k,ko,extra=''):
    return (f'<div style="display:flex;align-items:center;gap:14px;margin:10px 0 6px 0;font-weight:700;white-space:nowrap"><span style="font-size:27px">{C(n)} {w}</span>{extra}'
            f'<span style="font-size:21px;font-weight:600;color:var(--ink-soft)">{k} ({ko})</span></div>')
# 1쪽 : 뜻 · 모양
p=frm((f'{MV(".95em")} &nbsp;⇒&nbsp; {wv_("m")}odal {wv_("v")}erb (조동사)',25),(f'* 말투를 조절한다.',24))
p+=f'<div class="frm"><div class="fr" style="font-size:25px;padding-bottom:66px !important">{S_} + <span class="ar" data-d="f"><span class="pt">{MV(".95em")}</span> + <span class="nw">{V_}<span class="lab">수식</span></span></span> {sg("(원형)")}</div></div>'
p+=DIV+item('1','can','informal','자유롭게')
p+=branch('허가',canset(RD('( You )'),RD('( I )'),RD('( You )')))
p+=branch('능력',canset(free,free,free))
# 2쪽 : can 예문
def g(lab,rows): return f'<div class="eg" style="margin-bottom:26px !important">{"".join(rows)}<span class="gl" style="width:auto;border-radius:17px;padding:0 9px;right:-74px;color:#C0392B;white-space:nowrap">{lab}</span></div>'
xx=lambda en,nat: exn(en,nat,42,8)
q=item('1','can','informal','자유롭게')
q+=g('허가',[xx(f'{S("You")} {M("can")} {V("climb")} {O("a tree")}.','너는 나무에 올라가도 된다.'),
  xx(f'{M("Can")}&nbsp; {S("I")}&nbsp; {V("cook")} {O("this food")}?','제가 이 음식을 요리해도 되나요?'),
  xx(f'{S("You")} {M("can&#39;t")} {V("play")} {O("games")}.','너는 게임을 하면 안 된다.')])
q+=g('능력',[xx(f'{S("He")} {M("can")} {V("move")} {O("the box")}.','그는 그 상자를 옮길 수 있다.'),
  xx(f'{M("Can")} {S("Syd")} {V("study")} {O("English")}?','Syd는 영어를 공부할 수 있니?'),
  xx(f'{S("A man")} {M("can&#39;t")} {V("help")} {O("her")}.','한 남자는 그녀를 도울 수 없다.')])
# 3쪽 : be able to 공식
B_=lambda t: f'<span style="display:inline-flex;align-items:center">{t}{V_}</span>'; be=B_('be'); Be=B_('Be'); W=RD('(원형)')
r=item('2','be able to','formal','격식있는')
r+=branch('능력',[frow('평서',[(S_,''),(P,''),(be,''),(P,''),('able',''),(P,''),('to',''),(P,''),(V_,W)],58,6),
  frow('의문',[(Be,''),(P,''),(S_,''),(P,''),('able',''),(P,''),('to',''),(P,''),(V_,W),(P,''),('?','')],58,6),
  frow('부정',[(S_,''),(P,''),(be,''),(P,''),('not',''),(P,''),('able',''),(P,''),('to',''),(P,''),(V_,W)],58,6)],6,100)
r+=frm((f'⇒ &nbsp;{Be} &nbsp;( Am / Are / Is / Was / Were )',24))
# 4쪽 : be able to 예문 (물결 = 원형)
s=item('2','be able to','formal','격식있는')
for S1,b,v,o,n in [('I','am','fix','a car','나는 차를 고칠 수 있다.'),('They','are','clean','the rooms','그들은 그 방들을 청소할 수 있다.'),('Jack','is','touch','a lion','Jack은 사자를 만질 수 있다.'),('I','was','use','a hammer','나는 망치를 사용할 수 있었다.'),('The people','were','find','a key','그 사람들은 열쇠를 찾을 수 있었다.')]:
    s+=xx(f'{S(S1)}{chr(38)+"nbsp;" if S1=="I" else ""} {V(b,"be V")} able to {tg(chr(60)+"span class="+chr(34)+"mverb wvv"+chr(34)+chr(62)+v+chr(60)+"/span"+chr(62),"V")} {O(o)}.',n)
OUT['a']=pg1(T,p)+pg1(T,q)+pg1(T,r)+pg1(T,s)+ARRJS
open('/home/claude/work/note8/e6a_1222.html','w').write(head+'<body>'+OUT['a']+js)
