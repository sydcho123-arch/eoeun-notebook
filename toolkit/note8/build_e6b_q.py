exec(open('/home/claude/work/note8/gen2.py').read())
CCc=C("C"); CNn=C("n"); CSs=C("S"); COo=C("O"); CVv=C("v")
def S(w): return tg(ms(w),"S")
def V(w): return tg(mv(w),"V")
def BE(w): return tg(mv(w),"be V")
def DO(w): return RBX(tg(w,"do V"))
Z=lambda x,z=.86:f'<div style="zoom:{z}">'+x+'</div>'
ex=lambda en,nat: exn(en,nat,46,8)
sg=lambda t:f'<span class="sg">{t}</span>'
def wh(label,mean): return frm((f'<b>{label}</b> ⇒ {RBX(mean)}',24))
# ===== 필기 1 =====
T1=f'의문사 + to + {CVv}'
p=hd('의문사의 종류')
p+=frm((f'be{CVv} 의문문 ⇒ 의문사 + be{CVv} + {CSs} ?',21),(f'일반{CVv} 의문문 ⇒ 의문사 + do / does / did + {CSs} + {CVv} ?',21))
p+=DIV
p+=wh('When','시간')
p+=Z(ex(f'When {BE("is")} {S("your party")}?','네 파티는 언제니?'))
p+=Z(ex(f'When {DO("does")} {S("Syd")} {V("study")} math?','Syd는 언제 수학을 공부하니?'))
p+=wh('Where','장소')
p+=Z(ex(f'Where {BE("is")} {S("his room")}?','그의 방은 어디니?'))
p+=Z(ex(f'Where {DO("did")} {S("Syd")} {V("live")}?','Syd는 어디에 살았니?'))
q=wh('What','대상')
q+=Z(ex(f'What {BE("is")} {S("his bag")}?','그의 가방은 무엇이니?'))
q+=Z(ex(f'What {DO("do")} {S("you")} {V("like")}?','너는 무엇을 좋아하니?'))
q+=wh('How','상태 / 방법')
q+=Z(ex(f'How {BE("was")} {S("the test")}?','시험은 어땠니?'))
q+=Z(ex(f'How {DO("do")} {S("we")} {V("fix")} a car?','우리는 차를 어떻게 고치니?'))
q+=DIV+frm((red(f'⇒ be{CVv} : 상태'),21),(red(f'⇒ 일반{CVv} 앞의 do / does / did : 의문문을 만드는 do'),21))
OUT['e6b_q1']=pg1(T1,p)+pg1(T1,q)+ARRJS
open('/home/claude/work/note8/e6b_q1.html','w').write(head+'<body>'+OUT['e6b_q1']+js)
# ===== 필기 2 =====
T2=f'<span style="font-size:.72em">의문사 + to + {CVv} ⇒ {CNn} 용법</span>'
wv=lambda t,l:tg(f'<span class="wave">{t}</span>',l)
a=frm((f'의문사 + to + {CVv} &nbsp;⇒&nbsp; {CNn} 용법 &nbsp;{sg("( "+CSs+" 자리 / "+COo+" 자리 / "+CCc+" 자리 ) 사용")}',19))
a+=DIV
a+=hd(f'&lt; When to + {CVv} &gt;')
a+=frm((f'{CSs} 자리 ⇒ <span class="wave">When to + {CVv}</span> + be{CVv} + {CCc} {sg("("+CNn+")")} &nbsp;{red("- 시간")}',21))
a+=Z(ex(f'{wv("When to meet her","S (n)")} {BE("is")} {tg("today","C")}.','언제 그녀를 만날지는 오늘이다.'))
a+=Z(ex(f'{wv("When to move my house","S (n)")} {BE("is")} {tg("Sunday","C (n)")}.','언제 이사할지는 일요일이다.'))
a+=Z(ex(f'{wv("When to live in Daejeon","S (n)")} {BE("was")} {tg("1990","C (n)")}.','언제 대전에 살지는 1990년이었다.'))
a+=Z(ex(f'{wv("When to raise a cat","S (n)")} {BE("was")} {tg("last year","C")}.','언제 고양이를 키울지는 작년이었다.'))
vr2=lambda k,t:f'<div class="vr"><b>{k}</b> {t}</div>'
b=frm((f'{COo} 자리 ⇒ {CSs} + {CVv} + <span class="wave">When to + {CVv}</span> &nbsp;{red("- 언제")}',21))
b+=f'<div class="dnote" style="margin:2px 0 2px 38px">{CVv} 의 종류 {sg("(정보에 관한 "+CVv+")")}</div>'
b+=vb(vr2('don’t know','/ want to know · want to see'),vr2('ask','/ wonder'),vr2('doubt','(의심하다)'),vr2('명령은','tell'))
b+=DIV
b+=Z(ex(f'{S("I")} {V("don’t know")} {wv("when to take a test","O (n)")}.','나는 언제 시험을 볼지 모른다.'))
b+=Z(ex(f'{S("She")} {V("wants to see")} {wv("when to buy a new house","O (n)")}.','그녀는 언제 새 집을 살지 알고 싶어 한다.'))
b+=Z(ex(f'{S("Syd")} {V("asked")} {tg("her","O1")} {wv("when to throw a party","O2 (n)")}.','Syd는 그녀에게 언제 파티를 열지 물었다.'))
b+=Z(ex(f'{S("The man")} {V("doubted")} {wv("when to drive a car","O (n)")}.','그 남자는 언제 차를 운전할지 의심했다.'))
OUT['e6b_q2']=pg1(T2,a)+pg1(T2,b)+ARRJS
open('/home/claude/work/note8/e6b_q2.html','w').write(head+'<body>'+OUT['e6b_q2']+js)
