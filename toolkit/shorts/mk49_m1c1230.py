exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-30 중1C ② be able to ③ May
add('m1c_1230','중1 C반','2026-12-30','조동사 (능력 · 허가 · 추측)','be able to · may','2블록 7회차',[
 sc('can 과 be able to',['Can ⇒ informal','be@v + able + to + @v ⇒ formal','!의미상 차이는 X']),
 sc("② be able to - '능력'",['평서 ⇒ @S + be@v + able + to + @v','의문 ⇒ be@v + @S + able + to + @v + ?','부정 ⇒ @S + be@v + not + able + to + @v','!to 뒤 @v 는 원형']),
 sc('be able to 예문',ex=[E('We^S_S are^beV_V able to throw^V_V a+basketball.','우리는 농구공을 던질 수 있다.',size=28),E('Is^beV_V Syd^S_S able to find^V_V treasures?','Syd는 보물을 찾을 수 있니?',size=28),E("She^S_S isn't^beV_V able to use^V_V this+tool.",'그녀는 이 도구를 사용할 수 없다.',size=28)]),
 Q('I ____ able to drive my bus.','(나는 나의 버스를 운전할 수 있다.)',['is','am','are'],1,'I 뒤 be@v 는 am'),
 Q('Are you able to ____ a table?','(너는 탁자를 만들 수 있니?)',['make','makes','making'],0,'be@v + @S + able + to + @v (원형)'),
 sc('③ May - 허가',['평서 ⇒ You + may + @v','의문 ⇒ May + I + @v + ?','부정 ⇒ You + may + not + @v'],ex=[E('May^m.v I^S_S speak^V_V English?','제가 영어를 말해도 되나요?',size=32)]),
 sc("③ May - 추측 '~아마'",['평서 ⇒ @S + may + @v','부정 ⇒ @S + may + not + @v'],ex=[E('Syd^S_S may^m.v be^V_V kind.','Syd는 아마 친절할 것이다.',size=32)]),
 Q('You may not ____ the robots.','(너는 그 로봇들을 청소하면 안 된다.)',['cleans','clean','to clean'],1,'You + may + not + @v (원형)'),
 Q("'The girl may not work hard.' 에서 may 의 뜻은?",'(그 소녀는 아마 열심히 일하지 않을 것이다.)',['허가','추측'],1,"'~아마' ⇒ 추측"),
 sc('핵심 정리',["be@v + able + to + @v ⇒ '능력'",'May ⇒ 허가 / 추측',"!@v 는 모두 원형"],hold=2)],7)
