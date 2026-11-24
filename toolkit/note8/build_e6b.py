exec(open('/home/claude/work/note8/gen2.py').read())
CCc=C("C"); CNn=C("n"); CAa=C("a"); CVv=C("v"); CSs=C("S"); CPp=C("P"); CAd=C("ad")
T1=f'to + {CVv} ({CNn}) - It … to 구문'
p=frm((f'{CSs} 위치 ⇒ To + {CVv} + be{CVv} + {CCc} <span class="sg">({CAa})</span>',21),(red(f'to + {CVv} ({CNn}) &nbsp;⇒ 뒤로 이동'),20),(f'⇒ It + be{CVv} + {CCc} <span class="sg">({CAa})</span> + to + {CVv} <span class="sg">({CNn})</span>',21),(red('( 뜻 X )'),19))
p+=DIV
def itx(a,b,na):
    en1=f'{tg("<span class=wave>"+a[0]+"</span>","S (n)")} {tg(mv(a[1]),"be V")} {tg(a[2],"C (a)")}.'
    en2=f'{tg(ms("It"),"가S")} {tg(mv(b[0]),"be V")} {tg(b[1],"C (a)")} {tg("<span class=wave>"+b[2]+"</span>","진짜 S (n)")}'
    return exn(en1,na,30,8)+f'<div class="mg-arrow" style="margin:-4px 0 0 20px">⇒</div>'+exn(en2,'',44,0,'')
p+=itx(('To play games','is','fun'),('is','fun','to play games.'),'게임을 하는 것은 재미있다.')
p+=itx(('To cook pasta','is','difficult'),('is','difficult','to cook pasta.'),'파스타를 요리하는 것은 어렵다.')
p+=itx(('To make my table','was','happy'),('was','happy','to make my table.'),'내 식탁을 만드는 것은 행복했다.')
p+=itx(('To enter college','was not','easy'),('was not','easy','to enter college.'),'대학에 들어가는 것은 쉽지 않았다.')
q=frm((f'{CPp} + {CNn} ⇒ {CAd} 위치 <span class="sg">(생략 가능)</span> ⇒ {red("형식 X")}',21),(f'* It + be{CVv} + {CCc} <span class="sg">({CAa})</span> + {CPp} + {CNn} + to + {CVv} <span class="sg">({CNn})</span> &nbsp;{red("⇒ 의미상의 S")}',20),(red(f'{CCc} <span class="sg">({CAa})</span>가 기준 ⇒ for + {CNn} / of + {CNn}'),19))
q+=f'<div class="frm"><div class="fr" style="font-size:20px"><b>for + {CNn}</b> ⇒ easy, hard, difficult, important, surprising, necessary, possible, amazing, interesting … {red("(상황)")}</div><div class="fr" style="font-size:20px"><b>of + {CNn}</b> ⇒ kind, nice, rude, cruel, moral, polite, genius, smart, stupid, foolish, careful, careless … {red("(사람 : 성격 / 외모 / 지능)")}</div></div>'
q+=DIV
q+=hd('&lt; for 예문 &gt;')
def fx(a,nat,w,c,tv,rest,ofw='for'):
    en=f'{tg(ms("It"),"가S")} {tg(mv(a),"be V")} {tg(w,"C (a)")} {RBX(tg(ofw+" "+c,"의미상 S"))} {tg("<span class=wave>"+tv+"</span>","진짜 S")} {rest}'
    if len(rest)>20: en='<span style="font-size:.86em">'+en+'</span>'
    return exn(en,nat,44,10)
q+=fx('is','Syd가 그 퀴즈를 푸는 것은 어렵다.','hard','Syd','to solve','the quiz.')
q+=fx('is','그들이 많은 돈을 저축하는 것은 중요하다.','important','them','to save','a lot of money.')
q+=fx('was','Jack이 마을의 모든 쥐를 죽이는 것은 놀라웠다.','surprising','Jack','to kill','all mice in the town.')
q+=fx('was','우리가 서울대에 들어가는 것은 가능했다.','possible','us','to enter','Seoul college.')
r=hd('&lt; of 예문 &gt;')
r+=fx('is','Syd가 그 노인을 돕지 않다니 잔인하다.','cruel','Syd','not to help','the old guy.','of')
r+=fx('is','내 아들이 길에 침을 뱉다니 무례하다.','rude','my son','to spit','on the street.','of')
r+=fx('was','그녀가 100점을 받다니 똑똑했다.','smart','her','to get','100 scores.','of')
r+=fx('was','그 소녀가 영어를 말하지 않다니 어리석었다.','foolish','the girl','not to speak','English.','of')
Z=lambda x:'<div style="zoom:.84">'+x+'</div>'
OUT['e6b_it']=pg1(T1,'<div style="zoom:.72">'+p+'</div>')+pg1('의미상의 Ⓢ 사용'.replace('Ⓢ',CSs),Z(q))+pg1('의미상의 Ⓢ 사용'.replace('Ⓢ',CSs),r)+ARRJS
open('/home/claude/work/note8/e6b_it.html','w').write(head+'<body>'+OUT['e6b_it']+js)
