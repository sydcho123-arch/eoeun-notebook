exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-31 중1B <Do / Does / Did>
add('m1b_1231','중1 B반','2026-12-31','조동사 · 일반동사','Do / Does / Did','5블록 4회차',[
 sc('Do / Does / Did 는 두 가지!',['① m.v + @v ⇒ 뜻이 X',"② 일반 @v ⇒ '@n 를 하다'"]),
 sc('① m.v + @v',['평서 ⇒ @S + do / does / did + @v','!@v 를 강조 (@v 에 do 는 사용 X)','의문 ⇒ Do / Does / Did + @S + @v + ?','부정 ⇒ @S + do / does / did + not + @v',"!의문 · 부정의 @v 는 원형"]),
 sc('m.v 예문',ex=[E('Syd^S_S does^m.v study^V_V English hard.','Syd는 영어를 정말 열심히 공부한다.',size=30),E('Did^m.v you^S_S find^V_V a+key?','너는 열쇠를 찾았니?',size=30),E("The+man^S_S didn't^m.v finish^V_V the+work.",'그 남자는 그 일을 끝내지 않았다.',size=28)]),
 Q('I did ____ my table.','(나는 나의 탁자를 정말 청소했다.)',['cleaned','clean','cleans'],1,'did (m.v) + @v 원형'),
 Q('____ Syd teach students?','(Syd는 학생들을 가르치니?)',['Does','Do','Is'],0,'Syd (단수) ⇒ Does + @S + @v'),
 sc("② 일반 @v '@n 를 하다'",['평서 ⇒ @S + do / does / did + @n','의문 ⇒ Do / Does / Did + @S + do + @n + ?','부정 ⇒ @S + do / does / did + not + do + @n','!@n ⇒ homework, job, a play, duty …']),
 sc('일반 @v 예문',ex=[E('I^S_S did^V_V my+job.','나는 나의 일을 했다.',size=32),E('Did^m.v you^S_S do^V_V your+best?','너는 최선을 다했니?',size=30),E("Jack^S_S doesn't^m.v do^V_V a+play.",'Jack은 연극을 하지 않는다.',size=30)]),
 Q("Sara didn't ____ her work.",'(Sara는 그녀의 일을 하지 않았다.)',['did','does','do'],2,"didn't + do (원형) + @n"),
 sc('핵심 정리',['m.v ⇒ 뜻이 X, 뒤에 @v 원형',"일반 @v ⇒ '@n 를 하다'",'!의문 · 부정에서는 do 가 원형'],hold=2)],5)
