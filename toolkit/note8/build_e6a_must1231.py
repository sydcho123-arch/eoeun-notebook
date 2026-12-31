SRC_=open('/home/claude/work/note8/build_m1b_do1231.py').read(); exec(SRC_[:SRC_.index("mvv=f'")])
exec(SRC_[SRC_.index('pair=lambda'):SRC_.index("r=G('m.v'")])
# 2026-12-31 초6A 판서 <의무의 m.v> ① must (판서에 있는 것만)
cv=lambda t,fs='1em': f'<span style="display:inline-flex;align-items:center">{t}<span style="font-size:{fs}">{V_}</span></span>'
BE=cv('be'); CC=C("C"); NA=f'<span style="display:inline-flex;align-items:center;gap:3px">( {C("n")} / {C("a")} )</span>'; A1=f'<span style="display:inline-flex;align-items:center">( {C("a")} )</span>'
T=f'의무의&nbsp;{MV()}'
red=lambda t: f'<span style="color:#C0392B;font-weight:700;white-space:nowrap">{t}</span>'
def sec(t,note=''): return f'<div style="display:flex;align-items:center;gap:16px;font-size:26px;font-weight:700;margin:30px 0 0 6px;white-space:nowrap"><span style="display:inline-flex;align-items:center;gap:9px">{t}</span>{note}</div>'
def rowl(lab,cells,tag,mt=0): return f'<div style="margin-right:-34px;display:flex;align-items:flex-start;margin-top:{mt}px">{line(lab,cells)}<span style="margin-left:auto;align-self:flex-start;min-height:42px;display:inline-flex;align-items:center">{tag}</span></div>'
pill=lambda t: f'<span style="border:2.5px solid #C0392B;border-radius:17px;padding:1px 8px;margin-left:8px;color:#C0392B;font-weight:700;font-size:18px;white-space:nowrap">{t}</span>'
pl=c('+'); must=c('must'); no=c('not')
it=item('1','must') if 'item' in globals() else f'<div style="display:flex;align-items:center;gap:12px;font-size:28px;font-weight:700;margin:14px 0 0 4px">{C("1")} must</div>'
p=it+sec(f'- &nbsp;{BE} + {CC}',red("확신 ( ~임에 틀림없다 )"))
p+=br([rowl('평서',[c(S_),pl,must,pl,c(BE),pl,c(CC),c(NA)],pill('확신')),rowl('부정',[c(S_),pl,must,pl,no,pl,c(BE),pl,c(CC),c(A1)],pill('의무'),30)])
p+='<div style="height:26px"></div>'+sec(f'- &nbsp;<span style="display:inline-flex;align-items:center">일반{V_}</span>',red('의무'))
p+=br([line('평서',[c(S_),pl,must,pl,low(V_,'(원형)')]),line('의문',[must,pl,c(S_),pl,low(V_,'(원형)'),pl,c('?')],26),line('부정',[c(S_),pl,must,pl,no,pl,low(V_,'(원형)')],26)])
N=lambda w: tg(w,"n")
yy=lambda en,nat: exn(en,nat,40,3)
hd1=lambda t: f'<div style="display:flex;align-items:center;gap:22px;font-size:27px;font-weight:700;margin:12px 0 16px 4px;white-space:nowrap"><span style="display:inline-flex;align-items:center;gap:12px">{C("1")} must</span><span style="display:inline-flex;align-items:center;gap:9px;font-size:25px">- {t}</span></div>'
q=hd1(f'{BE} + {CC}')
q+=G('확신',[pair(yy(f'{S("He")} {MB("must")} {V("be")} {N("a student")}.','그는 학생임에 틀림없다.'),yy(f'{S("He")} {MB("must")} {V("be")} {A("smart")}.','그는 똑똑함에 틀림없다.')),
 pair(yy(f'{S("Syd")} {MB("must")} {V("be")} {N("a teacher")}.','Syd는 선생님임에 틀림없다.'),yy(f'{S("Syd")} {MB("must")} {V("be")} {A("stupid")}.','Syd는 어리석음에 틀림없다.'))])
q+='<div style="height:8px"></div>'+G('의무',[pair(yy(f'{S("Syd")} {MB("must")} {V("not be")} {A("rude")}.','Syd는 무례하면 안 된다.'),yy(f'{S("She")} {MB("must")} {V("not be")} {A("dirty")}.','그녀는 더러우면 안 된다.'))])
r=hd1(f'<span style="display:inline-flex;align-items:center">일반{V_}</span>')
r+=G('의무',[pair(yy(f'{S("Syd")} {MB("must")} {V("raise")} {O("a dog")}.','Syd는 개를 키워야 한다.'),yy(f'{S("I")}&nbsp; {MB("must")} {V("keep")} {O("the rule")}.','나는 그 규칙을 지켜야 한다.')),
 pair(yy(f'{MB("Must")} {S("he")} {V("break")} {O("a car")}?','그는 차를 부숴야 하니?'),yy(f'{MB("Must")} {S("Jane")} {V("study")} {O("English")}?','Jane은 영어를 공부해야 하니?')),
 pair(yy(f'{S("They")} {MB("must")} not {V("push")} {O("a button")}.','그들은 버튼을 누르면 안 된다.'),yy(f'{S("The man")} {MB("must")} not {V("touch")} {O("a tiger")}.','그 남자는 호랑이를 만지면 안 된다.'))])
open('/home/claude/work/note8/e6a_1231.html','w').write(head+'<body>'+''.join(pg1(T,x) for x in (p,q,r))+ARRJS+js)
