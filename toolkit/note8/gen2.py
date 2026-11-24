import re
src=open('/home/claude/work/note7/ca.html').read()
head=src[:src.index('<body>')]
head=head.replace('</head>','''<style>
  .eg{ position:relative; border-right:3px solid var(--ink-soft); border-radius:0 8px 8px 0; margin-right:70px; padding-right:6px; }
  .eg .gl{ position:absolute; right:-62px; top:50%; transform:translateY(-50%); font-size:18px; font-weight:700; background:var(--tag-bg); color:var(--tag-ink); border-radius:50%; width:34px; height:34px; display:flex; align-items:center; justify-content:center; border:2px solid var(--ink-soft); }
  .sub2{ font-family:"Gaegu"; font-weight:700; font-size:26px; color:var(--ink); margin:14px 0 2px 8px; }
  .sub2 .circ2{ display:inline-block; border:2.5px solid var(--ink); border-radius:50%; padding:0 9px; font-size:.8em; margin:0 2px; }
  .dnote{ color:#B03030; font-weight:700; font-size:18px; margin:0 0 2px 46px; }
  .rn{ color:#B03030; font-size:.62em; font-weight:700; display:block; text-align:left; line-height:1.1; margin-top:2px; }
  .lst2{ border-left:3px solid var(--ink-soft); padding:2px 0 2px 14px; margin:4px 0 6px 38px; }
  .lst2 div{ font-size:23px; font-weight:500; line-height:1.6; }
  .lst2 .sm2{ font-size:16px; font-weight:700; color:var(--ink-soft); margin-left:6px; }
  .frm{ border-left:3px solid var(--ink-soft); padding:4px 0 0 14px; margin:6px 0 10px 38px; }
  .frm .fr{ font-size:23px; font-weight:500; line-height:1.5; margin:0 0 12px; }
.circ{ display:inline-flex !important; align-items:center; justify-content:center; box-sizing:border-box; width:1.9em; height:1.9em; padding:0 !important; margin:0 3px !important; border:3px solid var(--ink); border-radius:50%; line-height:1; vertical-align:middle; position:relative; top:-.06em; text-align:center; font-weight:600; }
  .main-title .circ{ width:1.45em; height:1.45em; }
  .sec-title .circ{ width:1.6em; height:1.6em; font-size:.85em; }
  .wv2{ display:inline-block; padding-bottom:14px; background:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='14' height='7'><path d='M0 3.5 Q3.5 0 7 3.5 T14 3.5' fill='none' stroke='%232A5FA5' stroke-width='1.8'/></svg>") repeat-x left bottom; }
  .sheet .ex.t1{ margin-bottom:2px; }
  .sheet .ex.t1 .duo .en{ padding-bottom:25px; line-height:1.25; font-size:24px; }
  .sheet .ex.t1 .duo{ margin-bottom:0; }
  .sheet .ex.t1 .duo .kr{ line-height:1.25; font-size:16px; }
  .sheet .ex.t1 .natural{ margin-top:0; line-height:1.25; font-size:17px; }
  .sheet .eg{ margin-bottom:4px; }
  .sheet .frm .fr{ margin:0 0 2px; }
  .sheet .frm{ margin:2px 0 14px 38px; padding-top:0; }
  .sheet .sub2{ margin:2px 0 0 8px; }
</style></head>''',1)
legend='''<div class="legend">
    <span><i style="background:var(--subj)"></i>주어(S)</span>
    <span><i style="background:var(--verb)"></i>동사(V) · 해석</span>
    <span><i style="background:var(--tag-bg);border:1px solid var(--border)"></i>태그(단어 아래)</span>
    <span><i style="background:transparent;border:2px dotted var(--verb)"></i>물결 = 강조</span></div>'''
js=src[src.index('<script>'):]
def title(t):
    import re as _re
    L=len(_re.sub(r'<[^>]*>','',t))
    st=' style="font-size:%dpx"'%(38 if L>19 else 50) if L>19 else ''
    return f'<h1 class="main-title"{st}><span class="br">&lt;</span>{t}<span class="br">&gt;</span></h1>'
def tg(w,t,cls='tag'): return f'<span class="wstack"><span class="{cls}">{t}</span>{w}</span>'
def duo(en,kr): return f'<span class="duo"><span class="en">{en}</span><span class="kr">{kr}</span></span>'
def ex(duos,nat): return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{"".join(duos)}</p><div class="natural">{nat}</div></div>\n'
def grp(inner,lab): return f'<div class="eg">{inner}<span class="gl">{lab}</span></div>'
ms=lambda x:f'<span class="msubj">{x}</span>'
mv=lambda x:f'<span class="mverb">{x}</span>'
wv=lambda x:f'<span class="sverb wave">{x}</span>'
S='<b class="s">S</b>'; V='<b class="v">V</b>'
ab=lambda x:f'<span class="ab">{x}</span>'
def page(ttl,n,N,sub,body): return f'<div class="sheet"><span class="page-tag">{n} / {N}</span>{title(ttl)}<p class="subtitle">{sub}</p>{legend}{body}<span class="footer-mark">어은 영어공부방</span></div>\n'
def sec(t,extra=''): return f'<div class="sec-title" style="margin:6px 0 4px">{t}{extra}</div>'
head=head.replace('</head>',r"""<style>
  .xto{ color:#B03030; font-weight:700; text-decoration:line-through; text-decoration-thickness:3px; margin-right:2px; }
  .mg{ position:relative; border-left:3px solid var(--ink-soft); padding-left:30px; margin:2px 0 0 10px; }
  .mg::after{ content:"+"; position:absolute; left:-15px; top:50%; transform:translateY(-50%); width:27px; height:27px; background:var(--paper); border:2.5px solid var(--ink-soft); border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:20px; font-weight:700; color:var(--ink-soft); line-height:1; }
  .mg .exline{ font-size:23px; font-weight:500; padding-bottom:22px; line-height:1.3; }
  .mg-arrow{ font-size:28px; font-weight:700; color:var(--accent); margin:-4px 0 0 6px; line-height:1.1; }
  .stk{ text-decoration:line-through; text-decoration-color:#B03030; text-decoration-thickness:3px; color:var(--ink-soft); }
  .rep{ position:relative; display:inline-block; }
  .rep b{ position:absolute; left:50%; transform:translateX(-50%); top:-24px; color:#B03030; font-size:.8em; }
  .redn{ color:#B03030; font-weight:700; font-size:18px; }
  .abox{ display:inline-block; width:34px; height:34px; border-radius:50%; border:2.5px solid var(--ink); text-align:center; line-height:30px; font-weight:700; font-size:20px; vertical-align:middle; }
  .tbl{ display:grid; grid-template-columns:1fr 1fr; border:3px solid var(--ink-soft); margin:6px 8px 8px 38px; background:rgba(255,253,246,.7); }
  .tbl>div{ padding:6px 12px; font-size:19px; font-weight:500; line-height:1.55; border-right:3px solid var(--ink-soft); }
  .tbl>div:nth-child(2n){ border-right:none; }
  .tbl .th{ font-weight:700; font-size:20px; background:var(--tag-bg); border-bottom:3px solid var(--ink-soft); }
  .kl{ display:flex; flex-wrap:wrap; gap:2px 18px; font-size:22px; font-weight:500; margin:2px 0 4px 46px; }
  .vbox{ border-left:3px solid var(--ink-soft); padding-left:12px; margin:4px 0 6px 38px; }
  .vbox .vr{ font-size:21px; font-weight:500; line-height:1.5; margin:0 0 6px; }
  .vbox .vr b.k{ font-family:"Gaegu"; font-size:24px; margin-right:8px; }
  .sheet .ex.t1{ margin-bottom:4px; }
  .chs{ font-weight:500; }
  .mg .exline{ padding-bottom:16px !important; }
  .mg-arrow{ font-size:24px !important; margin:-6px 0 -2px 6px !important; }
  .sheet .ex.t1 .duo{ margin-right:9px; }
  .vbox .vr{ font-size:19px !important; }
</style></head>""",1)
def choice(a,b): return f'<span class="chs">[ {a} <span class="slash">/</span> {b} ]</span>'
def pg1(ttl,body): return f'<div class="sheet">{title(ttl)}{legend}{body}<span class="footer-mark">어은 영어공부방</span></div>\n'
def kl(words): return '<div class="kl">'+''.join(f'<span>{w}</span>' for w in words)+'</div>'
def alive(w): return f'{w}<span class="sg" style="font-size:.6em">(alive)</span>'
xto=lambda w='to': f'<span class="xto">{w}</span>'
red=lambda t: f'<span class="redn">{t}</span>'
def sentline(x): return f'<div class="exline">{x}</div>'
def merge(l1,l2): return f'<div class="mg">{sentline(l1)}{sentline(l2)}</div><div class="mg-arrow">⇒</div>'
OUT={}
# ============ N1 지각/관찰 V (10/15) ============
T='지각/관찰 <span class="circ">V</span>'
p='<div class="sec-title" style="margin:6px 0 4px">V5</div><div class="frm">'
p+=f'<div class="fr">{S} + {V} + {alive("O")} + <span class="mvlist" style="font-size:.9em"><span>{xto()} + {V}</span><span>{V}-ing</span></span> {red("⇒ to를 반드시 생략")}</div>'
p+=f'<div class="fr">⇒ {S}는 O의 <span class="mvlist" style="font-size:.85em"><span>{xto()}+{V}</span><span>{V}-ing</span></span> ({V}을) 관찰한다</div>'
p+=f'<div class="fr">{red("★ main V의 시제는 거의 항상 <u>과거</u>를 사용")} ⇒ <span class="abox">A</span> → <span class="abox">B</span> {red("(과거)")}</div></div>'
p+=f'<div class="sub2"><span class="circ2">V</span>의 종류</div>'+kl(['See','Watch','Hear','Feel','Notice','Observe'])
c=''
c+=ex([duo(f'{ms("I")} {tg(mv("saw"),"V")}','나는 봤다'),duo(tg('Syd','O'),'Syd가'),duo(choice(f'{xto()} study','studying'),'공부하는 것을'),duo('English.','영어를')],'나는 Syd가 영어를 공부하는 것을 봤다.')
c+=ex([duo(f'{ms("정빈")} {tg(mv("heard"),"V")}','정빈은 들었다'),duo(tg('a dog','O'),'개가'),duo(choice(f'{xto()} bark','barking'),'짖는 것을'),duo('at her friend.','그녀의 친구에게')],'정빈은 개가 그녀의 친구에게 짖는 것을 들었다.')
c+=ex([duo(f'{ms("My father")} {tg(mv("felt"),"V")}','나의 아버지는 느꼈다'),duo(tg('the ground','O'),'땅이'),duo(choice(f'{xto()} shake','shaking'),'흔들리는 것을')],'아버지는 땅이 흔들리는 것을 느꼈다.')
c+=ex([duo(f'{ms("We")} {tg(mv("noticed"),"V")}','우리는 알아챘다'),duo(tg('her','O'),'그녀가'),duo(choice(f'{xto()} sleep','sleeping'),'자는 것을'),duo('on the sofa.','소파 위에서')],'우리는 그녀가 소파에서 자는 것을 알아챘다.')
p+=c
p+=f'<div class="dnote" style="margin:4px 0 0 38px">( {V} / {V}-ing ) 중 선택 가능</div>'
OUT['jg']=pg1(T,p)
# ============ N2 R.P (10/15) ============
T='R.P'
p='<div class="sec-title" style="margin:6px 0 2px">R.P ⇒ Relative Pronoun <span class="sg" style="font-size:.7em">(관계대명사)</span></div>'
p+=f'<div class="note" style="margin:0 0 4px 38px;font-size:19px;color:var(--ink);font-weight:700">관련이 있는 대명사 {red("— 앞의 n을 꾸며주기 위해서 사용")}</div>'
p+=f'<div class="frm"><div class="fr"><span class="circ2" style="display:inline-block;border:2px solid var(--ink);border-radius:50%;padding:0 7px;font-size:.75em">1</span> 꾸며주는 {ab("n")}가 존재</div>'
p+='<div class="fr"><span class="circ2" style="display:inline-block;border:2px solid var(--ink);border-radius:50%;padding:0 7px;font-size:.75em">2</span> R.P의 뒤 문장은 <span class="wave" style="text-decoration-color:var(--ink)">불완전하다</span> <span class="sg">(형식이 불완전하다)</span></div>'
p+=f'<div class="fr"><span class="circ2" style="display:inline-block;border:2px solid var(--ink);border-radius:50%;padding:0 7px;font-size:.75em">3</span> <b>who</b> <span class="sg">— 사람 —</span> {ab("S")} &nbsp; <b>whom</b> <span class="sg">— 사람 —</span> {ab("O")}<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; <b>which</b> <span class="sg">— 사람 외 —</span> {ab("S")}/{ab("O")} &nbsp; <b>that</b> <span class="sg">— 전부 —</span> {ab("S")}/{ab("O")}</div></div>'
def rpex(s1,s2,step,final,nat):
    return merge(s1,s2)+f'<div class="exline" style="font-size:23px;font-weight:500;margin:8px 0 2px 10px">{step}</div><div class="mg-arrow">⇒</div>'+final+f'<div class="natural" style="margin:0 0 8px 0;font-size:17px">{nat}</div>'
p+='<div class="ex t1" style="margin-top:2px"><span class="ex-mark">ex)</span>'
p+=rpex(f'Syd has {tg("a friend","n")}.',f'{tg("A friend","n")} is foolish.',
  f'Syd has a friend <span class="rep"><b>who</b><span class="stk">a friend</span></span> is foolish.',
  f'<p class="flow">'+duo(f'{ms("Syd")} {mv("has")} <span class="antc">a friend</span>','Syd는 가지고 있다 / 친구를')+duo(f'<span class="bracket">[</span>{tg("who","R.P-S")} <span class="sverb">is</span> foolish<span class="bracket">]</span>.','어리석은')+'</p>'+f'<div class="cap" style="margin:0 0 0 4px;color:#B03030">S가 ✕ ⇒ 불완전 · who가 앞의 friend(n)를 꾸밈</div>',
  'Syd는 어리석은 친구가 있다.')+'</div>'
p+='<div class="ex t1" style="margin-top:2px"><span class="ex-mark">ex)</span>'
p+=rpex(f'I bought {tg("a cat","n")}.',f'{tg("A cat","n")} was cute.',
  f'I bought a cat <span class="rep"><b>which</b><span class="stk">a cat</span></span> was cute.',
  f'<p class="flow">'+duo(f'{ms("I")} {mv("bought")} <span class="antc">a cat</span>','나는 샀다 / 고양이를')+duo(f'<span class="bracket">[</span>{tg("which","R.P-S")} <span class="sverb">was</span> cute<span class="bracket">]</span>.','귀여웠던')+'</p>',
  '나는 귀여운 고양이를 샀다.')+'</div>'
OUT['rp']=pg1(T,p)
# ============ N3 5형식 to부정사 (10/13) ============
T='5형식 - to부정사'
p='<div class="sec-title" style="margin:6px 0 4px">V5</div><div class="frm">'
p+=f'<div class="fr">V5 : {S} + {alive(V)} + {alive("O")} + to + {V} <span class="sg">(C)</span> &nbsp; {red("S → O (V을 시킴)")}</div>'
p+=f'<div class="fr">⇒ {S}는 O에게 to+{V}의 행동을 하게 함 <span class="sg">(시킴)</span></div></div>'
p+=f'<div class="sub2"><span class="circ2">V</span>의 종류</div>'+kl(['Want','Ask','Allow','Expect','Encourage','Need','Like','Force','Order','Advise','Promise','Enable','Consider','Teach','Desire','Get'])
c=''
c+=ex([duo(f'{tg(ms("They"),"S")} {tg(mv("wanted"),"V")}','그들은 원했다'),duo(tg('Syd','O'),'Syd가'),duo(f'to {tg("clean","V")}','청소하기를'),duo('a room.','방을')],'그들은 Syd가 방을 청소하기를 원했다.')
c+=ex([duo(f'{tg(ms("정빈"),"S")} {tg(mv("asked"),"V")}','정빈은 요청했다'),duo(tg('효민','O'),'효민에게'),duo(f'to {tg("be","V")}','~이기를'),duo(f'{tg("quiet","C(a)")}.','조용한')],'정빈은 효민에게 조용히 해 달라고 부탁했다.')
c+=ex([duo(f'{tg(ms("Jane"),"S")} {tg(mv("forced"),"V")}','Jane은 강요했다'),duo(tg('Syd','O'),'Syd에게'),duo(f'to {tg("buy","V")}','사도록'),duo('more food.','더 많은 음식을')],'Jane은 Syd에게 음식을 더 사도록 강요했다.')
c+=ex([duo(f'{tg(ms("A girl"),"S")} {tg(mv("encouraged"),"V")}','한 소녀가 격려했다'),duo(tg('two students','O'),'두 학생을'),duo(f'to {tg("study","V")}','공부하도록'),duo('math hard.','수학을 / 열심히')],'한 소녀가 두 학생이 수학을 열심히 공부하도록 격려했다.')
p+=c
OUT['tv']=pg1(T,p)
# ============ N4 5형식 사역동사 (10/13) ============
T='5형식 - 사역동사'
p='<div class="sec-title" style="margin:6px 0 4px">V5 <span class="sg" style="font-size:.7em">사역 V</span></div><div class="frm">'
p+=f'<div class="fr">V5 : {S} + {V} + {alive("O")} + <span class="xto">to</span> + {V} <span class="sg">(C)</span> &nbsp; {red("S가 O에게 V를 시킴")}</div></div>'
p+=f'<div class="sub2"><span class="circ2">V</span>의 종류</div><div class="vbox"><div class="vr"><span class="mvlist" style="font-size:.95em"><span>make</span><span>let</span><span>have</span></span> + {alive("O")} + <span class="xto">to</span> + {V} {red("(생략 필수)")}</div>'
p+=f'<div class="vr">help + {alive("O")} + <span class="mvlist" style="font-size:.95em"><span><span class="xto">to</span> + {V} {red("(생략 가능)")}</span><span>to + {V}</span></span></div></div>'
c=''
c+=ex([duo(f'{tg(ms("They"),"S")} {tg(mv("made"),"V")}','그들은 시켰다'),duo(tg('Syd','O'),'Syd에게'),duo(f'{xto()} {tg("study","V")}','공부하도록'),duo('English hard.','영어를 / 열심히')],'그들은 Syd가 영어를 열심히 공부하게 했다.')
c+=ex([duo(f'{tg(ms("She"),"S")} {tg(mv("let"),"V")}','그녀는 허락했다'),duo(tg('a man','O'),'한 남자가'),duo(f'{xto()} {tg("write","V")}','쓰도록'),duo('a letter.','편지를')],'그녀는 한 남자가 편지를 쓰게 했다.')
c+=ex([duo(f'{tg(ms("I"),"S")} {tg(mv("have"),"V")}','나는 시킨다'),duo(tg('her','O'),'그녀에게'),duo(f'{xto()} {tg("check","V")}','확인하도록'),duo('a bag.','가방을')],'나는 그녀가 가방을 확인하게 시킨다.')
p+=c
p+=f'<div class="dnote" style="margin:0 0 6px 38px">to + V 생략 필수</div>'
p+=ex([duo(f'{tg(ms("Some friends"),"S")} {tg(mv("helped"),"V")}','몇몇 친구들이 도왔다'),duo(tg('a man','O'),'한 남자를'),duo(choice(f'to <u>drink</u>','<u>drink</u>'),'마시도록'),duo('water.','물을')],'몇몇 친구들이 한 남자가 물을 마시도록 도왔다.')
p+=f'<div class="dnote" style="margin:0 0 0 38px">to + V / {xto()}+V (생략 가능)</div>'
OUT['sa']=pg1(T,p)
# ============ N5 일반 5형식 (10/8) ============
T='일반 5형식'
nn=lambda x: f'<span class="ab">{x}</span>'
p='<div class="sec-title" style="margin:6px 0 2px">영어의 생략규칙 4가지</div><div class="frm">'
p+='<div class="fr"><span class="circ2" style="display:inline-block;border:2px solid var(--ink);border-radius:50%;padding:0 7px;font-size:.75em">1</span> 같은 단어 생략</div>'
p+='<div class="fr"><span class="circ2" style="display:inline-block;border:2px solid var(--ink);border-radius:50%;padding:0 7px;font-size:.75em">2</span> 뜻이 없는 단어는 생략 가능</div>'
p+=f'<div class="fr"><span class="circ2" style="display:inline-block;border:2px solid var(--ink);border-radius:50%;padding:0 7px;font-size:.75em">3</span> be{V}는 뜻이 없다 <span class="sg">(main {V}일 때는 생략 불가)</span> &nbsp;{red("→ ②")}</div>'
p+=f'<div class="fr"><span class="circ2" style="display:inline-block;border:2px solid var(--ink);border-radius:50%;padding:0 7px;font-size:.75em">4</span> {nn("ad")} 위치는 생략 가능 <span class="sg">(부사 · 꾸밈)</span></div></div>'
p+='<div class="sec-title" style="margin:10px 0 2px">V5</div><div class="frm">'
p+=f'<div class="fr">V5 : {S} + {V} + {alive("O")} + <b>C</b> {red("C ⇒ n / a 둘 다 사용 가능")}</div>'
p+=f'<div class="fr">V5 = V3 + V2 &nbsp;</div><div class="fr"><span class="sg">V3 : {S} + {V} + O &nbsp;(S ≠ O)</span></div><div class="fr"><span class="sg">V2 : O + be{V} + C &nbsp;(O = C)</span></div></div>'
p+='<div class="ex t1" style="margin-top:2px"><span class="ex-mark">ex)</span>'
p+=merge(f'{tg("Syd","S")} {tg("colored","V")} {tg("a wall","O")}.',f'{tg("A wall","S")} {tg("was","be V")} {tg("red","C(a)")}.')
p+=f'<div class="exline" style="font-size:23px;font-weight:500;margin:8px 0 2px 10px">Syd colored a wall <span class="stk">a wall</span> <span class="stk">was</span> red.</div><div class="cap" style="margin:0 0 0 10px">① 같은 단어 생략 · ③ be V 생략</div><div class="mg-arrow">⇒</div>'
p+='<p class="flow">'+duo(f'{tg(ms("Syd"),"S")} {tg(mv("colored"),"V")}','Syd는 칠했다')+duo(tg('a wall','O'),'벽을')+duo(f'{tg("red","C(a)")}.','빨갛게')+'</p><div class="natural">Syd는 벽을 빨갛게 칠했다.</div></div>'
pa=pg1(T,p)
p='<div class="sub2"><span class="circ2">V</span>의 종류</div><div class="vbox">'
p+=f'<div class="vr"><b class="k">n / a</b> think · make · consider</div>'
p+=f'<div class="vr"><b class="k">n</b> elect · name · call</div>'
p+=f'<div class="vr"><b class="k">a</b> paint · color · keep</div></div>'
def c5(a,b): return f'<span class="chs">[ {a} <span class="slash">/</span> {b} ]</span>'
p+=ex([duo(f'{tg(ms("I"),"S")} {tg(mv("thought"),"V")}','나는 생각했다'),duo(tg('a man','O'),'한 남자를'),duo(c5(f'a student {nn("n")}',f'sick {nn("a")}'),'학생이라고 / 아프다고')],'나는 한 남자가 학생이라고 / 아프다고 생각했다.')
p+=ex([duo(f'{tg(ms("Jane"),"S")} {tg(mv("made"),"V")}','Jane은 만들었다'),duo(tg('Syd','O'),'Syd를'),duo(c5(f'a teacher {nn("n")}',f'stupid {nn("a")}'),'선생님으로 / 멍청하게')],'Jane은 Syd를 선생님으로 / 멍청하게 만들었다.')
p+=ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("elected"),"V")}','Syd는 뽑았다'),duo(tg('효민','O'),'효민을'),duo(f'{tg("a president","C(n)")}.','회장으로')],'Syd는 효민을 회장으로 뽑았다.')
p+=ex([duo(f'{tg(ms("The man and his friend"),"S")} {tg(mv("called"),"V")}','그 남자와 그의 친구는 불렀다'),duo(tg('a dog','O'),'개를'),duo(f'{tg("덕구","C(n)")}.','덕구라고')],'그 남자와 그의 친구는 개를 덕구라고 불렀다.')
p+=ex([duo(f'{tg(ms("They"),"S")} {tg(mv("painted"),"V")}','그들은 칠했다'),duo(tg('a car','O'),'차를'),duo(f'{tg("blue","C(a)")}.','파랗게')],'그들은 차를 파랗게 칠했다.')
p+=ex([duo(f'{tg(ms("We"),"S")} {tg(mv("kept"),"V")}','우리는 유지했다'),duo(tg('her','O'),'그녀를'),duo(f'{tg("safe","C(a)")}.','안전하게')],'우리는 그녀를 안전하게 지켰다.')
pb=pg1(T,p)
OUT['g5']=pa.replace('</div>\n','</div>\n',1)+pb
# ============ N6 형식 V1,V2,V3 (날짜 미정) ============
T='형식 (V1, V2, V3)'
def hd(t): return f'<div class="sec-title" style="margin:6px 0 2px">{t}</div>'
p=hd('형식 ⇒ 문장의 구조')
p+=f'<div class="note" style="margin:0 0 4px 38px;font-size:20px;color:var(--ink);font-weight:700">{nn("n")} / {nn("V")} / {nn("a")} ⇒ 형식을 구성<br>{nn("ad")} 위치 ⇒ ① 꾸밈 ② 생략 가능 <span class="sg">(형식을 구성하지 않는다)</span></div>'
p+=f'<div class="sub2" style="margin-bottom:6px">V1 :</div><div class="frm" style="margin-bottom:18px"><div class="fr">{tg(S,"n")} + {V} + <span class="wstack"><span class="tag">ad</span>(P + n)</span> {red("⇒ S의 이동 / 위치")}</div></div>'
p+=f'<div class="sub2"><span class="circ2">V</span>의 종류</div><div class="vbox">'
p+=f'<div class="vr"><b class="k">(1) 이동</b> V : Go · Come · Walk · Run · Move · Fly · Depart + Jog · Drive …<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;P : To · From · Along · Over · Across · Around · Into · Down · Out · Away …</div>'
p+=f'<div class="vr"><b class="k">(2) 위치</b> V : Sit · Stand · Sleep · Lie · Die · Arrive · Stay + Stick · Study …<br>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;P : In · On · At · Under · Above · Below · Next to · By · Beside · Behind · After · Before …</div></div>'
p+=ex([duo(f'{ms("지원")} {tg(mv("walk"),"V")}','지원은 걷는다'),duo(f'{tg("along","p")} the street.','길을 따라')],'지원은 길을 따라 걷는다.')
p+=ex([duo(f'{ms("They")} {tg(mv("moved"),"V")}','그들은 이동했다'),duo(f'{tg("across","p")} the bridge.','다리를 가로질러')],'그들은 다리를 가로질러 이동했다.')
p+=ex([duo(f'{ms("Syd")} {tg(mv("arrived"),"V")}','Syd는 도착했다'),duo(f'{tg("next to","p")} the town.','마을 옆에')],'Syd는 마을 옆에 도착했다.')
p+=ex([duo(f'{ms("She")} {tg(mv("slept"),"V")}','그녀는 잤다'),duo(f'{tg("under","p")} the bed.','침대 아래에')],'그녀는 침대 아래에서 잤다.')
f1=pg1(T,p)
p=hd('V2')+f'<div class="frm"><div class="fr">V2 : {S} + {V} + <b>C</b> &nbsp;<span class="sg">C = S (같은 대상)</span> {red("⇒ S를 설명")}</div>'
p+=f'<div class="fr">{nn("n")} = 이름 / 직업 / 수 관련 표현 &nbsp; {nn("a")} = 감정 / 상태 / 상황</div></div>'
p+=f'<div class="sub2"><span class="circ2">V</span>의 종류</div><div class="vbox"><div class="vr">be{V} &nbsp;(am · are · is) ⇒ 아무 의미가 ✕ <span class="sg">(linking {V})</span></div><div class="vr">{V}<sub>2</sub> ({nn("a")}) ⇒ look · feel · get · stay · remain · keep</div></div>'
p+=ex([duo(f'{ms("Syd")} {tg(mv("stayed"),"V")}','Syd는 머물렀다'),duo(f'{tg("foolish","C(a)")}.','어리석은 상태로')],'Syd는 어리석은 상태로 있었다.')
p+=ex([duo(f'{ms("He")} {tg(mv("looks"),"V")}','그는 보인다'),duo(f'{tg("fat","C(a)")}.','뚱뚱한')],'그는 뚱뚱해 보인다.')
f2=pg1(T,p)
p=hd('V3')+f'<div class="frm"><div class="fr">V3 : {tg(S,"n")} + {V} + {tg("O","n")} &nbsp;<span class="sg">(S ≠ O)</span> </div><div class="fr">{red("⇒ S는 O에게 (직접적 / 간접적)으로 영향을 끼친다")}</div>'
p+=f'<div class="fr">{S} : 행동을 하는 대상 &nbsp;&nbsp; O : 행동을 받는 대상</div></div>'
p+=f'<div class="tbl"><div class="th">action {V} <span class="sg">(직접적)</span></div><div class="th">non-action {V} <span class="sg">(간접적)</span></div>'
p+=f'<div>① 시각적<br>② 횟수 표기 가능<br>⇒ <b>진행형 가능</b><br>be{V} + {V}-ing (O)<br><span class="sg">ex) Eat · Drink · Study · Go · Run · Hit …</span></div>'
p+=f'<div>① 비시각적<br>② 1회성 행동<br>⇒ <b>진행형 불가</b><br>be{V} + {V}-ing (X)<br><span class="sg">ex) Have · Own · Hate · Like · Love · Believe</span></div></div>'
p+=ex([duo(f'{ms("Syd")} {tg(mv("studies"),"V")}','Syd는 공부한다'),duo('history.','역사를')],'Syd는 역사를 공부한다.')
p+=ex([duo(f'⇒ {ms("Syd")} {tg(mv("is studying"),"V")}','Syd는 공부하고 있다'),duo(f'history {red("(O)")}','역사를')],'Syd는 역사를 공부하고 있다.')
p+=ex([duo(f'{ms("Syd")} {tg(mv("likes"),"V")}','Syd는 좋아한다'),duo('a cat.','고양이를')],'Syd는 고양이를 좋아한다.')
p+=ex([duo(f'⇒ {ms("Syd")} {tg(mv("is liking"),"V")}','Syd는 좋아하고 있다'),duo(f'a cat {red("(X)")}','고양이를')],'(좋아하고 있다는 진행형은 쓰지 않는다)')
f3=pg1(T,p)
OUT['fm']=f1+f2+f3

rt=lambda w,t: f'<span class="wstack"><span class="tag rt">{t}</span>{w}</span>'
# ============ N7 Be V / 일반 V (미지정) ============
T='Be <span class="circ">V</span> / 일반 <span class="circ">V</span>'
cc=lambda a,b: c5(a,b)
def aa(x): return f'<span class="ab" style="font-size:.6em">{x}</span>'
p=hd('Be V')+f'<div class="frm"><div class="fr"><b>평서문</b> : {S} + be{V} + <b>C</b> <span class="sg">({nn("n")} / {nn("a")})</span></div>'
p+=f'<div class="fr"><b>부정문</b> : {S} + <span class="rwave" style="text-decoration-color:var(--ink)">be{V} + not</span> + <b>C</b> <span class="sg">({nn("n")} / {nn("a")})</span> &nbsp; <span class="sg">am not · aren\'t · isn\'t</span></div>'
p+=f'<div class="fr"><b>의문문</b> : <span class="rwave" style="text-decoration-color:var(--ink)">Be{V}</span> + {S} + <b>C</b> + ? <span class="sg">({nn("n")} / {nn("a")})</span></div></div>'
bt=lambda x: tg(mv(x),'be V')
p+=ex([duo(f'{tg(ms("I"),"S")} {bt("am")}','나는 ~이다'),duo(c5(f'a doctor {aa("n")}',f'happy {aa("a")}')+'.','의사 / 행복한')],'나는 의사이다 / 행복하다.')
p+=ex([duo(f'{tg(ms("Syd"),"S")} {bt("is")}','Syd는 ~이다'),duo(c5(f'a teacher {aa("n")}',f'sick {aa("a")}')+'.','선생님 / 아픈')],'Syd는 선생님이다 / 아프다.')
p+=ex([duo(f'{tg(ms("They"),"S")} {bt("aren\'t")}','그들은 ~이 아니다'),duo(c5(f'students {aa("n")}',f'kind {aa("a")}')+'.','학생들 / 친절한')],'그들은 학생이 아니다 / 친절하지 않다.')
p+=ex([duo(f'{tg(ms("She"),"S")} {bt("isn\'t")}','그녀는 ~이 아니다'),duo(c5(f'a farmer {aa("n")}',f'bored {aa("a")}')+'.','농부 / 지루해하는')],'그녀는 농부가 아니다 / 지루해하지 않는다.')
p+=ex([duo(f'{bt("Are")} {tg(ms("you"),"S")}','~이니 / 너는'),duo(f'{tg("sleepy","C(a)")}?','졸린')],'너는 졸리니?')
p+=ex([duo(f'{bt("Is")} {tg(ms("Syd"),"S")}','~이니 / Syd는'),duo(f'{tg("18","C(n)")}? <span class="sg">(나이)</span>','18살')],'Syd는 18살이니?')
b1=pg1(T,p)
p=hd('일반 V')+'<div class="frm">'
p+=f'<div class="fr"><b>평서문</b> : {S} + {V}</div><div class="fr" style="margin-left:18px">{S}가 3인칭 단수이면 \'{V}s\' 형태로 사용<br>{S}가 1인칭 / 2인칭 / 복수이면 \'{V}\' 형태로 사용</div>'
p+=f'<div class="fr"><b>부정문</b> : {S} + <span class="rwave" style="text-decoration-color:var(--ink)">do / does / did + not</span> + <span class="wstack"><span class="tag rt">원형</span>{V}</span></div>'
p+=f'<div class="fr" style="margin-left:18px;font-size:20px">do : 1인칭 / 2인칭 / 복수 {S}<br>does : 3인칭 단수 {S}<br>did : 문장의 시제가 과거일 때 사용</div>'
p+=f'<div class="fr"><b>의문문</b> : <span class="rwave" style="text-decoration-color:var(--ink)">Do / Does / Did</span> <span class="sg">(조동사)</span> + {S} + <span class="wstack"><span class="tag rt">원형</span>{V}</span> + ?</div></div>'
p+=ex([duo(f'{tg(ms("I"),"S")} {tg(mv("go"),"V")}','나는 간다'),duo('to school.','학교에')],'나는 학교에 간다.')
p+=ex([duo(f'{tg(ms("She"),"S")} {tg(mv("goes"),"V")}','그녀는 간다'),duo('to the park.','공원에')],'그녀는 공원에 간다.')
p+=ex([duo(f'{tg(ms("Jane"),"S")} {tg(wv("doesn\'t"),"m.v")} {tg(mv("eat"),"V")}','Jane은 먹지 않는다'),duo('hamburgers.','햄버거를')],'Jane은 햄버거를 먹지 않는다.')
p+=ex([duo(f'{tg(ms("Two guys"),"S")} {rt(wv("didn\'t"),"과거")} {tg(mv("climb"),"V")}','두 남자는 오르지 않았다'),duo('a tree.','나무를')],'두 남자는 나무에 오르지 않았다.')
p+=ex([duo(f'{tg(wv("Do"),"m.v")} {tg(ms("you"),"S")} {tg(mv("like"),"V")}','너는 좋아하니'),duo('Syd?','Syd를')],'너는 Syd를 좋아하니?')
p+=ex([duo(f'{tg(wv("Does"),"m.v")} {tg(ms("he"),"S")} {tg(mv("teach"),"V")}','그는 가르치니'),duo('children?','아이들을')],'그는 아이들을 가르치니?')
p+=f'<div class="dnote" style="margin:2px 0 0 38px">do / does / did를 사용하면 {V}는 원형</div>'
b2=pg1(T,p)
OUT['bv']=b1+b2

# ============ 4형식 / 4형식 같은 3형식 (미지정) ============
def o1(w): return tg(w,'O1')
def o2(w): return tg(w,'O2')
S1=lambda w: tg(ms(w),'S')
V1=lambda w: tg(mv(w),'V')
T='4형식'
p=hd('V4')+f'<div class="frm"><div class="fr"><b>V4</b> : {S} + {V} + <b>O1</b> <span class="sg">(alive)</span> + <b>O2</b> <span class="sg">(stuff)</span> &nbsp;<span class="sg">({nn("n")} / {nn("n")})</span></div>'
p+=f'<div class="fr">{red("⇒ S는 O1(alive)에게 O2(stuff)를 전달한다")}</div></div>'
p+=hd('V의 종류')+kl(['Give','Throw','Send','Bring','Deliver','Show','Buy','Make','Offer','Hand','Cook','Bake','Get','…'])
p+=ex([duo(f'{S1("I")} {V1("give")}','나는 준다'),duo(o1('정빈'),'정빈에게'),duo(f'{o2("some money")}.','약간의 돈을')],'나는 정빈에게 약간의 돈을 준다.')
p+=ex([duo(f'{S1("정빈")} {V1("bought")}','정빈은 사 줬다'),duo(o1('his sister'),'그의 자매에게'),duo(f'{o2("a cat")}.','고양이를')],'정빈은 그의 자매에게 고양이를 사 줬다.')
p+=ex([duo(f'{S1("They")} {V1("cooked")}','그들은 요리해 줬다'),duo(o1('Syd'),'Syd에게'),duo(f'{o2("pasta")}.','파스타를')],'그들은 Syd에게 파스타를 요리해 줬다.')
p+=ex([duo(f'{S1("정빈")} {V1("sent")}','정빈은 보냈다'),duo(o1('his father'),'그의 아버지에게'),duo(f'{o2("a letter")}.','편지를')],'정빈은 그의 아버지에게 편지를 보냈다.')
OUT['v4']=pg1(T,p)

T='4형식 같은 3형식 <span class="sg" style="font-size:.5em">V3 (V4)</span>'
p=hd('V4 → V3')+f'<div class="frm"><div class="fr"><b>V4</b> : {S} + {V} + <b>O1</b> <span class="sg">(alive)</span> + <b>O2</b> <span class="sg">(stuff)</span></div>'
p+=f'<div class="fr">⇒ <b>V3</b> (V4) : {S} + {V} + <b>O2</b> <span class="sg">(stuff)</span> + <b>P</b> + <b>O1</b> <span class="sg">(alive)</span> &nbsp;<span class="sg">(O1과 O2 자리가 바뀜)</span></div></div>'
p+=hd('P의 종류 (V에 따라 결정)')
p+='<div class="frm">'
p+=f'<div class="fr"><b>To</b> : Send · Give · Throw · Teach · Tell · Show · Offer <span class="sg">(제공하다)</span></div>'
p+=f'<div class="fr"><b>For</b> : Make · Cook · Buy · Bake · Get · Build · Grant <span class="sg">(수여하다)</span></div>'
p+=f'<div class="fr"><b>Of</b> : Ask · Require · Inquire</div></div>'
b1=pg1(T,p)
RB=lambda w: f'<span class="rbox">{w}</span>'
def pair(a,b,c,d,e,f,g,h,nat1,nat2):
    pass
def conv(sv,s1,w1,o1w,o2w,s2,w2,o1x,o2x,pp,k1,k2,k3,k4,n1,n2):
    r=ex([duo(f'{S1(s1)} {tg(mv(w1),"V")}',k1),duo(o1(o1w),k2),duo(f'{o2(o2w)}.',k3)],n1)
    r+=ex([duo(f'⇒ {S1(s1)} {tg(mv(w1),"V")}',k1),duo(o2(o2x),k3),duo(f'{tg(RB(pp),"P")}',pp.upper()+'(전치사)'),duo(f'{o1(o1x)}.',k2)],n2)
    return r
p=hd('To')
p+=conv(0,'Syd','gave','his friend','a box','','', 'his friend','a box','to','Syd는 줬다','그의 친구에게','상자를','','Syd는 그의 친구에게 상자를 줬다.','Syd는 상자를 그의 친구에게 줬다.')
p+=conv(0,'I','show','her','a desk','','','her','a desk','to','나는 보여 준다','그녀에게','책상을','','나는 그녀에게 책상을 보여 준다.','나는 책상을 그녀에게 보여 준다.')
p+=hd('For')
p+=conv(0,'They','made','a girl','a new chair','','','a girl','a new chair','for','그들은 만들어 줬다','소녀에게','새 의자를','','그들은 소녀에게 새 의자를 만들어 줬다.','그들은 새 의자를 소녀를 위해 만들어 줬다.')
p+=conv(0,'Jane','got','her','some bread','','','her','some bread','for','Jane은 구해 줬다','그녀에게','약간의 빵을','','Jane은 그녀에게 약간의 빵을 구해 줬다.','Jane은 약간의 빵을 그녀를 위해 구해 줬다.')
p+=hd('Of')
p+=conv(0,'She','asked','her friend','a question','','','her friend','a question','of','그녀는 물었다','그녀의 친구에게','질문을','','그녀는 그녀의 친구에게 질문을 했다.','그녀는 그녀의 친구에게 질문을 했다.')
p+=ex([duo(f'{S1("정빈")} {tg(mv("inquired"),"V")}','정빈은 물었다'),duo(o2('the quiz'),'퀴즈를'),duo(f'{tg(RB("of"),"P")}','OF(전치사)'),duo(f'{o1("Syd")}.','Syd에게')],'정빈은 Syd에게 퀴즈를 물었다.')
OUT['v3x']=b1+pg1(T,p)

# ============ 의문사 where / what (초6A 10/27) ============
S1=lambda w: tg(ms(w),'S')
V1=lambda w: tg(mv(w),'V')
O_=lambda w: tg(w,'O')
RB=lambda w: f'<span class="rbox">{w}</span>'
# Where
T='의문사 Where'
p=hd('Be <span class="circ">V</span>')+f'<div class="frm"><div class="fr"><b>Be V</b> ⇒ <b>Where</b> + be{V} + <b>C</b> <span class="sg">({nn("n")})</span></div><div class="fr">{red("Where는 S 역할")}</div></div>'
for w,b,n,k1,k2,nat in [('is','my car','car','어디에 있니','나의 차가','내 차는 어디에 있니?'),('are','the friends','f','어디에 있니','그 친구들이','그 친구들은 어디에 있니?'),('was','his jacket','j','어디에 있었니','그의 재킷이','그의 재킷은 어디에 있었니?')]:
    p+=ex([duo(f'{tg(ms("Where"),"S")} {tg(mv(w),"be V")}',k1),duo(f'{tg(b,"n")}?',k2)],nat)
w1=pg1(T,p)
p=hd('일반 <span class="circ">V</span>')+f'<div class="frm"><div class="fr"><b>일반 V</b> ⇒ <b>Where</b> + {RB("do / does / did")} + {S} + <span class="wstack"><span class="tag rt">원형</span>{V}</span> + <b>O</b> + ?</div></div>'
def gx(d,s,v,o,k1,k2,k3,nat):
    return ex([duo(f'{tg("Where","ad")} {RB(d)}',k1),duo(f'{tg(ms(s),"S")} {tg(mv(v),"V")}',k2),duo(f'{tg(o,"O")}?',k3)],nat)
p+=gx('do','you','study','English','어디서 / 하니','너는 공부한다','영어를','너는 어디서 영어를 공부하니?')
p+=gx('does','지명','throw','a ball','어디서 / 하니','지명는 던진다','공을','지명은 어디서 공을 던지니?')
p+=gx('did','they','play','baseball','어디서 / 했니','그들은 한다','야구를','그들은 어디서 야구를 했니?')
p+=gx('does','지원','watch','a play','어디서 / 하니','지원은 본다','연극을','지원은 어디서 연극을 보니?')
p+=f'<div class="dnote" style="margin:6px 0 0 38px">{red("Where는")} {nn("ad")} {red("이다 (형식에 포함이 X)")}</div>'
OUT['wh']=w1+pg1(T,p)
# What
T='의문사 What'
p=hd('<span class="circ">m.v</span>')+f'<div class="frm"><div class="fr"><b>m.v</b> ⇒ {nn("O")} 자리 : <b>What</b> + <span class="ab">m.v</span> + {S} + {V} + ?</div></div>'
def wx(m,s,v,rest,k,k2,nat):
    return ex([duo(f'{tg("What","O")} {tg(wv(m),"m.v")}',k),duo(f'{tg(ms(s),"S")} {tg(mv(v),"V")}'+rest+'?',k2)],nat)
p+=wx('can','I','do',' for you','무엇을 / 할 수 있니','내가 한다 / 너를 위해','내가 너를 위해 무엇을 할 수 있니?')
p+=wx('should','Syd','play','','무엇을 / 해야 하니','Syd는 하며 논다','Syd는 무엇을 하며 놀아야 하니?')
p+=wx('could','she','buy','','무엇을 / 할 수 있었니','그녀는 산다','그녀는 무엇을 살 수 있었니?')
OUT['wt']=pg1(T,p)

# ============ 현재분사/과거분사 (중3 B반 10/27) ============
head=head.replace('</head>','''<style>
.ar{position:relative;display:inline-block;white-space:nowrap}
.ar .nw{position:relative}
.ar:has(.tag) .lab{top:calc(100% + 68px) !important}
.ar .lab{position:absolute;left:50%;transform:translateX(-50%);top:calc(100% + 44px);font-size:17px;font-weight:700;color:#C0392B;font-family:"Gaegu","Noto Sans KR",sans-serif;white-space:nowrap}
.ar-svg{position:absolute;left:0;top:0;overflow:visible;pointer-events:none}
.cross{text-decoration:line-through;text-decoration-color:#C0392B;text-decoration-thickness:2.5px}
</style></head>''',1)
def phr(art,part,noun,d,lab=''):
    l=f'<span class="lab">{lab}</span>' if lab else ''
    return f'<span class="ar" data-d="{d}">{(art+" ") if art else ""}<span class="pt wave">{part}</span> <span class="nw">{noun}{l}</span>.</span>'
def duo2(en,kr,pad=60): return f'<span class="duo"><span class="en" style="padding-bottom:{pad}px !important">{en}</span><span class="kr">{kr}</span></span>'
def px(art,part,noun,d,kr,lab=''):
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(phr(art,part,noun,d,lab),kr,88 if lab else 46)}</p></div>\n'
T='<현재분사 / 과거분사>'.replace('<','').replace('>','')
T='현재분사 / 과거분사'
p=f'<div class="frm"><div class="fr"><b>현재분사</b> ⇒ 행동을 <span class="wave">직접함</span></div><div class="fr"><b>과거분사</b> ⇒ 행동을 <span class="wave">받음</span></div><div class="fr">{red("⇒ 시제를 말하는 것이 아님")}</div></div>'
p+=hd('① 동작을 기반으로 사용하는 <span class="circ">V</span>')
p+=kl(['Run','Cook','Dance','Fly','Break','Ring','Drive','Roll','Sleep','Swim','Write','Sign','Say','…'])
p+=f'<div class="frm"><div class="fr"><b>A / the</b> + {V}-ing <span class="sg">(a)</span> + {nn("n")} <span class="sg">(alive / stuff)</span> ⇒ {red("행동을 직접함")}</div></div>'
for a,pt,n,k in [('The','cooking','boy','요리하는 / 소년'),('The','running','dog','달리는 / 개'),('A','dancing','girl','춤추는 / 소녀'),('A','flying','car','나는 / 차'),('','sleeping','people','자고 있는 / 사람들'),('The','rolling','stone','구르는 / 돌')]:
    p+=px(a,pt,n,'b',k)
p+=f'<div class="frm"><div class="fr"><b>A / the</b> + {V}ed <span class="sg">(a)</span> + {nn("n")} <span class="sg">(alive / stuff)</span> ⇒ {red("행동을 받음")}</div></div>'
for a,pt,n,k in [('The','cooked','food','요리된 / 음식'),('A','written','novel','쓰인 / 소설'),('The','signed','paper','서명된 / 서류'),('A','broken','window','깨진 / 창문'),('The','said','word','말해진 / 단어'),('A','moved','box','옮겨진 / 상자')]:
    p+=px(a,pt,n,'f',k)
fp=p
p=hd('② 감정을 기반으로 사용하는 <span class="circ">V</span>')
p+=kl(['Surprise','Interest','Bore','Shock','Satisfy','Disappoint','Amaze','…'])
p+=f'<div class="frm"><div class="fr"><b>A / the</b> + {V}-ing <span class="sg">(a)</span> + {nn("n")} <span class="sg">(alive / stuff)</span> ⇒ {red("외부적 평가")}</div></div>'
for a,pt,n,k in [('A','boring','game','지루한 / 게임'),('An','interesting','sport','흥미로운 / 스포츠'),('The','amazing','guy','놀라운 / 남자'),('The','disappointing','girl','실망스러운 / 소녀'),('The','shocking','movie','충격적인 / 영화'),('The','surprising','music','놀라운 / 음악')]:
    p+=px(a,pt,n,'f',k,'평가')
p+=f'<div class="frm"><div class="fr"><b>A / the</b> + {V}ed <span class="sg">(a)</span> + {nn("n")} <span class="sg">(alive / <span class="cross">stuff</span>)</span> ⇒ {red("내적 감정")}</div></div>'
for a,pt,n,k in [('The','bored','girl','지루해하는 / 소녀'),('An','interested','man','관심 있는 / 남자'),('The','satisfied','person','만족한 / 사람'),('A','disappointed','guy','실망한 / 남자'),('The','amazed','woman','놀란 / 여자'),('The','surprised','worker','놀란 / 노동자')]:
    p+=px(a,pt,n,'f',k,'감정')
ARRJS='<script>window.drawArr=function(){document.querySelectorAll(".ar-svg").forEach(e=>e.remove());document.querySelectorAll(".ar").forEach(a=>{if(!a.querySelector(".pt")||!a.querySelector(".nw"))return;const R=a.getBoundingClientRect(),pe=a.querySelector(".pt"),ne=a.querySelector(".nw"),p=pe.getBoundingClientRect(),n=ne.getBoundingClientRect();const tbs=[...a.querySelectorAll(".tag")].map(t=>t.getBoundingClientRect().bottom);const y=Math.max(p.bottom,n.bottom,...tbs)-R.top+(tbs.length?4:7);const lb=a.querySelector(".lab");if(lb){lb.style.setProperty("top",(y+27-(n.top-R.top))+"px","important");}const f=a.dataset.d==="f";const mod=f?pe:ne;const mr=mod.getBoundingClientRect();const mt=[...mod.querySelectorAll(".tag")].map(t=>t.getBoundingClientRect());const sy=(mt.length?Math.max(...mt.map(t=>t.bottom))+3:mr.bottom+3)-R.top;const sx=(mt.length?(mt[0].left+mt[0].width/2):(mr.left+mr.width/2))-R.left;const x2=f?(n.left+n.width*0.5-R.left):(p.left+p.width/2-R.left);const tr=Math.sign(x2-sx)||1;const h=a.dataset.h||"A";const V={A:[20,26,38,11],B:[10,28,40,11],C:[30,24,36,12],D:[16,30,45,10]}[h];const E=[x2,y+3];const c2=[x2-tr*V[0],E[1]+V[1]];const ang=Math.atan2(c2[1]-E[1],c2[0]-E[0]);const arm=t=>{const a2=ang+t*V[2]*Math.PI/180;return [E[0]+V[3]*Math.cos(a2),E[1]+V[3]*Math.sin(a2)];};const A1=arm(1),A2=arm(-1);const d=`M${sx} ${sy} C${sx} ${y+34} ${c2[0]} ${c2[1]+6} ${E[0]+Math.cos(ang)*0} ${E[1]}`;a.insertAdjacentHTML("beforeend",`<svg class="ar-svg" width="${R.width+60}" height="${R.height+80}" style="overflow:visible"><path d="${d}" fill="none" stroke="#C0392B" stroke-width="2.3" stroke-linecap="round"/><path d="M${A1[0]} ${A1[1]} L${E[0]} ${E[1]} L${A2[0]} ${A2[1]}" fill="none" stroke="#C0392B" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"/></svg>`)});};document.fonts.ready.then(()=>setTimeout(window.drawArr,150));</script>'
OUT['pp']=pg1(T,fp+p)+ARRJS

# ============ to + (V)(ad) 부사적 용법 3종류 (초5A) ============
def tt(extra=''): return f'to-v (<span class="circ">ad</span>){extra}'
def row(en,kr,nat,pad=46): return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{en}</p><div class="natural">{nat}</div></div>\n'
TV=lambda w: tg(f'<span class="wave">{w}</span>','to-v(ad)')
# A 목적
T=tt(' - 목적')
p=f'<div class="frm"><div class="fr"><b>목적</b> : ~하기 위해서 ⇒ to + {V} <span class="sg">(ad)</span></div><div class="fr">{red("문장의 형식에 포함되지 않음")}</div></div>'
p+=f'<div class="frm"><div class="fr">To + {V}, {S} + {V} ⇒ {S} + {V} + to + {V}</div><div class="fr">In order to + {V}, {S} + {V} ⇒ {S} + {V} + (in order) to + {V}</div></div>'
p+=ex([duo(TV('To meet')+' my friend,','내 친구를 만나기 위해서'),duo(f'{tg(ms("you"),"S")} {tg(mv("need"),"V")}','너는 필요하다'),duo(f'{tg("to wash","to-v(n)")} your body first.','씻는 것이 / 네 몸을 / 먼저')],'내 친구를 만나기 위해서 너는 먼저 몸을 씻어야 한다.')
p+=ex([duo(TV('To find')+' a key,','열쇠를 찾기 위해서'),duo(f'{tg(ms("I"),"S")} {tg(mv("turned on"),"V")}','나는 켰다'),duo('the light.','불을')],'열쇠를 찾기 위해서 나는 불을 켰다.')
p+=ex([duo(TV('In order to get up')+' early in the morning,','아침에 일찍 일어나기 위해서'),duo(f'{tg(ms("he"),"S")} {tg(mv("went to bed"),"V")}','그는 잠자리에 들었다'),duo('early.','일찍')],'아침에 일찍 일어나기 위해서 그는 일찍 잠자리에 들었다.')
p+=ex([duo(TV('In order to enter')+' Seoul College,','서울 대학에 들어가기 위해서'),duo(f'{tg(ms("you"),"S")} {tg(wv("must"),"m.v")} {tg(mv("study"),"V")}','너는 공부해야 한다'),duo('math hard.','수학을 / 열심히')],'서울 대학에 들어가기 위해서 너는 수학을 열심히 공부해야 한다.')
OUT['ta']=pg1(T,p)
# B 형용사 수식
T='to-v (<span class="circ">ad</span>) ⇒ (<span class="circ">a</span>) 수식'
def arx(pre,adj,tov,post,kr,nat):
    en=f'<span class="ar" data-d="b">{pre} <span class="pt">{tg(adj,"a")}</span> <span class="nw">{tg(f"<span class=wave>{tov}</span>","ad")}<span class="lab">수식</span></span> {post}</span>'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,kr,90)}</p><div class="natural">{nat}</div></div>\n'
p=f'<div class="frm"><div class="fr" style="padding-bottom:70px !important">{red("*")} {S} + be{V} + <span class="ar" data-d="b"><span class="pt">{nn("a")}</span> + <span class="nw">{tg("to + "+V,"ad")}<span class="lab">수식</span></span></span> ⇒ about <span class="sg">(~에 관하여)</span></div></div>'
p+=hd('<span class="circ">a</span>')
p+=kl(['Happy','Glad','Interesting','Sad','Bored','Angry','Good','Great','Sick','Easy','Hard'])
p+=arx(f'{tg(ms("I"),"S")} {tg(mv("am"),"be V")}','glad','to meet','her.','나는 기쁘다 / 그녀를 만나서','나는 그녀를 만나서 기쁘다.')
p+=arx(f'This game {tg(mv("is"),"be V")}','interesting','to play','.','이 게임은 흥미롭다 / 하기에','이 게임은 하기에 흥미롭다.').replace('</span></span> .','</span></span>.')
p+=arx(f'{tg(ms("He"),"S")} {tg(mv("is"),"be V")}','sad','to hear','the bad news.','그는 슬프다 / 그 나쁜 소식을 들어서','그는 그 나쁜 소식을 들어서 슬프다.')
OUT['tb']=pg1(T,p)+ARRJS
# C 관용적 표현
T=tt('의 관용적 표현 ⇒ 암기')
p=f'<div class="frm"><div class="fr"><b>①</b> live to be {nn("n")} <span class="sg">(나이)</span></div><div class="fr"><b>②</b> grow up to be {nn("n")} <span class="sg">(직업)</span></div><div class="fr"><b>③</b> wake up to be {nn("n")} <span class="sg">(대상)</span></div></div>'
def idi(a,v,rest,k1,nat):
    return ex([duo(f'{tg(ms(a),"S")} {tg(mv(v),"V")}',k1[0]),duo(f'{TV("to be")} {rest}.',k1[1])],nat)
p+=hd('live')
p+=idi('Syd','lived','90',('Syd는 살았다','~이 되기까지 / 90살'),'Syd는 90살까지 살았다.')
p+=idi('She','lived','58',('그녀는 살았다','~이 되기까지 / 58살'),'그녀는 58살까지 살았다.')
p+=f'<div class="dnote" style="margin:0 0 0 38px">{red("나이")}</div>'
p+=hd('grow up')
p+=ex([duo(f'{tg(ms("Syd\'s son"),"S")} {tg(mv("grew up"),"V")}','Syd의 아들은 자랐다'),duo(f'{TV("to be")} a lawyer.','~이 되기까지 / 변호사')],'Syd의 아들은 자라서 변호사가 되었다.')
p+=idi('Jane','grew up','a teacher',('Jane은 자랐다','~이 되기까지 / 선생님'),'Jane은 자라서 선생님이 되었다.')
p+=f'<div class="dnote" style="margin:0 0 0 38px">{red("직업")}</div>'
p+=hd('wake up')
p+=idi('She','woke up','a famous singer',('그녀는 깨어났다','~이 되기까지 / 유명한 가수'),'그녀는 깨어나 보니 유명한 가수가 되어 있었다.')
p+=idi('Jake','woke up','a smart guy',('Jake는 깨어났다','~이 되기까지 / 똑똑한 사람'),'Jake는 깨어나 보니 똑똑한 사람이 되어 있었다.')
p+=f'<div class="dnote" style="margin:0 0 0 38px">{red("대상")}</div>'
OUT['tc']=pg1(T,p)

# ============ 10/28 초5A ============
C=lambda x: f'<span class="circ">{x}</span>'
RBX=lambda w: f'<span class="rbox">{w}</span>'
# --- ③ 형용사적 용법 (n 뒤에 to+V)
T='to-v (<span class="circ">a</span>) ③'
p=f'<div class="frm"><div class="fr"><b>③</b> to + {V} <span class="sg">(a)</span> 뒤에 {nn("n")} 이 나올 때</div></div>'
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">{S} + {V} + <span class="ar" data-d="b"><span class="pt">{C("O")}</span> + <span class="nw">to + {V} <span class="sg">(a)</span><span class="lab">수식</span></span></span> + {nn("n")} <span class="wave sg">추가됨 (설명)</span></div></div>'
p+=hd(f'{C("O")} <span class="sg">(추상 / 관념 n)</span>')
p+=kl(['vision','dream','hobby','habit','way','plan','idea','opinion','…'])
p+=f'<div class="dnote" style="margin:0 0 6px 38px">{red("⇒ 설명이 필요하기 때문에")}</div>'
def adj3(pre,o,tov,n,kr,nat):
    en=f'{pre} <span class="ar" data-d="b"><span class="pt">{tg(o,"n")}</span> <span class="nw">{tg(f"<span class=wave>{tov}</span>","a")}<span class="lab">수식</span></span></span> {RBX(tg(n,"n"))}.'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,kr,90)}</p><div class="natural">{nat}</div></div>\n'
p+=adj3(f'{tg(ms("The man"),"S")} {tg(mv("found"),"V")}','his dream','to build','a tower','그 남자는 찾았다 / 그의 꿈을 / 만드는 / 탑을','그 남자는 탑을 짓는 그의 꿈을 찾았다.')
p+=adj3(f'{tg(ms("Syd"),"S")} {tg(mv("has"),"V")}','a hobby','to play','soccer','Syd는 가지고 있다 / 취미를 / 하는 / 축구를','Syd는 축구를 하는 취미를 가지고 있다.')
p+=adj3(f'{tg(ms("Jack"),"S")} {tg(mv("knows"),"V")}','the way','to drive','a truck','Jack은 안다 / 방법을 / 운전하는 / 트럭을','Jack은 트럭을 운전하는 방법을 안다.')
OUT['tp']=pg1(T,p)+ARRJS

# --- 수식관계 + 부사적 용법 ①②
T='수식 관계 · to-v (<span class="circ">ad</span>)'
p=hd('수식 관계')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">{red("*")} <span class="ar" data-d="f"><span class="pt">{C("a")}</span> + <span class="nw">{C("n")}<span class="lab">수식</span></span></span></div>'
p+=f'<div class="fr" style="padding-bottom:64px !important">{red("*")} <span class="ar" data-d="f"><span class="pt">{C("ad")}</span> + <span class="nw"><span class="wv2">{C("a")} / {C("ad")} / {C("v")} / 문장 전체</span><span class="lab">수식</span></span></span></div></div>'
p+=hd(f'① To + {V} <span class="sg">(ad)</span> 가 {C("a")} 를 꾸미는 경우')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">{S} + be{V} + <span class="ar" data-d="b"><span class="pt">{C("a")}</span> + <span class="nw">to + {V} <span class="sg">(ad)</span><span class="lab">수식</span></span></span> ⇒ about <span class="sg">(~에 대해서)</span></div></div>'
def adv1(sv,adj,tov,post,kr,nat):
    en=f'{sv} <span class="ar" data-d="b"><span class="pt">{tg(adj,"a")}</span> <span class="nw">{tg(f"<span class=wave>{tov}</span>","ad")}<span class="lab">수식</span></span></span> {post}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,kr,90)}</p><div class="natural">{nat}</div></div>\n'
p+=adv1(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")}','happy','to play','sports.','Syd는 ~이다 / 행복한 / 하는 것에 대해서 / 스포츠를','Syd는 스포츠를 해서 행복하다.')
p+=adv1(f'{tg(ms("I"),"S")} {tg(mv("am"),"be V")}','surprised','to meet','a mayor.','나는 ~이다 / 놀란 / 만나서 / 시장님을','나는 시장님을 만나서 놀랐다.')
p+=adv1(f'{tg(ms("민준"),"S")} {tg(mv("is"),"be V")}','glad','to study','history.','민준은 ~이다 / 기쁜 / 공부해서 / 역사를','민준은 역사를 공부해서 기쁘다.')
p+=hd(f'② To + {V} <span class="sg">(ad)</span> 가 목적 <span class="sg">(~하기 위해서)</span>')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important"><span class="ar" data-d="f"><span class="pt wave">To + {V}</span> , <span class="nw">{S} + {V}<span class="lab">위치 변경 가능</span></span></span></div>'
p+=f'<div class="fr" style="padding-bottom:64px !important"><span class="ar" data-d="f"><span class="pt wave">In order to + {V}</span> , <span class="nw">{S} + {V}<span class="lab">위치 변경 가능</span></span></span></div>'
p+=f'<div class="fr">⇒ 목적 <span class="sg">(~하기 위해서)</span></div></div>'
p+=ex([duo(TV('To enter college,')+' ','대학에 들어가기 위해서'),duo(f'{tg(ms("you"),"S")} {tg(wv("have to"),"m.v")} {tg(mv("learn"),"V")}','너는 ~해야 한다 / 배우다'),duo('math a lot.','수학을 / 많이')],f'대학에 들어가기 위해서 너는 수학을 많이 배워야 한다. {red("⇒ 콤마 있음")}')
p+=ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("baked"),"V")}','Syd는 구웠다'),duo('some bread','빵을 좀'),duo(TV('to earn')+' money.','돈을 벌기 위해서')],f'Syd는 돈을 벌기 위해서 빵을 좀 구웠다. {red("⇒ 콤마 없음")}')
p+=ex([duo(TV('In order to arrive')+' at the airport,','공항에 도착하기 위해서'),duo(f'{tg(ms("he"),"S")} {tg(wv("should"),"m.v")} {tg(mv("take"),"V")}','그는 ~해야 한다 / 타다'),duo('a taxi.','택시를')],f'공항에 도착하기 위해서 그는 택시를 타야 한다. {red("⇒ 콤마 있음")}')
p+=ex([duo(f'{tg(ms("They"),"S")} {tg(mv("save"),"V")}','그들은 저축한다'),duo('a lot of money','많은 돈을'),duo(TV('in order to help')+' the poor.','가난한 사람들을 돕기 위해서')],f'그들은 가난한 사람들을 돕기 위해서 많은 돈을 저축한다. {red("⇒ 콤마 없음")}')
OUT['tq']=pg1(T,p)+ARRJS

# ============ 10/28 중1A: to-v (a) ① ② ============
PRD=lambda w: f'<span style="color:#C0392B;font-weight:700">{w}</span>'
REDV='<b class="v" style="color:#C0392B">V</b>'
def gridrow(cells,cols):
    return f'<div style="display:grid;grid-template-columns:{cols};row-gap:4px;align-items:center;justify-items:center;font-size:23px;font-weight:500;margin:2px 0 4px 8px;width:max-content;">'+''.join(f'<div>{c}</div>' for c in cells)+'</div>'
def adjex(l1,l2,pre,noun,tov,post,kr,nat,box=True):
    n = RBX(tg(noun,'n')) if box else tg(noun,'n')
    en=f'{pre} <span class="ar" data-d="b"><span class="pt">{n}</span> <span class="nw">{tg(f"<span class=wave>{tov}</span>","a")}<span class="lab">수식</span></span></span>{post}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span>{merge(l1,l2)}<p class="flow">{duo2(en,kr,90)}</p><div class="natural">{nat}</div></div>\n'
def ytable(h1,h2,rows):
    t=f'<div class="tbl"><div class="th">{h1}</div><div class="th">{h2}</div>'
    for a,b in rows: t+=f'<div>{a}</div><div>{b}</div>'
    return t+'</div>'
# ---- ① 뒤에 아무것도 없는 경우
T='to-v (<span class="circ">a</span>) ①'
p=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">{red("*")} <span class="ar" data-d="f"><span class="pt">{C("a")}</span> + <span class="nw">{C("n")}<span class="lab">수식</span></span></span></div>'
p+=f'<div class="fr" style="padding-bottom:64px !important"><span class="ar" data-d="b"><span class="pt">{C("n")}</span> + <span class="nw">to + {C("v")} ({C("a")})<span class="lab">수식</span></span></span></div></div>'
p+=hd(f'① to + {C("v")} 뒤에 아무것도 없는 경우')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">⇒ {S} + {V} + <span class="ar" data-d="b"><span class="pt">{C("O")}</span> + <span class="nw">to + {V} ({C("a")})<span class="lab">수식</span></span></span> + <span style="color:#C0392B;font-weight:700">X</span></div></div>'
p+=f'<div class="dnote" style="margin:0 0 6px 38px">{red("원래 두 문장을 하나의 문장으로 합침.")}</div>'
p+='<div class="frm">'+gridrow([S,'+',V,'+',C('O'),'‖','','≠','','‖',f'({S})','+',REDV,'+',f'({C("O")})'],'60px 34px 60px 34px 70px')+'</div>'
p+=f'<div class="frm"><div class="fr">{red("*")} {V}는 꾸며 주려는 {C("n")}의 <b>\'용도\'</b></div></div>'
p+=ytable(f'{C("n")}의 종류',f'{C("v")} (용도)',[('Car, truck','drive'),('book, news','read'),('food, pizza','eat'),('game','play'),('phone, stuff','use'),('water, juice','drink'),('Ball','throw')])
p+=adjex(f'{ms("My father")} {mv("bought")} a truck.',f'{ms("My father")} {mv("drove")} a truck.',f'{tg(ms("My father"),"S")} {tg(mv("bought"),"V")}','a truck','to drive','.','나의 아버지는 샀다 / 트럭을 / 운전할','나의 아버지는 운전할 트럭을 샀다.')
p+=adjex(f'{ms("The people")} {mv("baked")} some cookies.',f'{ms("The people")} {mv("ate")} some cookies.',f'{tg(ms("The people"),"S")} {tg(mv("baked"),"V")}','some cookies','to eat','.','그 사람들은 구웠다 / 쿠키를 좀 / 먹을','그 사람들은 먹을 쿠키를 좀 구웠다.')
p+=adjex(f'{ms("Jane")} {mv("wanted")} a big ball.',f'{ms("Jane")} {mv("threw")} a big ball.',f'{tg(ms("Jane"),"S")} {tg(mv("wanted"),"V")}','a big ball','to throw','.','Jane은 원했다 / 큰 공을 / 던질','Jane은 던질 큰 공을 원했다.')
p+=adjex(f'{ms("I")} {mv("have")} a game.',f'{ms("I")} {mv("play")} a game.',f'{tg(ms("I"),"S")} {tg(mv("have"),"V")}','a game','to play','.','나는 가지고 있다 / 게임을 / 할','나는 할 게임이 있다.')
OUT['ja']=pg1(T,p)+ARRJS
# ---- ② 뒤에 P가 남는 경우
T='to-v (<span class="circ">a</span>) ②'
RB2=lambda w: f'<span class="rbox">{w}</span>'
p=hd(f'② to + {C("v")}의 뒤에 {C("p")}가 남는 경우')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">⇒ {S} + {V} + <span class="ar" data-d="b"><span class="pt">{C("O")}</span> + <span class="nw">to + {V} + {C("p")} ({C("a")})<span class="lab">수식</span></span></span></div></div>'
p+='<div class="frm">'+gridrow([S,'+',V,'','','+',C('O'),'‖','','≠','','','','‖',S,'+',V,'+',C('p'),'+',C('n')],'60px 34px 60px 34px 60px 34px 70px')+f'<div class="fr" style="margin-top:6px">⇒ <span class="wave">V<sub>1</sub></span> 문장을 기준으로 사용.</div></div>'
p+=f'<div class="frm"><div class="fr">{red("*")} {V} + {C("p")}는 꾸며 주려는 {C("n")}의 <b>\'용도\'</b></div></div>'
p+=ytable(f'{C("n")}의 종류',f'{C("v")} + {C("p")} (용도)',[('house, building',f'live {RB2("in")}'),('mop, tissue',f'clean {RB2("with")}'),('friend, person',f'play {RB2("with")} / talk {RB2("to")}'),('chair, sofa',f'sit {RB2("on")}'),('toy, stuff',f'play {RB2("with")}'),('pen, pencil',f'write {RB2("with")}'),('bed',f'sleep {RB2("on")}')])
def adjex2(l1,l2,pre,noun,tov,prep,kr,nat):
    en=f'{pre} <span class="ar" data-d="b"><span class="pt">{tg(noun,"n")}</span> <span class="nw">{tg(f"<span class=wave>{tov}</span>","a")}<span class="lab">수식</span></span></span> {tg(PRD(prep),"p")}.'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span>{merge(l1,l2)}<p class="flow">{duo2(en,kr,90)}</p><div class="natural">{nat}</div></div>\n'
p+=adjex2(f'{ms("Syd")} {mv("owns")} a building.',f'{ms("Syd")} {mv("lives")} {RB2("in")} a building.',f'{tg(ms("Syd"),"S")} {tg(mv("owns"),"V")}','a building','to live','in','Syd는 소유하고 있다 / 건물을 / 살 / ~안에','Syd는 살 건물을 소유하고 있다.')
p+=adjex2(f'{ms("They")} {mv("took")} a mop.',f'{ms("They")} {mv("cleaned")} {RB2("with")} a mop.',f'{tg(ms("They"),"S")} {tg(mv("took"),"V")}','a mop','to clean','with','그들은 가져갔다 / 대걸레를 / 청소할 / ~로','그들은 청소할 대걸레를 가져갔다.')
p+=adjex2(f'{ms("She")} {mv("got")} a new toy.',f'{ms("She")} {mv("played")} {RB2("with")} a new toy.',f'{tg(ms("She"),"S")} {tg(mv("got"),"V")}','a new toy','to play','with','그녀는 얻었다 / 새 장난감을 / 놀 / ~와','그녀는 가지고 놀 새 장난감을 얻었다.')
p+=adjex2(f'{ms("Jisu")} {mv("has")} a pen.',f'{ms("Jisu")} {mv("writes")} {RB2("with")} a pen.',f'{tg(ms("Jisu"),"S")} {tg(mv("has"),"V")}','a pen','to write','with','Jisu는 가지고 있다 / 펜을 / 쓸 / ~로','Jisu는 쓸 펜을 가지고 있다.')
OUT['jb']=pg1(T,p)+ARRJS

# ============ 10/30 중1A ============
OK='<b style="color:#2E7D32">(o)</b>'; NO='<b style="color:#C0392B">(x)</b>'
# --- 수식 관계
T='수식 관계'
def rel(l,r,mark,lab='수식',d='f',wv_=False):
    rr=f'<span class="wv2">{r}</span>' if wv_ else r
    return f'<div class="fr" style="padding-bottom:70px !important"><span class="ar" data-d="{d}"><span class="pt">{l}</span> + <span class="nw">{rr}<span class="lab">{lab}</span></span></span> &nbsp; {mark}</div>'
p=hd(f'① {C("a")} → {C("n")}')
p+=f'<div class="frm">{rel(C("a"),C("n"),OK)}{rel(C("a"),C("p.n"),NO)}</div>'
p+=hd(f'② {C("ad")} → {C("a")} / {C("v")} / {C("ad")} / 문장 전체')
p+=f'<div class="frm">{rel(C("ad"),C("a")+" / "+C("v")+" / "+C("ad")+" / 문장 전체",OK,wv_=True)}{rel(C("ad"),C("n"),NO)}</div>'
p+=f'<div class="dnote" style="margin:0 0 6px 38px">{red("(o) 꾸밀 수 있음 / (x) 꾸밀 수 없음")}</div>'
p=p.replace('①','①',1)
def mod(pre,pt,pt_t,nw,nw_t,post,kr,nat):
    en=f'{pre}<span class="ar" data-d="f"><span class="pt">{tg(pt,pt_t)}</span> <span class="nw">{tg(nw,nw_t)}<span class="lab">수식</span></span></span>{post}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,kr,96)}</p><div class="natural">{nat}</div></div>\n'
OUT['n1']=pg1(T,p)+ARRJS

# --- to-v (ad) ① : a를 수식
T='to-v (<span class="circ">ad</span>) ①'
p=hd(f'① {C("a")} 를 수식하는 경우')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:70px !important">⇒ {S} + be{V} + <span class="ar" data-d="b"><span class="pt">{C("a")}</span> + <span class="nw">to + {V} <span class="sg">(ad)</span><span class="lab">수식</span></span></span></div></div>'
p+=adv1(f'This game {tg(mv("is"),"be V")}','interesting','to play','.','이 게임은 ~이다 / 흥미로운 / 하기에','이 게임은 하기에 흥미롭다.').replace('</span></span> .','</span></span>.')
p+=adv1(f'{tg(ms("I"),"S")} {tg(mv("am"),"be V")}','happy','to wash','my car.','나는 ~이다 / 행복한 / 씻어서 / 내 차를','나는 내 차를 씻어서 행복하다.')
p+=adv1(f'{tg(ms("They"),"S")} {tg(mv("are"),"be V")}','glad','to meet','you.','그들은 ~이다 / 기쁜 / 만나서 / 너를','그들은 너를 만나서 기쁘다.')
OUT['n2']=pg1(T,p)+ARRJS

# --- to-v (ad) ② 목적
T='to-v (<span class="circ">ad</span>) ② - 목적'
TVm=lambda w: tg(f'<span class="wave">{w}</span>','목적 (ad)')
p=f'<div class="frm"><div class="fr"><b>※ 목적</b> : ~하기 위해서</div></div>'
p+=f'<div class="frm"><div class="fr" style="padding-bottom:56px !important"><span class="ar" data-d="f"><span class="pt"><span class="wave">To + {V}</span> <span class="sg">(ad)</span></span> , <span class="nw">{S} + {V} + {C("O")}<span class="lab">이동 가능 (콤마 삭제)</span></span></span></div>'
p+=f'<div class="fr" style="padding-bottom:56px !important"><span class="ar" data-d="f"><span class="pt"><span class="wave">In order to + {V}</span> <span class="sg">(ad)</span></span> , <span class="nw">{S} + {V} + {C("O")}<span class="lab">이동 가능 (콤마 삭제)</span></span></span></div></div>'
p+=f'<div class="dnote" style="margin:0 0 8px 38px">{red("콤마 ⇒ 문장의 시작점")}</div>'
p+=ex([duo(TVm('To enter Seoul college,'),'서울 대학에 들어가기 위해서'),duo(f'{tg(ms("he"),"S")} {tg(wv("has to"),"m.v")} {tg(mv("study"),"V")}','그는 ~해야 한다 / 공부하다'),duo('hard.','열심히')],'서울 대학에 들어가기 위해서 그는 열심히 공부해야 한다.')
p+=ex([duo(f'{tg(ms("You"),"S")} {tg(mv("need to be"),"V")}','너는 ~일 필요가 있다'),duo('kind','친절한'),duo(TVm('to make new friends.'),'새 친구를 사귀기 위해서')],'새 친구를 사귀기 위해서 너는 친절할 필요가 있다.')
p+=ex([duo(TVm('In order to raise two dogs,'),'개 두 마리를 키우기 위해서'),duo(f'{tg(ms("we"),"S")} {tg(mv("worked"),"V")}','우리는 일했다'),duo('hard.','열심히')],'개 두 마리를 키우기 위해서 우리는 열심히 일했다.')
p+=ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("baked"),"V")}','Syd는 구웠다'),duo('cookies','쿠키를'),duo(TVm('in order to make her happy.'),'그녀를 행복하게 하기 위해서')],'Syd는 그녀를 행복하게 하기 위해서 쿠키를 구웠다.')
OUT['n3']=pg1(T,p)+ARRJS

# --- to-v (ad) ③ 관용 표현
T=tt(' ③ - 관용 표현')
T='to-v (<span class="circ">ad</span>) ③ - 관용 표현'
p=f'<div class="frm"><div class="fr"><b>(1)</b> live to be {nn("n")} <span class="sg">(나이)</span> ⇒ {nn("n")} 까지 살다</div></div>'
p+=ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("lived"),"V")}','Syd는 살았다'),duo(f'{TV("to be")} {RBX(tg("90","n"))}.','~이 되기까지 / 90살')],'Syd는 90살까지 살았다.')
p+=ex([duo(f'{tg(ms("She"),"S")} {tg(mv("lived"),"V")}','그녀는 살았다'),duo(f'{TV("to be")} {RBX(tg("45","n"))}.','~이 되기까지 / 45살')],'그녀는 45살까지 살았다.')
p+=f'<div class="dnote" style="margin:0 0 10px 38px">{red("나이")}</div>'
p+=f'<div class="frm"><div class="fr"><b>(2)</b> grow up to be {nn("n")} <span class="sg">(직업)</span> ⇒ 커서 {nn("n")} 이 되다</div></div>'
p+=ex([duo(f'{tg(ms("They"),"S")} {tg(mv("grew up"),"V")}','그들은 자랐다'),duo(f'{TV("to be")} {RBX(tg("doctors","n"))}.','~이 되기까지 / 의사들')],'그들은 자라서 의사가 되었다.')
p+=ex([duo(f'{tg(ms("The girl"),"S")} {tg(mv("grew up"),"V")}','그 소녀는 자랐다'),duo(f'{TV("to be")} {RBX(tg("a lawyer","n"))}.','~이 되기까지 / 변호사')],'그 소녀는 자라서 변호사가 되었다.')
p+=f'<div class="dnote" style="margin:0 0 6px 38px">{red("직업")}</div>'
OUT['n4']=pg1(T,p)

# --- to-v (a) ③ n이 남는 경우
T='to-v (<span class="circ">a</span>) ③'
p=hd(f'뒤에 {C("n")} 이 남는 경우')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:70px !important">⇒ {S} + {V} + <span class="ar" data-d="b"><span class="pt">{C("O")}</span> + <span class="nw">to + {V} <span class="sg">(a)</span><span class="lab">수식</span></span></span> + {nn("n")} <span class="wave sg">내용 설명</span></div></div>'
p+=hd(f'{C("O")} <span class="sg">(추상 / 관념 n)</span>')
p+='<div class="kl" style="font-size:19px;gap:2px 12px;margin-left:46px">'+''.join(f'<span>{w}</span>' for w in ['vision','dream','plan','issue','idea','fact','opinion','habit','hobby','…'])+'</div>'
p+=f'<div class="dnote" style="margin:0 0 6px 38px">{red("(설명이 필요)")}</div>'
p+=adj3(f'{tg(ms("Syd"),"S")} {tg(mv("needs"),"V")}','the time','to meet','her','Syd는 필요하다 / 시간이 / 만날 / 그녀를','Syd는 그녀를 만날 시간이 필요하다.')
p+=adj3(f'{tg(ms("I"),"S")} {tg(mv("understood"),"V")}','the idea','to help','my son','나는 이해했다 / 생각을 / 도울 / 내 아들을','나는 내 아들을 도우려는 생각을 이해했다.')
p+=adj3(f'{tg(ms("The man"),"S")} {tg(mv("got"),"V")}','a habit','to bite','his nails','그 남자는 얻었다 / 습관을 / 물어뜯는 / 그의 손톱을','그 남자는 손톱을 물어뜯는 습관이 생겼다.')
OUT['n5']=pg1(T,p)+ARRJS

# ============ 10/29 초6A 의문사 Where/When/Why ============
def qm(wh,m,s,v,post,kr,nat,aux2=None):
    en=f'{tg(wh,"ad")} <span class="ar" data-d="f"><span class="pt">{RB(tg(m,"m.v"))}</span> {tg(ms(s),"S")} <span class="nw">{tg(mv(v),"V")}<span class="lab">원형</span></span></span> {post}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,kr,90)}</p><div class="natural">{nat}</div></div>\n'
def qg(wh,aux,s,v,post,kr,nat):
    en=f'{tg(wh,"ad")} <span class="ar" data-d="f"><span class="pt">{RB(tg(aux,"do"))}</span> {tg(ms(s),"S")} <span class="nw">{tg(mv(v),"V")}<span class="lab">원형</span></span></span> {post}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,kr,90)}</p><div class="natural">{nat}</div></div>\n'
def qb(wh,b,rest,kr,nat):
    en=f'{tg(wh,"ad")} {RB(tg(mv(b),"be V"))} {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,kr,40)}</p><div class="natural">{nat}</div></div>\n'
def fm_m(wh): return f'<div class="frm"><div class="fr" style="padding-bottom:70px !important;white-space:nowrap;font-size:20px">{C("m.v")} ⇒ {wh} + <span class="ar" data-d="f"><span class="pt">{C("m.v")}</span> + {C("S")} + <span class="nw">{C("v")}<span class="lab">원형</span></span></span> + {C("O")} + ?</div></div>'
def fm_g(wh): return f'<div class="frm"><div class="fr" style="padding-bottom:70px !important;white-space:nowrap;font-size:20px">일반 {C("v")} ⇒ {wh} + <span class="ar" data-d="f"><span class="pt"><span class="wave">do / does / did</span></span> + {C("S")} + <span class="nw">{C("v")}<span class="lab">원형</span></span></span> + {C("O")} + ?</div></div>'
def fm_b(wh,extra=''): return f'<div class="frm"><div class="fr" style="white-space:nowrap;font-size:20px">be{C("v")} ⇒ {wh} + be{C("v")} + {C("C")} <span class="sg">({C("n")})</span> + ? {extra}</div></div>'
# Where
T='의문사 Where'
p=hd(C('m.v'))+fm_m('Where')
p+=qm('Where','can','I','put','the bag?','어디에 / ~할 수 있니 / 내가 / 두다 / 가방을','내가 가방을 어디에 둘 수 있니?')
p+=qm('Where','should','we','go','?','어디로 / ~해야 하니 / 우리가 / 가다','우리는 어디로 가야 하니?')
en=f'{tg("Where","ad")} {RB(tg("does","do"))} {tg(ms("he"),"S")} <span class="ar" data-d="f"><span class="pt">{RB(tg(wv("have to"),"m.v"))}</span> <span class="nw">{tg(mv("sleep"),"V")}<span class="lab">원형</span></span></span>?'
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"어디서 / do(의문) / 그가 / ~해야 한다 / 자다",90)}</p><div class="natural">그는 어디서 자야 하니? <span class="redn">(does 뒤 have도 원형 / have to 뒤 sleep도 원형)</span></div></div>\n'
OUT['n6']=pg1(T,p)+ARRJS
# When
T='의문사 When'
W=lambda *x: '<div>'+''.join(x)+'</div>'
_bl=[('is','her birthday','언제 / ~이다 / 그녀의 생일','그녀의 생일은 언제니?'),('was','the party','언제 / ~였다 / 그 파티','그 파티는 언제였니?'),('is','the test','언제 / ~이다 / 그 시험','그 시험은 언제니?')]
_b=[qb('When',b,tg(r,'n')+'?',k,nat) for b,r,k,nat in _bl]
p=W(hd(f'be{C("v")}'),fm_b('When'),_b[0])+_b[1]+_b[2]
_m=[qm('When','should','we','take','a rest?','언제 / ~해야 하니 / 우리가 / 취하다 / 휴식을','우리는 언제 휴식을 취해야 하니?'),qm('When','could','he','drive','a new bus?','언제 / ~할 수 있었니 / 그가 / 운전하다 / 새 버스를','그는 언제 새 버스를 운전할 수 있었니?'),qm('When','can','I','sit','here?','언제 / ~할 수 있니 / 내가 / 앉다 / 여기에','내가 언제 여기에 앉을 수 있니?')]
p+=W(hd(C('m.v')),fm_m('When'),_m[0])+_m[1]+_m[2]
_g=[qg('When','did','Syd','use','a computer?','언제 / do(과거) / Syd가 / 사용하다 / 컴퓨터를','Syd는 언제 컴퓨터를 사용했니?'),qg('When','does','she','make','some chairs?','언제 / do / 그녀가 / 만들다 / 의자 몇 개를','그녀는 언제 의자 몇 개를 만드니?'),qg('When','do','I','set','the table?','언제 / do / 내가 / 차리다 / 식탁을','나는 언제 식탁을 차리니?')]
p+=W(hd('일반 '+C('v')),fm_g('When'),_g[0])+_g[1]+_g[2]
OUT['n7']=pg1(T,p)+ARRJS
# Why
T='의문사 Why'
_bl=[('is','this car','here','왜 / ~이다 / 이 차','왜 이 차야? (항의)'),('is','this guy','here','왜 / ~이다 / 이 남자','왜 이 남자야? (항의)'),('was','the bag','there','왜 / ~였다 / 그 가방','왜 그 가방이었어? (항의)')]
_b=[qb('Why',b,tg(r,'n')+'?',k,nat) for b,r,x,k,nat in _bl]
p=W(hd(f'be{C("v")}'),fm_b('Why',red('항의 / 의문?')),_b[0])+_b[1]+_b[2]
_g=[qg('Why','do','you','like','to play basketball?','왜 / do / 네가 / 좋아하다 / 농구하는 것을','너는 왜 농구하는 것을 좋아하니?'),qg('Why','did','I','help','her?','왜 / do(과거) / 내가 / 돕다 / 그녀를','내가 왜 그녀를 도왔니?'),qg('Why','does','Jack','live','here?','왜 / do / Jack이 / 살다 / 여기에','Jack은 왜 여기에 사니?')]
p+=W(hd('일반 '+C('v')),fm_g('Why'),_g[0])+_g[1]+_g[2]
OUT['n8']=pg1(T,p)+ARRJS


def smp(h,lab):
    en=f'{lab} &nbsp; This game {tg(mv("is"),"be V")} <span class="ar" data-d="b" data-h="{h}"><span class="pt">{tg("interesting","a")}</span> <span class="nw">{tg("<span class=wave>to play</span>","ad")}<span class="lab">수식</span></span></span>.'
    return f'<div class="ex t1"><p class="flow">{duo2(en,"",90)}</p></div>\n'
OUT['smp']=pg1('화살표 후보',''.join(smp(h,l) for h,l in [('A','① 기본'),('B','② 더 세워서'),('C','③ 더 눕혀서'),('D','④ 넓은 머리')]))+ARRJS

# ============ 10/31 고2A R.P의 구분 (칠판 배치 그대로)
FS=22
def L(t,ml=0): return f'<div style="font-size:{FS}px;font-weight:500;line-height:1.7;white-space:nowrap;margin:4px 0 4px {ml}px">{t}</div>'
def BR(inner,ml=0): return f'<div style="border-left:3px solid var(--ink-soft);padding:2px 0 2px 12px;margin-left:{ml}px">{inner}</div>'
def ROW(head,inner,mt=22):
    return f'<div style="display:flex;align-items:center;margin:{mt}px 0"><div style="font-size:24px;font-weight:700;width:148px;flex:none;line-height:1.4">{head}</div><div style="font-size:24px;font-weight:700;width:34px;flex:none">⇒</div>{BR(inner)}</div>'
T='R.P의 구분'
GO='<svg width="20" height="20" viewBox="0 0 20 20" style="vertical-align:-4px;margin:0 2px"><circle cx="10" cy="10" r="7.2" fill="none" stroke="#2E7D32" stroke-width="3.2"/></svg>'; NX='<svg width="20" height="20" viewBox="0 0 20 20" style="vertical-align:-4px;margin:0 2px"><path d="M3.5 3.5 L16.5 16.5 M16.5 3.5 L3.5 16.5" stroke="#C0392B" stroke-width="3.2" stroke-linecap="round"/></svg>'
p=ROW('R.P - whose',L(f'선행 {C("n")} {GO}')+L('뒤문장이 완전한 것처럼 보인다 ⇒')+L(f'<span style="display:inline-block;padding-bottom:34px">{tg("<span class=wave>whose + "+C("n")+"</span>","S")}</span> + {C("v")} + {C("O")}.'),mt=4)
p+=ROW('R.P - what',L(f'선행 {C("n")} {NX}')+L(f'뒤문장 불완전 ( {C("S")} / {C("O")} )')+L(f'what - {C("S")} 자리 ⇒')+L(f'{C("S")} 위치를 찾고 있는지 보기 - ex)',12))
p+=f'<div class="ex t1" style="margin-left:190px;margin-top:6px"><p class="flow">{duo2(tg(ms("What I like"),"S")+" "+tg(wv("is"),"Main V")+" her bag.","",40)}</p></div>\n'
p+=ROW('<span style="font-size:21px">R.P - which /<br>who / whom</span>',L(f'선행 {C("n")} {GO}')+L('수일치 확인')+L('뒤문장이 불완전')+L('계속적 용법 있음'))
sub=L(f'<b>R.P</b> &nbsp;-&nbsp; 뒤문장이 불완전')+L('<b>동격</b> &nbsp;-&nbsp; 뒤문장이 완전 /')+L(f'선행 {C("n")} (추상 / 관념)',34)+L('<b>강조구문</b> &nbsp;-&nbsp; 뒤문장이 불완전 /')+L(f'{C("S")}가 it',34)
thatin=L(f'선행 {C("n")} {NX} ⇒ {C("Con")}')
thatin+=f'<div style="display:flex;align-items:center;margin:4px 0">{L(f"선행 {C(chr(110))} {GO} ⇒")}{BR(sub,8)}</div>'
thatin+=f'<div style="font-size:{FS}px;line-height:1.65;margin:6px 0;padding-bottom:56px"><span class="ar" data-d="f"><span class="pt"><span class="wave">that</span></span> + <span class="nw">{C("n")}<span class="lab">수식</span></span></span></div>'
thatin+=f'<div style="display:flex;align-items:center;margin:2px 0"><b style="font-size:{FS+2}px;width:100px">R.ad ⇒</b>{BR(L(f"선행 {C(chr(110))} {GO}")+L("뒤문장 완전."))}</div>'
p+=ROW('R.P - that',thatin)
p=f'<div style="border-left:3px solid var(--ink-soft);margin:6px 0 0 14px;padding-left:12px;border-radius:0 0 0 0">{p}</div>'
OUT['n9']=pg1(T,p)+ARRJS

# ============ 11/02 초5A ============
TVo=lambda w: tg(f'<span class="wave">{w}</span>','ad - 목적')
# s1: V1 - to-v (ad) 목적
T='V1 - to-v (<span class="circ">ad</span>)'
p=f'<div class="frm"><div class="fr"><b>목적</b> : ~하기 위해서</div></div>'
def g1(a,b): return f'<div class="frm" style="margin-left:14px">{a}{b}</div>'
p+=hd('go')
p+=g1(ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("went"),"V")} {tg("to the library","p+n")}','Syd는 갔다 / 도서관에'),duo(TVo('to study history.'),'역사를 공부하기 위해서')],'Syd는 역사를 공부하기 위해서 도서관에 갔다.'),
      ex([duo(f'{tg(ms("I"),"S")} {tg(mv("went"),"V")} {tg("to school","p+n")}','나는 갔다 / 학교에'),duo(TVo('to meet my teacher.'),'선생님을 만나기 위해서')],'나는 선생님을 만나기 위해서 학교에 갔다.'))
p+=hd('come')
p+=g1(ex([duo(f'{tg(ms("She"),"S")} {tg(mv("came"),"V")} {tg("here","ad")}','그녀는 왔다 / 여기에'),duo(TVo('to cook the food.'),'음식을 요리하기 위해서')],'그녀는 음식을 요리하기 위해서 여기에 왔다.'),
      ex([duo(f'{tg(ms("민준"),"S")} {tg(mv("came"),"V")} {tg("to a party","p+n")}','민준은 왔다 / 파티에'),duo(TVo('to eat some pizza.'),'피자를 좀 먹기 위해서')],'민준은 피자를 좀 먹기 위해서 파티에 왔다.'))
OUT['s1']=pg1(T,p)
# s2: 관용표현
T='to-v (<span class="circ">ad</span>)의 관용표현'
p=f'<div class="frm"><div class="fr"><b>①</b> live to + be{V} + {nn("n")} <span class="sg">(나이)</span> ⇒ {nn("n")} <span class="sg">(나이)</span> 까지 살다.</div></div>'
p+=g1(ex([duo(f'{tg(ms("They"),"S")} {tg(mv("lived"),"V")}','그들은 살았다'),duo(f'{TV("to be")}<span style="margin-left:16px"></span>{RBX(tg("95","n (나이)"))}.','~이 되기까지 / 95살')],'그들은 95살까지 살았다.'),
      ex([duo(f'{tg(ms("She"),"S")} {tg(mv("lived"),"V")}','그녀는 살았다'),duo(f'{TV("to be")}<span style="margin-left:16px"></span>{RBX(tg("105","n (나이)"))}.','~이 되기까지 / 105살')],'그녀는 105살까지 살았다.'))
p+=f'<div class="frm"><div class="fr" style="margin-top:26px"><b>②</b> grow up to + be{V} + {nn("n")} <span class="sg">(직업)</span> ⇒ {nn("n")} <span class="sg">(직업)</span> 이 되다.</div></div>'
p+=g1(ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("grew up"),"V")}','Syd는 자랐다'),duo(f'{TV("to be")}<span style="margin-left:16px"></span>{RBX(tg("a teacher","n (직업)"))}.','~이 되기까지 / 선생님')],'Syd는 자라서 선생님이 되었다.'),
      ex([duo(f'{tg(ms("The girl"),"S")} {tg(mv("grew up"),"V")}','그 소녀는 자랐다'),duo(f'{TV("to be")}<span style="margin-left:16px"></span>{RBX(tg("a lawyer","n (직업)"))}.','~이 되기까지 / 변호사')],'그 소녀는 자라서 변호사가 되었다.'))
OUT['s2']=pg1(T,p)

# ============ 중3A (2블록 1·3·4·5회차) ============
ING=f'{C("v")}-ing'; ED=f'{C("v")}ed'
def FR(*rows,mt=0): return '<div class="frm"'+(f' style="margin-top:{mt}px"' if mt else '')+'>'+''.join(f'<div class="fr">{r}</div>' for r in rows)+'</div>'
def XL(html,lab=None,box=None,x=False,bold=None):
    s='⇒ '+html
    if box: s+=f' &nbsp;{RBX(box)}'
    if x: s+=f' &nbsp;{NO}'
    return f'<div class="exline" style="font-size:21px;font-weight:500;padding-bottom:6px !important;margin:0 0 2px 30px;line-height:1.5">{s}</div>'
ex0=lambda en: f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo(en,"")}</p></div>\n'
ex2=lambda a,b: f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo(a,"")}<span style="display:inline-block;width:80px"></span><span class="ex-mark">ex)</span> {duo(b,"")}</p></div>\n'
# ---- z1: 동명사와 현재분사 구분
T='동명사와 현재분사 구분'
p=hd(f'{ING} ({C("n")}) - 동명사 <span class="sg">\'행동\' (이름)</span>')
p+=FR(f'<b>①</b> {C("S")} 자리 ⇒ <span class="wave">{ING} + {C("n")}</span> + be{V} + {C("C")}')
p+=f'<div class="frm" style="margin-top:0"><div class="fr">{red("*")} {ING}는 행동 → 셀 수 없는 {C("n")} → be{V} {choice("is","was")}</div><div class="fr">{red("*")} {ING} 행동은 복수가 가능 → {ING} and {ING} + {V} <span class="sg">(복수)</span></div></div>'
p+=FR(f'<b>②</b> {C("O")} 자리 ⇒ {S} + {V} + {ING} <span class="sg">({C("O")})</span>')
p+=f'<div class="dnote" style="margin:0 0 2px 38px">{red("⇒ 이런 V :")}</div>'+kl(['keep','quit','finish','avoid','mind','stop','give up','deny','suggest','postpone','put off','enjoy','…'])
p+=FR(f'<b>③</b> {C("C")} 자리 ⇒ {S} + be{V} + {ING} <span class="sg">({C("C")})</span>')
p+=f'<div class="dnote" style="margin:0 0 2px 38px">{red("⇒ 주어 S : 추상 / 관념")} {C("n")}</div>'+kl(['dream','hobby','vision','belief','idea','issue','plan','schedule','decision','impression','way','thing','habit','…'])
p+=FR(f'<b>④</b> {C("p")} + {ING}')
p+=f'<div class="vbox" style="margin-left:60px"><div class="vr">because of + {ING}</div><div class="vr">instead of + {ING}</div><div class="vr">look forward to + {ING}</div><div class="vr">of + {ING} ⇒ about + {C("n")}</div><div class="vr">in + {ING} ⇒ when</div><div class="vr">on + {ING} ⇒ as soon as</div></div>'
p+=hd(f'{ING} ({C("a")}) - 현재분사')
p+=FR(f'<b>①</b> 진행형 ⇒ {S} + be{V} + {ING} <span class="sg">({C("a")})</span>')
p+=FR(f'<b>②</b> R.P의 생략 ⇒ 선행 {C("n")} + (R.P <span class="sg">({S})</span> + be{V}) + {choice(ING,ED)}')
p+=FR(f'<b>③</b> 지각 {V} ⇒ {S} + {V} + {C("O")} + {choice(V+' <span class="sg">(원형)</span>',ING+" ("+C("a")+")")}')
p+=f'<div class="dnote" style="margin:0 0 2px 38px">{red("⇒ 지각 / 관찰")} {V} :</div>'+kl(['see','watch','feel','hear','smell','notice','observe','…'])
p+=FR(f'<b>④</b> 분사구문의 생략','<span class="circ">con</span> + '+f'{S} + {V} + {C("O")} , {S} + {V}',f'⇒ {ING} <span class="sg">({C("a")})</span> + {C("O")} , {S} + {V}')
p+=hd(f'{ING} 의 구분 <span class="sg">(동명사 / 현재분사)</span>')
p+=FR(f'a/the + {ING} <span class="sg">({C("a")})</span> + {C("n")} + {V}<span class="sg">/</span>{V}s <span class="sg">(단 / 복)</span> &nbsp; {red("⇒ "+C("n")+" 이 행동하는 대상 출현")}',f'{red("("+C("n")+" 수에 따라)")}')
p+=FR(f'{ING} <span class="sg">({C("n")})</span> + a/the + {C("n")} + {V} <span class="sg">(단수)</span> &nbsp; {red("⇒ "+C("n")+" 는 행동의 대상이 누군지 모름")}')
p+=ex2(f'The {tg("working","a")} man is …',f'The {tg("cooking","a")} boys are …')+ex2(f'{tg("Making","n")} the friends is …',f'{tg("Cooking","n")} a bird is …')
p+=hd(f'명칭 / 장소 이름인 경우')
p+=FR(f'a/the + {ING} <span class="sg">({C("n")})</span> + {C("n")} + {V} <span class="sg">(단 / 복)</span> &nbsp; {red("⇒ 명칭 / 장소 이름인 경우")}',f'{red("("+C("n")+" 에 따라)")}')
for a,b in [('The smoking area is …','A parking lot is …'),('The running shoes are …','The living room is …'),('The swimming pool is …','A walking stick is …')]:
    p+=ex2(a,b)
OUT['z1']=pg1(T,p)
# ---- z2: a number
T='a number of / the number of'
p=FR(f'A number of + {C("n")}s <span class="sg">(복수)</span> + {V}<span class="xto">s</span> <span class="sg">(복수)</span>',f'The number of + {C("n")}s <span class="sg">(복수)</span> + {V}s <span class="sg">(단수)</span>')
p+=hd('위치 강조 (도치)')
p+=FR(f'{C("p")} + {C("n")} <span class="sg">(위치)</span> , {S} + {V}',f'→ {C("p")} + {C("n")} + <span class="ar" data-d="f"><span class="pt">{V}</span> + <span class="nw">{S}<span class="lab"> </span></span></span> <span class="sg">(강조)</span>')
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo(tg(ms("Syd"),"S")+" "+tg(mv("is"),"V")+" "+tg("under","p")+" "+tg("a table","n")+".","")}</p><div class="natural">Syd는 탁자 아래에 있다.</div></div>'
p+=XL('Under a table, Syd is')+XL('Under a table is Syd')
OUT['z2']=pg1(T,p)
# ---- z3: 분사
T='분사'
p=FR(f'{ING} — 현재분사',f'{ED} — 과거분사')
p+=f'<div class="dnote" style="margin:0 0 2px 38px">{C("v")} 가 행동을 기반으로 사용 :</div>'+kl(['fly','cook','dance','run','sleep','bark','move','sink','ring','burn','break','write'])
p+=f'<div class="dnote" style="margin:0 0 4px 38px">{C("n")} 가 사물 / 사람 둘 다 가능</div>'
def pt2(a,w1,t1,w2,t2,tail=''): return f'{a} {tg(w1,t1)} {tg(w2,t2)}{tail}'
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">\'{ING}\' &nbsp;The/A + <span class="ar" data-d="f"><span class="pt">{ING} <span class="sg">({C("a")})</span></span> + <span class="nw">{C("n")}<span class="lab">수식</span></span></span> <span class="sg">(직접 행동)</span></div></div>'
for a,b in [(('A','flying','man'),('A','flying','car')),(('The','running','dog'),('A','barking','dog')),(('The','ringing','phone'),('A','sinking','boat'))]:
    p+=ex2(pt2(a[0],a[1],'a',a[2],'n'),pt2(b[0],b[1],'a',b[2],'n'))
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">\'{ED}\' &nbsp;The/A + <span class="ar" data-d="f"><span class="pt">{ED} <span class="sg">({C("a")})</span></span> + <span class="nw">{C("n")}<span class="lab">수식</span></span></span> <span class="sg">(행동받음)</span></div></div>'
for a,b in [(('The','written','novel'),('The','cooked','pasta')),(('The','burned','dog'),('The','moved','truck')),(('A','colored','book'),('The','broken','pen'))]:
    p+=ex2(pt2(a[0],a[1],'a',a[2],'n'),pt2(b[0],b[1],'a',b[2],'n'))
p+=f'<div class="dnote" style="margin:14px 0 2px 38px">{C("v")} 가 감정을 기반으로 사용 :</div>'+kl(['worry','satisfy','interest','surprise','bore','disappoint'])
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">\'{ING}\' ⇒ A/the + <span class="ar" data-d="f"><span class="pt">{ING}</span> + <span class="nw">{C("n")}<span class="lab">수식</span></span></span> ⇒ 외부적 평가</div><div class="fr" style="margin-left:34px">{C("n")} ⇒ 사람 / 사물 가능</div></div>'
for a,b in [(('An','interesting','guy'),('The','surprising','game')),(('The','boring','girl'),('A','worrying','boy'))]:
    p+=ex2(pt2(a[0],a[1],'a',a[2],'n'),pt2(b[0],b[1],'a',b[2],'n'))
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">\'{ED}\' ⇒ A/the + <span class="ar" data-d="f"><span class="pt">{ED}</span> + <span class="nw">{C("n")}<span class="lab">수식</span></span></span></div><div class="fr" style="margin-left:34px">⇒ {C("n")} 의 감정 / 상태를 표현 (느낌) ⇒ {C("n")} 는 사람만 가능</div></div>'
p+=ex2(pt2('A','bored','a','man','n'),pt2('The','surprised','a','sport','n')+f' &nbsp;{NO}')
p+=ex2(pt2('The','disappointing','a','game','n')+f' &nbsp;{OK}',pt2('The','disappointed','a','game','n')+f' &nbsp;{NO}')
OUT['z3']=pg1(T,p)+ARRJS
# ---- z4: 소유격 R.P
T='소유격 R.P (Relative Pronoun)'
p=FR(f'Pronoun ⇒ <span class="circ">P.n</span> → 소유격')
p+='<div class="frm" style="margin-left:60px">'+''.join(f'<div class="fr" style="margin:0 0 2px">{a} — {b}</div>' for a,b in [('I','my'),('You','your'),('We','our'),('They','their'),('She','her'),('He','his'),('It','its')])+f'<div class="fr" style="margin:4px 0 0">{red("⇒ whose")}</div></div>'
p+=hd("어퍼스트로피 's 의 변환")
p+=FR(f'{C("n")}\'s <span class="sg">(alive)</span> + {C("n")} <span class="sg">(stuff)</span>',f'→ 소유격 <span class="sg">(alive)</span> + {C("n")} <span class="sg">(stuff)</span> &nbsp; {red("its ⇒ alive (x)")}',f'→ {C("n")} <span class="sg">(stuff)</span> + of + {C("n")} <span class="sg">(alive)</span>')
p+=XL('Syd\'s pen')+XL('His pen &nbsp;⇄&nbsp; a pen of Syd')
p+=hd('[특징]')
p+=FR(f'<b>①</b> 선행 {C("n")} 있음 ⇒ whose = 바로 앞 {C("n")}',f'<b>②</b> 뒷문장이 완전한 것처럼 보임 ⇒ whose + {C("n")} <span class="sg">(한 단어)</span><br>&nbsp;&nbsp;&nbsp;&nbsp;⇒ {C("S")} / {C("O")} 의 종류가 있다',f'<b>③</b> 생략 불가능')
def whx(l1,l2,note,fin,nat):
    return '<div class="ex t1"><span class="ex-mark">ex)</span>'+merge(l1,l2)+f'<div class="cap" style="margin:0 0 4px 10px;color:#B03030">{note}</div></div>'+f'<div class="ex t1"><span class="ex-mark">⇒</span><p class="flow">{duo2(fin,"",96)}</p><div class="natural">{nat}</div></div>\n'
p+=whx(f'{ms("Syd")} {mv("found")} {tg("Jane","n")}.',f'{RBX("Jane\'s")} bag was black.',"Jane's → her",f'{ms("Syd")} {mv("found")} <span class="wave" style="text-decoration-color:#B03030">Jane</span> {red("=")} whose <span class="ar" data-d="f"><span class="pt">{RBX(tg("bag","n"))}</span> <span class="nw">{mv("was")}<span class="lab">수일치</span></span></span> black.','Syd는 가방이 검은색인 Jane을 찾았다.')
p+=whx(f'{ms("I")} {mv("want")} {tg("a dog","n")}.',f'{RBX("A dog\'s")} leg is broken.',"A dog's → its",f'{ms("I")} {mv("want")} <span class="wave" style="text-decoration-color:#B03030">a dog</span> {red("=")} whose <span class="ar" data-d="f"><span class="pt">{RBX(tg("leg","n"))}</span> <span class="nw">{mv("is")}<span class="lab">수일치</span></span></span> broken.','나는 다리가 부러진 개를 원한다.')
OUT['z4']=pg1(T,p)+ARRJS
# ---- z5: R.ad
T='R.ad (관계부사)'
p=FR(f'Relative adverb = {C("p")} + R.P')
p+=hd('&lt;조건&gt;')
p+=FR(f'<b>①</b> 선행 {C("n")} 존재',f'<b>②</b> 뒷문장이 완전 → {C("p")} + {C("n")} 생략 가능',f'<b>③</b> 생략은 조건부 가능 ⇒ 선행 {C("n")} - R.ad 둘 중 하나 생략 가능 &nbsp;{red("(일반 "+C("n")+" 불가 · that 불가)")}')
p+=hd(f'{red("★")} 선행 {C("n")} - R.ad ⇒ {C("p")} + R.P (which)')
p+=FR('The place &nbsp;<b>where</b> <span class="sg">(장소)</span> ⇒ in, on, at, under + which','The time / day / moment &nbsp;<b>when</b> <span class="sg">(시간)</span> ⇒ in, on, at + which','The reason &nbsp;<b>why</b> <span class="sg">(이유)</span> ⇒ for + which','The way &nbsp;<b>how</b> <span class="sg">(방법)</span> ⇒ the way in which '+red('(the way / how 둘 중 하나만 사용 가능)'))
def R(*rows): return ''.join(rows)
# where
p+=hd('where')
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2("① Syd likes "+tg("the place","선행 n")+".","",30)}</p></div><div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2("② They were born in "+tg("the place","n")+".","",30)}</p></div>'
p+=XL('Syd likes the place <b>where</b> they were born')
p+=XL('Syd likes the place <b>which</b> they were born',box='in')+XL('Syd likes the place <b>that</b> they were born',box='in')
p+=XL('Syd likes the place <b>(where)</b> they were born')+XL('Syd likes <b>(the place) where</b> they were born')
p+=XL('Syd likes the place <b>(which)</b> they were born',box='in')+XL('Syd likes the place <b>in that</b> they were born',x=True)
p+=XL(f'Syd likes <b>[house / building]</b> <span class="sg">(일반 {C("n")})</span> <b>where</b> they were born &nbsp;{red("⇒ 생략 불가능")}')
# when
p+=hd('when - 시간')
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2("① They recommend "+tg("the moment","선행 n")+".","",30)}</p></div><div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2("② Syd saw her at "+tg("the moment","n")+".","",30)}</p></div>'
p+=XL(f'They recommend the moment {RBX(tg("which","R.ad"))} Syd saw her')
for s,b,x in [('the moment <b>at which</b>',None,False),('the moment <b>which</b>','at',False),('the moment <b>that</b>','at',False),('the moment <b>(when)</b>',None,False),('<b>(the moment) when</b>',None,False),('the moment <b>(which)</b>','at',False),('the moment <b>at that</b>',None,True),('a day <b>(when)</b>',None,True),('<b>(a day) when</b>',None,True),('the day <b>when</b>','at',True)]:
    p+=XL(f'They recommend {s} Syd saw her',box=b,x=x)
# why
p+=hd('why')
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2("① Syd knows "+tg("the reason","선행 n")+".","",30)}</p></div><div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2("② I didn\'t buy a car for "+tg("the reason","n")+".","",30)}</p></div>'
p+=XL(f'Syd knows the reason {RBX(tg("why","R.ad"))} I didn\'t buy a car')
for s,b,x in [('the reason <b>for which</b>',None,False),('the reason <b>which</b>','for',False),('the reason <b>that</b>','for',False),('the reason <b>(why)</b>',None,False),('<b>(the reason) why</b>',None,False),('the reason <b>(which)</b>',None,True),('the reason <b>for that</b>',None,True),('the reason <b>why</b>','for',True)]:
    p+=XL(f'Syd knows {s} I didn\'t buy a car',box=b,x=x)
# how
p+=hd('how')
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2("① Syd found "+tg("the way","선행 n")+".","",30)}</p></div><div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2("② He drove a car in "+tg("the way","n")+".","",30)}</p></div>'
p+=XL('Syd found the way he drove a car')
for s,b,x in [('<b>how</b>',None,False),('the way <b>which</b>','in',False),('the way <b>that</b>','in',False),('the way <b>(which)</b>','in',False),('the way <b>how</b> &nbsp;'+red('중복 · 사용 불가'),None,True),('<b>(the way) how</b>','in',True),('the way <b>in that</b>',None,True)]:
    p+=XL(f'Syd found {s} he drove a car',box=b,x=x)
OUT['z5']=pg1(T,p)

# ---- z6: used to
T='used to'
p=FR(f'<b>①</b> {S} <span class="sg">(alive ✗)</span> + be{V} + used <span class="sg">(p.p)</span> + to + {V} <span class="sg">(원형)</span> &nbsp;→ 수동 : {V}로 사용되다')
p+=ex([duo(f'{tg(ms("My chair"),"S")} {tg(mv("is"),"be V")} {tg("used","p.p")} to {tg("sit","V")} with a dog.','')],'내 의자는 개와 함께 앉는 데 사용된다.')
p+=FR(f'<b>②</b> {S} +',mt=6)
p+=f'<div class="vbox" style="margin-left:60px"><div class="vr">be{V} + used to + {ING} &nbsp;<span class="sg">({C("p")} + ({C("n")}))</span></div><div class="vr">get + used to + {ING} &nbsp;<span class="sg">({C("p")} + ({C("n")}))</span></div><div class="vr">be accustomed to + {ING} &nbsp;<span class="sg">({C("p")} + ({C("n")}))</span></div></div>'
p+=FR(f'⇒ {ING} 에 익숙하다')
p+=ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("gets used"),"V")} {tg("to","p")} {tg("playing","n")} basketball.','')],'Syd는 농구를 하는 것에 익숙해진다.')
p+=ex([duo(f'{tg(ms("시연"),"S")} {tg(mv("is accustomed"),"V")} {tg("to","p")} {tg("traveling","n")} around the world.','')],'시연이는 세계 곳곳을 여행하는 것에 익숙하다.')
p+=FR(f'<b>③</b> {S} +',mt=6)
p+=f'<div class="vbox" style="margin-left:60px"><div class="vr">would + {V} <span class="sg">(be{V} ✗)</span></div><div class="vr">used to + {V} <span class="sg">(be{V} ○)</span></div></div>'
p+=FR('⇒ 과거의 행동 <span class="sg">(~하곤 했다)</span>')
p+=ex0('I would [ play the guitar / <span class="stk">be a teacher</span> ] &nbsp;≠ 의미 다름')
p+=ex0('Syd used to [ play the guitar / be a teacher ] &nbsp;=')
OUT['z6']=pg1(T,p)
# ---- z7: con-ad
T='con-ad (접속부사)'
p=hd('게다가')
p+='<div class="vbox" style="margin-left:60px">'+''.join(f'<div class="vr">{w}</div>' for w in ['In addition','Additionally','Moreover',"What's more",'Likewise','Besides','Also','Furthermore'])+'</div>'
p+=hd('결과')
p+='<div class="vbox" style="margin-left:60px">'+''.join(f'<div class="vr">{w}</div>' for w in ['To sum up','As a result','In consequence','Consequently','Finally','So','Thus','Hence',"That's why",'Therefore','Eventually'])+'</div>'
OUT['z7']=pg1(T,p)

# ============ 11/02 중1B ============
VR=lambda s: f'<div class="vr" style="font-size:30px !important;line-height:1.7;margin:0 0 8px">{s}</div>'
T='품사와 위치의 종류'
p=hd('품사')
p+='<div class="vbox" style="margin-left:50px">'+''.join(VR(f'{C(a)} &nbsp;—&nbsp; {b}') for a,b in [('n','명사'),('a','형용사'),('v','동사'),('ad','부사')])+'</div>'
p+=hd('위치')
p+='<div class="vbox" style="margin-left:50px">'+''.join(VR(f'{C(a)} &nbsp;—&nbsp; {b}') for a,b in [('S','주어'),('C','보어'),('O','목적어'),('Con','접속사'),('P','전치사'),('m.v','조동사')])+'</div>'
OUT['z8']=pg1(T,p)
# 빈도부사
T='F.ad - 빈도부사'
p=f'<div class="frm"><div class="fr">{C("v")} 의 행동을 얼마나 자주 하는지 설명. <span class="wave">(주관적)</span></div></div>'
p+=hd('positive')
p+='<div class="vbox" style="margin-left:50px">'+''.join(f'<div class="vr" style="font-size:26px !important;line-height:1.6;margin:0 0 4px">{a} &nbsp;—&nbsp; {b}</div>' for a,b in [('always','항상'),('often','자주'),('usually','보통'),('frequently','빈번히'),('sometimes','가끔'),('occasionally','아주 가끔')])+'</div>'
p+=hd('negative')
p+='<div class="vbox" style="margin-left:50px"><div class="vr" style="font-size:26px !important;line-height:1.6;margin:0">seldom<br>hardly<br>rarely<br>barely</div></div>'
p+=f'<div class="frm"><div class="fr">⇒ 거의 {C("v")} 안 한다.</div></div>'
p+='<div class="vbox" style="margin-left:50px;margin-top:10px"><div class="vr" style="font-size:26px !important;line-height:1.6;margin:0">not ever<br>never</div></div>'
p+=f'<div class="frm"><div class="fr">⇒ 절대 {C("v")} 안 함.</div></div>'
OUT['z9']=pg1(T,p)
FAC='<span class="circ" style="width:auto !important;padding:0 11px !important;border-radius:22px !important;font-size:.8em">F.ad</span>'
# 빈도부사의 위치
T='빈도부사의 위치'
FA=lambda w: RBX(tg(w,'F.ad'))
def ar2(a,b,n): return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(a,"",96)}</p><div class="natural">{n}</div></div>\n'
p=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important"><b>①</b> be{V} ⇒ {S} + be{V} + <span class="ar" data-d="f"><span class="pt">{FAC}</span> + <span class="nw">{C("C")} <span class="sg">({C("a")})</span><span class="lab">수식</span></span></span></div></div>'
p+=ex([duo(f'{tg(ms("I"),"S")} {tg(mv("am"),"be V")} {FA("always")} {tg("sick","C(a)")}.','')],'나는 항상 아프다.')
p+=ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {FA("hardly")} {tg("angry","C(a)")}.','')],'Syd는 거의 화내지 않는다.')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important"><b>②</b> 일반 {V} ⇒ {S} + <span class="ar" data-d="f"><span class="pt">{FAC}</span> + <span class="nw">{V}<span class="lab">수식</span></span></span> + {C("O")}</div></div>'
p+=ex([duo(f'{tg(ms("They"),"S")} {FA("usually")} {tg(mv("eat"),"V")} {tg("some bread","O")}.','')],'그들은 보통 빵을 좀 먹는다.')
p+=ar2(f'<span class="ar" data-d="f"><span class="pt">{tg(ms("He"),"S")}</span> {FA("barely")} <span class="nw">{tg(mv("touches"),"V")}<span class="lab">수일치</span></span></span> {tg("his truck","O")}.','','그는 자신의 트럭을 거의 만지지 않는다.')
p+=f'<div class="frm"><div class="fr"><b>③</b> m.v ⇒ {S} + {C("m.v")} + {FAC} + {V} <span class="sg">(원형)</span> + {C("O")}</div></div>'
p+=ex([duo(f'{tg(ms("She"),"S")} {tg(wv("can"),"m.v")} {FA("sometimes")} {tg(mv("help"),"V")} {tg("the kids","O")}.','')],'그녀는 가끔 아이들을 도울 수 있다.')
p+=ex([duo(f'{tg(ms("Syd"),"S")} {tg(wv("should"),"m.v")} {FA("rarely")} {tg(mv("climb"),"V")} {tg("a big tree","O")}.','')],'Syd는 큰 나무에 거의 오르지 말아야 한다.')
OUT['z10']=pg1(T,p)+ARRJS

# ============ 11/02 중1B Do/Does/Did ============
T='Do / Does / Did'
MVc=C("m.v")
def arx2(a,b,lab,n): return f'<span class="ar" data-d="f"><span class="pt">{a}</span> <span class="nw">{b}<span class="lab">{lab}</span></span></span>'
p=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important"><b>①</b> {MVc} ⇒ <span class="ar" data-d="f"><span class="pt">{MVc}</span> + <span class="nw">{V}<span class="lab">수식</span></span></span></div></div>'
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important"><b>평서</b> : {S} + <span class="ar" data-d="f"><span class="pt"><span class="wave">do / does / did</span></span> + <span class="nw">{V}<span class="lab">강조</span></span></span> + {C("O")}</div>'
p+=f'<div class="fr"><b>부정</b> : {S} + do / does / did + not + {V} + {C("O")}</div><div class="fr" style="margin-left:34px">줄임말 &nbsp;don\'t · doesn\'t · didn\'t</div><div class="fr"><b>의문</b> : Do / Does / Did + {S} + {V} + {C("O")} + ?</div></div>'
def ex3(S_,aux,rest,lab,suf=''):
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(S_+" "+arx2(tg(wv(aux),"m.v"),rest[0],lab,0)+" "+rest[1],"",96)}</p>{suf}</div>\n'
# 강조
p+=ex3(tg(ms("I"),"S"),'do',(tg(mv("care"),"V"),'for a dog.'),'강조')
p+=ex3(tg(ms("Syd"),"S"),'does',(tg(mv("help"),"V"),'the poor.'),'강조')
p+=ex3(tg(ms("The girl"),"S"),"doesn't",(tg(mv("wear"),"V"),'a cap.'),'부정')
p+=ex3(tg(ms("She"),"S"),"didn't",(tg(mv("work"),"V"),'at the store.'),'부정')
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(arx2(tg(wv("Do"),"m.v"),tg(mv("need"),"V"),"의문",0).replace("</span></span></span>","</span></span></span>",1)[:0]+"",""+"",96)}</p></div>' if False else ''
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(arx2(tg(wv("Do"),"m.v")+" "+tg(ms("you"),"S"),tg(mv("need"),"V"),"의문",0)+" a cup?","",96)}</p></div>\n'
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(arx2(tg(wv("Does"),"m.v")+" "+tg(ms("he"),"S"),tg(mv("like"),"V"),"의문",0)+" to play games?","",96)}</p></div>\n'
p+=f'<div class="frm"><div class="fr"><b>②</b> 일반 {V} ⇒ V3 : {S} + do / does / did + {C("O")} <span class="sg">({C("n")})</span> &nbsp;{red("⇒ "+C("n")+" 의 행동을 하다")}</div></div>'
p+='<div class="vbox" style="margin-left:60px"><div class="vr">homework</div><div class="vr">job</div><div class="vr">duty</div><div class="vr"><span class="wave">one\'s</span> best <span class="sg">(소유격 : my · your · his · her · their · our · its) &nbsp;⇒ \'최선을 다하다\'</span></div></div>'
p+=f'<div class="frm"><div class="fr">{S} 기준</div><div class="fr" style="margin-left:34px">do ⇒ 1인칭 / 2인칭 / 복수 {C("n")}s</div><div class="fr" style="margin-left:34px">does ⇒ 3인칭 + 단수 {C("n")}</div><div class="fr" style="margin-left:34px">did ⇒ 과거</div></div>'
p+=ex([duo(f'{tg(ms("I"),"S")} {tg(mv("did"),"V")} <span class="wave" style="text-decoration-color:#B03030">{tg("my best","O")}</span>.','')],'나는 최선을 다했다.')
p+=ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("does"),"V")} <span class="wave" style="text-decoration-color:#B03030">{tg("his homework","O")}</span>.','')],'Syd는 자신의 숙제를 한다.')
OUT['z11']=pg1(T,p)+ARRJS

# ============ 11/03 초6A 의문사 How / Why ============
def exq(lead,aux,S_,V_,rest):
    en=f'{lead} <span class="ar" data-d="f"><span class="pt">{RBX(tg(aux,"m.v"))}</span> {S_} <span class="nw">{V_}<span class="lab">원형</span></span></span> {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",96)}</p></div>\n'
def exb(lead,aux,rest):
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(lead+" "+RBX(tg(aux,"be V"))+" "+rest,"",30)}</p></div>\n'
T='의문사 - How'
p=f'<div class="frm"><div class="fr">Be {V} ⇒ How + {RBX("be"+V)} + {C("C")} <span class="sg">({C("n")})</span> ⇒ {RBX("상태 / 상황")}</div></div>'
p+=exb('How','is','the day today?').replace('the day today?','your day today?')
p+=exb('How','was','your test?')
p+=exb('How','are','you?')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">일반 {V} ⇒ How + <span class="ar" data-d="f"><span class="pt"><span class="wave">do / does / did</span></span> + {S} + <span class="nw">{V}<span class="lab">원형</span></span></span> + ? ⇒ {RBX("방법")}</div></div>'
p+=exq('How','did',tg(ms("you"),"S"),tg(mv("finish"),"V"),'the job?')
p+=exq('How','does',tg(ms("Syd"),"S"),tg(mv("teach"),"V"),'students?')
p+=exq('How','do',tg(ms("I"),"S"),tg(mv("open"),"V"),'the door?')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">m.v ⇒ How + <span class="ar" data-d="f"><span class="pt">{C("m.v")}</span> + {S} + <span class="nw">{V}<span class="lab">원형</span></span></span> + ? ⇒ {RBX("방법")}</div></div>'
p+=exq('How','could',tg(ms("you"),"S"),tg(mv("make"),"V"),'new friends at school?')
p+=exq('How','will',tg(ms("you"),"S"),tg(mv("get"),"V"),'to the park?')
p+=exq('How','can',tg(ms("I"),"S"),tg(mv("eat"),"V"),'this seafood?')
OUT['z12']=pg1(T,p)+ARRJS
T='의문사 - Why'
p=f'<div class="frm"><div class="fr" style="padding-bottom:64px !important">m.v ⇒ Why + <span class="ar" data-d="f"><span class="pt"><span class="wave">{C("m.v")}</span></span> + {S} + <span class="nw">{V}<span class="lab">원형</span></span></span> + ? ⇒ 이유</div></div>'
p+=exq('Why','should',tg(ms("I"),"S"),tg(mv("sleep"),"V"),'with a dog?')
p+=exq('Why','could',tg(ms("they"),"S"),tg(mv("drink"),"V"),'more water?')
p+=exq('Why','will',tg(ms("Syd"),"S"),tg(mv("help"),"V"),'that guy?')
OUT['z13']=pg1(T,p)+ARRJS

# ============ 11/03 중2 n절 - that절 ============
T='<span class="circ">n</span>절의 종류'
def th(lead,v,mid,rest,nat):
    en=f'{lead} <span class="ar" data-d="f"><span class="pt">{tg(mv(v),"V")}</span> {mid} <span class="nw">{tg("(that)","Con")}<span class="lab">생략 가능</span></span></span> {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",96)}</p><div class="natural">{nat}</div></div>\n'
p=hd('<span class="circ" style="width:1.5em;height:1.5em">1</span> that 절')
O1=C("O")+'<sub>1</sub>'; O2=C("O")+'<sub>2</sub>'
p+=f'<div class="frm"><div class="fr" style="padding-bottom:50px !important">V3 ⇒ {S} + {V} + {tg("(that)","Con")} + {tg(S+" + "+V,C("O")+" 자리")}</div><div class="fr" style="margin-left:30px">{red("(that) 생략 가능 &nbsp; ㄴ 뒤 문장은 완전")}</div></div>'
p+=f'<div class="dnote" style="margin:0 0 2px 38px">{V} 의 종류 <span class="sg">(생각 / 의견)</span></div><div class="vbox" style="margin-left:60px"><div class="vr">think / believe</div><div class="vr">know / say</div><div class="vr">understand / ask</div><div class="vr">realize / suggest</div><div class="vr">mean / mention</div></div>'
p+=th(tg(ms("I"),"S"),'thought','',f'{tg(ms("Jane"),"S")} {tg(mv("was"),"V")} a kind man.','나는 Jane이 친절한 사람이라고 생각했다.')
p+=th(tg(ms("The girl"),"S"),'believed','',f'{tg(ms("math"),"S")} {tg(mv("was"),"V")} so hard.','그 소녀는 수학이 매우 어렵다고 믿었다.')
p+=th(tg(ms("This guy"),"S"),'mentioned','',f'{tg(ms("Syd"),"S")} {tg(mv("taught"),"V")} her English well.','이 남자는 Syd가 그녀에게 영어를 잘 가르쳤다고 말했다.')
p+=th(tg(ms("He"),"S"),'means','',f'{tg(ms("all students"),"S")} {tg(mv("are"),"V")} lazy.','그는 모든 학생이 게으르다는 뜻으로 말한다.')
p+=f'<div class="frm" style="margin-top:14px"><div class="fr" style="padding-bottom:50px !important">V4 ⇒ {S} + {V} + {O1} <span class="sg">(alive)</span> + {tg("(that)","Con")} + {tg(S+" + "+V,O2+" 자리")} <span class="sg">(stuff)</span></div><div class="fr" style="margin-left:30px">{red("(that) 생략 가능 &nbsp; ㄴ 뒤 문장은 완전")}</div></div>'
p+=f'<div class="dnote" style="margin:0 0 2px 38px">{V} 의 종류</div><div class="vbox" style="margin-left:60px"><div class="vr">tell / promise</div><div class="vr">persuade / announce</div><div class="vr">advise / inform</div><div class="vr">warn / show</div></div>'
p+=th(tg(ms("I"),"S"),'told',f'{tg("my friend","O")}','Syd ate too much pizza.'.replace('Syd',f'{tg(ms("Syd"),"S")}',1).replace('ate',f'{tg(mv("ate"),"V")}',1),'나는 내 친구에게 Syd가 피자를 너무 많이 먹었다고 말했다.')
p+=th(tg(ms("They"),"S"),'advised',f'{tg("her","O")}',f'{tg(ms("their dog"),"S")} {tg(mv("was"),"V")} dangerous.','그들은 그녀에게 자신들의 개가 위험하다고 충고했다.')
p+=th(tg(ms("She"),"S"),'warned',f'{tg("her son","O")}',f'{tg(ms("he"),"S")} {tg(mv("shouldn\'t"),"V")} play games.','그녀는 아들에게 그가 게임을 하면 안 된다고 경고했다.')
p+=th('<span style="font-size:.8em">'+tg(ms("The doctor"),"S"),'persuaded',f'{tg("me","O")}',f'{tg(ms("I"),"S")} {tg(mv("had to"),"V")} eat more vitamin C.</span>','의사는 내게 비타민 C를 더 많이 먹어야 한다고 설득했다.')
OUT['z14']=pg1(T,p)+ARRJS

# ============ 11/04 초5A 가주어 It / 의미상의 S ============
CN=C("n"); CA=C("a"); CV=C("v")
T=f'to + {CV} ({CN})'
p=hd(f'It … to + {CV} 구문 ⇒ {CN} 용법')
p+=f'<div class="frm"><div class="fr" style="padding-bottom:62px !important;font-size:21px">{red("*")} <span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>To + "+V+"</span>","S (n)")}</span> + be{V} + {C("C")} ({CA}) <span class="nw">&emsp;&emsp;<span class="lab">이동</span></span></span></div>'
p+=f'<div class="fr" style="font-size:20px">{red("⇒ S가 길어져서 뒤로 이동 (to + v)")}</div>'
p+=f'<div class="fr" style="font-size:21px">{RBX("It 사용")} ⇒ It + be{V} + {C("C")} ({CA}) + to + {CV} ({CN})</div><div class="fr" style="font-size:20px">{red("⇒ 대상에 대한 언급이 X (뜻이 X)")}</div></div>'
def itex(first,mid,last,rest,q):
    a=f'<span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>"+first+"</span>","S (n)")}</span> {mid} {last}.<span class="nw">&emsp;<span class="lab">이동</span></span></span>'
    b=f'⇒ {tg(ms("It"),"S")} {rest}'
    return (f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(a,"",84)}</p>'
            f'<p class="flow">{duo2(b,"",34)}</p><div class="natural" style="color:#B03030">{q}</div></div>\n')
p+=itex('To write a letter',f'{tg(mv("is"),"be V")} not','easy',f'{tg(mv("is"),"be V")} not easy to write a letter.','편지를 누구한테 쓰는지? / 누가 쓰는지?')
p+=itex('To fix a car',f'{tg(mv("was"),"be V")}','important',f'{tg(mv("was"),"be V")} important to fix a car.','누구한테 중요한지? / 누가 차를 고치는지?')
p+=itex('To draw a picture',f'{tg(mv("is"),"be V")}','good',f'{tg(mv("is"),"be V")} good to draw a picture.','누구한테 좋은지? / 누가 그리는지?')
p+=f'<div class="dnote" style="margin:6px 0 0 38px;font-size:22px">⇒ {CN}(대상)에 대한 정보가 \'X\'</div>'
OUT['y1']=pg1(T,p)+ARRJS

T=f'의미상의 {C("S")}'
p=f'<div class="dnote" style="margin:0 0 6px 38px;font-size:21px">⇒ {CN}(대상)에 대한 정보를 주기 위해 사용</div>'
p+=f'<div class="frm"><div class="fr" style="padding-bottom:56px !important;font-size:19px">{red("*")} It + be{V} + <span class="ar" data-d="f"><span class="pt">{C("C")} ({CA})</span> + <span class="nw">[ for + {CN} / of + {CN} ]<span class="lab">결정</span></span></span> + to + {CV}.</div>'
p+=f'<div class="fr" style="font-size:20px">( {C("P")} + {CN} ) ⇒ {C("ad")} 위치 &nbsp;{red("형식 구성이 X · 생략 가능")}</div></div>'
p+=f'<div class="sub2" style="color:#B03030">{CA} 기준</div>'
p+=f'<div class="vbox" style="margin-left:60px"><div class="vr"><b>for + {CN}</b> ⇒ easy, difficult, hard, important, surprising, interesting … <span class="sg">(상황)</span></div><div class="vr"><b>of + {CN}</b> ⇒ kind, nice, cruel, rude, wise, smart, foolish, careful … <span class="sg">(사람의 성격, 지능)</span></div></div>'
def fo(a,w,prep,who,rest,nat):
    en=f'{tg(ms("It"),"S")} {tg(mv(w[0]),"be V")} <span class="ar" data-d="f"><span class="pt">{tg(w[1],"C (a)")}</span> <span class="nw">{RBX(prep+" "+who)}<span class="lab">{a}</span></span></span> {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",62)}</p><div class="natural">{nat}</div></div>\n'
p+=hd('① for')
p+=fo('상황',('is','important'),'for','us','to make a new robot.','우리한테 중요함')
p+=fo('상황',('was','difficult'),'for','Syd','to solve a problem.','Syd한테 어려움')
p+=hd('② of')
p+=fo('성격',('is','nice'),'of','Syd','to help a kid.','Syd가 착함')
p+=fo('성격',('was','smart'),'of','Jack','to teach students.','Jack이 똑똑함')
OUT['y2']=pg1(T,p)+ARRJS

# ============ 11/04 중1A 동명사 ============
CN=C("n"); CA=C("a"); CV=C("v"); CS=C("S"); CO=C("O"); CC=C("C"); CP=C("P")
T=f'{CV}-ing ({CN}) 동명사'
p=f'<div class="frm"><div class="fr" style="font-size:22px;padding-bottom:6px !important">{CV} <span class="sg">(행동)</span> → {CV}-ing <span class="sg">(이름)</span></div><div class="fr" style="font-size:20px">↳ {CV}의 의미는 가지고 있다 <span class="sg">(품사는 {CN})</span></div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:18px">{CN} ⇒ ( {CS} 위치 / {CO} 위치 / {CC} 위치 / {CP} + {CV}-ing 위치 )</div></div>'
# S 위치
p+=hd(f'{CS} 위치')
p+=f'<div class="frm"><div class="fr" style="font-size:21px;padding-bottom:74px !important"><span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>"+CV+"-ing + <span style=color:#C0392B>("+CN+")</span></span>","S 자리")}</span> + <span class="nw">be{V}<span class="lab">단수</span></span></span> + {CC} ({CA}) &nbsp;{red("↳ ("+"n"+") 생략 가능")}</div>'
p+=f'<div class="fr" style="font-size:20px">{red("* 행동은 셀 수 X ⇒ be"+"V"+"는 단수")}</div></div>'
def sx(first,vb,rest):
    en=f'<span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>"+first+"</span>","S (n)")}</span> <span class="nw">{tg(mv(vb),"be V")}<span class="lab">단수</span></span></span> {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",62)}</p></div>\n'
p+=sx('Fixing her truck','is','not hard.')
p+=sx('Helping children','is','good for you.')
# O 위치
p+=hd(f'{CO} 위치')
p+=f'<div class="frm"><div class="fr" style="font-size:21px;padding-bottom:56px !important">{CS} + <span class="ar" data-d="f"><span class="pt">{CV}</span> + <span class="nw">{CV}-ing<span class="lab">{CO} 자리</span></span></span></div></div>'
p+=f'<div class="sub2" style="color:#B03030">{CV}의 종류</div>'+kl(['finish','avoid','enjoy','put off','give up','stop','mind','postpone','suggest','deny','keep …'])
def ox(s_,v_,ing,rest):
    en=f'{tg(ms(s_),"S")} <span class="ar" data-d="f"><span class="pt">{tg(mv(v_),"V")}</span> <span class="nw">{tg("<span class=wave>"+ing+"</span>","V-ing")}</span></span> {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",52)}</p></div>\n'
p+=ox('Syd','stops','cleaning','the room.')
p+=ox('I','gave up','meeting','a girl.')
# C 위치
p+=hd(f'{CC} 위치')
p+=f'<div class="frm"><div class="fr" style="font-size:21px;padding-bottom:56px !important"><span class="ar" data-d="f"><span class="pt">{CS}</span> + {RBX("be"+V)} + <span class="nw">{CV}-ing<span class="lab">{CC} 자리</span></span></span> &nbsp;{red("(수량 X)")}</div></div>'
p+=f'<div class="sub2" style="color:#B03030">추상 / 관념 {CN} : 설명이 필요한 {CN}</div>'+kl(['issue','plan','hobby','habit','schedule','idea','vision','opinion','way','fact','news …'])
def cx(s_,rest,ing,tail):
    en=f'<span class="ar" data-d="f"><span class="pt">{RBX(tg(ms(s_),"S"))}</span> {tg(mv("is"),"be V")} <span class="nw">{tg("<span class=wave>"+ing+"</span>","V-ing")}</span></span> {tail}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",52)}</p></div>\n'
p+=cx('My hobby','','reading','a book.')
p+=cx('Her idea','','entering','the cave.')
OUT['u1']=pg1(T,p)+ARRJS

# ============ 11/04 중1A P + v-ing 위치 ============
T=f'{CP} + {CV}-ing 위치'
p=f'<div class="frm"><div class="fr" style="font-size:22px;padding-bottom:40px !important">⇒ {tg("<span class=wave>"+CP+" + "+CV+"-ing</span>","ad 위치")} , {CS} + {CV}</div></div>'
p+=hd(f'① by + {CV}-ing , {CS} + {CV}')
p+=f'<div class="frm"><div class="fr" style="font-size:21px;padding-bottom:56px !important">⇒ <span class="ar" data-d="f"><span class="pt">( 원인 )</span> &emsp;&emsp;&emsp; <span class="nw">( 결과 )<span class="lab"></span></span></span></div></div>'
def by(first,mid,s_,rest,nat):
    en=f'{tg("<span class=wave>"+first+"</span>","ad")}, {tg(ms(s_),"S")} {tg(mv(mid),"V")} {rest}'
    if len(first)>30: en='<span style="font-size:.88em">'+en+'</span>'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",34)}</p><div class="natural">{nat}</div></div>\n'
p+=by('By eating pizza too much','felt','he','very bad.','피자를 너무 많이 먹어서 그는 몸이 아주 안 좋았다.')
p+=by('By listening to music with my friend','feel','I','comfortable.','친구와 음악을 들으면서 나는 편안하다.')
p+=hd(f'② {CS} + look + forward + to + {CV}-ing')
p+=f'<div class="frm"><div class="fr" style="font-size:21px">{red("( "+"P"+" + "+"n"+" )")} ⇒ expect</div></div>'
def lf(s_,vb,rest,nat):
    en=f'{tg(ms(s_),"S")} {RBX(tg(mv(vb[0]),"V")+" "+vb[1]+" "+tg("to","P")+" "+vb[2])} {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",34)}</p><div class="natural">{nat}</div></div>\n'
p+=lf('Syd',('looks','forward','meeting'),'his daughter.','Syd는 그의 딸을 만나기를 기대한다.')
p+=lf('The man',('is looking','forward','taking'),'a test.','그 남자는 시험을 보기를 기대하고 있다.')
OUT['u2']=pg1(T,p)+ARRJS

# ============ 11/05 중2 2블록 7회(10/20) 수식 요소 ============
CN=C("n"); CA=C("a"); CV=C("v"); CS=C("S"); CO=C("O"); CC=C("C"); CP=C("p"); CD=C("ad")
def vr(k,t): return f'<div class="vr"><b class="k">{k}</b> {t}</div>'
def vb(*rows): return '<div class="vbox">'+''.join(rows)+'</div>'
def fr1(t,fs=21,pb=None):
    st=f'font-size:{fs}px'+(f';padding-bottom:{pb}px !important' if pb else '')
    return f'<div class="frm"><div class="fr" style="{st}">{t}</div></div>'
T='수식 요소의 종류'
p=hd(f'① {CD} ; {CA} + ly')+kl(['sadly','happily','easily'])
p+=f'<div class="sub2">단어 자체가 {CD}인 경우</div>'
p+=vb(vr('hard',f'{CA} / {CD} ⇒ hardly <span class="sg">(거의 ~않다)</span>'),vr('fast',f'{CA} / {CD} ⇒ <span class="xto">fastly</span> <span class="sg">(X)</span>'),vr('late',f'{CA} / {CD} ⇒ lately <span class="sg">(최근에)</span>'))
p+=hd(f'② {C("m.v")} ; {CS} + {C("m.v")} + {CV}')+kl(['can','would','have to','may'])
p+=hd(f'③ {CN} 꾸미는 {CA}')+fr1(f'<span class="ar" data-d="f"><span class="pt">{CA}</span> + <span class="nw">{CN}</span></span>',21,34)
p+=f'<div class="sec-title" style="margin:6px 0 2px;font-size:19px;white-space:nowrap">④ {C("con")} : {C("con")} + {CS} + {CV} , {CS} + {CV} = {CS} + {CV} + {C("con")} + {CS} + {CV}</div>'
p+=vb(vr('등위','Fanboys ⇒ for, and, nor, but, or, yet, so'),vr(f'{CN}절','that절, whether, if절, 의문사절'),vr('시간','when, while, as'),vr('양보','although, even if, even though, though'),vr('이유','because, since, as'),vr('가정','if, when, providing, provided'),vr('목적','so that, in order that'))
B_v7a=p
p=hd(f'⑤ {CP} + {CN}')+fr1(f'{CS} + <span class="ar" data-d="b"><span class="pt">{CV}</span> + <span class="nw">{CP} + {CN}<span class="lab">문장 전체 수식</span></span></span>',21,64)
p+=vb(vr(f'이동 {CP}','to, from, for, around, over, up, down'),vr(f'위치 {CP}','in, on, at, under, above, beside, next to'),vr(f'시간 {CP}','during, for, after, since, every, previous'),'<div class="vr" style="margin-left:34px"><span class="sg">↳ 포인트의 시간, 기간의 시간, 기한의 시간, 상황의 시간</span></div>',vr(f'추가 {CP}','like, such as, about, around, as'))
p+=hd(f'⑥ {C("d")} + {CN}')
p+=hd('⑦ R.P ⇒ who, whom, that, whose, which, what')
p+=hd('⑧ R.ad ⇒ when, where, how, why')
p+=hd('⑨')+fr1(f'<span class="ar" data-d="b"><span class="pt">{CN}</span> + <span class="nw">to + {CV} <span class="sg">(a)</span><span class="lab">수식</span></span></span>',21,64)
p+=vb(vr('(1)','X'),vr('(2)',CP),vr('(3)',CN))
B_v7b=p
p=hd(f'⑩ to + {CV} <span class="sg">(ad)</span>')
p+=vb(vr('',f'to + {CV} , {CS} + {CV}'),vr('',f'in order to + {CV} , {CS} + {CV}'),vr('',f'so as to + {CV} , {CS} + {CV}'))
p+=hd(f'⑪ [ to + {CV} / {CV}-ing ] + {CN} <span class="sg">생략 가능</span>')
def e0(en,pad=10): return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",pad)}</p></div>\n'
p+=e0('Syd <span style="text-decoration:underline">finds</span> a key ⇒')
p+=vb(vr('','finding a key is easy'),vr('','to find a key is easy'))
p+=hd(f'⑫ {CN}구 ⇒ 동격 {CN}')
p+=fr1(f'<span class="ar" data-d="b"><span class="pt">{CN}</span> <span class="nw">( {CN}구 )<span class="lab">수식 (생략이 가능)</span></span></span>',21,70)
en=f'<span class="ar" data-d="b"><span class="pt">{tg("Syd","S")}</span> <span class="nw">{tg("( a teacher at the school )","동격 (n)")}<span class="lab">수식 (생략 가능)</span></span></span> {tg(mv("is"),"V")} kind.'
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",92)}</p></div>\n'
B_v7c=p

# ============ 11/05 중2 2블록 8회(10/22) to+v의 기능 ============
def rt(txt,lab): return f'<span style="display:inline-block;position:relative;margin-bottom:20px">{txt}<span style="position:absolute;left:50%;transform:translateX(-50%);top:100%;margin-top:-2px;font-size:15px;line-height:1;color:#B03030;font-weight:700;border:2px solid #C0392B;border-radius:50%;padding:1px 6px">{lab}</span></span>'

TV_=f'to + {CV}'
T=f'to + {CV}의 기능'
def ex2(pre,pt,nw,post='',pad=58):
    en=f'{pre}<span class="ar" data-d="b"><span class="pt">{pt}</span> <span class="nw">{nw}<span class="lab">수식</span></span></span>{post}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",pad)}</p></div>\n'
p=hd(f'① {CN} 용법')
p+=vb(vr(CS,f'{rt(TV_,"n")} + be{CV} + {CC} <span style="color:#B03030">⇒ 행동은 셀 수 없어서 단수</span>'),
      vr(CO,f'{CS} + {CV} + {rt(TV_,"n")} ⇒ {CV}의 종류'))
p+=kl(['want','wish','hope','decide','ask','allow','need','promise','expect','force','order','plan'])
p+=vb(vr(CC,f'{CS} + be{CV} + {rt(TV_,"n")} ⇒ {CS}는 추상, 관념 {CN}'))
p+=kl(['vision','opinion','fact','plan','dream','idea','way','hobby','habit'])
p+=hd(f'② {CA} 용법')
p+=vb(vr(CC,f'⇒ {CS} + be{CV} + {rt(TV_,"a")} ⇒ {CS}가 살아있는 대상'))
p+=e0('Syd is to fly to the sky')
B_v8a=p
def W(x): return '<div style="break-inside:avoid">'+x+'</div>'
p=f'<div class="frm"><div class="fr" style="font-size:21px;padding-bottom:50px !important"><span class="ar" data-d="b"><span class="pt">{CN}</span> + <span class="nw">to + {CV}<span class="lab">(a) 수식</span></span></span> ⇒</div></div>'
p+=W(vb(vr('',f'{CN} + {TV_} + x ⇒ 일반 v3 결핍'))+ex2('I have a ','car','to drive'))
p+=W(vb(vr('',f'{CN} + {TV_} + {CP} ⇒ vi 문제 결핍'))+ex2('she bought a ','chair','to sit on'))
p+=W(vb(vr('',f'{CN} + to + {CV} + {CN} ⇒ 꾸밈을 받는 {CN}가 추상 / 관념 {CN}'))+ex2('Syd knows a ','hobby','to play a game'))
B_v8b=p
p=hd(f'③ {CD}적 용법')
p+=f'<div class="sub2">목적</div>'
p+=vb(vr('',f'to + {CV} , {CS} + {CV}'),vr('',f'in order to + {CV} , {CS} + {CV}'),vr('',f'so as to + {CV} , {CS} + {CV}'))
p+=f'<div class="dnote" style="margin:0 0 6px 38px">⇒ ~하기 위해서</div>'
p+=f'<div class="sub2">{CA} 수식</div>'
p+=fr1(f'{CS} + be{CV} + <span class="ar" data-d="b"><span class="pt">{CA}</span> + <span class="nw">to + {CV} <span class="sg">(ad)</span><span class="lab">수식</span></span></span> ⇒ about',21,64)
p+=f'<div class="sub2">구문</div>'
p+=vb(vr('',f'{CS} + live to be {CN} <span class="sg">(나이)</span> ⇒ 몇 살까지 산다'),vr('',f'{CS} + grow up to be {CN} <span class="sg">(직업)</span> ⇒ 직업이 되었다'))
B_v8c=p

OUT['v7']=pg1('수식 요소의 종류',B_v7a+B_v7b+B_v7c)+ARRJS
OUT['v8']=pg1(f'to + {CV}의 기능',B_v8a+B_v8b+B_v8c)+ARRJS

# ============ 11/05 중2 3블록 4회 (if / whether / It...that) ============
CCON=C("Con"); CO=C("O")
def topn(x,lab): return f'<span style="display:inline-block;position:relative">{x}<span style="position:absolute;left:0;top:-30px;white-space:nowrap;font-size:16px;font-weight:700;color:#B03030">{lab}</span></span>'
def exw(inner,pad=64): return f'<div class="ex t1" style="padding-top:26px;margin-bottom:6px !important"><span class="ex-mark">ex)</span><p class="flow">{duo2(inner,"",pad)}</p></div>\n'
def pt_(w,t): return tg(w,t)
# ---- w1 <if - (Con)>
T=f'if - ({CCON})'
p=f'<div class="frm"><div class="fr" style="font-size:22px">일반 {CCON} - if <span class="sg">(만약 ~라면…)</span></div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:20px;padding-bottom:30px !important;white-space:nowrap">* if + {CS} + {tg(CV,"현재")} , {CS} + will + {tg(CV,"원형")}</div>'
p+=f'<div class="fr" style="font-size:20px;padding-bottom:30px !important;white-space:nowrap">⇒ {CS} + will + {tg(CV,"원형")} + if + {CS} + {tg(CV,"현재")} &nbsp;{red("← 위치 변경 가능")}</div></div>'
en=f'<span class="ar" data-d="b"><span class="pt">{tg("<span class=wave>If</span>","Con")} {tg("he","S")} {tg("helps","V")} a kid,</span> {tg(ms("his mom"),"S")} <span class="nw">{RBX(tg(mv("will"),"m.v"))}<span class="lab">(X)</span></span></span> {tg("appreciate","V")} it a lot.'
p+=exw(en,100)
en=f'{tg(ms("Jack"),"S")} <span class="ar" data-d="f"><span class="pt">{RBX(tg(mv("will"),"m.v"))}</span> {tg("shout","V")} at her <span class="nw">{tg("<span class=wave>if</span>","Con")} {tg("she","S")} {tg("is","V")} so late at school.<span class="lab">(X)</span></span></span>'
p+=exw(en,100)
OUT['w1']=pg1(T,p)+ARRJS
# ---- w2 <if / whether - (Con)>
T=f'if / whether - ({CCON})'
p=f'<div class="frm"><div class="fr" style="font-size:20px;padding-bottom:84px !important;white-space:nowrap">* <span class="ar" data-d="b"><span class="pt">{CS} + {CV}</span> + <span class="nw">{tg("[ <span class=wave>if / whether</span> ] + "+CS+" + "+CV,"O ( n절 Con )")}<span class="lab">이동 X</span></span></span> &nbsp;{red("⇒ ~인지 아닌지 (확실치 X)")}</div></div>'
p+=f'<div class="sub2">{CV}의 종류 <span class="sg" style="font-size:.7em">(정보에 관한 {CV})</span></div>'
p+=vb(vr('','wonder, want to [ know / see ], ask'),vr('',"don't know, not sure, 명령문 'tell'"),vr('','can tell, doubt …'))
def wx(sub,vb_,wh,rest,ornot,tail,ps=(0,)):
    en=f'{tg(ms(sub),"S")} <span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>"+vb_+"</span>","V")}</span> <span class="nw">{topn(RBX(tg(wh,"Con")),ornot)}</span></span> {rest} {red("+ (or not)(O)")}'
    return exw('<span style="font-size:.86em">'+en+'</span>',52)
p+=wx('Syd','wondered','whether','his wife was pretty.','(or not)(O)',0)
p+=wx('I',"don't know",'whether','he can speak English well.','(or not)(O)',0)
p+=wx('They',"aren't sure",'if','Mack finished his duty.','(or not)(X)',0)
p+=wx('The boy','doubted','if','a dog ate a lot of bones.','(or not)(X)',0)
OUT['w2']=pg1(T,p)+ARRJS
# ---- w3 <It ... that (Con)>
T=f'It ··· that ({CCON})'
p=f'<div class="frm"><div class="fr" style="font-size:20px;padding-bottom:44px !important;white-space:nowrap">It + be{CV} + {CC} <span class="sg">(a)</span> + {tg("<span class=wave>that + "+CS+" + "+CV+"</span>","완전한 문장")}</div><div class="fr">{red("⇒ about의 의미")}</div></div>'
def itx(vb_,adj,rest):
    en=f'{tg(ms("It"),"S")} {tg(mv(vb_),"V")} {tg(adj,"C(a)")} {tg("that","Con")} {rest}'
    return exw(en,40)
p+=itx('is','nice','his friend becomes rich.')
p+=itx('was','false',"Syd got 'F' grade.")
p+=itx('is','good','she is healthy.')
OUT['w3']=pg1(T,p)+ARRJS

# ============ 초5B 11/05 업로드: 방향 전치사 / 일반 Con / it의 종류 / 미래시제 ============
CPP=C("P"); CMV=C("m.v"); CCON=C("Con"); CAD=C("ad")
def pex(subj,vb_,pre,noun,tail='.',sp=True):
    s_=ms(subj) if sp else subj
    en=f'{s_} {tg(mv(vb_),"V")} {tg(pre,"P")} {RBX(tg(noun,"장소"))}{tail}'
    return f'<div class="ex t1" style="margin-bottom:6px !important"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",56)}</p></div>\n'
T=f'방향 전치사 ({CPP})'
p=f'<div class="frm" style="margin-top:6px"><div class="fr" style="font-size:21px">⇒ {CAD} 위의 C 생략 가능</div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:22px">V1 <span class="sg">(1형식)</span> : {CS} + {CV} + ( {CPP} + {CO} )</div></div>'
p+=vb(vr('①','direction C (방향) ✓'),vr('②','position C (위치)'))
p+=f'<div class="frm"><div class="fr" style="font-size:22px">{CS} ──{CV}──▶ {CPP} + {CO}</div><div class="fr" style="font-size:21px">⇒ {CS}가 ( {CPP} + {CO} )의 장소로 이동한다.</div></div>'
p+=f'<div class="sub2">이동 \'o\'</div>'
p+=vb(vr(CV,'C (direction) : go, come, fly, move, drive, jump, run, jog, leave …'),vr(CPP,f'C (direction) : to, from, around, across, along, over, into, toward &nbsp;{red("(into : ‘안으로’)")}'))
p+='<div style="height:18px"></div>'
p+=pex('I','go','to','school')
p+=pex('Syd','comes','from','Seoul')
p+=pex('They','fly','around','a city')
p+=pex('은채','moved','across','the bridge',sp=False)
p+=pex('The man','drove','along','the tree')
p+=pex('A girl','ran','toward','a dog')
p+=pex('She','jumps','into','a car')
p+=pex('Some people','jogged','over','a town')
p+=pex('Syd','left','from','Japan')
OUT['x1']=pg1(T,p)+ARRJS

T=f'일반 ({CCON})'
p=f'<div class="frm" style="margin-top:6px"><div class="fr" style="font-size:22px">Because ⇒ <u>Because</u> + {CS} + {CV} <span style="color:#B03030;font-weight:700">,</span> {CS} + {CV}</div><div class="fr" style="font-size:22px;margin-left:104px">{CS} + {CV} + because + {CS} + {CV}</div></div>'
def bx(en): return f'<div class="ex t1" style="margin-bottom:6px !important"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",56)}</p></div>\n'
p+=bx(f'{RBX(tg("Because","Con"))} {ms("Syd")} {mv("was")} fat, {ms("he")} {mv("couldn’t have")} a seat.')
p+=bx(f'{RBX(tg("Because","Con"))} {ms("I")} {mv("was")} so hungry, {ms("I")} {mv("ate")} three hotdogs.')
p+=bx(f'{ms("My father")} {mv("worked")} a lot {RBX(tg("because","Con"))} {ms("he")} {mv("wanted")} to buy a new house.')
OUT['x2']=pg1(T,p)+ARRJS

T='it의 종류'
p=f'<div class="frm" style="margin-top:6px"><div class="fr" style="font-size:22px">① it ⇒ 대명사 <span class="sg">(pronoun)</span> ⇒ 사물, 동물 … , <span class="stk">사람</span></div></div>'
p+=kl(['he, she, it …','some, any, no …'])
p+=bx(f'{ms("It")} {mv("is")} {tg("<span class=wave>my cat</span>","동물")}.')
p+=bx(f'{ms("It")} {mv("was")} {tg("<span class=wave>my bag</span>","사물")}.')
p+=f'<div class="frm"><div class="fr" style="font-size:22px">② it ⇒ 시간, 날씨, 거리, 계절, 요일, ‘<span class="wave">앞문장 전체</span>’</div><div class="fr" style="font-size:20px">{red("⇒ 비인칭 Ⓢ")}</div></div>'
def ix(w,k): return bx(f'{ms("It")} {mv("is")} {w}. &nbsp;<span style="font-size:.72em;font-weight:700">– {k}</span>')
p+=ix('sunny','날씨')
p+=ix('5km','거리')
p+=ix('Monday','요일')
p+=ix('summer','계절')
p+=f'<div class="frm"><div class="fr" style="font-size:22px">③ 앞에서 나온 모든 내용의 문장 ⇒ 그것 (it)</div></div>'
p+=bx(f'<span class="wave">Syd hit his friend and kicked a dog.</span><br>↳ {ms("It")} {mv("is")} so bad.')
p+=bx(f'<span class="wave">I studied English yesterday.</span><br>↳ {ms("It")} {mv("is")} great.')
OUT['x3']=pg1(T,p)+ARRJS

T=f'미래시제 ({CMV})'
p=hd(f'will &nbsp;{red("~할 것이다 · ‘no plan’ (계획 X)")}')
p+=f'<div class="frm"><div class="fr" style="font-size:21px">평서문 : {CS} + <span class="wave">will</span> + {CV}</div></div>'
p+=bx(f'{ms("I")} {mv("will")} do my homework.')
p+=f'<div class="frm"><div class="fr" style="font-size:21px">부정문 : {CS} + will + not + {CV} &nbsp;{red("(⇒ won’t)")}</div></div>'
p+=bx(f'{ms("Syd")} {mv("will")} not help the rich. {red("(⇒ won’t)")}')
p+=f'<div class="frm"><div class="fr" style="font-size:21px">의문문 : <span class="wave">will</span> + {CS} + {CV} + ?</div></div>'
p+=bx(f'{mv("Will")} {ms("she")} find a car?')
p+=hd(f'be going to &nbsp;{red("~할 예정이다 · ‘planned’ (계획된)")}')
p+=f'<div class="frm"><div class="fr" style="font-size:21px">평서문 : {CS} + {RBX("be"+CV)} + going + to + {CV}</div></div>'
p+=vb(vr('am','– I'),vr('are','– you, we, they, 복수 '+C("n")),vr('is','– he, she, it, 단수 '+C("n")))
p+=bx(f'{ms("They")} {mv("are")} going to fix a train.')
p+=f'<div class="frm"><div class="fr" style="font-size:21px">부정문 : {CS} + {RBX("be"+CV)} + not + going + to + {CV}</div></div>'
p+=kl(['am not','aren’t','isn’t'])
p+=bx(f'{ms("Syd")} {mv("is")} not going to teach students. {red("(⇒ isn’t)")}')
p+=f'<div class="frm"><div class="fr" style="font-size:21px">의문문 : {RBX("Be"+CV)} + {CS} + going + to + {CV} + ?</div></div>'
p+=kl(['Am','Are','Is'])
p+=bx(f'{mv("Am")} {ms("I")} going to eat pizza?')
OUT['x4']=pg1(T,p)+ARRJS

# ============ 초5B 조동사: 의무의 조동사 (9/29 2블록 2회) / may·can (10/1 2블록 3회) ============
def fq(lbl,f,extra=''): return f'<div class="frm"><div class="fr" style="font-size:21px">{lbl} : {f}{extra}</div></div>'
bs=f'be{CV}'
T=f'의무의 조동사 ({CMV})'
p=hd(f'① must &nbsp;{red("의무 (~해야 한다) / 추측 (~임이 틀림없다)")}')
p+='<div style="break-inside:avoid">'
p+=fq('추측 · 평서문',f'{CS} + must + {RBX(bs)} + {CC} <span class="sg">({CN} / {CA})</span>')
p+=bx(f'{ms("Syd")} {mv("must be")} {choice(tg("a teacher","n"),tg("sick","a"))}.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('추측 · 부정문',f'{CS} + must + <span class="wave">not</span> + {RBX(bs)} + {CC} <span class="sg">({CN} / {CA})</span>')
p+=bx(f'{ms("They")} {mv("must not be")} dirty. &nbsp;{red("⇒ (~일 리가 없다)")}')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('일반 · 평서문',f'{CS} + must + {CV}',f' &nbsp;{red("의무 (~해야 한다)")}')
p+=bx(f'{ms("I")} {mv("must")} {tg("<span class=wave>care for</span>","V")} my dog.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('일반 · 부정문',f'{CS} + must not + {CV}',f' &nbsp;{red("(~하면 안 된다)")}')
p+=bx(f'{ms("She")} {mv("must not")} {tg("<span class=wave>throw</span>","V")} coins.')
p+='</div>'
p+=hd(f'② have to &nbsp;{red("의무")}')
p+='<div style="break-inside:avoid">'
p+=fq('평서문',f'{CS} + [ has to / have to ] + {CV}',f' &nbsp;{red("⇒ 의무")}')
p+=f'<div class="frm"><div class="fr" style="font-size:19px">{red("has to : 3인칭 + 단수 &emsp; / &emsp; have to : 1인칭 / 2인칭 / 복수")}</div></div>'
p+=bx(f'{tg(ms("Syd’s wife"),"3인칭 + 단수")} {mv("has to")} live in Daejeon. <span style="font-size:.72em;font-weight:700">– 의무</span>')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('부정',f'{CS} + <span class="wave">do / does / did</span> + not + have + to + {CV}',f' &nbsp;{red("⇒ 불필요 (~할 필요 없다) · 선택권이 있는 의무")}')
p+=bx(f'{ms("She")} {tg("<span class=wave>doesn’t</span>","부정")} {mv("have to")} eat pizza. <span style="font-size:.72em;font-weight:700">– 불필요</span>')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('의문',f'Do / Does / Did + {CS} + have + to + {CV} + ?',f' &nbsp;{red("⇒ 의무")}')
p+=f'<div class="frm"><div class="fr" style="font-size:19px">{red("모든 "+CMV+" 뒤의 "+CV+"는 항상 원형")}</div></div>'
p+=bx(f'{mv("Do")} {ms("I")} have to drive a truck? <span style="font-size:.72em;font-weight:700">– 의무</span>')
p+=bx(f'{tg(mv("Did"),"과거")} {ms("Syd")} have to make a new table? <span style="font-size:.72em;font-weight:700">– 의무</span>')
p+='</div>'
p+=hd(f'③ should &nbsp;{red("~해야 한다 (선택권이 있는 의무)")}')
p+='<div style="break-inside:avoid">'
p+=fq('평서문',f'{CS} + should + {CV}')
p+=bx(f'{ms("Syd")} {mv("should")} sleep on the floor.')
p+=bx(f'{ms("I")} {mv("should")} throw a ball.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('부정문',f'{CS} + should + not + {CV}',f' &nbsp;{red("(⇒ shouldn’t)")}')
p+=bx(f'{ms("They")} {mv("shouldn’t")} touch gold.')
p+=bx(f'{ms("은채")} {mv("shouldn’t")} eat candy.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('의문문',f'Should + {CS} + {CV} + ?')
p+=bx(f'{mv("Should")} {ms("I")} stay here?')
p+=bx(f'{mv("Should")} {ms("he")} make a map?')
p+='</div>'
p+=hd('④ need to')
p+='<div style="break-inside:avoid">'
p+=fq('평서문',f'{CS} + [ need / needs ] to + {CV}',f' &nbsp;{red("(needs : 3인칭 + 단수)")}')
p+=bx(f'{ms("I")} {mv("need")} to take a test.')
p+=bx(f'{ms("She")} {mv("needs")} to find a key now.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('부정문',f'{CS} + do / does / did + not + need to + {CV}')
p+=kl(['do – 1인칭 / 2인칭 / 복수 '+CN,'does – 3인칭 + 단수','did – 과거'])
p+=bx(f'{ms("Syd")} {mv("doesn’t")} need to care for a dog.')
p+=bx(f'{ms("They")} {mv("don’t")} need to solve a problem.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('의문문',f'Do / Does / Did + {CS} + need to + {CV} + ?')
p+=bx(f'{mv("Do")} {ms("you")} need to drink water?')
p+=bx(f'{tg(mv("Did"),"과거")} {ms("she")} need to read a newspaper?')
p+='</div>'
OUT['n5']=pg1(T,p)+ARRJS

T=f'조동사 ({CMV}) - may / can'
p=f'<div class="frm" style="margin-top:6px"><div class="fr" style="font-size:21px">{CS} + {CMV} + {CV} : {CS}의 말투를 조절하기 위해 사용</div><div class="fr" style="font-size:19px">{red("모든 "+CMV+" 뒤의 "+CV+"는 동사원형")}</div></div>'
p+=hd('may')
p+=hd2 if False else ''
p+=f'<div class="sub2">① 허가 <span class="sg" style="font-size:.7em">(~해도 되다 · 공손)</span></div>'
p+='<div style="break-inside:avoid">'
p+=fq('평서문',f'{RBX("You")} + may + {CV}')
p+=bx(f'{RBX(ms("You"))} {mv("may")} read a comic book.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('부정문',f'{RBX("You")} + may + {RBX("not")} + {CV}')
p+=bx(f'{RBX(ms("You"))} {mv("may not")} drink juice.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('의문문',f'May + {RBX("I")} + {CV} + ?')
p+=bx(f'{mv("May")} {RBX(ms("I"))} kill a lion?')
p+='</div>'
p+=f'<div class="sub2">② 추측 <span class="sg" style="font-size:.7em">(아마도 ~일 것이다)</span></div>'
p+='<div style="break-inside:avoid">'
p+=fq('평서문',f'{CS} + may + {CV}')
p+=bx(f'{ms("Syd")} {mv("may")} meet a girl.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('부정문',f'{CS} + may + {RBX("not")} + {CV}')
p+=bx(f'{ms("He")} {mv("may not")} help the old man.')
p+='</div>'
p+=hd('can')
p+=f'<div class="sub2">① 허가 <span class="sg" style="font-size:.7em">(~해도 되다)</span></div>'
p+='<div style="break-inside:avoid">'
p+=fq('평서문',f'{RBX("You")} + can + {CV}')
p+=bx(f'{RBX(ms("You"))} {mv("can")} drop some money.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('부정문',f'{RBX("You")} + {RBX("can’t")} + {CV}')
p+=bx(f'{RBX(ms("You"))} {mv("can’t")} pay for a ticket.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('의문문',f'Can + {RBX("I")} + {CV} + ?')
p+=bx(f'{mv("Can")} {RBX(ms("I"))} push the door?')
p+='</div>'
p+=f'<div class="sub2">② 능력 <span class="sg" style="font-size:.7em">(~할 수 있다)</span></div>'
p+='<div style="break-inside:avoid">'
p+=fq('평서문',f'{CS} + can + {CV}')
p+=bx(f'{ms("Syd")} {mv("can")} teach students well.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('부정문',f'{CS} + can’t + {CV}')
p+=bx(f'{ms("She")} {mv("can’t")} attend the class.')
p+='</div>'
p+='<div style="break-inside:avoid">'
p+=fq('의문문',f'Can + {CS} + {CV} + ?')
p+=bx(f'{mv("Can")} {ms("she")} solve a quiz?')
p+='</div>'
OUT['n6']=pg1(T,p)+ARRJS

# ============ 초5B 비교급 / 최상급 (2블록 1회) ============
CAA=C("a")
def ex2(en,pad=56): return f'<div class="ex t1" style="margin-bottom:6px !important"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",pad)}</p></div>\n'
T='비교급'
p=f'<div class="frm" style="margin-top:6px"><div class="fr" style="font-size:21px">{CAA}의 정도를 비교 &nbsp;<span class="sg">{CAA} (감정 / 상태 / 상황)</span></div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:21px">170 &lt; 180 ⇒ <span class="wave">taller</span></div><div class="fr" style="font-size:21px">{CAA} &lt; {CAA} ⇒ <span class="wave">angrier</span></div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:20px">{CS} + be{CV} + [ {CAA} + er <span class="sg">(2음절 이하)</span></div><div class="fr" style="font-size:20px;margin-left:96px">/ more + {CAA} <span class="sg">(3음절 이상)</span> ]</div><div class="fr" style="font-size:20px;margin-left:30px">+ than + {CN} <span class="sg">(<span class="wave">비교 대상</span>)</span></div></div>'
p+=f'<div class="sub2">음절 <span class="sg" style="font-size:.7em">⇒ 모음의 개수 (a, e, i, o, u, y)</span></div>'
p+='<div class="tbl"><div class="th">2음절 이하 '+CAA+'</div><div class="th">3음절 이상 '+CAA+'</div><div>tall ⇒ taller<br>smart ⇒ smarter<br>pretty ⇒ prettier<br>slow ⇒ slower<br>fast ⇒ faster<br>thin ⇒ thinner<br>fat ⇒ fatter</div><div>important<br>possible<br>necessary<br>amazing<br>handsome<br>beautiful<br>interesting</div></div>'
p+=f'<div class="sub2">2음절 이하</div>'
for sj,vb_,w,tail in [('Syd','is','prettier','than a pig.'),('The son','was','smarter','than a dog.'),('She','is','fatter','than Syd.')]:
    p+=ex2(f'{ms(sj)} {mv(vb_)} {tg(RBX(w),CAA+"er")} {tail}')
p+=f'<div class="sub2">3음절 이상</div>'
for sj,vb_,w,tail in [('Syd','is','more handsome','than his sister.'),('This game','is','more interesting','than English.'),('혜준','is','more important','than her brother.')]:
    p+=ex2(f'{ms(sj)} {mv(vb_)} {tg(RBX(w),CAA)} {tail}')
OUT['y3']=pg1(T,p)+ARRJS

T='최상급'
p=f'<div class="frm" style="margin-top:6px"><div class="fr" style="font-size:21px">⇒ {CAA}의 정도가 가장 강한 {CN}</div><div class="fr" style="font-size:21px">⇒ ★ <span class="wave">than</span>을 쓸 수 없다 <span class="sg">(비교 대상 X)</span></div><div class="fr" style="font-size:21px">⇒ 모든 문장의 {CN}에 사용 가능</div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:20px">{CS} + {CV} + [ the + {CAA} + est <span class="sg">(2음절 이하)</span></div><div class="fr" style="font-size:20px;margin-left:96px">/ the + most + {CAA} <span class="sg">(3음절 이상)</span> ]</div><div class="fr" style="font-size:20px;margin-left:30px">+ ★ {CN} <span class="sg">(필수)</span> + <span class="stk">than</span></div></div>'
def sx(sj,vb_,adj,noun,tail=''):
    en=f'{ms(sj)} {mv(vb_)} <span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>"+adj+"</span>",CAA)}</span> <span class="nw">{tg(noun,"n")}<span class="lab"></span></span></span>{tail}'
    return ex2(en,70)
p+=f'<div class="sub2">2음절 이하</div>'
p+=sx('Syd','is','the biggest','boy','.')
p+=sx('They','bought','the ugliest','doll','.')
p+=sx('She','made','the tallest','desk','.')
p+=f'<div class="sub2">3음절 이상</div>'
p+=sx('Syd','is','the most important','man',' in the world.')
p+=sx('They','sold','the most interesting','game','.')
en=f'<span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>The most beautiful</span>",CAA)}</span> <span class="nw">{tg("girl","n")}<span class="lab"></span></span></span> {mv("is")} kind.'
p+=ex2(en,70)
p+=f'<div class="sub2">2음절 이하 <span class="sg" style="font-size:.7em">(원급 – 비교급 – 최상급)</span></div>'
p+=vb(*[vr('',t) for t in ['big – bigger – biggest','tall – taller – tallest','sick – sicker – sickest','sad – sadder – saddest','fat – fatter – fattest','ugly – uglier – ugliest','smart – smarter – smartest','short – shorter – shortest','fast – faster – fastest']])
p+=f'<div class="sub2">3음절 이상 <span class="sg" style="font-size:.7em">most + {CAA} + {CN}</span></div>'
p+=kl(['important','necessary','handsome','beautiful','foolish','interesting','possible'])
p+=f'<div class="sub2">불규칙 <span class="sg" style="font-size:.7em">(비교급 · 최상급)</span></div>'
p+=vb(*[vr('',t) for t in ['few – fewer – fewest','little – less – least','good – better – best','bad – worse – worst','many / much – more – most']])
OUT['y4']=pg1(T,p)+ARRJS

# ============ 초5B 1블록 8회: 빈도 부사 / 같은 대상을 표현하는 (P.n) / 재귀 대명사 ============
CFA=C("F.ad"); CPN=C("P.n"); CM=C("m.v")
def fr(t,fs=20,ml=0): return f'<div class="frm"><div class="fr" style="font-size:{fs}px;margin-left:{ml}px">{t}</div></div>'
def h2(t): return f'<div class="sec-title" style="margin:10px 0 2px;font-size:22px">{t}</div>'
T=f'빈도 부사 ({CFA})'
p=f'<div class="frm" style="margin-top:6px"><div class="fr" style="font-size:21px">{CFA} ⇒ Frequency adverb <span class="sg">(빈도 부사)</span></div><div class="fr" style="font-size:21px">⇒ {CV}의 행동이 얼마나 <span class="wave">자주</span> 하는지 나타내는 단어 <span class="sg">(<u style="text-decoration-color:#B03030">주관적</u>)</span></div></div>'
p+='<div class="tbl"><div class="th">Positive (긍정적)</div><div class="th">Negative (부정적)</div><div>always – 항상<br>often – 자주<br>usually – 보통<br>sometimes – 가끔</div><div>rarely, barely, seldom, hardly<br>⇒ 거의 '+CV+' 안 한다<br>never – 절대 안 한다<br>'+red("⇒ not을 포함")+'</div></div>'
p+=h2(f'① Be{CV} 위치')
p+=fr(f'⇒ {CS} + be{CV} + {CFA} + {CC} ({CAA})')
p+=fr(f'{CAA} : 감정 / 상태 / 상황',19,20)
p+=fr(f'{CN} : 이름 / 직업 / 주관적 표현 (나이 / 키 / 거리 등)',19,20)
p+=ex2(f'{ms("Syd")} {mv("is")} {tg("<span class=wave>always</span>",CFA)} happy.',56)
p+=ex2(f'{ms("They")} {mv("are")} {tg("<span class=wave>rarely</span>",CFA)} sick.',56)
p+=h2(f'② 일반 {CV} 위치')
p+=fr(f'⇒ {CS} + {CFA} + {CV}')
p+=ex2(f'{ms("Syd")} {tg("<span class=wave>often</span>",CFA)} {mv("cooks")} food for his wife.',56)
p+=ex2(f'{ms("We")} {tg("<span class=wave>barely</span>",CFA)} {mv("wash")} a car.',56)
p+=h2(f'③ {CM} 위치')
p+=fr(f'⇒ {CS} + {CM} + {CFA} + {CV}')
p+=ex2(f'{ms("I")} {mv("can")} {tg("<span class=wave>usually</span>",CFA)} solve a quiz.',56)
p+=ex2(f'{ms("Syd")} {mv("should")} {tg("<span class=wave>never</span>",CFA)} kill a bird.',56)
OUT['z15']=pg1(T,p)+ARRJS

def tb(rows): return '<div class="tbl"><div class="th">구분</div><div class="th">표현</div>'+''.join(f'<div>{a}</div><div>{b}</div>' for a,b in rows)+'</div>'
T=f'같은 대상을 표현하는 ({CPN})'
p=h2('① another')+fr('⇒ ★ 단수 : 같은 대상이 3개 이상 있을 때, 마지막 하나를 제외한 아무거나 하나 '+red('(3개)'),19)
p+=tb([('처음 사과','one apple<br>an apple<br>the apple'),('다음 사과들','another apple<br>another one<br>another'),('마지막 사과','the other apple<br>the other one<br>the other')])
p+=h2('② other')+fr('⇒ ★ 복수 : 같은 대상이 3묶음 이상 있을 때, 마지막 묶음을 제외한 묶음들 '+red('(3묶음)'),19)
p+=tb([('처음 묶음','two apples<br>the apples'),('다음 묶음들','other apples<br>other ones<br>others'),('마지막 묶음','the other apples<br>the other ones<br>the others')])
p+=h2('③ the other')+fr('⇒ 마지막 (하나 / 대상들) '+red('(2개 / 2묶음)'),19)
p+=tb([('단수 · 처음','one apple<br>an apple<br>the apple'),('단수 · 마지막 (2개)','the other apple<br>the other one<br>the other'),('복수 · 처음','two apples<br>the apples'),('복수 · 마지막 (2묶음)','the other apples<br>the other ones<br>the others')])
OUT['z16']=pg1(T,p)+ARRJS

T='재귀 대명사'
p=fr('스스로 : self <span class="sg">(단수)</span> / selves <span class="sg">(복수)</span>',21)
p+=tb([('self (단수)','myself<br>yourself<br>himself<br>herself<br>itself'),('selves (복수)','ourselves<br>yourselves<br>themselves')])
p+=fr(f'Pronoun ⇒ 대명사 &nbsp;({CN} 대신 사용)',21)
p+=h2(f'① {CPN} (대명사)')
p+=fr('⇒ 문장의 형식에 포함 됨',20)+fr(f'⇒ {CO} 자리에 사용',20)
p+=ex2(f'{tg(ms("He"),"S")} {tg(mv("saved"),"V")} himself.',56)
p+=ex2(f'{tg(ms("Jane"),"S")} {tg(mv("hates"),"V")} herself.',56)
p+=h2(f'② {CAD} (부사) &nbsp;{red("(강조)")}')
p+=fr('<span class="wave">⇒ 생략이 가능 / 문장의 형식에 포함 X</span>',20)+fr(f'⇒ {CS} 바로 뒤에 쓰거나 / 문장 맨 끝에 사용',20)
p+=ex2(f'{tg(ms("Syd"),"S")} {tg("himself",CAD)} {tg(mv("studies"),"V")} {tg("hard",CAD)}.',56)
p+=ex2(f'{tg(ms("They"),"S")} {tg(mv("work"),"V")} {tg("hard",CAD)} / {tg("themselves",CAD)}.',56)
OUT['z17']=pg1(T,p)+ARRJS

# ============ 초5B 11/05 오늘: 위치 전치사 ============
def qex(subj,vb_,pre,rest,obj='',sp=True):
    s_=ms(subj) if sp else subj
    en=f'{s_} {tg(mv(vb_),"V")} '+(obj+' ' if obj else '')+f'{RBX(tg(pre,"P"))} {rest}.'
    return f'<div class="ex t1" style="margin-bottom:6px !important"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",56)}</p></div>\n'
T=f'위치 전치사 ({CPP})'
p=f'<div class="frm" style="margin-top:6px"><div class="fr" style="font-size:22px">V1 <span class="sg">(1형식)</span> : {CS} + {CV} + {CPP} + {CO} <span class="sg">(position)</span> <span class="sg">(장소)</span></div></div>'
def circ(x,y,t,col="#333"): return f'<circle cx="{x}" cy="{y}" r="13" fill="none" stroke="{col}" stroke-width="1.8"/><text x="{x}" y="{y+5}" text-anchor="middle" font-size="15" font-weight="700" fill="{col}">{t}</text>'
DG=('<svg width="250" height="158" viewBox="0 0 300 190" style="display:block">'
 '<rect x="8" y="8" width="230" height="110" rx="4" fill="none" stroke="#333" stroke-width="2"/>'
 '<circle cx="62" cy="38" r="12" fill="none" stroke="#333" stroke-width="2"/>'
 '<path d="M62 50 V82 M62 60 L44 74 M62 60 L80 74 M62 82 L48 104 M62 82 L76 104" fill="none" stroke="#333" stroke-width="2" stroke-linecap="round"/>'
 +circ(62,134,"S")+
 '<path d="M100 62 H205" stroke="#333" stroke-width="2"/><path d="M196 55 L206 62 L196 69" fill="none" stroke="#333" stroke-width="2"/>'
 +circ(150,86,"V","#2F5FA8")+
 '<path d="M30 128 V150 H132" fill="none" stroke="#333" stroke-width="2"/>'
 +circ(160,150,"P")+'<text x="184" y="156" font-size="16">+</text>'+circ(212,150,"n")+
 '</svg>')
p+=f'<div class="frm"><div style="display:flex;gap:14px;align-items:center">{DG}<div class="fr" style="font-size:20px;white-space:nowrap">★ {CS}는 {CO}(장소)의 위치에 있다.<br><span class="sg">({CV}는 다양하게 가능)</span></div></div></div>'
p+=f'<div class="sub2">위치 {CPP} <span class="sg">(이동 X)</span></div>'
p+=vb(vr(CV,'C (position) : arrive, live, stay, sleep, die, stand, lie, sit … <span class="sg">(위치 V)</span>'),vr('','study, play, eat, wash, watch, read … <span class="sg">(일반 V)</span>'),vr(CPP,f'C (position) : in, on, at, behind, beside, next to, by {red("(옆에)")}, between, among {red("(~사이에)")}, in front of …'))
p+='<div style="height:18px"></div>'
p+=qex('Syd','arrived','at','the airport')
p+=qex('I','live','in','Daejeon')
p+=qex('She','slept','on','the bed')
p+=qex('A boy','stands','behind','Syd')
p+=qex('Jane','sits','beside','a tiger')
p+=qex('The people','studied','in front of','the tree','math')
p+=qex('Some guys','watched','in','the park','a movie')
p+=qex('My mom','read','among','her friends','a book')
OUT['w1']=pg1(T,p)+ARRJS

# ============ 중1B 11/05 오늘: 수량표현 (a) ============
CAA=C("a"); CNN=C("n")
head=head.replace('</head>',r"""<style>
  .phl{position:relative;display:inline-block}
  .phl .pl{position:absolute;left:0;top:calc(100% + 22px);font-size:17px;font-weight:700;color:#C0392B;font-family:"Gaegu","Noto Sans KR",sans-serif;white-space:nowrap}
  .divl{border-top:3px solid var(--ink-soft);margin:16px 8px 12px 8px}
  .tbl3{grid-template-columns:1fr 1fr 1fr !important}
  .tbl3>div:nth-child(3n){border-right:none !important}
  .tbl3>div:nth-child(3n+1){border-right:3px solid var(--ink-soft) !important}
</style></head>""",1)
DIV='<div class="divl"></div>'
NX=f'{CNN}<span style="color:#C0392B;font-weight:700">✗</span>'
NS=f'{CNN}s'
def fl(t,fs=21,ml=0): return f'<div class="frm"><div class="fr" style="font-size:{fs}px;margin-left:{ml}px">{t}</div></div>'
T=f'수량표현 ({CAA})'
p=f'<div class="sub2">수일치</div>'
p+=vb(vr(f'단수 {CNN}',f'⇒ 셀 수 있는 것 1개 / 1명 , 셀 수 없는 {CNN}'),vr('',f'<span class="sg">셀 수 없는 {CNN} :</span> 기체 · 액체 · 가루 · 고체 {CNN}'),vr('','bread, money, homework, furniture …'),vr(f'복수 {CNN}',f'⇒ 셀 수 있는 {CNN} 2개 이상 / 2명 이상'))
p+=DIV
p+=f'<div class="frm" style="margin-top:6px"><div class="fr" style="font-size:22px">★ {CNN} ⇒ {CS} 자리</div></div>'
p+=vb(vr(f'{CNN}가 단수',f'⇒ {CV}s'),vr(f'{CNN}가 복수',f'⇒ {CV}{red("✗")} <span class="sg">(s 없음)</span>'))
p+='<div class="tbl tbl3"><div class="th">'+CNN+' 단수</div><div class="th">'+CNN+' 복수</div><div class="th">'+CNN+'가 셀 수 ✗</div>'
p+=f'<div>a / an + {CNN}<br>the + {CNN}</div><div>수량 + {NS}<br>the + {NS}</div><div>{CNN}<br>the + {CNN}</div></div>'
P1a=pg1(T,p); p=''
p+=f'<div class="sub2">많은</div>'
p+=vb(vr('many',f'+ {NS} <span class="sg">(셀 수 있는 {CNN})</span>'),vr('much',f'+ {NX} <span class="sg">(셀 수 없는 {CNN})</span>'),vr('a lot of',f'+ {NS} / {NX}'),vr('&nbsp;&nbsp;&nbsp;‖',''),vr('lots of',f'+ {NS} / {NX}'))
p+=fl(red('⇒ 많은'),20)
p+=DIV
p+=f'<div class="sub2">적은</div>'
p+=vb(vr('a few',f'+ {NS} <span class="sg">(셀 수 있는 {CNN})</span> ⇒ 긍정적인 <span class="sg">(약간 있는)</span>'),vr('few',f'+ {NS} <span class="sg">(셀 수 있는 {CNN})</span> ⇒ 부정적인 <span class="sg">(거의 없는)</span>'),vr('a little',f'+ {CNN} <span class="sg">(셀 수 없는 {CNN})</span> ⇒ 긍정적인 <span class="sg">(약간 있는)</span>'),vr('little',f'+ {CNN} <span class="sg">(셀 수 없는 {CNN})</span> ⇒ 부정적인 <span class="sg">(거의 없는)</span>'))
p+=fl(red('⇒ 적은'),20)
P1=P1a+pg1(T,p)

def ph(words,lab): return f'<span class="phl"><span class="wave" style="color:#B03030;font-weight:700">{words}</span><span class="pl">{lab}</span></span>'
def sa(phrase,lab,vb_,rest,vlab='',sbox=''):
    en=f'<span class="ar" data-d="f"><span class="pt">{ph(phrase,lab)}</span> <span class="nw">{mv(vb_)}<span class="lab">{vlab}</span></span></span> {rest}'
    return ex2(en,66)
def oa(subj,vb_,pre,phrase,lab,tail='.'):
    en=f'{ms(subj)} {mv(vb_)} {pre}{ph(phrase,lab)}{tail}'
    return ex2(en,58)
SB=lambda w: f'{w}<span class="rbox" style="padding:0 3px;margin-left:1px">s</span>'
sc=lambda t: f'<div class="sub2">{t}</div>'
q=sec('&lt;많은&gt;')
q+=sc('many')
q+=sa(f'Many {SB("friend")}',f'복수 {NS}','want','to have a dog.')
q+=oa('Syd','sold','',f'many {SB("car")}',f'복수 {NS}')
q+=sc('much')
q+=sa('Much bread',f'단수 {CNN}','is','here.')
q+=oa('They','found','',' much money'.strip(),f'단수 {CNN}')
q+=sc('a lot of = lots of')
q+=sa('A lot of people',f'복수 {NS}','help','her.')
q+=oa('She','needed','','lots of waste',f'단수 {CNN}')
q+=fl('<u>person</u> ⇒ <u>people</u> . &nbsp;/&nbsp; <u>persons</u> .',20)
q+=DIV
q+=sec('&lt;적은&gt;')
q+=sc(f'a few / few + {NS}')
q+=sa('A few boys',f'복수 {NS}','buy','apples.')
q+=oa('A dog','found','','few books',f'복수 {NS}')
q+=sc(f'a little / little + {CNN}')
q+=sa('A little girl','작은 소녀','hates','a cat.','단수 가능')
q+=oa('I','draw','','little bread',f'단수 {CNN}')
P2=f'<div class="sheet">{title(T)}{legend}{q}<span class="footer-mark">어은 영어공부방</span></div>\n'
OUT['v1']=P1+P2+ARRJS

# ============ 중1B 2블록6회~3블록1회 (10/12, 10/15, 10/19, 10/22) ============
CPp=C("P"); CMV=C("m.v")
def bx(en): return f'<div class="ex t1" style="margin-bottom:2px !important"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",30)}</p></div>\n'
def fq(lbl,f,extra=''): return f'<div class="frm"><div class="fr" style="font-size:21px">{lbl} : {f}{extra}</div></div>'
def GG(*x): return ''.join(x)
def G(*x): return '<div style="break-inside:avoid">'+''.join(x)+'</div>'
bs=f'be{CV}'
# --- mb1: 의무의 조동사 (10/12)
T=f'의무의 조동사 ({CMV})'
p=hd(f'① must &nbsp;{red("의무 (~해야 한다) / 추측 (~임이 틀림없다)")}')
p+=G(fq('일반 · 의무',f'{CS} + must + {CV} <span class="sg">(원형)</span>',f' &nbsp;{red("~해야 한다 (규칙, 법)")}'),
 bx(f'{ms("Syd")} {mv("must")} {tg("<span class=wave>enter</span>","V")} the room.'),bx(f'{ms("I")} {mv("must")} {tg("<span class=wave>use</span>","V")} a chair.'))
p+=G(fq('추측',f'{CS} + must + {RBX(bs)} + {CC} <span class="sg">({CN} / {CA})</span>',f' &nbsp;{red("~인 것이 확실하다")}'),
 bx(f'{ms("Syd")} {mv("must be")} {choice(tg("a teacher","n"),tg("sick","a"))}.'),bx(f'{ms("He")} {mv("must be")} happy.'))
p+=hd(f'② have to &nbsp;{red("의무 (센 표현)")}')
p+=G(fq('평서문',f'{CS} + [ has to / have to ] + {CV} <span class="sg">(원형)</span>'),
 f'<div class="frm"><div class="fr" style="font-size:19px">{red("has to : 3인칭 + 단수 &emsp; / &emsp; have to : 1인칭 / 2인칭 / 복수 "+CN)}</div></div>',
 bx(f'{tg(ms("She"),"3인칭 + 단수")} {mv("has to")} drive a car.'),bx(f'{ms("We")} {mv("have to")} raise a dog.'))
p+=G(fq('부정문',f'{CS} + don’t / doesn’t + have to + {CV}'),fq('의문문',f'Do / Does / Did + {CS} + have to + {CV} + ?'))
p+=hd(f'③ should &nbsp;{red("선택적 의무 (약한 표현)")}')
p+=G(fq('평서문',f'{CS} + should + {CV}'),bx(f'{ms("민준")} {mv("should")} kick a desk.'),bx(f'{ms("He")} {mv("should")} love her.'))
p+=G(fq('부정문',f'{CS} + should + not ⇒ shouldn’t + {CV}'),fq('의문문',f'Should + {CS} + {CV} + ?'))
p+=hd(f'④ need to &nbsp;{red("의무 (친절한 표현)")}')
p+=G(fq('평서문',f'{CS} + [ need / needs ] to + {CV}',f' &nbsp;{red("(needs : 3인칭 + 단수)")}'),
 bx(f'{ms("I")} {mv("need")} to care for a baby.'),bx(f'{ms("민준")} {mv("needs")} to jump high.'))
p+=G(fq('부정문',f'{CS} + don’t / doesn’t + need to + {CV}'),fq('의문문',f'Do / Does / Did + {CS} + need to + {CV} + ?'))
OUT['mb1']=pg1(T,p)+ARRJS
# 능력 / 충고
T=f'능력 · 비꼬는 표현 ({CMV})'
p=hd(f'① be able to &nbsp;{red("능력 (~할 수 있다)")}')
p+=G(fq('평서문',f'{CS} + be{CV} + able to + {CV}'),fq('부정문',f'{CS} + be{CV} + not + able to + {CV}'),fq('의문문',f'be{CV} + {CS} + able to + {CV} + ?'),
 bx(f'{ms("She")} {mv("is")} able to help the students.'),bx(f'{ms("I")} {mv("am")} able to solve a quiz.'),bx(f'{ms("They")} {mv("are")} able to jump high.'))
p+=hd(f'② had better &nbsp;{red("~하는 것이 낫다 (비꼬는 표현)")}')
p+=G(fq('평서문',f'{CS} + had better + {CV} <span class="sg">(원형)</span>'),fq('부정문',f'{CS} + had better + not + {CV} <span class="sg">(원형)</span>'),fq('의문문',f'Had + {CS} + better + {CV} + ?',f' &nbsp;{red("(거의 안 씀)")}'),
 bx(f'{ms("민준")} {mv("had better")} eat pizza.'),bx(f'{ms("She")} {mv("had better")} play a game.'))
OUT['mb1b']=pg1(T,p)+ARRJS
# --- mb2: V1 + 전치사 (10/15)
T=f'{CPp} + {CN} (장소)'
p=f'<div class="frm"><div class="fr" style="font-size:21px">V1 : {CS} + {CV} + {CPp} + {CN} <span class="sg">⇒ 이동 / 위치</span></div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:19px">(alive) &nbsp; 이동 {CV} + 이동 {CPp} &emsp; / &emsp; 위치 {CV} + 위치 {CPp}</div></div>'
p+=hd(f'① 이동 &nbsp;{red("(움직여서 장소로)")}')
p+=f'<div class="frm"><div class="fr" style="font-size:19px">이동 {CV} : go, walk, run, jump, fly, drive, move, come …</div><div class="fr" style="font-size:19px">이동 {CPp} : to, from, through, out, into, toward, around, over, across, along</div></div>'
p+=GG(bx(f'{ms("Syd")} {mv("flies")} {RBX("from")} the house.'),bx(f'{ms("I")} {mv("drive")} {RBX("around")} the city.'),bx(f'{ms("He")} {mv("goes")} {RBX("to")} school.'),bx(f'{ms("민준")} {mv("moved")} {RBX("through")} a cave.'),bx(f'{ms("She")} {mv("jumped")} {RBX("into")} the city.'))
P1a=pg1(T,p); p=''
p+=hd(f'② 위치 &nbsp;{red("(한 곳에 머무름)")}')
p+=f'<div class="frm"><div class="fr" style="font-size:19px">위치 {CV} : arrive, sleep, sit, stand, stay, die, live, be …</div><div class="fr" style="font-size:19px">위치 {CPp} : in, on, under, at, beside, by, next to, behind, in front of</div></div>'
p+=GG(bx(f'{ms("I")} {mv("stand")} {RBX("next to")} a cat.'),bx(f'{ms("She")} {mv("stayed")} {RBX("at")} the hotel.'),bx(f'{ms("We")} {mv("arrived")} {RBX("in")} the airport.'),bx(f'{ms("Syd")} {mv("slept")} {RBX("on")} the bed.'),bx(f'{ms("He")} {mv("lived")} {RBX("behind")} a tree.'))
OUT['mb2']=P1a+pg1(T,p)+ARRJS
# --- mb3: 허가 (10/19)
T=f'허가의 조동사 ({CMV})'
p=f'<div class="frm"><div class="fr" style="font-size:19px">{red("허락을 해주거나 / 허락을 구함")}</div></div>'
p+=hd('① may &nbsp;<span class="sg">(정중한 표현)</span>')
p+=GG(fq('평서문',f'You + may + {CV}'),bx(f'{ms("You")} {mv("may")} eat this food.'),fq('부정문',f'You + may + not + {CV}'),bx(f'{ms("You")} {mv("may not")} jump here.'),fq('의문문',f'May + <span class="wave">I</span> + {CV} + ?'),bx(f'{mv("May")} {ms("I")} use this pen?'))
P1a=pg1(T,p); p=''
p+=hd('② can')
p+=GG(fq('평서문',f'You + can + {CV}'),bx(f'{ms("You")} {mv("can")} fly to the sky.'),fq('부정문',f'You + can’t <span class="sg">(cannot)</span> + {CV}'),bx(f'{ms("You")} {mv("can’t")} play a game.'),fq('의문문',f'Can + <span class="wave">I</span> + {CV} + ?',f' &nbsp;{red("⇒ I 외에 다른 S도 가능")}'),bx(f'{mv("Can")} {ms("I")} wear a cap?'))
OUT['mb3']=P1a+pg1(T,p)+ARRJS
# --- mb4: 수동태 (10/19)
T='수동태'
p=f'<div class="frm"><div class="fr" style="font-size:21px">※ 수동태 = {CS} + be{CV} + {CV}-ed <span class="sg">(P.P)</span></div><div class="fr" style="font-size:21px">※ {CO} 가 행동을 받는 것</div></div>'
p+=G(bx(f'{ms("Syd")} {mv("killed")} <u>a mouse</u>.'),bx(f'⇒ <u>A mouse</u> {mv("was killed")} by Syd.'))
p+=G(bx(f'{ms("I")} {mv("helped")} <u>a man</u>.'),bx(f'⇒ <u>A man</u> {mv("was helped")}.'))
p+=G(bx(f'{ms("Syd")} {mv("buys")} <u>a bag</u>.'),bx(f'⇒ <u>A bag</u> {mv("is bought")} by Syd.'))
OUT['mb4']=pg1(T,p)+ARRJS
# --- mb5: used to (10/22)
T='used to'
p=hd('① used to ⇒ 수동태')
p+=fq('',f'{CS} + be{CV} + used to + {CV}',f' &nbsp;{red("~하는 데 사용되다")}')
p+=GG(bx(f'This computer {mv("is used to")} play a game.'),bx(f'My wallet {mv("is used to")} hold money.'),bx(f'The phone {mv("is used to")} call others.'))
p+=hd('② be / get used to + v-ing')
p+=fq('',f'{CS} + [ be{CV} / get ] + used to + {CV}-ing',f' &nbsp;{red("~하는 것에 익숙하다")} <span class="sg">(P + n)</span>')
p+=GG(bx(f'{ms("Syd")} {mv("is used to")} teaching students.'),bx(f'{ms("Syd")} {mv("gets used to")} reading a newspaper.'))
P1a=pg1(T,p); p=''
p+=hd('③ used to / would')
p+=fq('',f'{CS} + [ used to / would ] + {CV}',f' &nbsp;{red("~하곤 했다 (과거의 행동)")}')
p+=f'<div class="frm"><div class="fr" style="font-size:19px">used to + {CV} {CMV} <span class="sg">(be {CV} 가능)</span> &emsp; / &emsp; would + {CV} {CMV} <span class="sg">(be + {CC})</span></div></div>'
p+=GG(bx(f'{ms("Syd")} {mv("used to")} dance at school.'),bx(f'{ms("Syd")} {mv("used to")} be a teacher.'),bx(f'{ms("Syd")} {mv("would")} play the guitar.'),bx(f'{ms("Syd")} {mv("would")} be a doctor.'))
OUT['mb5']=P1a+pg1(T,p)+ARRJS

# ============ 중1A 11/06: 수량표현 (a) (예문은 중1B 수량표현 필기에서 추가) ============
T=f'수량표현 ({CAA})'
p=f'<div class="sub2">수일치</div>'
p+=vb(vr(f'단수 {CNN}',f'⇒ ① 셀 수 있는 {CNN} 1개 / 1명'),vr('',f'② 셀 수 없는 {CNN}'),vr(f'복수 {CNN}',f'⇒ 셀 수 있는 {CNN} 2개 / 2명 이상'))
p+=DIV
p+=f'<div class="sub2">{CNN}가 ...</div>'
p+=vb(vr(f'{CNN}가 단수',f'⇒ a / an + {CNN}'),vr('',f'the + {CNN} <span class="sg">(셀 수 있는 {CNN} / 셀 수 ✗)</span>'),vr('',f'{CNN} <span class="sg">(셀 수 ✗)</span>'),vr(f'{CNN}가 복수',f'⇒ 수량 + {NS}'),vr('',f'the + {NS}'))
p+=DIV
p+=f'<div class="sub2">{CV}</div>'
p+=vb(vr(f'{CS}가 단수면',f'⇒ {CV}s'),vr(f'{CS}가 복수면',f'⇒ {CV}{red("✗")}'))
P1a=pg1(T,p); p=''
p+=f'<div class="sub2">많은</div>'
p+=vb(vr('many',f'+ {NS} <span class="sg">(셀 수 있는 {CNN})</span>'),vr('much',f'+ {NX} <span class="sg">(셀 수 없는 {CNN})</span>'),vr('a lot of',f'+ {NS} / {NX}'),vr('lots of',f'+ {NS} / {NX}'))
p+=fl(red('⇒ 많은'),20)
p+=DIV
p+=f'<div class="sub2">적은</div>'
p+=vb(vr('a few',f'+ {NS} <span class="sg">(셀 수 있는 {CNN})</span>'),vr('few',f'+ {NS} <span class="sg">(셀 수 있는 {CNN})</span>'),vr('a little',f'+ {NX} <span class="sg">(셀 수 없는 {CNN})</span>'),vr('little',f'+ {NX} <span class="sg">(셀 수 없는 {CNN})</span>'))
p+=fl(red('⇒ 적은 &nbsp;/&nbsp; A little boy <span class="sg">(가능)</span> ⇒ 작은 소년'),20)
OUT['y1']=P1a+pg1(T,p)+P2+ARRJS

# ============ 중1A 11/06 that - (Con) ============
def bx3(en): return f'<div class="ex t1" style="margin-bottom:4px !important"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",60)}</p></div>\n'
T=f'that - ({CCON})'
p=f'<div class="frm"><div class="fr" style="font-size:21px">V3 : {CS} + {CV} + ( that ) + {CS} + {CV} &nbsp;{red("← that 생략 가능")}</div></div>'
p+=fl(f'{CO} <span class="sg">({CN}절)</span> ⇒ 문장 <span class="sg">({CS} + {CV})</span>',20)
p+=f'<div class="sub2">{CV}의 종류 : 생각 / 의견 {CV}</div>'
p+=kl(['think','believe','know','say','ask','suggest','learn','understand','mean','mention','…'])
p+=fl(red('⇒ that 뒤 문장은 완전 (형식이 완전)'),20)
p+=DIV
p+=bx3(f'{ms("I")} {RBX(tg(mv("thought"),"V"))} (that) {tg(ms("Syd"),"S")} {tg(mv("was"),"V")} smart.')
p+=bx3(f'{ms("She")} {RBX(tg(mv("said"),"V"))} (that) {tg(ms("his friend"),"S")} {tg(mv("studied"),"V")} math {tg("<span class=wave>a lot</span>","ad")}.')
p+=bx3(f'{ms("Syd")} {RBX(tg(mv("learned"),"V"))} (that) {tg(ms("listening to music"),"S")} {tg(mv("was"),"V")} necessary.')
OUT['y2']=pg1(T,p)+ARRJS

# ============ 중1A 11/06 6과 본문 필기 ============
T='6과 본문 필기'
def bx4(*ch): return f'<div class="ex t1" style="margin-bottom:4px !important"><span class="ex-mark">ex)</span><p class="flow">{"".join(duo2(c,"",44) for c in ch)}</p></div>\n'
p=hd('6과 &lt;Join the Zero-Waste Challenge&gt;')
p+=bx4(f'Every day, {ms("we")} {mv("produce")} {tg("<span class=wave>lots of waste</span>","단수 n")},',f'and the Earth {tg(mv("is"),"단수")} getting {tg("sicker","비교급")} and {tg("sicker","비교급")}.')
p+=bx4(f'Do {ms("you")} {mv("want")} {tg(RBX("to save"),"O (n용법)")} the Earth?')
p+=hd('Challenge 1 &nbsp;Reduce Food Waste')
p+=bx4(f'My birthday {tg(mv("was"),"과거")} last Saturday,',f'{RBX("and")} my family {RBX("and")} I ate out.')
p+=bx4(f'There {tg(mv("were"),"복수")} lots of {tg(SB("leftover"),"복수 n")},',f'but we brought them home.')
p+=bx4(f'FYI, you can find great cooking ideas',f'for leftovers {tg(RBX("on"),"P")} the Internet.')
P1=pg1(T,p)
p=hd('Challenge 2 &nbsp;Reuse')
p+=bx4(f'{ms("I")} {mv("wanted")} {tg(RBX("to buy"),"O (n용법)")} a new one,',f'but I thought again.')
p+=bx4(f'{ms("I")} {mv("learned")} {tg("(that)","Con · 생략 가능")}',f'{tg(ms("reusing"),"v-ing (n)")} is important for zero-waste living.')
p+=bx4(f'So, {ms("I")} {mv("decided")} {tg(RBX("to fix it"),"O (n용법)")}',f'{RBX("and")} reuse it.')
p+=bx4(f'<span class="ar" data-d="b"><span class="pt">I want to {RBX("have")} a car {RBX("and")}</span> <span class="nw">drive<span class="lab"></span></span></span> a truck.')
p+=fl(f'be{CV} + good + at + {CV}-ing &nbsp;{red("⇒ "+CV+"-ing를 잘하다")}',20,38)
p+=bx4(f'I’m not very good at {tg("<span class=wave>sewing</span>","n")},',f'and I don’t think {tg("(that)","Con · 생략 가능")}',f'{tg(ms("the bag"),"단수 S")} {tg(mv("looks"),"V")} perfect.')
p+=bx4(f'{ms("I")} {mv("guess")}{tg(",","that 생략")} it’s all right.')
OUT['y3']=P1+pg1(T,p)+ARRJS

# ============ 초6B 2블록 2회 (10/12): 수량표현 (a) ============
T=f'수량표현 ({CAA}) ⇒ determiner ({C("d")}) <span class="sg">(한정사)</span>'
T=f'수량표현 ({CAA})'
p=f'<div class="sub2">determiner ({C("d")}) <span class="sg">(한정사)</span></div>'
p+=fl(f'★ {C("d")} + {CNN} ⇒ 항상 꾸며주려는 {CNN}을 같이 사용',21)
p+=DIV
p+=vb(vr(f'셀 수 있는 {CNN}',f'⇒ a / the + {CNN} , &nbsp;수량 + {NS} , &nbsp;수량표현({CAA}) + {NS}'),vr('',f'the + {NS}'),vr(f'셀 수 없는 {CNN}',f'⇒ the + {CNN} , &nbsp;수량표현({CAA}) + {CNN}'))
p+=DIV
p+=f'<div class="sub2">S · O · V</div>'
p+=vb(vr(CS,'⇒ 행동을 하는 대상'),vr(CO,'⇒ 행동을 받는 대상'),vr(CV,'⇒ 행동'))
p+=vb(vr(f'{CNN}','⇒ 이름 / 직업 / 수와 관련된 표현'),vr('n','⇒ 감정 / 상태 / 상황'))
p+=f'<div class="sub2">수일치</div>'
p+=vb(vr(f'{CNN}가 복수',f'⇒ {NS}'),vr(f'{CNN}가 단수',f'⇒ {CNN}'))
p+=fl(f'{CS}가 복수 ⇒ {CV}가 복수 ⇒ {CV}{red("✗")}',21)
p+=fl(f'{CS}가 단수 ⇒ {CV}가 단수 ⇒ {CV}s',21)
P1a=pg1(T,p); p=''
p+=fl(f'{CS} 자리가 {CV}의 s를 결정한다.',21)
p+=vb(vr('단수','⇒ 1개 / 셀 수 없는 '+CNN),vr('복수','⇒ 셀 수 있는 것 2개 이상'))
p+=fl(red('※ 주어만 동사 수일치에 영향을 준다.'),21)
p+=DIV
p+=f'<div class="sub2">① many <span class="sg">(많은)</span> + {NS} <span class="sg">(셀 수 있는 {CNN})</span></div>'
p+=oa('주원','bought','',f'many {SB("car")}',f'복수 {NS}')
p+=oa('They',"didn't want",'',f'many {SB("dog")}',f'복수 {NS}')
p+=f'<div class="sub2">② much <span class="sg">(많은)</span> + {NX} <span class="sg">(셀 수 없는 {CNN})</span></div>'
p+=oa('Some people','gave','me ','much bread',f'단수 {CNN}')
p+=oa('I','threw','a beggar ','much money',f'단수 {CNN}')
P2a=f'<div class="sheet">{title(T)}{legend}{p}<span class="footer-mark">어은 영어공부방</span></div>\n'; p=''
p+=f'<div class="sub2">③ a lot of = lots of <span class="sg">(많은)</span> + {NS} / {NX}</div>'
p+=sa('A lot of people',f'복수 {NS}','live','in Seoul.')
p+=oa('He','used','','a lot of sugar',f'셀 수 ✗ {CNN}')
p+=oa('The man','sold','','lots of '+SB('book'),f'복수 {NS}')
p+=oa('We','will eat','','lots of pizza',f'셀 수 ✗ {CNN}')
p+=f'<div class="sub2">④ a few / few + {NS} <span class="sg">(셀 수 있는 {CNN})</span></div>'
p+=fl('a few ⇒ 약간 있는 &nbsp;/&nbsp; few ⇒ 거의 없는 <span class="sg">(적은 수)</span>',19)
p+=sa('A few students',f'복수 {NS}','swim','in the pool.')
p+=oa('They','took','',f'few {SB("bag")}',f'복수 {NS}')
P2b=f'<div class="sheet">{title(T)}{legend}{p}<span class="footer-mark">어은 영어공부방</span></div>\n'; p=''
p+=f'<div class="sub2">⑤ a little / little + {CNN} <span class="sg">(셀 수 없는 {CNN})</span></div>'
p+=fl('a little ⇒ 약간 있는 &nbsp;/&nbsp; little ⇒ 거의 없는 <span class="sg">(적은 양)</span>',19)
p+=oa('Syd','drank','','a little juice',f'단수 {CNN}')
p+=oa('He','should give','me ','little money',f'단수 {CNN}','.')
p+=f'<div class="sub2">⑥ several + {NS} <span class="sg">(셀 수 있는 {CNN})</span> ⇒ 여러 개의</div>'
p+=oa('She','bought','',f'several {SB("table")}',f'복수 {NS}')
p+=oa('I','made','',f'several {SB("robot")}',f'복수 {NS}')
p+=f'<div class="sub2">⑦ a variety of + {NS} <span class="sg">(셀 수 있는 {CNN})</span> ⇒ 다양한 <span class="sg">(많은)</span></div>'
p+=oa('Mark','has','',f'a variety of {SB("track")}',f'복수 {NS}')
p+=sa('A variety of children',f'복수 {NS}','play','soccer.')
P2c=f'<div class="sheet">{title(T)}{legend}{p}<span class="footer-mark">어은 영어공부방</span></div>\n'
OUT['y4']=P1a+P2a+P2b+P2c+ARRJS

# ============ 초6B 짝이 있는 대명사 / 같은 의미를 가진 대명사 (워크북 p.12~13) ============
CNs=f'{CNN}s'
def bq(en): return f'<div class="ex t1" style="margin-bottom:4px !important"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",56)}</p></div>\n'
NSt=lambda w: tg(w,'ns')
Sx=lambda w: tg(ms(w),'S'); Vx=lambda w: tg(mv(w),'V'); Ox=lambda w: tg(w,'O')
T='대명사'
SUB1=f'<div class="sub2" style="font-size:26px">짝이 있는 대명사</div>'
# --- z1: one of / both (워크북 p.12 위 두 개) ---
p=SUB1+sec('① one')+f'<div class="frm"><div class="fr" style="font-size:20px">one <span class="sg">(단수 : 1개 / 1명)</span></div></div>'
p+=vb(vr('one of','+ the + '+CNs),vr('','+ 소유격 + '+CNs),vr('','+ 대명사 복수형태 <span class="sg">(us / them)</span>'))
p+=fl(f'+ {CV}s <span class="sg">(단수 동사)</span> &nbsp;{red("← us / them 뒤의 "+CNN+"는 생략 가능")}',20)
p+=DIV
p+=bq(f'{ms("One")} of the {NSt("friends")} {Vx("is")} not ugly.')
p+=bq(f'{ms("One")} of my {NSt("sons")} {Vx("studies")} English hard.')
p+=bq(f'{Sx("This")} {Vx("is")} one of her {NSt("dogs")}.')
p+=bq(f'{ms("One")} of {NSt("them")} {Vx("attacked")} me.')
Z1a=pg1(T,p)
p=SUB1+sec('② both')+f'<div class="frm"><div class="fr" style="font-size:20px">both <span class="sg">(2개 / 2명) (양쪽)</span></div></div>'
p+=vb(vr('Both A and B',f'<span class="sg">(A와 B 둘 다)</span>'),vr('Both + '+CNs,'<span class="sg">(복수)</span>'),vr('Both',f'⇒ 두 개 / 두 명 <span class="sg">({CS} 자리에 단독으로도 사용)</span>'))
p+=fl(f'+ {CV}{red("✗")} <span class="sg">(복수 동사)</span>',20)
p+=DIV
p+=bq(f'Both {Sx("Syd and his wife")} {Vx("hate")} us.')
p+=bq(f'{Sx("I")} {Vx("ordered")} both {tg("coke and juice","O")}.')
p+=bq(f'Both {Sx("children")} {Vx("like")} making trouble. <span class="sg">(사고치다)</span>')
p+=bq(f'{Sx("She")} {Vx("wants")} to have <u>both</u>.')
Z1b=pg1(T,p)
OUT['z1']=Z1a+Z1b+ARRJS
# --- z2: either / neither (워크북 p.12 아래 두 개) ---
p=SUB1+sec('③ either')+f'<div class="frm"><div class="fr" style="font-size:20px">either <span class="sg">(양자택일 : 둘 중 하나)</span></div></div>'
p+=vb(vr('(1)',f'Either + {CNN} <span class="sg">(단수)</span>'),vr('(2)',f'Either of + the + {CNs} <span class="sg">(복수)</span>'),vr('(3)',f'Either A or B <span class="sg">({CNN} , {CNN})</span>'))
p+=DIV
p+=bq(f'Either {NSt("dog")} {Vx("is")} cute.')
p+=bq(f'Either of the {NSt("children")} {Vx("is")} ugly.')
p+=bq(f'Either of the {NSt("friends")} {Vx("makes")} trouble.')
p+=bq(f'{Sx("Syd")} {Vx("will drink")} either {tg("coke","A")} or {tg("juice","B")}.')
p+=bq(f'{Sx("They")} {Vx("solve")} either {tg("math","A")} or {tg("English","B")}.')
Z2a=pg1(T,p)
p=SUB1+sec('④ neither')+f'<div class="frm"><div class="fr" style="font-size:20px">neither <span class="sg">(둘 다 아니다)</span></div></div>'
p+=vb(vr('(1)',f'Neither of + the + {CNs}'),vr('(2)',f'Neither A nor B <span class="sg">({CNN} , {CNN})</span>'))
p+=DIV
p+=bq(f'Neither of the {NSt("guys")} {Vx("likes")} books.')
p+=bq(f'Neither of the {NSt("people")} {Vx("helps")} the poor.')
p+=bq(f'{Sx("I")} {Vx("ate")} neither {tg("hot dogs","A")} nor {tg("hamburgers","B")}.')
p+=bq(f'{Sx("Syd")} {Vx("bought")} neither {tg("a bag","A")} nor {tg("a pen","B")}.')
Z2b=pg1(T,p)
OUT['z2']=Z2a+Z2b+ARRJS
# --- z3: another / other / the other (워크북 p.13) ---
AP=lambda n=1,f=1: ''.join(f'<svg width="30" height="30" viewBox="0 0 30 30" style="vertical-align:middle;opacity:{f}"><circle cx="15" cy="17" r="10" fill="#fff" stroke="#444" stroke-width="2.2"/><path d="M15 7 q1-5 5-5" fill="none" stroke="#444" stroke-width="2.2"/></svg>' for _ in range(n))
def tb3(h1,h2,h3,c1,c2,c3):
    return f'<div class="tbl tbl3"><div class="th">{h1}</div><div class="th">{h2}</div><div class="th">{h3}</div><div>{c1}</div><div>{c2}</div><div>{c3}</div></div>'
SUB2=f'<div class="sub2" style="font-size:26px">같은 의미를 가진 대명사</div>'
p=SUB2+sec('① Another')+fl('같은 대상이 3개 / 3명 이상 있을 때 <u>또 다른 하나</u> <span class="sg">(단수)</span>',19)
p+=tb3('처음 1개','또 다른 하나','마지막 하나',AP(1)+'<br>an apple<br>one apple<br>the apple',AP(1)+AP(1)+AP(1)+'<br>Another apple<br>Another one <span class="sg">(대상)</span><br>Another',AP(1)+'<br>The other apple<br>The other one<br>The other')
p+=DIV
p+=sec('② other')+fl('같은 대상이 3개 / 3명 이상 있을 때 <u>또 다른 묶음</u> <span class="sg">(복수)</span>',19)
p+=tb3('처음 묶음','또 다른 묶음','마지막 묶음',AP(2)+'<br>Two apples<br>the apples',AP(2)+'&nbsp;&nbsp;'+AP(2)+'<br>other apples<br>other ones<br>others',AP(2)+'<br>the other apples<br>the other ones<br>the others')
Z3a=pg1(T,p)
p=SUB2+sec('③ the other')+fl('<u>마지막 것 (들)</u> <span class="sg">(단수 / 복수)</span>',19)
p+=f'<div class="tbl"><div class="th">단수 : 둘 중 남은 하나</div><div class="th">복수 : 남은 묶음</div><div>{AP(1)}&nbsp;&nbsp;{AP(1)}<br>an apple / one apple / the apple<br>{red("⇒")} The other apple<br>{red("⇒")} The other one<br>{red("⇒")} The other</div><div>{AP(2)}&nbsp;&nbsp;{AP(2)}<br>Two apples / the apples<br>{red("⇒")} The other apples<br>{red("⇒")} The other ones<br>{red("⇒")} The others</div></div>'
p+=DIV
p+=sec('정리 <span class="sg">(단수 / 복수 확인)</span>')
p+=vb(vr('Another','<span class="sg">단수</span>'))
p+=bq(f'{Sx("Another friend")} {Vx("helped")} {tg("my study","O")}.')
p+=bq(f'{Sx("I")} {Vx("need")} {tg("another one","O")}.')
p+=bq(f'{Sx("Syd")} {Vx("sold")} another.')
Z3b=pg1(T,p); p=''
p+=SUB2
p+=vb(vr('other','<span class="sg">복수</span>'))
p+=bq(f'Other {NSt("people")} {Vx("lived")} in peace.')
p+=bq(f'{Sx("She")} {Vx("hated")} other ones.')
p+=bq(f'{Sx("Jack")} {Vx("bought")} others.')
p+=DIV
p+=vb(vr('the other(s)','<span class="sg">단 / 복수</span>'))
p+=bq(f'{ms("The other friend")} {Vx("killed")} my dog. <span class="sg">(단수)</span>')
p+=bq(f'{Sx("We")} {Vx("found")} the other keys. <span class="sg">(복수)</span>')
p+=bq(f'{Sx("She")} {Vx("ate")} the other ones. <span class="sg">(복수)</span>')
Z3c=pg1(T,p)
OUT['z3']=Z3a+Z3b+Z3c+ARRJS

def bq2(en): return f'<div class="ex t1" style="margin-bottom:0px !important"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",30)}</p></div>\n'
# ============ 초6B 2블록 1회: 조동사 기본 (p.8) / 의무의 조동사 (p.9) ============
CAn=C("a")
def fo(label,formula): return vr(label,formula)
Tb=f'조동사 기본 ({CMV})'
p=fl(f'{CS} + {CMV} + {CV} &nbsp;⇒ 말의 뜻<span class="sg">(의미)</span>을 조절하는 단어',20)
p+=fl(red(f'⇒ {CV}는 항상 동사원형'),20)
p+=DIV
p+=sec('① may')
p+=f'<div class="sub2">허가 <span class="sg">(해도 되니?)</span></div>'
p+=vb(fo('평서문',f': You + may + {CV}'),fo('부정문',f': You + may not + {CV}'),fo('의문문',f': May I + {CV} + ?'))
p+=bq2(f'{Sx("You")} {Vx("may")} sit on a chair.')
p+=bq2(f'{Sx("You")} {Vx("may not")} sleep now.')
p+=bq2(f'{Vx("May")} {Sx("I")} eat this food?')
p+=f'<div class="sub2">추측 <span class="sg">(아마도?)</span></div>'
p+=vb(fo('평서문',f': {CS} + may + {CV}'),fo('부정문',f': {CS} + may + not + {CV}'))
p+=bq2(f'{Sx("Syd")} {Vx("may")} love a cat.')
p+=bq2(f'{Sx("윤민")} {Vx("may not")} be kind.')
B1=pg1(Tb,p); p=''
p+=sec('② can')
p+=f'<div class="sub2">허가 <span class="sg">(해도 되니?)</span></div>'
p+=vb(fo('평서문',f': You + can + {CV}'),fo('부정문',f": You + can't + {CV}"),fo('의문문',f': Can I + {CV} + ?'))
p+=bq2(f'{Sx("You")} {Vx("can")} fly to the sky.')
p+=bq2(f"{Sx('You')} {Vx(chr(99)+'an'+chr(39)+'t')} make a robot.")
p+=bq2(f'{Vx("Can")} {Sx("I")} study math?')
p+=DIV
p+=f'<div class="sub2">능력 <span class="sg">(할 수 있다)</span></div>'
p+=vb(fo('평서문',f': {CS} + can + {CV}'),fo('부정문',f": {CS} + can't + {CV}"),fo('의문문',f': Can + {CS} + {CV} + ?'))
p+=bq2(f'{Sx("지민")} {Vx("can")} bake bread.')
p+=bq2(f"{Sx('윤우')} {Vx('can'+chr(39)+'t')} eat bugs.")
p+=bq2(f'{Vx("Can")} {Sx("Syd")} teach students?')
B2=pg1(Tb,p)
OUT['z4']=B1+B2+ARRJS

Tc=f'의무의 조동사 ({CMV})'
p=sec('① must <span class="sg">(법 / 규칙)</span>')
p+=f'<div class="sub2">be {CV} ⇒ 확신</div>'
p+=vb(fo('평서문',f'= {CS} + must + be + {CNN} / {C("a")} <span class="sg">(확신)</span>'),fo('부정문',f'= {CS} + must + not + be + {CNN} / {C("a")} <span class="sg">(부정 확신)</span>'))
p+=bq2(f'{Sx("Syd")} {Vx("must be")} {tg("a tutor","n")} / {tg("sick","a")}.')
p+=bq2(f'{Sx("민서")} {Vx("must be")} {tg("a student","n")} / {tg("stupid","a")}.')
p+=bq2(f'{Sx("Syd")} {Vx("must not be")} dirty.')
p+=bq2(f'{Sx("He")} {Vx("must not be")} foolish.')
p+=f'<div class="sub2">일반 {CV} ⇒ ~해야 한다 <span class="sg">(의무)</span></div>'
p+=vb(fo('평서문',f': {CS} + must + {CV}'),fo('부정문',f': {CS} + must + not + {CV}'))
p+=bq2(f'{Sx("윤우")} {Vx("must")} study English.')
p+=bq2(f'{Sx("She")} {Vx("must")} make money.')
p+=bq2(f'{Sx("Syd")} {Vx("must not")} open the window.')
p+=bq2(f'{Sx("They")} {Vx("must not")} kick a baby.')
C1=pg1(Tc,p); p=''
p+=sec('② have to <span class="sg">(선택권이 없는 의무)</span>')
p+=vb(fo('평서문',f': {CS} + has / have to + {CV}'),fo('','&nbsp;&nbsp;&nbsp;has ⇒ 3인칭 단수 &nbsp;/&nbsp; have ⇒ 1, 2인칭 · 복수'),fo('의문문',f': Do / Does / Did + {CS} + have to + {CV} + ?'),fo('부정문',f': {CS} + Do / Does / Did not + have to + {CV}'),fo('','&nbsp;&nbsp;&nbsp;<span class="sg">don\'t ⇒ 1, 2인칭 · 복수 / doesn\'t ⇒ 3인칭 단수 / didn\'t ⇒ 과거</span>'))
p+=DIV
p+=bq2(f'{Sx("I")} {Vx("have to")} get up early.')
p+=bq2(f'{Sx("Syd")} {Vx("has to")} help the man.')
p+=bq2(f'{Vx("Do")} {Sx("I")} {Vx("have to")} kill a mouse?')
p+=bq2(f'{Vx("Does")} {Sx("he")} {Vx("have to")} fix a car?')
p+=bq2(f"{Sx('Syd')} {Vx('doesn'+chr(39)+'t have to')} push a girl.")
p+=bq2(f"{Sx('They')} {Vx('didn'+chr(39)+'t have to')} study math.")
C2=pg1(Tc,p); p=''
p+=sec('③ should <span class="sg">(선택권이 있는 의무)</span>')
p+=vb(fo('평서문',f': {CS} + should + {CV}'),fo('부정문',f': {CS} + should + not + {CV} ⇒ shouldn\'t'),fo('의문문',f': Should + {CS} + {CV} + ?'))
p+=bq2(f'{Sx("I")} {Vx("should")} do my homework.')
p+=bq2(f"{Sx('He')} {Vx('shouldn'+chr(39)+'t')} take care of her cat.")
p+=bq2(f'{Vx("Should")} {Sx("Syd")} take a pill?')
p+=sec('④ need to <span class="sg">(친절한 권유)</span>')
p+=vb(fo('평서문',f': {CS} + need to + {CV} &nbsp;<span class="sg">(1, 2인칭 · 복수)</span>'),fo('','&nbsp;&nbsp;&nbsp;needs to + '+CV+' <span class="sg">(3인칭 단수)</span>'),fo('부정문',f': {CS} + do / does / did + not + need to + {CV}'),fo('','&nbsp;&nbsp;&nbsp;<span class="sg">1, 2인칭 · 복수 / 3인칭 단수 / 과거</span>'),fo('의문문',f': Do / Does / Did + {CS} + need to + {CV} + ?'))
p+=bq2(f'{Sx("They")} {Vx("need to")} find a key.')
p+=bq2(f"{Sx('You')} {Vx('don'+chr(39)+'t need to')} make money.")
p+=bq2(f'{Vx("Does")} {Sx("he")} {Vx("need to")} take a nap?')
C3=pg1(Tc,p)
OUT['z5']=C1+C2+C3+ARRJS

# ============ 초6B 시제 (워크북 p.5~7) ============
def tl(kind):
    # 시간선 그림: past / now / future
    reg={'pres':(112,148,'repeat'),'prog':(70,170,'span'),'past':(20,108,'span'),'ppro':(30,100,'curve'),'fut':(118,205,'span')}[kind]
    a,b,_=reg
    xs=''.join(f'<text x="{x}" y="46" font-size="14" fill="#444" text-anchor="middle">×</text>' for x in range(a,b+1,12))
    if kind=='ppro': xs+=f'<path d="M{a} 52 Q{(a+b)/2} 78 {b} 52" fill="none" stroke="#C0392B" stroke-width="2"/>'
    if kind=='prog': xs+=f'<path d="M{a} 52 Q{(a+b)/2} 80 {b} 52" fill="none" stroke="#C0392B" stroke-width="2" stroke-dasharray="4 3"/>'
    return f'<svg width="190" height="68" viewBox="0 0 240 86" style="margin:2px 0"><line x1="6" y1="40" x2="232" y2="40" stroke="#444" stroke-width="2"/><line x1="112" y1="14" x2="112" y2="66" stroke="#444" stroke-width="2"/>{xs}<text x="10" y="82" font-size="13" fill="#444">past</text><text x="98" y="12" font-size="13" fill="#444">now</text><text x="190" y="82" font-size="13" fill="#444">future</text></svg>'
T='시제'
SUBt=lambda t: f'<div class="sub2" style="font-size:26px">{t}</div>'
# 1) present + present progressive
p=SUBt('present &nbsp;현재시제')+fl(f'★ {CS} + {CV} + {CO}',21)
p+=vb(vr('조건',f'① 평소의 행동'),vr('',f'② 습관'),vr('',f'③ 사실'))
p+=tl('pres')
p+=bq2(f'{Sx("I")} {Vx("study")} English.')
p+=bq2(f'{Sx("They")} {Vx("help")} their mom.')
p+=bq2(f'{Sx("He")} {Vx("bites")} his nails.')
p+=bq2(f'{Sx("The baby")} {Vx("cries")}.')
p+=bq2(f'{Sx("The earth")} {Vx("goes")} around.')
S1=pg1(T,p); p=''
p=SUBt('present progressive &nbsp;현재 진행형')+fl(f'{CS} + be{CV} + {CV} + ~ing &nbsp;<span class="sg">(am / are / is)</span>',21)
p+=fl(red('⇒ 과거에 시작, 지금 말하고, 미래에도 아마 할 것'),19)
p+=tl('prog')
p+=f'<div class="tbl"><div class="th">Action {CV} <span class="sg">(동작)</span></div><div class="th">Non-action {CV} <span class="sg">(상태)</span></div><div>① 시각적<br>② 횟수 표현 가능<br>⇒ be + {CV} + ~ing 가능<br><span class="sg">ex) study, eat, drink, drive, hit, kick, make, take, bring, go, run …</span></div><div>① 비시각적<br>② 1회성 ✗<br>⇒ <s>be + {CV} + ~ing</s><br><span class="sg">ex) hate, like, love, have, own, believe, think, start, begin</span></div></div>'
S2=pg1(T,p); p=''
p=SUBt('present progressive &nbsp;현재 진행형')
p+=f'<div class="sub2">Action {CV}</div>'
p+=bq2(f'{Sx("Syd")} {Vx("drives")} a truck. <span class="sg">⇒ 평소</span>')
p+=bq2(f'⇒ {Sx("Syd")} {Vx("is driving")} a truck. <span class="sg">⇒ 지금</span>')
p+=bq2(f'{Sx("I")} {Vx("make")} money. <span class="sg">⇒ 평소</span>')
p+=bq2(f'⇒ {Sx("I")} {Vx("am making")} money. <span class="sg">⇒ 지금</span>')
p+=DIV
p+=f'<div class="sub2">Non-action {CV}</div>'
p+=bq2(f'{Sx("He")} {Vx("loves")} her. (○)')
p+=bq2(f'⇒ {Sx("He")} {Vx("is loving")} her. (✗)')
p+=bq2(f'{Sx("She")} {Vx("has")} a car. (○)')
p+=bq2(f'⇒ {Sx("She")} {Vx("is having")} a car. (✗)')
S3=pg1(T,p); p=''
# 2) past
p=SUBt('past &nbsp;과거시제')+fl(f'{CS} + {CV}ed + {CO} &nbsp;<span class="sg">(과거형 {CV})</span>',21)
p+=fl(f'{CS} + didn\'t + {CV} &nbsp;<span class="sg">(과거 부정 : 동사원형)</span>',21)
p+=fl(red('⇒ 예전에 일어난 끝난 사건'),20)
p+=fl(red(f'⇒ {CS}의 수일치가 중요하지 않다'),20)
p+=tl('past')
p+=vb(vr(f'{CV}ed 규칙 : y ⇒ ~ied','studied, cried, tried'),vr('단자음+단모음+단자음','⇒ 끝 한 번 더 + ed : stopped, planned, dropped'),vr('모음 + y ⇒ ~ed','played, enjoyed, stayed'),vr('불규칙','have ⇒ had'))
p+=bq2(f'{Sx("I")} {Vx("studied")} English at home.')
p+=bq2(f"{Sx('Syd')} {Vx('didn'+chr(39)+'t finish')} the work.")
p+=bq2(f'{Sx("They")} {Vx("stopped")} the game.')
p+=bq2(f'{Sx("He")} {Vx("stayed")} at the place.')
p+=bq2(f'{Sx("She")} {Vx("had")} a candy.')
S4=pg1(T,p); p=''
p=SUBt('past progressive &nbsp;과거 진행')+fl(f'{CS} + be{CV} + {CV} + ~ing &nbsp;<span class="sg">(was / were)</span>',21)
p+=fl(red('⇒ 과거에 끝난 사건을 묘사함'),20)
p+=tl('ppro')
p+=bq2(f'{Sx("I")} {Vx("was making")} a new pen.')
p+=bq2(f'{Sx("Syd")} {Vx("was taking")} a book.')
p+=bq2(f'{Sx("The man and the girl")} {Vx("were playing")}.')
p+=bq2(f'{Sx("The people")} {Vx("were fighting")} each other.')
p+=DIV
p+=f'<div class="sub2">past vs past progressive</div>'
p+=vb(vr('past','⇒ 끝난 사건 <span class="sg">(시간 : 언제)</span>'),vr('past progressive','⇒ 끝난 사건 <span class="sg">(묘사 : 어떻게, 언제, 누구랑?)</span>'))
p+=bq2(f'{Sx("I")} {Vx("ran")} to school. <span class="sg">⇒ 시간 (언제)</span>')
p+=bq2(f'{Sx("I")} {Vx("was running")} to school. <span class="sg">⇒ 묘사</span>')
p+=fl(red('⇒ 의미상 두 문장의 뜻은 같다. (의미가 다르다)'),19)
S5=pg1(T,p); p=''
# 3) future
p=SUBt('future time &nbsp;미래 시제')+fl(red('아직 일어나지 않은 미래의 사건'),19)+tl('fut')
p+=f'<div class="sub2">즉흥적 <span class="sg">(will)</span></div>'
p+=vb(vr('',f'{CS} + will + {CV} <span class="sg">(원형)</span>'),vr('',f'{CS} + will + not + {CV} <span class="sg">(원형)</span> ⇒ won\'t'),vr('',f'Will + {CS} + {CV} + ?'))
p+=bq2(f'{Sx("I")} {Vx("will do")} my homework.')
p+=bq2(f'{Sx("Syd")} {Vx("will take")} a picture.')
p+=bq2(f"{Sx('She')} {Vx('will not help')} you. <span class=\"sg\">(= won't)</span>")
p+=bq2(f"{Sx('Jane')} {Vx('will not give')} you a present. <span class=\"sg\">(= won't)</span>")
p+=bq2(f'{Vx("Will")} {Sx("윤우")} study science?')
p+=bq2(f'{Vx("Will")} {Sx("you")} attend a class?')
S6=pg1(T,p); p=''
p=SUBt('future time &nbsp;미래 시제')+f'<div class="sub2">계획적 <span class="sg">(be going to)</span></div>'
p+=vb(vr('',f'{CS} + be{CV} + going to + {CV} <span class="sg">(원형)</span>'),vr('',f'{CS} + be{CV} + not + going to + {CV} <span class="sg">(원형)</span>'),vr('',f'Be{CV} + {CS} + going to + {CV} + ?'))
p+=fl(f'be{CV} : am / are / is &nbsp;⇒ &nbsp;not : am not / aren\'t / isn\'t',19)
p+=bq2(f'{Sx("I")} {Vx("am going to throw")} a ball. <span class="sg">⇒ I\'m</span>')
p+=bq2(f'{Sx("We")} {Vx("are going to break")} a car. <span class="sg">⇒ we\'re</span>')
p+=bq2(f"{Sx('Syd')} {Vx('is not going to read')} a book. <span class=\"sg\">⇒ isn't</span>")
p+=bq2(f"{Sx('They')} {Vx('are not going to take care of')} a dog.")
p+=fl(red("⇒ They're / aren't"),18)
p+=bq2(f'{Vx("Are")} {Sx("you")} {Vx("going to draw")} a painting?')
p+=bq2(f'{Vx("Is")} {Sx("지원")} {Vx("going to write")} a letter?')
S7=pg1(T,p)
OUT['z6']=S1+S2+S3+S4+S5+S6+S7+ARRJS

# ============ 초6B 1블록: 일반동사 / be동사 / 단어 외우는 순서 ============
CC=C("C")
Tg='일반동사'
p=sec('부정문')+fl(f'{CS} + do / does / did + not + {CV} <span class="sg">(원형)</span>',21)
p+=vb(vr("don't",f'⇒ 1인칭 / 2인칭 / 복수 {CNN}'),vr("doesn't",f'⇒ 3인칭 단수 {CNN}'),vr("didn't",'⇒ 과거시제'))
DN="doesn't eat"; DN2="don't love"; DN3="didn't help"
p+=bq2(f'{Sx("Syd")} {Vx(DN)} a bug.')
p+=bq2(f'{Sx("We")} {Vx(DN2)} a boy.')
p+=bq2(f'{Sx("Jane")} {Vx(DN3)} his friend.')
p+=DIV
p+=sec('의문문')+fl(f'Do / Does / Did + {CS} + {CV} <span class="sg">(원형)</span> + ?',21)
p+=bq2(f'{Vx("Do")} {Sx("you")} need a cat?')
p+=bq2(f'{Vx("Does")} {Sx("지원")} solve a problem?')
p+=bq2(f'{Vx("Did")} {Sx("he")} cut a line?')
OUT['z7']=pg1(Tg,p)+ARRJS

Tbe=f'be{CV}'
p=fl(f'{CV}2 : {CS} + be{CV} + {CC} &nbsp;<span class="sg">({CS} = {CC})</span>',21)
p+=vb(vr('am',f'⇒ I'),vr('are',f'⇒ we, you, they, 복수 {CNN}'),vr('is',f'⇒ he, she, it, 단수 {CNN}'))
p+=vb(vr('was','⇒ am과 is의 과거'),vr('were','⇒ are의 과거'))
p+=sec('평서문')+fl(f'{CS} + am / are / is / was / were + {CC} &nbsp;<span class="sg">({CNN} / {C("a")})</span>',20)
p+=vb(vr(CNN,'⇒ 이름 / 직업 / 수와 관련된 표현'),vr(C("a"),'⇒ 감정 / 상태 / 상황'))
p+=bq2(f'{Sx("I")} {Vx("am")} {tg("a doctor","n")} / {tg("happy","a")}.')
p+=bq2(f'{Sx("You")} {Vx("are")} {tg("Syd","n")} / {tg("sick","a")}.')
p+=bq2(f'{Sx("She")} {Vx("is")} {tg("a teacher","n")} / {tg("married","a")}.')
p+=bq2(f'{Sx("Syd")} {Vx("was")} {tg("Tim","n")} / {tg("ugly","a")}.')
p+=bq2(f'{Sx("They")} {Vx("were")} {tg("boys","n")} / {tg("handsome","a")}.')
B1=pg1(Tbe,p); p=''
p=sec('의문문')+fl(f'Be{CV} + {CS} + {CC} + ?',21)
p+=bq2(f'{Vx("Am")} {Sx("I")} a lawyer?')
p+=bq2(f'{Vx("Are")} {Sx("we")} happy?')
p+=bq2(f'{Vx("Is")} {Sx("he")} foolish?')
p+=DIV
p+=sec('부정문')+fl(f'{CS} + be{CV} + not + {CC}',21)
p+=vb(vr('am not','⇒ 줄임 ✗'),vr('are not',"⇒ aren't"),vr('is not',"⇒ isn't"),vr('was not',"⇒ wasn't"),vr('were not',"⇒ weren't"))
p+=bq2(f'{Sx("I")} {Vx("am not")} surprised. <span class="sg">⇒ I\'m not</span>')
p+=bq2(f"{Sx('Two boys')} {Vx(chr(97)+'ren'+chr(39)+'t')} full.")
p+=bq2(f"{Sx('Syd')} {Vx('isn'+chr(39)+'t')} 85 kg.")
B2=pg1(Tbe,p)
OUT['z8']=B1+B2+ARRJS

Tw='단어 외우는 순서'
p=vb(vr('①','모르는 단어 <u>형광펜</u>으로 체크'),vr('②','단어당 3~5번 정도 쓰면서 <span class="sg">(+ 소리 내면서 암기 / 뜻, 스펠링 같이)</span>'),vr('③','자가 test <span class="sg">(내가 잘 모르는 단어 위주로 시험)</span>'),vr('④','반복 ' + C("1") + '로 가기'))
OUT['z9']=pg1(Tw,p)+ARRJS

# ============ 초6B 기본 용어 정리 ============
Tk='기본 용어 정리'
p=vb(vr('1인칭','⇒ 나 자신 : I , we'),vr('2인칭','⇒ 소리를 공유하는 대상 : You'),vr('3인칭','⇒ 소리를 공유하지 않는 대상 : He, she, it, they'))
p+=DIV
p+=vb(vr('단수',f'① 셀 수 있는 {CNN} &nbsp;⇒ 1개 / 1명'),vr('',f'② 셀 수 없는 {CNN} ⇒ 기체 / 액체 / 가루 / 고체 {CNN}'),vr('','&nbsp;&nbsp;&nbsp;<span class="sg">bread, money, furniture, equipment, fruit</span>'),vr('복수',f'셀 수 있는 {CNN} ⇒ 2개 / 2명 이상'))
p+=DIV
p+=vb(vr('원형','⇒ 원래 형태의 단어 &nbsp;<span class="sg">(ran ⇒ run , wolves ⇒ wolf)</span>'),vr('','&nbsp;&nbsp;&nbsp;~s, ~es, ~ed, 불규칙 형태가 아닌 것'))
p+=vb(vr('문법','⇒ 규칙 (rule) : 수일치 / 형식 / 시제 …'),vr('어법','⇒ 문장이 말이 되는지?'))
p+=bq2(f'{Sx("Syd")} {Vx("eats")} {Ox("pizza")}')
p+=bq2(f'{Sx("Pizza")} {Vx("eats")} {Ox("Syd")} &nbsp;{red("⇒ 어법 오류")}')
OUT['z10']=pg1(Tk,p)+ARRJS

# ===== 기본 용어 정리 2쪽 =====
q=vb(vr('도치',f'⇒ 위치를 변경하는 것'),vr('',f'Be{CV} 의문형 / 일반{CV} 의문형 / 강조 도치'))
q+=DIV
q+=sec('불규칙 형태')
q+=vb(vr(f'{CV}의 규칙','run ⇒ runs &nbsp;,&nbsp; want ⇒ wants'),vr(f'{CV}의 불규칙','study ⇒ studies &nbsp;,&nbsp; eat ⇒ ate'),vr('','push ⇒ pushes &nbsp;,&nbsp; break ⇒ broke'))
q+=vb(vr(f'{CNN}의 규칙','a boy ⇒ boys &nbsp;,&nbsp; a girl ⇒ girls'),vr(f'{CNN}의 불규칙','a wife ⇒ wives &nbsp;,&nbsp; a mouse ⇒ mice'))
q+=DIV
q+=sec('의문사')
q+=vb(vr('Who',f'⇒ 사람 ({CS})'),vr('Whom',f'⇒ 사람 ({CO})'),vr('Which',f'⇒ 사람 외 ({CS} / {CO})'),vr('What',f'⇒ 사람 외 ({CS} / {CO})'),vr('When','⇒ 시간'),vr('Where','⇒ 장소'),vr('Why','⇒ 이유'),vr('How','⇒ 상태 / 방법'))
q+=f'<div style="margin:6px 0 0 40px">When ~ How ⇒ {C("ad")} 위치 &nbsp;{red("(생략 가능!)")}</div>'
OUT['z10']=pg1(Tk,p)+pg1(Tk,q)+ARRJS

# ===== 초6B 품사와 위치 =====
CPo=C("p"); CDd=C("d"); CAd=C("ad"); CNn=C("n"); CAa=C("a"); CVv=C("v"); CSs=C("S"); COo=C("O"); CCc=C("C")
ST4='<style>.tbl4{grid-template-columns:1fr 1fr 1fr 1fr !important}.tbl4>div{border-right:3px solid var(--ink-soft) !important;font-size:17px !important}.tbl4>div:nth-child(4n){border-right:none !important}</style>'
def row(tag,mean,role): return f'<div style="display:flex;align-items:center;gap:10px">{tag}</div><div></div>'
def t2(rows):
    h='<div class="tbl"><div class="th">의미</div><div class="th">역할</div>'
    for i,(m,r) in enumerate(rows):
        st=' style="border-bottom:3px solid var(--ink-soft)"' if i<len(rows)-1 else ''
        h+=f'<div{st}>{m}</div><div{st}>{r}</div>'
    return h+'</div>'
def t4(h,c): 
    return '<div class="tbl tbl4">'+''.join(f'<div class="th">{x}</div>' for x in h)+''.join(f'<div>{x}</div>' for x in c)+'</div>'
Tp='품사와 위치'
p=sec('품사 ⇒ 의미 / 역할')
p+=t2([(f'{CNn} &nbsp;이름 / 직업 / 수 관련 표현 <span class="sg">(나이 / 키 / 거리 / 무게)</span>',f'{CSs} / {COo} / {CCc} / {CPo} + {CNn}'),
(f'{CVv} &nbsp;행동 / 동작',f'{CSs}의 바로 뒤에 사용'),
(f'{CAa} &nbsp;감정 / 상태 / 상황',f'① {CAa} + {CNn} <span class="sg">({CNn}을 수식)</span><br>② {CCc} 자리에 쓰는 {CAa} <span class="sg">(be {CVv}와 같이 사용)</span>')])
p+=f'<div class="sub2" style="font-size:24px">{CDd} &nbsp;⇒ 수식어 : {CDd} + {CNn} <span class="sg">({CNn}을 수식)</span></div>'
p+=ST4+t4(['① 관사','② 소유격','③ 지시대명사','④ 수량 '+CAa],['a, an, the','my, your, his,<br>her, its, our,<br>their','this, that,<br>these, those','many, much,<br>a lot of'])
p+=f'<div class="sub2" style="font-size:24px">{CPo} &nbsp;⇒ {CPo} + {CNn} : 문장 전체를 수식</div>'
p+=ST4+t4(['① 방향','② 위치','③ 시간','④ 추가'],['to, from, around,<br>over, across …','in, on, at,<br>under, behind …','in, on, at,<br>since …','with, like,<br>than …'])
p+=f'<div class="sub2" style="font-size:24px">{CAd} &nbsp;⇒ {CAa} / {CVv} / {CAd} / 문장 전체를 수식 &nbsp;<span class="sg">( 위치 자유 )</span></div>'
OUT['z11']=pg1(Tp,p)+ARRJS


def figsvg(kind):
    ink='#2b2118'
    def fig(x,lab):
        return (f'<circle cx="{x}" cy="14" r="8" fill="none" stroke="{ink}" stroke-width="2.2"/>'
        f'<path d="M{x} 22 L{x} 52 M{x-14} 34 L{x} 28 L{x+14} 34 M{x} 52 L{x-9} 66 M{x} 52 L{x+9} 66" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle cx="{x}" cy="82" r="9" fill="none" stroke="{ink}" stroke-width="2"/><text x="{x}" y="86" text-anchor="middle" font-size="12" font-weight="700" fill="{ink}">{lab}</text>')
    def arr(x1,x2):
        return (f'<path d="M{x1} 30 L{x2} 30 M{x2-9} 24 L{x2} 30 L{x2-9} 36" fill="none" stroke="{ink}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<circle cx="{(x1+x2)//2}" cy="56" r="9" fill="none" stroke="{ink}" stroke-width="2"/><text x="{(x1+x2)//2}" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="{ink}">v</text>')
    if kind=='S': body=fig(24,'S')+arr(60,150)
    else: body=arr(10,100)+fig(128,'O')
    return f'<svg width="165" height="94" viewBox="0 0 165 94" style="display:block;margin:2px 0 0 6px">{body}</svg>'
# ===== 품사와 위치 2쪽 =====
CMv=C("m.v"); CCon=C("Con")
def t2b(rows):
    h='<div class="tbl" style="grid-template-columns:90px 1fr"><div class="th">구분</div><div class="th">의미 / 역할</div>'
    for i,(a,b) in enumerate(rows):
        bb='border-bottom:3px solid var(--ink-soft);' if i<len(rows)-1 else ''
        h+=f'<div style="text-align:center;{bb}">{a}</div><div style="{bb}">{b}</div>'
    return h+'</div>'
q=sec('문장 성분 · 연결어')
q+=t2b([(CSs,f'행동을 하는 대상 &nbsp;({CVv})<br>{figsvg("S")}'),
(COo,f'행동을 받는 대상 &nbsp;({CVv})<br>{figsvg("O")}'),
(CCc,f'{CSs}와 같은 대상 &nbsp;<span class="sg">({CNn} 또는 {CAa}를 사용 가능)</span>'),
(CCon,f'문장을 추가시켜 주는 단어<br>{CCon} + {CSs} + {CVv} , {CSs} + {CVv}<br>⇒ Because, if, when, while …'),
(CMv,f'{CVv}를 꾸며 주는 단어 &nbsp;<span class="sg">(말투를 조정)</span><br>{CSs} + {CMv} + {CVv} <span class="sg">({CMv}가 {CVv}를 꾸밈)</span><br>⇒ can, may, must, should …')])
OUT['z11']=OUT['z11'].replace(ARRJS,'')+pg1(Tp,q)+ARRJS

# ===== 고2 분사구문의 종류 =====
CCo=C("Con"); CVq=C("v"); CNq=C("n"); CAq=C("a"); CSq=C("S"); CCq=C("C")
Tg='분사구문의 종류'
def num(n): return f'<span style="display:inline-block;width:30px;height:30px;line-height:28px;text-align:center;border:2px solid #2b2118;border-radius:50%;font-weight:700;margin-right:6px">{n}</span>'
VI=f'{CVq}-ing + {CNq} &nbsp;/&nbsp; {CVq}ed'
def tg2(rows):
    h='<div class="tbl" style="grid-template-columns:190px 1fr"><div class="th">조건</div><div class="th">형태</div>'
    for n,a,b in rows: h+=f'<div>{num(n)}{a}</div><div>{b}</div>'
    return h+'</div>'
g=''
g+=tg2([('1',f'양쪽 {CSq} 같음<br>양쪽 시제 같음',f'({CCo}) + [ {VI} ] , {CSq} + {CVq}'),
('2',f'양쪽 {CSq} 같음<br>양쪽 시제 다름',f'({CCo}) + having + p.p , {CSq} + {CVq}'),
('3',f'양쪽 {CSq} 다름<br>양쪽 시제 같음',f'({CCo}) + {CSq} + [ {VI} ] , {CSq} + {CVq}'),
('4',f'양쪽 {CSq} 다름<br>양쪽 시제 다름',f'({CCo}) + {CSq} + having + p.p , {CSq} + {CVq}')])
g+=f'<div style="margin:8px 0 0 38px"><span class="sg">( ) = {CCo} 생략 가능</span> &nbsp;&nbsp; {red(f"{CCo} 생략 잘 안 하는 경우")} &nbsp;⇒ {red("After, before, while, when")}</div>'
g+=DIV
g+=sec(f'{num("5")}분사구문의 부정 <span class="sg">(문장의 부정)</span>')
g+=vb(vr('①',f'not + [ {VI} ] , {CSq} + {CVq}'),vr('②',f'Not having + p.p , {CSq} + {CVq}'),vr('③',f'{CSq} + not + [ {VI} ] , {CSq} + {CVq}'),vr('④',f'{CSq} + not + having + p.p , {CSq} + {CVq}'))
g+=DIV
g+=sec(f'{num("6")}{CAq} / {CNq} 남는 경우')
g+=f'<div style="margin:6px 0 0 38px;font-size:21px">({CCo}) + (being) + {CCq}({CAq} / {CNq}) , {CSq} + {CVq}<br><span class="sg">{CCo} 생략 가능 &nbsp;·&nbsp; being 생략 가능</span></div>'
OUT['z12']=pg1(Tg,g)+ARRJS

# ===== 고2 5형식의 종류 =====
T5='5형식의 종류'
V5='<b>V5</b>'
NA=f'({CNq} / {CAq})'; AA=f'({CAq})'; NN=f'({CNq})'
def vw(w,t): return f'<span style="display:inline-block;margin:2px 10px 4px 0">{w} {t}</span>'
r1=''.join([vw('make',NA),vw('think',NA),vw('consider',NA),vw('find',AA)])
r2=''.join([vw('keep',AA),vw('paint',AA),vw('color',AA),vw('name',NN),vw('call',NN),vw('elect',NN)])
h=vb(vr(f'{V5} + O + {CCq}',r1+'<br>'+r2))
h+=DIV
h+=vb(vr(f'{V5} + O + to {CVq}','want, allow, ask, require, request, expect,<br>encourage, enable, desire, lead, force, order'))
h+=DIV
h+=vb(vr(f'{V5} + O + 원형 {CVq}',f'make, have, let <span class="sg">(사역)</span> , help <span class="sg">({red("to 생략 가능")})</span>'))
OUT['z13']=pg1(T5,h)+ARRJS

# ===== 중1B 11/09 to부정사 =====
CN=C("n"); CA=C("a"); CV=C("v"); CS=C("S"); CO=C("O"); CC=C("C"); CP=C("P"); CD=C("ad")
# --- z14: To+v의 기본
Tb='To+v의 기본'
p=f'<div class="frm"><div class="fr" style="font-size:22px">{CV} ⇒ to + {CV} &nbsp;( {CN} / {CA} / {CD} )</div></div>'
def ar1(l,r): return f'<span class="ar" data-d="f"><span class="pt">{l}</span> <span class="nw">{r}</span></span>'
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(Sx("Syd")+" "+Vx("eats")+" "+Ox("pizza")+".","",30)}</p><div class="natural">Syd는 피자를 먹는다. <span class="sg">(eat - 먹다)</span></div></div>\n'
p+=f'<div class="mg-arrow">⇒</div>'
def tex(phrase,vb_,rest,nat):
    en=f'{tg("<span class=wave>"+phrase+"</span>","S (n)")} {tg(mv(vb_),"V")} {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",34)}</p><div class="natural">{nat}</div></div>\n'
p+=tex('To eat pizza','is','good.','피자를 먹는 것은 좋다.')
p+=f'<div class="frm"><div class="fr" style="font-size:20px">{red("(먹는 행동) ⇒ 이름")}({CN}) ⇒ {red("V가 아니다")}</div></div>'
p+=DIV
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(Sx("He")+" "+Vx("helps")+" "+Ox("the poor")+".","",30)}</p><div class="natural">그는 가난한 사람들을 돕는다.</div></div>\n'
p+=f'<div class="mg-arrow">⇒</div>'
p+=tex('To help the poor','is','nice.','가난한 사람들을 돕는 것은 멋지다.')
OUT['z14']=pg1(Tb,p)+ARRJS

# --- z15: to-v (n) - S자리
Tn=f'to-v ({CN}) - S자리'.replace('to-v','to-v')
p=f'<div class="frm"><div class="fr" style="font-size:22px">to + {CV} ⇒ ( {CN} / {CA} / {CD} ) 용법</div><div class="fr" style="font-size:20px">{CN} ⇒ 이름 / 직업 / 수 관련 표현</div><div class="fr" style="font-size:18px;white-space:nowrap">{CN} ⇒ {CS} 자리 / {CO} 자리 / {CC} 자리 / {CP} + {CN} &nbsp;{red("(P+n 자리 : to+v ✕)")}</div></div>'
def sx2(first,vb_,rest,nat):
    en=f'<span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>"+first+"</span>","S (n)")}</span> <span class="nw">{tg(mv(vb_),"be V")}<span class="lab">단수</span></span></span> {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",72)}</p><div class="natural" style="margin-top:16px">{nat}</div></div>\n'
p+=f'<div class="frm"><div class="fr" style="font-size:21px">{CS} 자리 ⇒ to + {CV} + <span class="sg">({CN})</span> + be{V} + {CC} <span class="sg">({CA})</span></div><div class="fr" style="font-size:20px">{red("S는 행동이기 때문에 셀 수 없다 ⇒ V는 단수")}</div></div>'
p+=sx2('To make a robot','is','fun.','로봇을 만드는 것은 재미있다.')
p+=sx2('To finish homework fast','is','not easy.','숙제를 빨리 끝내는 것은 쉽지 않다.')
p+=sx2('To cook pasta in the room','was','stinky.','방에서 파스타를 요리하는 것은 냄새가 고약했다.')
p+=sx2('To study English alone','was','difficult.','영어를 혼자 공부하는 것은 어려웠다.')
OUT['z15']=pg1(Tn,p)+ARRJS

# --- z16: to-v (n) - O자리
To=f'to-v ({CN}) - O자리'
p=f'<div class="frm"><div class="fr" style="font-size:22px;padding-bottom:56px !important">{CO} 자리 ⇒ <span class="ar" data-d="f"><span class="pt">{CS} + {CV}</span> + <span class="nw">to + {CV}<span class="lab">{CO} <span class="sg">({CN})</span></span></span></span></div></div>'
p+=f'<div class="sub2" style="color:#B03030">{CV}의 종류 <span class="sg">(to + {CV} 받음 · {CO} 자리)</span></div>'
p+=kl(['want','hope','wish','plan','need','ask','decide','expect','force','order','promise','agree …'])
p+=f'<div class="frm"><div class="fr" style="font-size:20px">{red("("+"v"+")의 종류 암기")}</div></div>'
def ox3(s_,v_,tov,rest,nat):
    en=f'{tg(ms(s_),"S")} {RBX(tg(mv(v_),"V"))} {tg("<span class=wave>"+tov+"</span>","O (n)")} {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",40)}</p><div class="natural">{nat}</div></div>\n'
p+=ox3('I','want','to fly','to the sky.','나는 하늘로 날기를 원한다.')
p+=ox3('Syd','plans','to clean','the room.','Syd는 방을 청소할 계획이다.')
p+=ox3('Jane','expected','to meet','her friend.','Jane은 그녀의 친구를 만나기를 기대했다.')
p+=ox3('They','wish','to get','new cars.','그들은 새 차를 갖기를 바란다.')
OUT['z16']=pg1(To,p)+ARRJS

# ===== 초6B 11/09 to+v의 기본 (z17) =====
Tc='To+v의 기본'
def sv1(sub,vb_,obj):  # 평서문 S V O
    return f'{Sx(sub)} {Vx(vb_)} {Ox(obj)}.'
def tex3(ph,parenobj,be_,adj,nat,extra=''):
    en=f'{tg("<span class=wave>"+ph+" <span style=color:#B03030>("+parenobj+")</span></span>","S (n)")} {tg(mv(be_),"be V")} {tg(adj,"C (a)")}'
    return f'<div class="ex t1"><span class="ex-mark">⇒</span><p class="flow">{duo2(en,"",30)}</p><div class="natural" style="margin-top:-4px">{nat}</div></div>\n'
p=f'<div class="frm"><div class="fr" style="font-size:22px">{CV} ⇒ to + {CV} &nbsp;( {CN} / {CA} / {CD} )</div><div class="fr" style="font-size:18px">{CV}의 의미는 있음 &nbsp;·&nbsp; to + {CV}의 {CV}는 원형</div><div class="fr" style="font-size:20px">{red("⇒ 역할이 가능하다")} &nbsp;<span class="sg">( ) = {red("생략 가능")}</span></div></div>'
for (a,b,c,ph,po,be_,adj,nat) in [
 ('Syd','plays','games','To play','games','is','fun.','게임을 하는 것은 재미있다.'),
 ('Syd','makes','a friend','To make','a friend','is','hard.','친구를 사귀는 것은 어렵다.'),
 ('Jack','helps','the girl','To help','the girl','is','not good.','그 소녀를 돕는 것은 좋지 않다.')]:
    p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(sv1(a,b,c),"",12)}</p></div>\n'
    p+=tex3(ph,po,be_,adj,nat)
NW=lambda x: f'<span style="white-space:nowrap">{x}</span>'
p+=f'<div class="vbox" style="margin-top:-6px;font-size:15px;line-height:1.05;padding:0 10px;display:grid;grid-template-columns:1fr 1fr;column-gap:10px">'+''.join([vr('①',NW(f'to + {CV}는 {CV}가 변한 것')),vr('②',NW(f'{CN}/{CA}/{CD} 용법 가능')),vr('③',NW(f'to + {CV}의 {CV}: 원형')),vr('④',NW('to + v의 뒤는 생략 가능'))])+'</div>'
OUT['z17']=pg1(Tc,p)+ARRJS

# ===== 초6B 11/09 to+v (n) S자리 (z18) =====
Td=f'To + {CV} ({CN})'
def sx3(ph,obj,be_,rest,nat,pad=60):
    en=f'<span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>"+ph+" <span style=color:#B03030>("+obj+")</span></span>","S (n)")}</span> <span class="nw">{tg(mv(be_),"be V")}<span class="lab">단수</span></span></span> {rest}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",pad)}</p><div class="natural" style="margin-top:12px">{nat}</div></div>\n'
p=f'<div class="frm"><div class="fr" style="font-size:21px">{CN}의 역할 ⇒ 이름 / 직업 / 수 관련 표현</div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:20px">{CS} 위치 ⇒ to + {CV} + <span class="sg">({CN})</span> + be{V} + {CC} <span class="sg">({CA})</span></div><div class="fr" style="font-size:19px">{red("행동은 셀 수 없다 ⇒ be")}{V} {red("는 단수")} <span class="sg">(to + {CV} - {CS} 자리)</span></div></div>'
for ph,obj,be_,rest,nat in [
 ('To find','a key','is','difficult.','열쇠를 찾는 것은 어렵다.'),
 ('To earn','money','is','so hard.','돈을 버는 것은 정말 어렵다.'),
 ('To help','my mom','was','good.','엄마를 돕는 것은 좋았다.'),
 ('To use','a phone quietly','is','important.','전화기를 조용히 사용하는 것은 중요하다.'),
 ('To play','the guitar','was','exciting.','기타를 치는 것은 신났다.')]:
    p+=sx3(ph,obj,be_,rest,nat,74)
    if ph=='To help': p1=p; p=''
NW=lambda x: f'<span style="white-space:nowrap">{x}</span>'
p+=f'<div class="vbox" style="margin-top:6px;font-size:15px;line-height:1.05;padding:0 10px;display:grid;grid-template-columns:1fr 1fr 1fr;column-gap:8px">'+''.join([vr('★',NW(f'to + {CV}: 원형')),vr('★',NW(f'뒤 {CN} 생략 가능')),vr('★',NW(f'be{V}는 단수'))])+'</div>'
OUT['z18']=pg1(Td,p1)+pg1(Td,p)+ARRJS

# ===== 형용사의 역할 (z19, 반 미지정) =====
Te='형용사의 역할'
def exa(sub,be_,adj):
    en=f'{tg(Sx(sub),"S")} {tg(mv(be_),"be V")} {tg(adj,"C (a)")}.'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",30)}</p></div>\n'
def exb(vn,pre,adj,noun,post,om):
    en=f'{pre} <span class="ar" data-d="f"><span class="pt">{tg(adj,"a")}</span> <span class="nw">{tg(noun+("." if post=="." else ""),"n")}<span class="lab">수식</span></span></span>{" "+post if post!="." else ""}'
    return f'<div class="ex t1"><span class="ex-mark">{vn}</span><p class="flow">{duo2(en,"",68)}</p><div class="natural" style="margin-top:-4px">{red(om+" 생략 가능")}</div></div>\n'
p=f'<div class="frm"><div class="fr" style="font-size:21px">{CA}의 역할</div>'
p+=f'<div class="fr" style="font-size:19px">① {CC} 자리 <span class="sg">({CA} - 감정 / 상태 / 상황)</span> ⇒ {red("형식에 포함")} <span class="sg">({red("생략 불가")})</span></div><div class="fr" style="font-size:19px">&nbsp;&nbsp;&nbsp;{CC} - ({CN} / {CA})</div>'
p+=f'<div class="fr" style="font-size:19px">② {CA} + {CN} ⇒ {red("형식에 포함 X")} <span class="sg">({red("생략 가능")})</span></div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:21px">① {CC} 자리</div><div class="fr" style="font-size:20px">⇒ {CS} + be{V} + {CC} <span class="sg">({CA})</span></div></div>'
for a,b,c in [('Syd','is','happy'),('Syd','is','angry'),('He','was','bad')]:
    p+=exa(a,b,c)
p+=f'<div class="vbox" style="margin-top:6px;font-size:16px;line-height:1.1;padding:0 10px">{vr("★",NW(f"{CC} ({CA}) 생략 불가"))}</div>'
p1=p
p=f'<div class="frm"><div class="fr" style="font-size:21px">② {CA} + {CN}</div><div class="fr" style="font-size:19px">⇒ {CN}가 있는 모든 문장에 사용 가능 ⇒ {red("꾸며주는 ")}{CA}{red("는 생략이 가능하다")}</div></div>'
for vn,pre,adj,noun,post,om in [
 ('V1','My','cute','sister','sleeps on the bed.','cute'),
 ('V2','Syd is an','ugly','boy','.','ugly'),
 ('V3','I have a','fast','car','.','fast'),
 ('V4','She gave him a','red','desk','.','red'),
 ('V5','Syd called her a','pretty','girl','.','pretty')]:
    p+=exb(vn,pre,adj,noun,post if post!='.' else '.',om)
OUT['z19']=pg1(Te,p1)+pg1(Te,p)+ARRJS

# ===== 시간의 종류 (z20, 중2 11/10) =====
Tt='시간의 종류'
def tex(pre,tw,mid,noun,post,tail=''):
    en=f'{pre}{RBX(tw)} {mid}{tg(noun,"n")}{post}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",16)}</p></div>\n'
def tl(num,name,ex_,kr):
    return f'<div class="fr" style="font-size:19px">{num} {name} - ex) {red(ex_)}</div><div class="fr" style="font-size:18px;margin-left:34px">⇒ {kr}</div>'
p=f'<div class="frm">'+tl('①','포인트의 시간','in, on, at, since, every ...','구체적인 시간 <span class="sg">(몇 시, 몇 분 ...)</span>')+tl('②','기간의 시간','for, ago, later','길이 <span class="sg">(몇 년 동안, 몇 달 동안 ...)</span>')+tl('③','상황의 시간','After, before, during','스케줄, 이벤트')+'</div>'
p+=sec('① 포인트의 시간')
p+=tex('Syd ate some food ','at','','5 p.m.','')
p+=tex('They go to school ','every','','Monday','.')
p1=p
p=sec('② 기간의 시간')
p+=tex('Syd played a game ','for','','3 hours','.')
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(tg("15 days","n")+" "+RBX("ago")+", the man was dead.","",16)}</p></div>\n'
p+=sec('③ 상황의 시간')
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(RBX("After")+" "+tg("vacation","n")+", she took a test.","",16)}</p></div>\n'
p+=f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(RBX("During")+" "+tg("the day","n")+", I had a meeting.","",16)}</p></div>\n'
OUT['z20']=pg1(Tt,p1+p)+ARRJS

# ===== 5형식 동사의 종류 (z21, 중2 11/10 두번째) =====
Tv='5형식 V의 종류'
def e5(s,vb_,o,c,ctag,nat,pad=26):
    en=f'{tg(ms(s),"S")} {tg(mv(vb_),"V")} {tg(o,"O")} {tg(c+".",ctag)}'
    return f'<div class="ex t1"><span class="ex-mark">ex)</span><p class="flow">{duo2(en,"",pad)}</p><div class="natural" style="margin-top:2px">{nat}</div></div>\n'
p=f'<div class="frm"><div class="fr" style="font-size:22px">V5 : {S} + {V} + {CO} + {CC} <span class="sg">(n / a)</span></div><div class="fr" style="font-size:19px">{CO} = {CC} {red("⇒ C 자리")} <span class="sg">(O를 설명)</span></div></div>'
p+=f'<div class="sub2"><span class="circ2">V</span>의 종류</div><div class="vbox" style="font-size:17px">'
p+=f'<div class="vr"><b class="k">n / a</b> make · think · consider</div>'
p+=f'<div class="vr"><b class="k">a</b> find · keep · color · paint</div>'
p+=f'<div class="vr"><b class="k">n</b> name · elect · call</div></div>'
p+=sec(f'① {CN} / {CA} 모두 가능')
p+=e5('I','made','Jane','a thief','C (n)','나는 Jane을 도둑으로 만들었다.')
p+=e5('Syd','thought','his friend','silly','C (a)','Syd는 그의 친구가 어리석다고 생각했다.')
p+=e5('The girl','considered','her father','wise','C (a)','그 소녀는 아버지가 현명하다고 여겼다.')
p1=p
p=sec(f'② {CA}만 가능')
p+=e5('She','kept','a baby','safe','C (a)','그녀는 아기를 안전하게 지켰다.')
p+=e5('Two boys','found','the box','dirty','C (a)','두 소년은 그 상자가 더럽다는 것을 알았다.')
p+=e5('The artist','colored','the door','blue','C (a)','그 화가는 문을 파랗게 칠했다.')
p+=sec(f'③ {CN}만 가능')
p+=e5('Syd','named','a dog','덕구','C (n)','Syd는 개를 덕구라고 이름 지었다.')
p+=e5('She','elected','him','a president','C (n)','그녀는 그를 회장으로 뽑았다.')
p+=e5('Mack','called','him','a good student','C (n)','Mack은 그를 좋은 학생이라고 불렀다.')
OUT['z21']=pg1(Tv,p1)+pg1(Tv,p)+ARRJS

# ============ 중1C 기본 용어 정리 (11/10) ============
Ty='영어 문법 기본 용어 정리'
p=vb(vr('1인칭','⇒ 나 자신 : I'),vr('2인칭','⇒ 소리를 공유하는 대상 : You, we'),vr('3인칭','⇒ 소리를 공유하지 않는 대상 : They, He, she, it'))
p+=DIV
p+=vb(vr('단수',f'① 셀 수 있는 {CNN} &nbsp;⇒ 1개 / 1명'),vr('',f'② 셀 수 없는 {CNN} ⇒ 기체 / 액체 / 가루 / 고체 {CNN}'),vr('','&nbsp;&nbsp;&nbsp;<span class="sg">homework, bread, money, furniture</span>'),vr('복수',f'셀 수 있는 {CNN} ⇒ 2개 / 2명 이상'))
p+=DIV
p+=vb(vr(f'{CV} 원형','⇒ ~s / ~es가 없는 형태'),vr('','&nbsp;&nbsp;&nbsp;~ed가 안 붙었거나 / 불규칙 '+CV+'가 아닌 경우'))
p+=vb(vr(f'{CNN} 원형','⇒ ~s / ~es가 없는 형태'),vr('','&nbsp;&nbsp;&nbsp;불규칙 '+CNN+'가 아닌 경우'))
p+=vb(vr('문법','⇒ 규칙 (rule) : 수일치 / 형식 / 시제'),vr('어법','⇒ 말이 되는가!'))
p+=bq2(f'{Sx("Syd")} {Vx("eats")} {Ox("pizza")} &nbsp;{red("⇒ 3형식")}')
p+=bq2(f'{Sx("Pizza")} {Vx("eats")} {Ox("Syd")} &nbsp;{red("⇒ 3형식 (어법 오류) (X)")}')
q=vb(vr('도치','⇒ 문장의 위치를 변경하는 것 &nbsp;⇒ 의문형 문장'))
q+=DIV
q+=sec('불규칙 형태')
q+=vb(vr(f'{CV}의 불규칙','eat ⇒ ate &nbsp;,&nbsp; break ⇒ broke'),vr('','run ⇒ ran &nbsp;,&nbsp; drink ⇒ drank'))
q+=vb(vr(f'{CNN}의 불규칙','box ⇒ boxes &nbsp;,&nbsp; wife ⇒ wives'))
q+=DIV
q+=sec('의문사 문장')
q+=vb(vr('Who',f'⇒ 사람 ⇒ {CS} 자리'),vr('Whom',f'⇒ 사람 ⇒ {CO} 자리'),vr('Which',f'⇒ 사람 외 ⇒ {CS} / {CO} 자리'),vr('What',f'⇒ 사람 외 ⇒ {CS} / {CO} 자리'),vr('When','⇒ 시간'),vr('Where','⇒ 장소'),vr('Why','⇒ 이유'),vr('How','⇒ 상태 / 방법'))
q+=f'<div style="margin:6px 0 0 40px">When ~ How ⇒ {C("ad")} 위치</div>'
OUT['y1c']=pg1(Ty,p)+pg1(Ty,q)+ARRJS

# ============ 중1A 11/11 F.ad - 빈도부사 (두 판서 합침) ============
Cv_=C("v"); CSs_=C("S"); COo_=C("O"); CCc_=C("C"); Ca_=C("a"); Cmv_=C("m.v")
FAC2='<span class="circ" style="width:auto !important;padding:0 11px !important;border-radius:22px !important;font-size:.8em">F.ad</span>'
FA2=lambda w: RBX(tg(w,'F.ad'))
Tf='F.ad - 빈도부사'
p=f'<div class="frm" style="margin-bottom:10px !important"><div class="fr" style="font-size:20px !important;white-space:nowrap">※ {CSs__ if False else CSs_}가 {Cv_}의 행동을 얼마나 자주 하는지 <span class="wave">주관적</span>으로 말하는 표현</div><div class="fr" style="margin-left:34px;font-size:20px !important">↳ 의견 &nbsp;⇒ {red("현재시제 기준")}</div></div>'
p+='<div class="tbl"><div class="th">Positive</div><div class="th">Negative</div>'
p+='<div style="line-height:1.45;font-size:21px">always<br>often<br>usually<br>sometimes</div>'
p+=f'<div style="font-size:21px;line-height:1.4"><div style="padding-bottom:6px">hardly<br>seldom<br>barely<br>rarely<br>{red("⇒ 거의 "+Cv_+" 안 함")}</div><div style="border-top:3px solid var(--ink-soft);padding-top:6px">not ever<br>never<br>{red("⇒ 절대 안 함")}</div></div></div>'
p+='<style>.sheet .tbl>div{padding:3px 12px !important}</style>'
p+=hd('쓰이는 위치')
def f1(a,b,pad=52): return f'<div class="frm"><div class="fr" style="padding-bottom:{pad}px !important">{a}</div></div>'
p+=f1(f'<b>①</b> be{Cv_} ⇒ {CSs_} + <span class="ar" data-d="b"><span class="pt">be{Cv_}</span> + <span class="nw">{FAC2}<span class="lab">수식</span></span></span> + {CCc_} <span class="sg">({Ca_})</span>','')
p+=ex([duo(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {FA2("always")} {tg("sick","C(a)")}.','')],'Syd는 항상 아프다.')
p+=ex([duo(f'{tg(ms("I"),"S")} {tg(mv("am"),"be V")} {FA2("hardly")} {tg("sad","C(a)")}.','')],'나는 거의 슬프지 않다.')
p+=f1(f'<b>②</b> 일반 {Cv_} ⇒ {CSs_} + <span class="ar" data-d="f"><span class="pt">{FAC2}</span> + <span class="nw">{Cv_}<span class="lab">수식</span></span></span> + {COo_} <span class="sg"></span>','')
p+=f'<div class="frm" style="margin-top:-18px !important"><div class="fr" style="margin-left:34px">{red("⇒ "+Cv_+" 수일치 신경 쓸 것")}</div></div>'
p+=ex([duo(f'<span class="ar" data-d="f"><span class="pt">{tg(ms("Jack"),"S")}</span> {FA2("often")} <span class="nw">{tg(mv("goes"),"V")}<span class="lab">단수</span></span></span> to church.','')],'Jack은 자주 교회에 간다.')
p+=ex([duo(f'{tg(ms("They"),"S")} {FA2("rarely")} {tg(mv("clean"),"V")} {tg("the room","O")}.','')],'그들은 방을 거의 청소하지 않는다.')
p+=DIV
p+=f1(f'<b>③</b> {Cmv_} ⇒ {CSs_} + {Cmv_} + <span class="ar" data-d="f"><span class="pt">{FAC2}</span> + <span class="nw">{Cv_}<span class="lab">수식</span></span></span> + {COo_}','')
p+=ex([duo(f'{tg(ms("She"),"S")} {tg(wv("can"),"m.v")} {FA2("sometimes")} {tg(mv("cook"),"V")} {tg("the food","O")} for him.','')],'그녀는 가끔 그를 위해 음식을 요리할 수 있다.')
p+=ex([duo(f'{tg(ms("May"),"S")} {tg(wv("should"),"m.v")} {FA2("never")} {tg(mv("wash"),"V")} {tg("the car","O")}.','')],'May는 절대 세차를 해서는 안 된다.')
p=p.replace('<div class="natural">Jack은','<div class="natural" style="margin-top:46px !important">Jack은')
OUT['fa1']=pg1(Tf,p)+ARRJS

# ============ 중1A 11/11 To+v의 n용법 (ta1) ============
Tt1='To + v의 n용법'
p=f'<div class="frm"><div class="fr" style="font-size:21px">to + {CV}는 {CV}가 변한 것</div><div class="fr" style="font-size:20px">⇒ 원래 {CV}기 때문에 {red("① 의미")} &nbsp;{red("② 형식")} 을 가져온다.</div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:22px">to + {CV} ⇒ ( {CN} / {CA} / {CD} ) 용법</div><div class="fr" style="font-size:20px">{CN} ⇒ 이름 / 직업 / 수 관련 표현</div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:21px">{CS} 자리 ⇒ to + {CV} + <span class="sg">({CN})</span> + be{V} + {CC} <span class="sg">({CA})</span></div><div class="fr" style="font-size:20px">{red("행동은 셀 수 없다 ⇒ be")}{V} {red("는 단수")} <span class="sg">({CN} 생략 가능)</span></div></div>'
for ph,obj,be_,rest,nat in [
 ('To write','a letter','is','not easy.','편지를 쓰는 것은 쉽지 않다.'),
 ('To travel','around the world','is','fantastic.','전 세계를 여행하는 것은 환상적이다.'),
 ('To go','to school','is','boring.','학교에 가는 것은 지루하다.'),
 ('To make','new friends','was','important.','새 친구를 사귀는 것은 중요했다.')]:
    p+=sx3(ph,obj,be_,rest,nat,38).replace("margin-top:12px","margin-top:%dpx !important"%(34 if ph in ("To write","To go") else 18))
p+='<style>.sheet .frm{margin-bottom:6px !important}</style>'
OUT['ta1']=pg1(Tt1,p)+ARRJS

# ============ 초6A 11/12 관계대명사 - 주격 관계대명사 (rp2) ============
Trp='<span style="font-size:38px">관계대명사 - 주격 관계대명사</span>'
CNn=C("n"); CAa=C("a"); CVv=C("v"); CSs=C("S"); COo=C("O")
p=f'<div class="sec-title" style="margin:6px 0 2px">R.P ⇒ Relative pronoun <span class="sg" style="font-size:.7em">(관계대명사)</span></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:21px">⇒ {CNn} 수식하기 위해서 사용</div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:20px"><b>① 선행 {CNn} 존재</b> ⇒ R.P 문장이 꾸며주는 {CNn}</div><div class="fr" style="margin-left:34px;font-size:19px">{red("↳ R.P의 앞의 "+CNn)}</div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:20px"><b>② 뒷문장이 불완전하다.</b> ⇒ 형식이 불완전하다.</div><div class="fr" style="margin-left:34px;font-size:19px">( {CNn}, {CAa}, {CVv} 중에 하나 빠짐 )</div></div>'
p+=f'<div class="frm"><div class="fr" style="font-size:20px">R.P {CSs} ⇒ R.P 문장의 {CSs}가 없음.</div><div class="fr" style="font-size:20px">R.P {COo} ⇒ R.P 문장의 {COo}가 없음.</div></div>'
p+=DIV
p+=hd('R.P의 종류')
p+=f'<div class="frm"><div class="fr" style="font-size:21px"><b>who</b> &nbsp;- 사람 ( {CSs} 자리 )</div><div class="fr" style="font-size:21px"><b>whom</b> &nbsp;- 사람 ( {COo} 자리 )</div><div class="fr" style="font-size:21px"><b>which</b> &nbsp;- 사람 외 ( {CSs} / {COo} 자리 )</div><div class="fr" style="font-size:21px"><b>that</b> &nbsp;- 전부 ( {CSs} / {COo} 자리 )</div></div>'
pA=p
# --- page 2/3 : who
def whoex(n1,main_rest,n2,rest2,ante,stp,fin,nat):
    t=f'<div class="frm" style="margin-bottom:2px !important"><div class="fr" style="font-size:19px"><b>①</b> {RBX(n1)} {main_rest} {red("- main 문장 (형식)")}</div><div class="fr" style="font-size:19px"><b>②</b> {n2} {rest2} {red("- R.P 문장 (생략 가능)")}</div><div class="fr" style="font-size:18px">{red("⇒ "+ante+" ⇒ 선행 ")}{CNn}</div></div>'
    t+=f'<div class="exline" style="font-size:21px;font-weight:500;margin:24px 0 0 10px;padding-bottom:0 !important">{stp}</div><div class="cap" style="margin:0 0 0 10px;color:#B03030;line-height:1.2">사람 ({CSs})</div><div class="mg-arrow">⇒</div>'
    t+=f'<div class="ex t1" style="margin-top:0"><span class="ex-mark">ex)</span><p class="flow">{fin}</p><div class="natural" style="margin-top:30px !important">{nat}</div></div>'
    return t
def fin_(sub,rp,rest,vb,obj,tag='O'):
    return duo2(f'<span class="ar" data-d="b"><span class="pt">{tg(ms(sub),"S")}</span> <span class="nw"><span class="bracket">[</span>{tg("who","R.P-S")} {rp}<span class="bracket">]</span><span class="lab">수식</span></span></span> {tg(mv(vb),"V")} {tg(obj,tag)}.','',46)
def st_(sub,rep,rest): return f'{sub} <span class="rep"><b>who</b><span class="stk">({rep})</span></span> {rest}'
E1=whoex('Syd','is smart.','Syd','is ugly.','Syd',st_('Syd','Syd','is ugly is smart.'),duo2(f'<span class="ar" data-d="b"><span class="pt">{tg(ms("Syd"),"S")}</span> <span class="nw"><span class="bracket">[</span>{tg("who","R.P-S")} <span class="sverb">is</span> ugly<span class="bracket">]</span><span class="lab">수식</span></span></span> {tg(mv("is"),"V")} {tg("smart","C(a)")}.','',46),'못생긴 Syd는 똑똑하다.')
E2=whoex('A boy','helps a lady.','A boy','has two cars.','A boy',st_('A boy','A boy','has two cars helps a lady.'),fin_('A boy','<span class="sverb">has</span> two cars','', 'helps','a lady'),'자동차 두 대를 가진 소년이 한 숙녀를 돕는다.')
E3=whoex('Jane','loves a man.','She','bought a dog.','Jane',st_('Jane','she','bought a dog loves a man.'),fin_('Jane','<span class="sverb">bought</span> a dog','', 'loves','a man'),'개를 산 Jane은 한 남자를 사랑한다.')
E4=whoex('Jack','caught a ball.','He','had a daughter.','Jack',st_('Jack','he','had a daughter caught a ball.'),fin_('Jack','<span class="sverb">had</span> a daughter','', 'caught','a ball'),'딸이 있었던 Jack은 공을 잡았다.')
pB=hd('Who')+E1+DIV+E2
pC=hd('Who')+E3+DIV+E4
OUT['rp2']=pg1(Trp,pA)+pg1(Trp,pB)+pg1(Trp,pC)+ARRJS

# ============ 11/12~13 번들 (m1b / m2 / m1c) ============
CNn=C("n"); CAa=C("a"); CVv=C("v"); CSs=C("S"); COo=C("O"); CCc=C("C"); CDd=C("ad"); CPp=C("P")
def exn(en,nat,pad=46,mt=14,mark='ex)'):
    return f'<div class="ex t1"><span class="ex-mark">{mark}</span><p class="flow">{duo2(en,"",pad)}</p>{('<div class="natural" style="margin-top:%dpx !important">%s</div>'%(mt,nat)) if nat else ''}</div>\n'
def arf(pt,nw,lab,d='f'): return f'<span class="ar" data-d="{d}"><span class="pt">{pt}</span> <span class="nw">{nw}<span class="lab">{lab}</span></span></span>'
def frm(*rows): return '<div class="frm">'+''.join(f'<div class="fr" style="font-size:{fs}px">{t}</div>' for t,fs in rows)+'</div>'

# ---- 중1B C 역할 ----
T1='C 역할'
p=frm((f'{CVv}2 ⇒ {CSs} + be{CVv} + {CCc} &nbsp;{red("⇒ S = C (같은 대상)")}',21),(f'{CCc} ⇒ {CNn} <span class="sg">(이름 / 직업 / 수 관련 표현)</span> &nbsp;or&nbsp; {CAa} <span class="sg">(감정 / 상태 / 상황)</span>',19),(red(f'be{CVv}는 뜻이 ✗'),20))
p+=DIV
p+=hd(f'{CCc} = {CNn}')
p+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("a student","C (n)")} &nbsp;{red("(Syd = a student)")}','Syd는 학생이다.',30)
p+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("a doctor","C (n)")} &nbsp;{red("(Syd = a doctor)")}','Syd는 의사이다.',30)
p+=DIV
p+=hd(f'{CCc} = {CAa}')
p+=exn(f'{tg(ms("Jane"),"S")} {tg(mv("is"),"be V")} {tg("smart","C (a)")}.','Jane은 똑똑하다.',30)
p+=exn(f'{tg(ms("Jane"),"S")} {tg(mv("is"),"be V")} {tg("ugly","C (a)")}.','Jane은 못생겼다.',30)
OUT['m1b_c1']=pg1(T1,p)+ARRJS

# ---- 중1B To+v - C 위치 ----
T2='To + v - C 위치'
p=frm((f'{CCc} 위치 ⇒ {CSs} + be{CVv} + to + {CVv} <span class="sg">({CNn})</span>',21),(f'{CSs} ⇒ 추상 / 관념 {CNn} &nbsp;<span class="sg">(설명이 필요한 {CNn})</span>',20),('vision, dream, plan, idea, opinion, hobby, habit, way, thing …',19),(red(f'S = to + {CVv} &nbsp;(C = {CNn})'),20))
p+=DIV
def cx(S,v,tov,rest,nat,sl='단수'):
    en=f'{tg(ms(S),"S")} {tg(mv(v),"be V")} {tg("<span class=wave>"+tov+"</span>","C (n)")} {rest}'
    return exn(en,nat,30,10)
p+=cx('My hobby','is','to play','the piano.','내 취미는 피아노를 치는 것이다.')
p+=cx('Her idea','is','to buy','a new phone.','그녀의 생각은 새 휴대폰을 사는 것이다.')
p+=cx("Syd's opinion",'was','to bake','some bread.','Syd의 의견은 빵을 조금 굽는 것이었다.')
p+=cx('His habit','is','to bite','fingernails.','그의 습관은 손톱을 물어뜯는 것이다.')
p+=cx("Jack's vision",'was','to travel','around the world.','Jack의 비전은 세계 일주를 하는 것이었다.')
OUT['m1b_c2']=pg1(T2,p)+ARRJS

# ---- 중2 It ... to+v 구문 (2장: 가주어 / 의미상의 S) ----
T3='It … to + v 구문'
p=frm((f'To + {CVv} <span class="sg">({CNn})</span> + be{CVv} + {CCc} <span class="sg">({CAa})</span>',21),(f'{CSs}<span class="sg">({CNn})</span> = To + {CVv}<span class="sg">({CNn})</span> &nbsp;{red("⇒ 뒤로 이동")}',20),(f'It + be{CVv} + {CCc} <span class="sg">({CAa})</span> + to + {CVv} <span class="sg">({CNn})</span>',21),(red(f'⇒ to + {CVv} 부분이 진짜 {CSs} ({CNn})'),19),(red(f'※ {CNn}(대상)이 존재하지 않음 ⇒ It'),19))
p+=DIV
def itx(a,b,na,nb=None):
    en1=f'{tg("<span class=wave>"+a[0]+"</span>","S (n)")} {tg(mv(a[1]),"be V")} {tg(a[2],"C (a)")}.'
    en2=f'{tg(ms("It"),"가S")} {tg(mv(b[0]),"be V")} {tg(b[1],"C (a)")} {tg("<span class=wave>"+b[2]+"</span>","진짜 S (n)")}'
    return exn(en1,na,30,8)+f'<div class="mg-arrow" style="margin:-4px 0 0 20px">⇒</div>'+exn(en2,'',44,0,'')
p+=itx(('To fix my house','is','easy'),('is','easy','to fix my house.'),'내 집을 고치는 것은 쉽다.')
p+=itx(('To study history','is','necessary'),('is','necessary','to study history.'),'역사를 공부하는 것은 필요하다.')
q=frm((f'It + be{CVv} + {CCc}<span class="sg">({CAa})</span> + {CPp}+{CNn} + to + {CVv} &nbsp;{red("⇒ 의미상의 S")}',20),(red(f'{CCc}<span class="sg">({CAa})</span>가 기준'),19))
q+=f'<div class="frm"><div class="fr" style="font-size:20px"><b>for + {CNn}</b> ⇒ difficult, easy, hard, interesting, possible, necessary, amazing, surprising, exciting, fun … {red("(상황)")}</div><div class="fr" style="font-size:20px"><b>of + {CNn}</b> ⇒ pretty, ugly, nice, kind, wise, rude, cruel, silly, foolish, smart, clever, genius, polite … {red("(사람 : 외모 / 성격 / 지능)")}</div></div>'
q+=DIV
q+=hd('for + n')
def fx(a,nat,w,c,tv,rest,ofw='for'):
    en=f'{tg(ms("It"),"가S")} {tg(mv(a),"be V")} {tg(w,"C (a)")} {RBX(tg(ofw+" "+c,"의미상 S"))} {tg("<span class=wave>"+tv+"</span>","진짜 S")} {rest}'
    if len(rest)>20: en='<span style="font-size:.86em">'+en+'</span>'
    return exn(en,nat,44,10)
q+=fx('is','그들이 그 문제를 푸는 것은 어렵다.','difficult','them','to solve','the problem.')
q+=fx('is','Syd가 대회에서 이기는 것은 가능하다.','possible','Syd','to win','the contest.')
q+=fx('was','Jane이 자전거를 타는 것은 신났다.','exciting','Jane','to ride','a bike.')
q+=fx('was','그녀의 학생들이 기타 치는 법을 배우는 것은 놀라웠다.','amazing','her students','to learn','how to play the guitar.')
r=hd('of + n')
r+=fx('is','Syd가 숙제를 확인해 주다니 친절하다.','nice','Syd','to check','the homework.','of')
r+=fx('is','그녀가 개를 차다니 무례하다.','rude','her','to kick','a dog.','of')
r+=fx('was','Alice가 100점을 받다니 똑똑했다.','smart','Alice','to get','100 scores.','of')
r+=fx('was','의사가 아이를 구하다니 현명했다.','wise','a doctor','to save','a kid.','of')
OUT['m2_it']=pg1(T3,p)+pg1('의미상의 S',q)+pg1('의미상의 S',r)+ARRJS

# ---- 중2 One of 명사 구문 ----
T4='One of 명사 구문'
p=frm((f'one + of + [ the + {CNn}s / 소유격 + {CNn}s / {CPp}.{CNn} <span class="sg">(us / them)</span> ] + {CVv}s <span class="sg">(단수)</span>',20),(f'one ⇒ 진짜 {CSs} <span class="sg">({CNn})</span> &nbsp;{red("⇒ 수일치 : one → v-s")}',20),(red(f'(P + {CNn}) = a 의미'.replace('a 의미','ad 의미')),19))
p+=DIV
def ox(w,rest,nat,ph):
    en=f'{arf(tg("<span class=wave>one</span>","S (n)"),tg(mv(w),"V"),"수일치")} {rest}'
    return exn(en,nat,72,16)
def ox1(first,w,rest,nat):
    en=f'{arf(tg(ms("One")+" "+RBX("<span style=color:#B03030>of</span> "+first[1]),"S (n)") if False else tg("<span class=wave>"+first+"</span>","S (n)"),tg(mv(w),"V"),"단수")} {rest}'
    return exn(en,nat,72,18)
p+=ox1('One of my friends','is','ugly.','내 친구들 중 한 명은 못생겼다.')
p+=ox1('One of them','was','not kind.','그들 중 한 명은 친절하지 않았다.')
OUT['m2_one']=pg1(T4,p)+ARRJS

# ---- 중1C n / v 수일치 ----
T5=f'{CNn} / {CVv} 수일치'
p=f'<div class="frm"><div class="fr" style="font-size:21px">★ {CNn}는 ( {CSs} / {COo} / {CCc} ) 에 사용</div></div>'
p+=vb(vr(f'{CNn}가 단수',f'⇒ a / an + {CNn} &nbsp;⇒ 1개 / 1명'),vr('',f'the + {CNn} &nbsp;⇒ 1개 / 1명 / 셀 수 없는 {CNn}'),vr('',f'{CNn} &nbsp;⇒ 셀 수 없는 {CNn}'))
p+=f'<div class="frm" style="margin-left:34px"><div class="fr" style="font-size:19px">a person &nbsp;/&nbsp; the person , the water &nbsp;/&nbsp; water</div></div>'
p+=vb(vr(f'{CNn}가 복수',f'⇒ 수량표현 <span class="sg">(2 이상)</span> + {CNn}s &nbsp;⇒ 2개 이상 / 2명 이상'),vr('',f'The + {CNn}s &nbsp;⇒ 2개 이상 / 2명 이상'))
p+=f'<div class="frm" style="margin-left:34px"><div class="fr" style="font-size:19px"><span class="ar" data-d="f"><span class="pt"><span class="wave">20</span></span> <span class="nw">apples<span class="lab">복수</span></span></span> &nbsp;/&nbsp; The apples <span class="sg">(수량은 모름)</span></div></div>'
p+='<div style="height:24px"></div>'
p+=DIV
p+=frm((f'{CNn} 단수 ⇒ {CSs}<span class="sg">({CNn})</span> + {CVv}s',21),(f'{CNn} 복수 ⇒ {CSs}<span class="sg">({CNn}s)</span> + {CVv}',21),(red(f'⇒ {CNn}와 {CVv}의 수일치는 반대 관계이다.'),20),(red(f'{CNn} → {CVv}s &nbsp;/&nbsp; {CNn}s → {CVv}'),20))
q=hd(f'{CNn} 단수')
def sv2(S,v,rest,lab,nat):
    en=f'{arf(tg(ms(S),"S"),tg(mv(v),"V"),lab)} {rest}'
    return exn(en,nat,64,16)
q+=sv2('A person','helps','<span class="sg"></span>her.','단수','한 사람이 그녀를 돕는다.')
q+=sv2('Syd','eats','pizza.','단수','Syd는 피자를 먹는다.')
q+=DIV
q+=hd(f'{CNn} 복수')
q+=sv2('Two kids','kick','a ball.','복수','두 아이가 공을 찬다.')
q+=sv2('The dogs','bite','her.','복수','그 개들이 그녀를 문다.')
OUT['m1c_sa']=pg1(T5,p)+pg1(T5,q)+ARRJS

# ---- 중1C 수량표현 ----
T6=f'수량표현 ({CAa})'
NSs=f'{CNn}s'; NXx=f'{CNn}<span style="color:#C0392B;font-weight:700">✗</span>'
p=vb(vr('many',f'+ {NSs} <span class="sg">(셀 수 있는 {CNn})</span>'),vr('much',f'+ {NXx} <span class="sg">(셀 수 없는 {CNn})</span>'),vr('a lot of',f'+ {NSs} / {NXx}'),vr('&nbsp;&nbsp;&nbsp;‖',''),vr('lots of',f'+ {NSs} / {NXx}'))
p+=frm((red(f'⇒ 많은 + {CNn}'),21))
p+=DIV
p+=vb(vr('a few',f'+ {NSs} <span class="sg">(셀 수 없는 ✗ → 셀 수 있는 {CNn})</span> {red("약간 있는 P")}'),vr('few',f'+ {NSs} {red("거의 없는 N")}'),vr('a little',f'+ {NXx} <span class="sg">(셀 수 없는 {CNn})</span> {red("약간 있는 P")}'),vr('little',f'+ {NXx} {red("거의 없는 N")}'))
p+=frm((red(f'⇒ 적은 + {CNn} (수나 양)'),21))
p+=frm((f'A little + {CNn} <span class="sg">(셀 수 있는 {CNn})</span> &nbsp;⇒ 작은 + {CNn}',20))
q=hd('많은')
q+=exn(f'{arf(tg("<span class=wave>Many people</span>","S (복수 n)"),tg(mv("like"),"V"),"복수")} to drink water. &nbsp;{red("likes (✗)")}','많은 사람들이 물 마시는 것을 좋아한다.',64,16)
q+=exn(f'{tg(ms("I"),"S")} don\'t {tg(mv("need"),"V")} {tg("<span class=wave>much money</span>","O (단수 n)")}.','나는 많은 돈이 필요하지 않다.',40,10)
q+=exn(f'{arf(tg("<span class=wave>A lot of children</span>","S (복수 n)"),tg(mv("play"),"V"),"복수")} games. &nbsp;{red("plays (✗)")}','많은 아이들이 게임을 한다.',64,16)
q+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("has"),"V")} {tg("<span class=wave>lots of bread</span>","O (단수 n)")}.','Syd는 많은 빵을 가지고 있다.',40,10)
r=hd('적은')
r+=exn(f'{arf(tg("<span class=wave>A few cats</span>","S (복수 n)"),tg(mv("eat"),"V"),"복수")} mice. &nbsp;{red("eats (✗)")}','몇 마리의 고양이가 쥐를 먹는다.',64,16)
r+=exn(f'{tg(ms("They"),"S")} {tg(mv("bought"),"V")} {tg("<span class=wave>few bags</span>","O (복수 n)")}.','그들은 가방을 거의 사지 않았다.',40,10)
r+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("drank"),"V")} {tg("<span class=wave>a little milk</span>","O (단수 n)")}.','Syd는 우유를 조금 마셨다.',40,10)
r+=exn(f'{arf(tg("<span class=wave>Little juice</span>","S (단수 n)"),tg(mv("is"),"be V"),"단수")} in the cup. &nbsp;{red("are (✗)")}','컵에 주스가 거의 없다.',64,16)
r+=exn(f'{tg(ms("She"),"S")} {tg(mv("likes"),"V")} {tg("<span class=wave>a little boy</span>","O (n)")}. &nbsp;{red("사용 가능 (작은 소년)")}','그녀는 작은 소년을 좋아한다.',40,10)
OUT['m1c_qty']=pg1(T6,p)+pg1(T6,q)+pg1(T6,r)+ARRJS

# ---- 중1C to+v의 기초 ----
T7=f'to + {CVv}의 기초'
p=frm((f'{CVv} ⇒ to + {CVv} &nbsp;<span class="sg">(동작)</span>',22),(f'{CVv}의 의미는 남아, 품사는 변한다. &nbsp;{red(f"( to + {CVv}는 {CVv}가 아니다 )")}',20))
p+=DIV
p+=frm((f'to + {CVv} ⇒ ( {CNn} / {CAa} / {CDd} ) 용법',22))
p+=DIV
p+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("eats"),"V")} {tg("pizza","O")}.','Syd는 피자를 먹는다.',30,8)
p+=f'<div class="mg-arrow" style="margin:-2px 0 0 20px">⇒</div>'
en=f'{tg("<span class=wave>To eat <span style=color:#B03030>(pizza)</span></span>","S (n)")} {tg(mv("is"),"V")} {tg("good","C (a)")}.'
p+=exn(en,'피자를 먹는 것은 좋다.',30,10,'')
OUT['m1c_tov']=pg1(T7,p)+ARRJS

# ---- 중1C 11/17: to+v (n) S 자리 ----
T9c=f'to + {CVv} ({CNn}) - S 자리'
p=frm((f'{CNn} ⇒ <span class="sg">( 이름 / 직업 / 수 관련 표현 )</span>',20),(f'{CNn} ⇒ {CSs} / {COo} / {CCc} / {CPp} + {CNn}',20))
p+=frm((f'to + {CVv} ⇒ {CSs} 위치 / {COo} 위치 / {CCc} 위치 / <span style="position:relative;display:inline-block">{CPp} + {CNn}<span style="position:absolute;left:-4px;right:-4px;top:50%;border-top:3px solid #222;transform:rotate(-6deg)"></span></span>',19))
p+=hd(f'{CSs} 위치')
p+=f'<div class="frm"><div class="fr" style="font-size:21px;padding-bottom:74px !important"><span class="ar" data-d="f"><span class="pt">{tg("<span class=wave>To + "+CVv+" + <span style=color:#C0392B>("+CNn+")</span></span>","S 자리")}</span> + <span class="nw">be{CVv}<span class="lab">단수</span></span></span> + {CCc} ({CAa}) &nbsp;{red("↳ ("+"n"+") 생략 가능")}</div>'
p+=f'<div class="fr" style="font-size:19px">{red(f"⇒ 행동은 셀 수 ✗ ⇒ 셀 수 없는 {CNn} ⇒ be{CVv}는 단수")}</div></div>'
def tsx(first,vb_,rest,nat):
    en=f'{arf(tg("<span class=wave>"+first+"</span>","S (n)"),tg(mv(vb_),"be V"),"단수")} {rest}'
    return exn(en,nat,64,16)
p+=tsx('To find <span style="color:#B03030">(a key)</span>','is','not easy.','열쇠를 찾는 것은 쉽지 않다.')
p+=tsx('To save <span style="color:#B03030">(some money)</span>','is','difficult.','돈을 모으는 것은 어렵다.')
q=''
q+=tsx('To make <span style="color:#B03030">(new friends)</span>','was','awesome.','새 친구를 사귀는 것은 멋졌다.')
q+=tsx('To study <span style="color:#B03030">(English)</span>','was','boring.','영어를 공부하는 것은 지루했다.')
q+=frm((red(f'to + {CVv}가 {CSs} 자리 ({CNn}) ⇒ {CVv}는 항상 단수'),20))
OUT['m1c_tovn']=pg1(T9c,p)+pg1(T9c,q)+ARRJS

# ---- 중1C 11/17: O / C의 사용 ----
T13c=f'{COo} / {CCc}의 사용'
p=frm((f'V3 : {CSs} + {CVv} + {COo} &nbsp;<span class="sg">({CNn} &nbsp;&nbsp; {CNn})</span>',22),(red(f'★ {CSs} ≠ {COo} &nbsp;(다른 대상)'),21))
p+=vb(vr(CSs,f': {CVv}의 행동을 하는 대상'),vr(COo,f': {CVv}의 행동을 받는 대상'))
p+='<div class="frm" style="text-align:center"><div class="fr" style="font-size:22px;letter-spacing:2px">'+f'{CSs} &nbsp;──{CVv}──▶&nbsp; {COo}'+'</div></div>'
p+=DIV
p+=frm((f'V2 : {CSs} + be{CVv} + {CCc} &nbsp;<span class="sg">({CNn} / {CAa})</span>',22),(red(f'★ {CSs} = {CCc} &nbsp;(같은 대상)'),21))
p+=vb(vr(CNn,': 이름 / 직업 / 수 관련 표현'),vr(CAa,': 감정 / 상태 / 상황'))
q=hd(f'{CCc} ({CNn})')
q+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("a teacher","C (n)")} &nbsp;{red("(Syd = a teacher)")}','Syd는 선생님이다.',30,10)
q+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("a boy","C (n)")} &nbsp;{red("(Syd = a boy)")}','Syd는 소년이다.',30,10)
q+=frm((red(f'{CCc} ({CNn})'),20))
q+=DIV
q+=hd(f'{CCc} ({CAa})')
q+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("unhappy","C (a)")} &nbsp;{red("(Syd = unhappy)")}','Syd는 불행하다.',30,10)
q+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("ugly","C (a)")} &nbsp;{red("(Syd = ugly)")}','Syd는 못생겼다.',30,10)
q+=frm((red(f'{CCc} ({CAa})'),20))
OUT['m1c_oc']=pg1(T13c,p)+pg1(T13c,q)+ARRJS

# ---- 중1C 11/17: to + v (n) - O 자리 ----
T14c=f'to + {CVv} ({CNn}) - O 자리'
p=frm((f'{COo} 위치 ⇒ {CSs} + {CVv} + to + {CVv} &nbsp;<span class="sg">{COo}({CNn})</span>',21),(red(f'{CSs} ≠ {COo} &nbsp;(다른 대상)'),19))
p+=vb(vr(f'{CVv}의 종류',f'want, need, plan, decide, agree, order, force, ask, hope, wish, promise …'),vr('&nbsp;',red(f'⇒ to + {CVv} 만 가능한 {CVv}')))
p+=vb(vr(f'{CVv}의 종류',f'like, love, hate, start, begin, continue'),vr('&nbsp;',red(f'⇒ to + {CVv} = {CVv}-ing &nbsp;(뜻이 같음)')))
p+=DIV
def ox4(S,v,tov,rest,nat):
    en=f'{tg(ms(S),"S")} {RBX(tg(mv(v),"V"))} {tg("<span class=wave>"+tov+"</span>","O (n)")} {rest}'
    return exn(en,nat,40,10)
p+=ox4('Syd','needs','to make','a robot.','Syd는 로봇을 만들 필요가 있다.')
p+=ox4('They','agreed','to run','so fast.','그들은 아주 빠르게 달리기로 동의했다.')
p+=ox4('The people','promised','to donate','some money.','사람들은 약간의 돈을 기부하기로 약속했다.')
en=f'{tg(ms("She"),"S")} {RBX(tg(mv("loved"),"V"))} <span class="chs">[ {tg("<span class=wave>to write</span>","O (n)")} <span class="slash">/</span> {tg("<span class=wave>writing</span>","O (n)")} ]</span> a letter.'
p+=exn(en,'그녀는 편지 쓰는 것을 아주 좋아했다. &nbsp;'+red(f'⇒ to + {CVv} / {CVv}-ing 둘 다 가능'),40,10)
OUT['m1c_tovo']=pg1(T14c,p)+ARRJS

# ---- 중1A 11/13: to+v (n) O자리 / C자리, C-보어 ----
T8=f'to + {CVv} ({CNn}) - O 자리'
p=frm((f'{COo} 자리 ⇒ {CSs} + <span style="color:#C0392B">★</span> {CVv} + to + {CVv} <span class="sg">({CNn})</span>',21),(red(f'{CVv} ≠ to + {CVv} &nbsp;<span class="sg">({COo} 자리)</span>'),19))
p+=vb(vr(f'to + {CVv} 만 받는 {CVv}',f'want, hope, wish, plan, expect, ask, decide, need, order, force, promise …'),vr(f'to + {CVv} / {CVv}-ing',f'<span class="sg">(둘 다)</span> love, like, hate, start, begin, continue'))
p+=DIV
def ox2(S,v,tov,rest,nat,note):
    en=f'{tg(ms(S),"S")} {tg(mv(v),"V")} {RBX(tg("<span class=wave>"+tov+"</span>","O (n)"))} {rest} &nbsp;{red(note)}'
    return exn(en,nat,40,10)
p+=ox2('Syd','hopes','to jump','high.','Syd는 높이 뛰기를 바란다.','⇒ jumping (✗)')
p+=ox2('They','planned','to meet','a pretty girl.','그들은 예쁜 소녀를 만날 계획이었다.','⇒ meeting (✗)')
def ox3b(S,v,a,b,rest,nat):
    en=f'{tg(ms(S),"S")} {tg(mv(v),"V")} <span class="chs">[ {RBX(tg("<span class=wave>"+a+"</span>","O (n)"))} <span class="slash">/</span> {RBX(tg("<span class=wave>"+b+"</span>","O (n)"))} ]</span> {rest}'
    return exn(en,nat,40,10)
p+=ox3b('I','love','to ride','riding','a bike.','나는 자전거 타는 것을 아주 좋아한다.')
p+=ox3b('She','starts','to study','studying','history.','그녀는 역사 공부를 시작한다.')
OUT['m1a_o']=pg1(T8,p)+ARRJS

T9=f'to + {CVv} ({CNn}) - C 자리'
p=frm((f'{CCc} 자리 ⇒ {CSs} + be{CVv} + to + {CVv}',21),(f'{CSs} <span class="sg">(추상 / 관념 {CNn})</span> &nbsp;=&nbsp; {CCc}<span class="sg">({CNn})</span>',20))
p+=frm((f'{CNn}의 종류 ⇒ vision, dream, idea, schedule, plan, opinion, news, habit, hobby, way, thing …',19),(red('⇒ 설명을 해 준다.'),20),(red(f'{CSs} = to + {CVv} &nbsp;⇒ {CSs}는 추상 / 관념 {CNn}'),19))
p+=DIV
def cx2(S,v,tov,rest,nat):
    en=f'{tg("<span class=wave>"+S+"</span>","S (추상 n)")} {tg(mv(v),"be V")} {tg("<span class=wave>"+tov+"</span>","C (n)")} {rest}'
    return exn(en,nat,40,10)
p+=cx2('My vision','is','to become','a lawyer.','나의 비전은 변호사가 되는 것이다.')
p+=cx2("Syd's plan",'is','to travel','to Japan.','Syd의 계획은 일본으로 여행을 가는 것이다.')
p+=cx2('Her hobby','was','to watch','a movie.','그녀의 취미는 영화를 보는 것이었다.')
p+=cx2("Jack's idea",'was','to clean','the truck first.','Jack의 생각은 트럭을 먼저 청소하는 것이었다.')
OUT['m1a_c']=pg1(T9,p)+ARRJS

T10=f'{CCc} - 보어'
p=frm((f'V2 : {CSs} + be{CVv} + {CCc} <span class="sg">({CNn} / {CAa})</span>',22))
p+=vb(vr(CNn,'⇒ 이름 / 직업 / 수 관련 표현'),vr(CAa,'⇒ 감정 / 상태 / 상황'))
p+=frm((f'{CSs} = {CCc} &nbsp;<span class="sg">(같은 대상)</span>',22))
p+=DIV
p+=hd(f'{CCc} ({CNn})')
p+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("a doctor","C (n)")} &nbsp;{red("(Syd = a doctor)")}','Syd는 의사이다.',30,10)
p+=exn(f'{tg(ms("I"),"S")} {tg(mv("am"),"be V")} {tg("a tutor","C (n)")} &nbsp;{red("(I = tutor)")}','나는 과외 선생님이다.',30,10)
p+=DIV
p+=hd(f'{CCc} ({CAa})')
p+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("happy","C (a)")} &nbsp;{red("(Syd = happy)")}','Syd는 행복하다.',30,10)
p+=exn(f'{tg(ms("She"),"S")} {tg(mv("is"),"be V")} {tg("sick","C (a)")} &nbsp;{red("(she = sick)")}','그녀는 아프다.',30,10)
OUT['m1a_cb']=pg1(T10,p)+ARRJS

# ---- 초6B 11/13: O의 사용 / to+v (n) O자리 ----
T11=f'{COo}의 사용'
p=frm((f'V3 : {CSs} + {CVv} + {COo} &nbsp;<span class="sg">({CNn} &nbsp;&nbsp; {CNn})</span>',22),(red(f'★ {CSs} ≠ {COo} &nbsp;(다른 대상)'),21))
p+=vb(vr(CSs,f': {CVv}의 행동을 하는 대상'),vr(COo,f': {CVv}의 행동을 받는 대상'))
p+='<div class="frm" style="text-align:center"><div class="fr" style="font-size:22px;letter-spacing:2px">'+f'{CSs} &nbsp;──{CVv}──▶&nbsp; {COo}'+'</div></div>'
p+=DIV
def o3(S,v,obj,nat,note):
    return exn(f'{tg(ms(S),"S")} {tg(mv(v),"V")} {tg(obj,"O")}. &nbsp;{red(note)}',nat,40,10)
p+=o3('I','hate','my friend','나는 내 친구를 싫어한다.','(I ≠ friend)')
p+=o3('Syd','throws','a ball','Syd는 공을 던진다.','(Syd ≠ ball)')
p+=o3('They','bought','a car','그들은 자동차를 샀다.','(They ≠ car)')
OUT['e6b_o']=pg1(T11,p)+ARRJS

T12=f'to + {CVv} ({CNn})'
p=frm((f'{COo} 자리 ⇒ {CSs} + <span style="color:#C0392B">★</span> {CVv} + to + {CVv} &nbsp;<span class="sg">{COo}({CNn})</span>',21),(red(f'{CSs} ≠ to + {CVv}'),19),(f'{CVv}의 종류 : want, need, plan, hope, decide, ask, promise, force, order, expect …',19),(red(f'★ {CVv}의 종류 암기'),19))
p+=DIV
def o4(S,v,tov,rest,nat):
    en=f'{tg(ms(S),"S")} {RBX(tg(mv(v),"V"))} {tg("<span class=wave>"+tov+"</span>","O (n)")} {rest}'
    return exn(en,nat,28,4)
p+=o4('Syd','wants','to help','her.','Syd는 그녀를 돕고 싶어 한다.')
p+=o4('They','expect','to fly','to the sky.','그들은 하늘로 날기를 기대한다.')
p+=o4('She','wishes','to sleep','for a long time.','그녀는 오랫동안 자기를 바란다.')
p+=o4('Jane','planned','to study','math.','Jane은 수학을 공부할 계획이었다.')
p+=o4('We','needed','to meet','her.','우리는 그녀를 만날 필요가 있었다.')
OUT['e6b_t']=pg1(T12,p)+ARRJS

# ============ 중1B 11/16: Con - 접속사 / that - Con ============
CCon=C("Con"); CSs=C("S"); CVv=C("v"); COo=C("O"); CNn=C("n")
def cl(inner,label,pb=34,lab_top=6):
    return (f'<span style="position:relative;display:inline-block;border-bottom:3px solid #B03030;padding-bottom:{pb}px;margin-right:6px">{inner}'
            f'<span style="position:absolute;left:50%;transform:translateX(-50%);top:calc(100% + {lab_top}px);white-space:nowrap;color:#B03030;font-weight:700;font-size:18px;font-family:\'Gaegu\',\'Noto Sans KR\',sans-serif">{label}</span></span>')
T1n=f'{CCon} - 접속사'
p=frm((f'{CCon}의 기능 ⇒ 문장을 붙여 준다 <span class="sg">({CSs} + {CVv} 추가)</span>',21))
p+='<div class="frm"><div class="fr" style="font-size:21px;padding-bottom:34px !important">★ '+cl(f'{CCon} + {CSs} + {CVv}','Con 문장',8,4)+f'<span style="color:#B03030;font-weight:700;font-size:26px">,</span>&nbsp; '+cl(f'{CSs} + {CVv}','main 문장 (형식)',8,4)+f' &nbsp;{red("← 콤마 있음")}</div></div>'
p+=frm((f'⇒ {CSs} + {CVv} + {CCon} + {CSs} + {CVv}',21),(f'{CCon}의 종류 ⇒ because, if, when, after, before …',21))
p+=DIV
def cx2(a,b,nat): return exn(f'{cl(a,"Con 문장")} {cl(b,"main 문장 (형식)")}',nat,58,8)
p+=cx2(f'{RBX(tg("Because","Con"))} {tg(ms("Syd"),"S")} {tg(mv("is"),"V")} ugly,',f'{tg(ms("I"),"S")} {tg(mv("hate"),"V")} {tg("him","O")}.','Syd가 못생겼기 때문에, 나는 그를 싫어한다.')
p+=cx2(f'{RBX(tg("If","Con"))} {tg(ms("she"),"S")} {tg(mv("is"),"V")} kind,',f'{tg(ms("I"),"S")} {tg(mv("will like"),"V")} {tg("her","O")}.','그녀가 친절하다면, 나는 그녀를 좋아하게 될 것이다.')
p+=cx2(f'{RBX(tg("After","Con"))} {tg(ms("a boy"),"S")} {tg(mv("finished"),"V")} his work,',f'{tg(ms("he"),"S")} {tg(mv("got"),"V")} tired.','한 소년이 일을 끝낸 후에, 그는 피곤해졌다.')
OUT['m1b_n1']=pg1(T1n,p)+ARRJS

T2n=f'that - {CCon}'
p=frm((f'V3 : {CSs} + {CVv} + ( that ) + {CSs} + {CVv} &nbsp;{red("← that 생략 가능 (뜻 ✗)")}',21),(f'<span class="sg">( that ) = {CCon}</span> &nbsp;⇒ &nbsp;{COo} <span class="sg">({CNn}절)</span> &nbsp;⇒ &nbsp;{CSs} + {CVv}',20))
p+=f'<div class="sub2">{CVv}의 종류 : 생각 / 의견 {CVv}</div>'
p+=kl(['think','believe','know','say','understand','realize','suggest','…'])
p+=DIV
def tx2(S,v,thatpart,nat):
    en=(f'{tg(ms(S),"S")} <span class="ar" data-d="f"><span class="pt">{RBX(tg(mv(v),"V"))}</span> '
        f'<span class="nw">{cl(tg("(that)","Con")+" "+thatpart,"<span style=\'font-family:Noto Sans KR\'>O (n절)</span>",68,6)}</span></span>')
    return exn(en,nat,100,6)
E1=tx2('Syd','thought',f'{tg(ms("she"),"S")} {tg(mv("was"),"V")} so kind.','Syd는 그녀가 매우 친절하다고 생각했다.')
E2=tx2('I','said',f'{tg(ms("a woman"),"S")} {tg(mv("loved"),"V")} him so much.','나는 한 여자가 그를 매우 사랑한다고 말했다.')
E3=tx2('Jack','knows',f'{tg(ms("Syd"),"S")} {tg(mv("teaches"),"V")} students well.','Jack은 Syd가 학생들을 잘 가르친다는 것을 안다.')
E4=tx2('They','realized',f'{tg(ms("all students"),"S")} {tg(mv("were"),"V")} lazy.','그들은 모든 학생들이 게으르다는 것을 깨달았다.')
OUT['m1b_n2']=pg1(T2n,p+E1+E2)+pg1(T2n,E3+E4)+ARRJS

# ============ 초6B 11/16: (C) 보어 / to+v (n) C 자리 ============
CCc=C("C"); CNn=C("n"); CAa=C("a"); CVv=C("v"); CSs=C("S")
T1s=f'({CCc})'
p=frm((f'V2 : {CSs} + be{CVv} + {CCc} <span class="sg">({CNn} / {CAa})</span>',22),(red(f'{CSs} = {CCc} &nbsp;(같은 대상)'),21))
p+=vb(vr(CNn,'⇒ 이름 / 직업 / 수 관련 표현'),vr(CAa,'⇒ 감정 / 상태 / 상황'))
p+=DIV
p+=hd(f'{CCc} ({CNn})')
p+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("a tutor","C (n)")}. &nbsp;{red("(Syd = tutor)")}','Syd는 과외 선생님이다.',30,10)
p+=exn(f'{tg(ms("I"),"S")} {tg(mv("am"),"be V")} {tg("Jane","C (n)")}. &nbsp;{red("(I = Jane)")}','나는 Jane이다.',30,10)
p+=DIV
p+=hd(f'{CCc} ({CAa})')
p+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")} {tg("bored","C (a)")}. &nbsp;{red("(Syd = bored)")}','Syd는 지루하다.',30,10)
p+=exn(f'{tg(ms("They"),"S")} {tg(mv("were"),"be V")} {tg("unhappy","C (a)")}. &nbsp;{red("(They = unhappy)")}','그들은 불행했다.',30,10)
OUT['e6b_c1']=pg1(T1s,p)+ARRJS

T2s=f'to + {CVv} ({CNn})'
p=frm((f'{CCc} 자리 ⇒ {CSs} + be{CVv} + to + {CVv}',21),(f'{CSs} <span class="sg">(추상 / 관념 {CNn})</span> &nbsp;=&nbsp; {CCc}<span class="sg">({CNn})</span>',20),(f'{CNn}의 종류 ⇒ vision, dream, hobby, habit, idea, opinion, news, way, thing, plan, schedule …',19),(red('⇒ 설명이 필요하다.'),20),(red(f'{CSs} = to + {CVv} &nbsp;⇒ {CSs}는 추상 / 관념 {CNn}'),19))
p+=DIV
def cx3(S,v,tov,rest,nat):
    en=f'{tg("<span class=wave>"+S+"</span>","S (추상 n)")} {tg(mv(v),"be V")} {tg("<span class=wave>"+tov+"</span>","C (n)")} {rest}'
    return exn(en,nat,40,10)
p+=cx3('My vision','is','to travel','to Japan.','나의 비전은 일본으로 여행을 가는 것이다.')
p+=cx3('Her hobby','is','to play','the piano.','그녀의 취미는 피아노를 치는 것이다.')
p+=cx3("Syd's idea",'was','to study','English very hard.','Syd의 생각은 영어를 매우 열심히 공부하는 것이었다.')
p+=cx3("Jack's way",'was','to climb','a big tree.','Jack의 방법은 큰 나무에 오르는 것이었다.')
OUT['e6b_c2']=pg1(T2s,p)+ARRJS

# ============ 초6A 11/17: R.P ⓞ / R.P ⓞ 예문 ============
CNn=C("n"); CVv=C("v"); CSs=C("S"); COo=C("O")
def stk(top,bot,fs=.62,col=None):
    c=f';color:{col}' if col else ''
    return f'<span style="display:inline-flex;flex-direction:column;align-items:center;vertical-align:top;line-height:1.15;margin:0 3px">{top}<span style="font-size:{fs}em;margin-top:3px{c}">{bot}</span></span>'
TRo=f'R.P {COo}'
p=f'<div class="frm"><div class="fr" style="font-size:23px">R.P {COo} &nbsp;⇒&nbsp; R.P 문장에 <span class="wave">{COo}가 없음</span>.</div></div>'
p+=DIV
def rowO(num,lab):
    return f'<div class="fr" style="font-size:23px;margin:6px 0 6px 8px"><b>{num}</b> &nbsp;{stk(CSs,"("+CNn+")")} + {CVv} + {stk(COo,"("+CNn+")")} &nbsp;{red("⇒ "+lab)}</div>'
p+='<div class="frm">'+rowO('①','main 문장')+f'<div class="fr" style="font-size:20px;margin:0 0 0 214px;line-height:1">||</div>'+rowO('②','R.P 문장')+f'<div class="fr" style="font-size:21px;margin-top:14px">{red("⇒ 같은 "+CNn+" 2개 ⇒ 선행 "+CNn)}</div></div>'
p+=DIV
p+=f'<div class="frm"><div class="fr" style="font-size:22px;margin-bottom:10px">R.P {COo}의 뒤쪽 ⇒</div>'
p+=f'<div class="fr" style="font-size:22px;margin:12px 0 118px 10px">'+arf(f'{CSs} + {CVv} + {COo}',f'<span class="bracket">[</span> {CSs} + {CVv} + <span class="sg">(</span>{COo}<span class="sg">)</span> <span class="bracket">]</span>','수식','b')+f'</div><div style="height:90px"></div>'
p+=f'<div class="fr" style="font-size:20px">{red("main 문장")} &nbsp;&nbsp; {red("R.P 문장")} {red("⇒ R.P 문장의 "+COo+"는 생략")}</div></div>'
OUT['e6a_c1']=pg1(TRo,p)+ARRJS

def exO(m_s,m_v,m_o,r_s,r_v,r_o,rp,nat):
    t=f'<div class="frm" style="margin-bottom:10px !important">'
    t+=f'<div class="fr" style="font-size:21px;margin:4px 0"><b>①</b> {ms(m_s)} {mv(m_v)} {RBX(m_o)}. {red("- main 문장")}</div>'
    t+=f'<div class="fr" style="font-size:21px;margin:10px 0 4px"><b>②</b> {ms(r_s[0].upper()+r_s[1:])} {mv(r_v)} {RBX(r_o)}. {red("- R.P 문장")}</div>'
    t+=f'<div class="fr" style="font-size:19px;margin-top:10px">{red("⇒ 같은 "+CNn+" ⇒ 선행 "+CNn+" \'"+m_o+"\'")}</div></div>'
    t+=exn(f'<span style="font-size:.84em">{m_s} {m_v} <span class="wave">{m_o}</span> <span style="color:#B03030;font-weight:700">∧</span> {r_s} {r_v} {stk("("+m_o+").",COo+" 생략",.8,"#B03030")}</span>','',22,0,'⇒')
    t+='<div style="height:34px"></div>'
    t+=exn(f'{m_s} {m_v} '+arf(tg("<span class=wave>"+m_o+"</span>",COo+"("+CNn+")"),f'<span class="bracket">[</span>{tg(rp,"R.P "+COo)} {r_s} {r_v}<span class="bracket">]</span>.','수식','b'),'',30,0,'⇒')
    t+=f'<div class="natural" style="margin:96px 0 0 22px !important">{nat}</div>'
    return t
T2s=f'R.P {COo} 예문'
pa=exO('They','bought','a new car','I','wanted to buy','a new car','which','그들은 내가 사고 싶었던 새 차를 샀다.')
pb=exO('Syd','needs','a table','my father','made','a table','which','Syd는 우리 아버지가 만드신 탁자가 필요하다.')
pc=exO('She','helped','an old guy','the people','bothered','an old guy','whom','그녀는 사람들이 괴롭혔던 한 노인을 도왔다.')
OUT['e6a_c2']=pg1(T2s,pa)+pg1(T2s,pb)+pg1(T2s,pc)+ARRJS

# ============ 중2 11/17 To+v / v-ing - O 자리 ============
CNn=C("n"); CVv=C("v"); CSs=C("S"); COo=C("O")
Tm=f'<span style="font-size:.8em">기말고사 · To+{CVv} / {CVv}-ing - {COo} 자리</span>'
def chx(ok,bad=None,both=None):
    if both: return f'<span class="chs">[ {both[0]} <span class="slash">/</span> {both[1]} ]</span>'
    return f'<span class="chs">[ <b>{ok}</b> <span class="slash">/</span> {xto(bad)}<span class="sg">(x)</span> ]</span>'
def ox2(s,v,phr,rest,nat):
    en=f'{tg(ms(s),"S")} {tg(mv(v),"V")} {tg(phr,"O")} {rest}'
    return exn(en,nat,34,2)
def grpbox(num,lab,words,exs,extra=''):
    t=f'<div class="frm" style="margin-bottom:2px"><div class="fr" style="font-size:22px"><b>{num}</b> &nbsp;{lab}</div></div>'+kl(words)+extra+'<div style="height:6px"></div>'+exs
    return t
g1_=grpbox('①',f'To+{CVv} &nbsp;⇒',['want','wish','hope','plan','decide','ask','promise','need','expect','agree','order','force','…'],
  ox2('Syd','planned',chx('to fly','flying'),'to the sky.','Syd는 하늘로 날아가기로 계획했다.')+
  ox2('I','promised',chx('to meet','meeting'),'her.','나는 그녀를 만나기로 약속했다.'))
g2_=grpbox('②',f'{CVv}-ing &nbsp;⇒',['put off','postpone','mind','enjoy','finish','avoid','give up','deny','keep','stop','suggest','quit','…'],
  ox2('She','gave up',chx('finding','to find'),'a key.','그녀는 열쇠를 찾는 것을 포기했다.')+
  ox2('They','kept',chx('driving','to drive'),'a taxi.','그들은 계속 택시를 운전했다.'))
g3_=grpbox('③',f'[ To+{CVv} / {CVv}-ing ] = &nbsp;⇒',['like','love','hate','start','continue','begin'],
  ox2('Syd','hated',chx(None,both=('eating','to eat')),'pizza.','Syd는 피자 먹는 것을 싫어했다.')+
  ox2('He','continued',chx(None,both=('studying','to study')),'history.','그는 역사를 계속 공부했다.'),
  red('⇒ 두 형태 모두 가능 (뜻 같음)').join(['<div class="dnote" style="margin:2px 0 2px 46px">','</div>']))
g4_=grpbox('④',f'[ To+{CVv} / {CVv}-ing ] ≠ &nbsp;⇒',['remember','try','forget','regret'],
  ox2('Jack','tried',chx(None,both=('to kill','killing')),'a woman.','to kill : Jack은 한 여자를 죽이려고 애썼다.<br>killing : Jack은 한 여자를 죽여 보았다.')+
  ox2('She','regretted',chx(None,both=('to write','writing')),'a letter.','to write : 그녀는 편지를 쓰게 되어 유감스러웠다.<br>writing : 그녀는 편지를 쓴 것을 후회했다.'),
  '<div class="dnote" style="margin:2px 0 2px 46px">⇒ <span class="wave">서로 변경 불가</span> (뜻이 달라짐)</div>')
OUT['m2_toing']=pg1(Tm,g1_+DIV+g2_)+pg1(Tm,g3_+DIV+g4_)+ARRJS

# ============ 중2 11/17 같은 대상의 (P.n) ============
CNn=C("n"); CVv=C("v"); CSs=C("S"); COo=C("O"); CAa=C("a"); CPp=C("P")
Tpn=f'<span style="font-size:.8em">기말고사 · 같은 대상의 ({CPp}.{CNn})</span>'
def pnex(en,nat): return exn(en,nat,34,2)
def pnbox(num,head,note,forms,exs):
    t=f'<div class="frm" style="margin-bottom:2px"><div class="fr" style="font-size:22px"><b>{num}</b> &nbsp;{head}</div><div class="fr" style="font-size:19px;margin:0 0 4px 34px">{red(note)}</div>'+forms+'</div>'
    t+='<div style="height:2px"></div>'+exs
    return t
def pnforms(rows,res):
    r=''.join(f'<div class="fr" style="font-size:21px;margin:2px 0 2px 34px">{a} &nbsp;&nbsp;{red("]")}</div>' for a in rows[:0])
    r=''.join(f'<div class="fr" style="font-size:21px;margin:2px 0 2px 34px">{a}</div>' for a in rows)
    return f'{r}<div class="fr" style="font-size:20px;margin:2px 0 0 34px">{red("⇒ "+res)}</div>'
pn1=pnbox('①',f'Another &nbsp;⇒ 단수 {CAa} / {CPp}.{CNn}','⇒ 같은 대상 3개 이상 (가운데 것)',
  pnforms([f'Another + {CNn} &nbsp;&nbsp;/&nbsp;&nbsp; Another one &nbsp;&nbsp;/&nbsp;&nbsp; Another'],f'단수 {CNn}'),
  pnex(f'{tg(ms("Syd"),"S")} {tg(mv("bought"),"V")} {tg("<span class=wave>another desk</span>","단수 n")}.','Syd는 또 다른 책상 하나를 샀다.')+
  pnex(f'{tg("<span class=wave>Another</span>","단수 n")} {tg(mv("hates"),"V")} me.','또 다른 한 명은 나를 싫어한다.'))
pn2=pnbox('②',f'other &nbsp;⇒ 복수 {CAa}','⇒ 같은 대상은 2개 이상 (가운데 것들)',
  pnforms([f'other + {CNn}s &nbsp;&nbsp;/&nbsp;&nbsp; other ones &nbsp;&nbsp;/&nbsp;&nbsp; others'],f'복수 {CNn}s'),
  pnex(f'{tg("<span class=wave>Other people</span>","복수 n")} {tg(mv("don\'t like"),"V")} here.','다른 사람들은 여기를 좋아하지 않는다.')+
  pnex(f'{tg(ms("They"),"S")} {tg(mv("don\'t have"),"V")} {tg("<span class=wave>any other questions</span>","복수 n")}.','그들은 다른 질문이 하나도 없다.'))
pn3=pnbox('③',f'The other(s) &nbsp;⇒ 단수 / 복수 {CAa} / {CPp}.{CNn}','⇒ 마지막 것(들)',
  pnforms([f'The other + {CNn} / {CNn}s','The other + one / ones','The other &nbsp;/&nbsp; The others'],f'단수 {CNn} / 복수 {CNn}s'),
  pnex(f'{tg(ms("Syd"),"S")} {tg(mv("wants"),"V")} {tg("<span class=wave>the other pizza</span>","단수 n")}.','Syd는 나머지 피자를 원한다.')+
  pnex(f'{tg(ms("She"),"S")} {tg(mv("sold"),"V")} {tg("<span class=wave>the other ones</span>","복수 n")}.','그녀는 나머지 것들을 팔았다.'))
OUT['m2_other']=pg1(Tpn,pn1+DIV+pn2)+pg1(Tpn,pn3)+ARRJS

# ============ 초5B 11/17 의문사 (서론) ============
CNn=C("n"); CSs=C("S"); COo=C("O"); CVv=C("v"); CCc=C("C"); CAd=C("ad"); CAa=C("a")
Tq='의문사'
def qrow(lab,form,exs): return f'<div class="frm" style="margin-bottom:2px"><div class="fr" style="font-size:22px"><b>{lab}</b> ⇒ {form}</div></div>'+exs
q1=f'<div class="frm" style="margin-bottom:4px"><div class="fr" style="font-size:18px;white-space:nowrap">의문형 문장 ⇒ {CSs} 와 {CVv} 의 위치를 바꾸고 <b>?</b> 를 추가하는 문장.</div></div>'
q1+=hd('의문형 문장의 종류')
q1+=qrow('be '+CVv,f'<span class="rbox">Be {CVv}</span> + {CSs} + {CCc} <span class="sg">({CNn} / {CAa})</span> + ?',
  exn(f'{tg(mv("Are"),"be V")} {tg(ms("they"),"S")} hungry?','그들은 배고프니?',34,2))
q1+=qrow('일반 '+CVv,f'<span class="rbox">Do / Does / Did</span> + {CSs} + {CVv} + {COo} + ?',
  exn(f'Did {tg(ms("Syd"),"S")} {tg(mv("hate"),"V")} her?','Syd는 그녀를 미워했니?',34,2))
q1+=qrow('m.v','<span class="rbox">m.v</span> + '+f'{CSs} + {CVv} + {COo} + ?',
  exn(f'{tg(mv("Can"),"m.v")} {tg(ms("you"),"S")} {tg(mv("read"),"V")} a letter?','너는 편지를 읽을 수 있니?',34,2))
q2=hd('의문사의 종류')+vb(vr('Who',f'⇒ 사람 ({CSs})'),vr('Whom',f'⇒ 사람 ({CSs} / {COo})'),vr('Which',f'⇒ 사람 외 ({CSs} / {COo})'),vr('What',f'⇒ 사람 외 ({CSs} / {COo})'))
q2+=f'<div class="dnote" style="margin:4px 0 10px 38px">{red("⇒")} {CNn} {red("위치에 사용")}</div>'
q2+=vb(vr('When',f'⇒ 시간 ({CAd})'),vr('Where',f'⇒ 장소 ({CAd})'),vr('Why',f'⇒ 이유 ({CAd})'),vr('How',f'⇒ 상태 / 방법 ({CAd})'))
q2+=f'<div class="dnote" style="margin:4px 0 0 38px">{red("⇒")} {CAd} {red("위치에 사용")}</div>'
OUT['e5b_q']=pg1(Tq,q1)+pg1(Tq,q2)+ARRJS

# ============ 초5A 11/18: 등위 (Con) ============
CCon=C("Con"); CSs=C("S"); CVv=C("v"); COo=C("O")
Tdc=f'등위 {CCon}'
def dcl(inner,label,pb=34):
    return (f'<span style="position:relative;display:inline-block;border-bottom:3px solid #B03030;padding-bottom:{pb}px;margin-right:6px">{inner}'
            f'<span style="position:absolute;left:50%;transform:translateX(-50%);top:calc(100% + 4px);white-space:nowrap;color:#B03030;font-weight:700;font-size:18px;font-family:\'Gaegu\',\'Noto Sans KR\',sans-serif">{label}</span></span>')
def omit(t): return f'<span style="color:#B03030;font-weight:700;border:2px solid #B03030;border-radius:14px;padding:0 6px;margin:0 2px">{t}</span>'
def con(w): return RBX(tg(w,"Con"))
dp=frm((f'{CCon} ⇒ {CSs} + {CVv} 을 추가해 주는 단어',22))
dp+='<div class="frm"><div class="fr" style="font-size:21px;padding-bottom:40px !important">★ '+dcl(f'{CSs} + {CVv}','main 문장 (형식)',8)+f' + '+dcl(f'{CCon} + {CSs} + {CVv}','Con 문장',8)+'</div></div>'
dp+=DIV
dp+=hd(f'등위 {CCon} 의 종류')
dp+=vb(vr('and',f'⇒ 더하다 ( + )'),vr('or',f'⇒ 둘 중 하나 ( / )'),vr('but',f'⇒ 반전 ( ↔ )'))
dp+=DIV
dp+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("needs"),"V")} an apple {con("and")} {tg(mv("fixes"),"V")} a car.','Syd는 사과 하나가 필요하고 차를 고친다.',44,8)
dp+=exn(f'{tg(ms("They"),"S")} {tg(mv("will drink"),"V")} water {con("or")} tea.','그들은 물이나 차를 마실 것이다.',44,8)
dp+=exn(f'{tg(ms("Jane"),"S")} {tg(mv("has"),"V")} much money{red(",")} {con("but")} {tg(ms("she"),"S")} {tg(mv("has"),"V")} no friend.','Jane은 돈이 많지만, 친구가 없다.',44,8)

def f1(S,v1,o1,rest,S2,nat,nat2,v2=None,full=None):
    pass
dq=hd(f'등위 {CCon} 의 특징 ①')+f'<div class="dnote" style="margin:0 0 4px 38px">앞에서부터 같은 대상 생략</div>'
dq+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("found"),"V")} a key {con("and")} {omit("he")} {omit("found")} a pen.','Syd는 열쇠를 찾았고 (그는) (찾았다) 펜을.',46,8)
dq+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("found"),"V")} a key {con("and")} a pen.','Syd는 열쇠와 펜을 찾았다.',30,8,'⇒')
dq+=exn(f'{tg(ms("The man"),"S")} {tg(mv("cooked"),"V")} the pasta {con("and")} {omit("he")} {omit("cooked")} {tg("pizza","O")}.','그 남자는 파스타를 요리했고 (그는) (요리했다) 피자를.',46,8)
dq+=exn(f'{tg(ms("The man"),"S")} {tg(mv("cooked"),"V")} the pasta {con("and")} pizza.','그 남자는 파스타와 피자를 요리했다.',30,8,'⇒')
dq+=exn(f'{tg(ms("A doctor"),"S")} {tg(mv("cured"),"V")} a cat {con("and")} {omit("she")} {tg(mv("raised"),"V")} a dog.','의사는 고양이를 치료했고 (그녀는) 개를 키웠다.',46,8)
dq+=exn(f'{tg(ms("A doctor"),"S")} {tg(mv("cured"),"V")} a cat {con("and")} {tg(mv("raised"),"V")} a dog.','의사는 고양이를 치료하고 개를 키웠다.',46,8,'⇒')
OUT['e5a_dcon']=pg1(Tdc,dp)+pg1(Tdc,dq)
dr=hd(f'등위 {CCon} 의 특징 ②')+f'<div class="dnote" style="margin:0 0 4px 38px">양쪽 문장의 시제는 일치</div>'
dr+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("earned"),"과거")} some money {con("or")} {omit("he")} {tg(mv("plays"),"현재")} soccer.',f'Syd는 돈을 벌었거나 축구를 한다. &nbsp;{red("(과거 ≠ 현재)  plays ⇒ played (o)")}',46,8)
dr+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("earned"),"과거")} some money {con("or")} {tg(mv("played"),"과거")} soccer.',f'Syd는 돈을 벌었거나 축구를 했다. &nbsp;{red("(과거 = 과거)")}',46,8,'⇒')
dr+=DIV
dr+=exn(f'{tg(ms("I"),"S")} {tg(mv("bought"),"과거")} a table {con("or")} {tg(mv("sold"),"과거")} a computer.',f'나는 탁자를 샀거나 컴퓨터를 팔았다. &nbsp;{red("(과거 = 과거)")}',46,8)
dr+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("made"),"과거")} a robot {con("or")} {tg(mv("took"),"과거")} a rest.',f'Syd는 로봇을 만들었거나 휴식을 취했다. &nbsp;{red("(과거 = 과거)")}',46,8)
dt=hd(f'등위 {CCon} 의 특징 ③')+f'<div class="dnote" style="margin:0 0 4px 38px">등위 {CCon} 뒤에 {CSs} + {CVv} 가 나오면 콤마를 사용한다</div>'
def cm(S,v,mid,c,S2,v2,rest,nat):
    return exn(f'<span style="font-size:22px">{tg(ms(S),"S")} {tg(mv(v),"V")} {mid}{red("<span style=\'font-size:1.3em\'>,</span>")} {con(c)} {tg(ms(S2),"S")} {tg(mv(v2),"V")} {rest}</span>',nat,46,8)
dt+=cm('They','liked','an animal','but','their father','didn’t buy','a dog.','그들은 동물을 좋아했지만, 그들의 아버지는 개를 사지 않았다.')
dt+=cm('My mom','washed','a car','and','her son','drove','it.','엄마는 차를 닦았고, 그녀의 아들은 그것을 운전했다.')
dt+=cm('We','drew','a man','but','he','didn’t like','our painting.','우리는 한 남자를 그렸지만, 그는 우리 그림을 좋아하지 않았다.')
OUT['e5a_dcon']+=pg1(Tdc,dr)+pg1(Tdc,dt)+ARRJS

# ============ 중1A 11/18: 기말고사 · 7과 본문 - 등위 (Con) 규칙 ============
CCon=C("Con"); CSs=C("S"); CVv=C("v"); COo=C("O"); CMv=C("m.v")
Tdr=f'등위 {CCon} 규칙'
def con(w): return RBX(tg(w,"Con"))
def omit(t): return f'<span style="color:#B03030;font-weight:700;border:2px solid #B03030;border-radius:14px;padding:0 6px;margin:0 2px">{t}</span>'
ra=hd(f'등위 {CCon} 종류')
ra+=f'<div class="frm"><div class="fr" style="font-size:24px">And, or, <span style="border-bottom:3px solid #B03030">but</span>, <span style="border-bottom:3px solid #B03030">yet</span>, so. &nbsp;{red("( but = yet )")}</div></div>'
ra+=DIV
ra+=hd(f'① 앞에서부터 같은 단어 생략')
ra+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("bought"),"V")} {tg("a car","O")} {con("and")} {omit("he")} {omit("bought")} {tg("a truck","O")}.','Syd는 차를 샀고 (그는) (샀다) 트럭을.',46,8)
ra+=hd(f'② 양쪽 문장의 시제는 동일')+f'<div class="dnote" style="margin:0 0 4px 38px">{red("(단, "+CSs+" + "+CVv+" 가 다 있는 경우는 다를 수 있다)")}</div>'
ra+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("made"),"과거")} a box {con("and")} {tg(mv("took"),"과거")} a rest.',f'Syd는 상자를 만들고 휴식을 취했다. &nbsp;{red("(과거 = 과거)")}',46,8)
ra+=hd(f'③ {CCon} 의 뒤에 {CSs} + {CVv} 다 나오면 콤마 사용')
ra+=f'<div class="frm"><div class="fr" style="font-size:22px">{CSs} + {CVv} {red("<span style=\'font-size:1.4em\'>,</span>")} {CCon} + <span style="border-bottom:3px solid #B03030;padding-bottom:2px">{CSs} + {CVv}</span> &nbsp;<span style="font-size:19px">{red("⇒ 다 있으면 콤마 사용")}</span></div></div>'
ra+=exn(f'{tg(ms("Syd"),"S")} {tg(mv("found"),"V")} a wallet{red("<span style=\'font-size:1.3em\'>,</span>")} {con("but")} {tg(ms("he"),"S")} {tg(mv("didn’t use"),"V")} the money.','Syd는 지갑을 찾았지만, 그는 그 돈을 쓰지 않았다.',46,8)
def rf(html,note,pb=70):
    return f'<div class="frm"><div class="fr" style="font-size:22px;padding-bottom:{pb}px !important">{html}</div><div class="fr" style="font-size:20px;margin:-6px 0 10px 0">{note}</div></div>'
rb=hd(f'등위 {CCon} 의 문장 규칙')
rb+=rf(f'<span class="ar" data-d="b"><span class="pt">{CSs}</span> + {CVv} + {CCon} + <span class="nw">{CVv}<span class="lab">수일치 · 시제</span></span></span>',
       f'⇒ ① {CSs} 수일치 &nbsp; ② {CVv} 시제 일치')
rb+=rf(f'{CSs} + <span class="ar" data-d="b"><span class="pt">{CMv}</span> + {CVv} + {CCon} + <span class="nw">{CVv}<span class="lab">원형</span></span></span>',
       f'⇒ {CVv} 는 {CMv} 를 받아서 {red("원형")} 사용')
rb+=rf(f'{CSs} + {CVv} + <span class="ar" data-d="b"><span class="pt"><span style="border-bottom:3px solid #B03030">{CVv}-ing</span></span> + {CCon} + <span class="nw"><span style="border-bottom:3px solid #B03030">{CVv}-ing</span><span class="lab">같은 형태 (=)</span></span></span>',
       f'⇒ 둘 다 {red(CVv+"-ing")}')
rb+=rf(f'{CSs} + {CVv} + <span class="ar" data-d="b"><span class="pt">to + {CVv}</span> + {CCon} + <span class="nw">(to) + {CVv}<span class="lab">원형</span></span></span>',
       f'⇒ 뒤의 {CVv} 는 {red("원형")}')
OUT['m1a_dconr']=pg1(Tdr,ra)+pg1(Tdr,rb)+ARRJS

# ============ 중1A 11/18 (2): 기말고사 · 7과 본문 - To + v (ad) ============
CSs=C("S"); CVv=C("v"); CAd=C("ad"); CAa=C("a"); CCc=C("C")
Ttad=f'To + {CVv} ({CAd})'
def wv2(t): return f'<span class="wave">{t}</span>'
def adx(pre,adj,tov,post,nat):
    en=f'<span class="ar" data-d="b">{pre} <span class="pt">{tg(adj,"a")}</span> <span class="nw">{tg(wv2(tov),"ad")}</span> {post}</span>'
    return exn(en,nat,64,0)
ta=frm((f'{CAd} ⇒ ( {CVv} / {CAa} / {CAd} / 문장 전체 ) 를 수식한다.',22))
ta+=hd(f'① {CAa} 를 수식하는 경우')
ta+=f'<div class="frm"><div class="fr" style="font-size:22px;padding-bottom:56px !important">{red("*")} {CSs} + {CVv} + <span class="ar" data-d="b"><span class="pt">{CCc} ({CAa})</span> + <span class="nw">{tg(wv2("to + "+CVv),"ad")}<span class="lab">수식</span></span></span></div><div class="fr" style="font-size:20px;margin-top:-4px">{red("⇒ to + "+CVv+" ("+CAd+") : "+CAa+" 수식")}</div></div>'
ta+=adx(f'{tg(ms("I"),"S")} {tg(mv("am"),"be V")}','happy','to study','math.','나는 수학을 공부해서 행복하다.')
ta+=adx(f'{tg(ms("Syd"),"S")} {tg(mv("is"),"be V")}','pleased','to meet','you.','Syd는 너를 만나서 기쁘다.')
ta+=adx(f'{tg(ms("They"),"S")} {tg(mv("are"),"be V")}','excited','to play','games.','그들은 게임을 하게 되어 신이 난다.')
ta+=adx(f'{tg(ms("She"),"S")} {tg(mv("is"),"be V")}','glad','to travel','to Japan.','그녀는 일본으로 여행을 가게 되어 기쁘다.')
tb=hd(f'② 목적 : ~하기 위해서 ⇒ 문장 전체 수식')
def mv_(lead):
    return (f'<div class="frm"><div class="fr" style="font-size:22px;padding-bottom:70px !important"><span class="ar" data-d="f"><span class="pt">{wv2(lead)}</span>'
            f'{red("<span style=\'font-size:1.3em\'>,</span>")} {CSs} + {CVv} &nbsp; <span class="nw">&nbsp;&nbsp;&nbsp;<span class="lab">이동 가능 (콤마 X)</span></span></span></div></div>')
tb+=mv_(f'To + {CVv}')+mv_(f'In order to + {CVv}')
cm1=red("<span style='font-size:1.3em'>,</span>")
tb+=exn(f'{tg(wv2("To buy a house"),"ad")}{cm1} {tg(ms("Syd"),"S")} {tg(mv("works"),"V")} so hard.','집을 사기 위해서, Syd는 아주 열심히 일한다.',46,8)
tb+=exn(f'{tg(ms("My mom"),"S")} {tg(mv("studied"),"V")} history {tg(wv2("to take a test"),"ad")}.','엄마는 시험을 보기 위해서 역사를 공부했다.',46,8)
tb+=exn(f'<span style="font-size:21px">{tg(wv2("In order to draw a picture well"),"ad")}{cm1} {tg(ms("Syd"),"S")} {tg(mv("practiced"),"V")} drawing a lot.</span>','그림을 잘 그리기 위해서, Syd는 그리기를 많이 연습했다.',46,8)
tb+=exn(f'{tg(ms("I"),"S")} {tg(mv("enter"),"V")} school {tg(wv2("in order to learn Korean"),"ad")}.','나는 한국어를 배우기 위해서 학교에 들어간다.',46,8)
OUT['m1a_tvad']=pg1(Ttad,ta)+pg1(Ttad,tb)+ARRJS
