exec(open('/home/claude/work/note8/gen2.py').read())
CCon=C("Con")
PF='기말고사 · '
def mk(ttl,*pages):
    return ''.join(pg1(PF+ttl,p) for p in pages)+ARRJS
def abx(inner,note,kr,pad=46,mt=6):
    return exn(inner+(f' &nbsp;{red(note)}' if note else ''),kr,pad,mt)
# ---------- A : to + v (n) - C 자리 ----------
TA=f'to + {CVv} ({CNn}) - {CCc} 자리'
p=frm((f'{CCc} 위치 ⇒ {CSs} + be{CVv} + to + {CVv} &nbsp;<span class="sg">{CCc}({CNn})</span>',21),(red(f'{CSs} = {CCc} &nbsp;(같은 대상)'),19))
p+=hd(f'{CSs} ({CNn}) 의 종류 &nbsp;<span class="sg">( 추상 / 관념 {CNn} )</span>')
p+=kl(['vision','dream','idea','opinion','plan','schedule','way','thing','habit','hobby','issue','problem','…'])
p+=DIV
def cx(subj,vb_,tov,rest,nat,eq):
    en=f'{tg(ms(subj),"S (n)")} {tg(mv(vb_),"be V")} {tg("<span class=wave>"+tov+"</span>","C (n)")} {rest}'
    return abx(en,eq,nat,52,6)
p+=cx('My habit','is','to bite','nails.','내 습관은 손톱을 물어뜯는 것이다.','( S = C )')
p+=cx('Her idea','is','to travel','to China.','그녀의 생각은 중국으로 여행을 가는 것이다.','( S = C )')
q=''
q+=cx("Syd's plan",'is','to take','a test.','Syd의 계획은 시험을 보는 것이다.','( S = C )')
q+=cx('His hobby','was','to play','the guitar.','그의 취미는 기타를 치는 것이었다.','( S = C )')
q+=cx('Our opinion','was','to help','the poor.','우리의 의견은 가난한 사람들을 돕는 것이었다.','( S = C )')
q+='<div class="frm" style="margin-top:14px"><div class="fr" style="font-size:22px">★ '+f'{CSs} 가 추상 / 관념 {CNn} &nbsp;⇒&nbsp; <span style="border:2.5px solid #C0392B;border-radius:8px;padding:6px 14px;display:inline-block;color:#C0392B;font-weight:700">{CSs} = to + {CVv}<br>{CCc} ({CNn})</span></div></div>'
OUT['m1c_tovc']=mk(TA,p,q).replace('font-size:38px','font-size:29px')
# ---------- B : that - Con ----------
TB=f'that - {CCon}'
p=frm((f'{CCon} ⇒ {CSs} + {CVv} 를 추가해 주는 단어 &nbsp;{red("↳ 절 ( 문장 )")}',21))
p+=frm((f'{CCon} + {CSs} + {CVv} &nbsp;,&nbsp; {CSs} + {CVv}',22),(red(f'{CCon} 문장 &nbsp;+&nbsp; Main 문장 ( 형식 )'),19),(f'⇒ {CSs} + {CVv} + {CCon} + {CSs} + {CVv} .',22))
p+=DIV
p+=hd(f'V3 : {CSs} + {CVv} + <span class="wave">( that )</span> + {CSs} + {CVv}')
p+=frm((f'<span class="sg">( 생각 / 의견 )</span> &nbsp;{CCon}: {red("that 생략 가능")} &nbsp;⇒ &nbsp;{COo} ({CNn}절)',20))
p+=hd(f'{CVv} 의 종류')
p+=kl(['think','believe','know','say','understand','suggest','ask','realize','agree','…'])
def tx(S_,v,rest,nat):
    en=f'{tg(ms(S_),"S")} {tg(mv(v),"V")} {tg("(that)","Con")} {tg("<span class=wave>"+rest+"</span>","O (n절)")}'
    return exn(en,nat,52,6)
q=tx('I','thought','my girlfriend was so nice.','나는 내 여자친구가 아주 착하다고 생각했다.')
q+=tx('Syd','said','his son sang a song well.','Syd는 그의 아들이 노래를 잘 불렀다고 말했다.')
q+=tx('They','suggest','the people should clean the park.','그들은 사람들이 공원을 청소해야 한다고 제안한다.')
q+=tx('She','understood','he loved his dog.','그녀는 그가 그의 개를 사랑한다는 것을 이해했다.')
q+=frm((red(f'⇒ ( that ) {CCon} 뒤에는 {CSs} + {CVv} 가 온다 &nbsp;( {COo}({CNn}절) )'),19))
OUT['m1c_that']=mk(TB,p,q)
for k in ('m1c_tovc','m1c_that'):
    open(f'/home/claude/work/note8/{k}.html','w').write(head+'<body>'+OUT[k]+js)
print('ok')
