exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1b_toa','중1 B반','2026-11-19','to부정사','To + @v (@ad) - @a 수식','4블록 1회차',[
 sc('① To + @v (@ad) 의 위치',['@ad ⇒ 위치 자유','( @a / @v / @ad / 문장 전체 ) 를 수식']),
 sc('② @a 를 수식하는 경우',['@S + be @v + @C ( @a ) + to + @v','!to + @v ( @ad ) 가 @a 를 수식  ( = ~해서 )']),
 sc('③ 예문 1',['to + v ( ad ) ⇒ a 수식'],ex=[E('I^S_S am^be_V glad^a to+see+you.^ad','나는 너를 만나서 기쁘다.',size=38),E('Syd^S_S is^be_V happy^a to+play+games.^ad','Syd는 게임을 해서 행복하다.',size=34)]),
 Q('I am glad ____ you.','(나는 너를 만나서 기쁘다.)',['to see','see','seeing'],0,'be v + a + to + v (ad) ⇒ ~해서'),
 sc('④ 예문 2',['감정 a + to + v ⇒ ~해서'],ex=[E('They^S_S are^be_V sad^a to+break+the+window.^ad','그들은 창문을 깨서 슬프다.',size=32),E('She^S_S was^be_V surprised^a to+meet+a+mayor.^ad','그녀는 시장을 만나서 놀랐다.',size=32)]),
 Q('She was surprised ____ a mayor.','(그녀는 시장을 만나서 놀랐다.)',['to meet','meet','meets'],0,'a (surprised) 뒤 to + v (ad) 가 수식'),
 sc('핵심 정리',['@S + be @v + @C ( @a ) + to + @v','!to + v ( @ad ) ⇒ @a 를 수식  ( = ~해서 )','glad · happy · sad · surprised …'],hold=2)],21)
add('m1b_tos','중1 B반','2026-11-19','to부정사','To + @v (@ad) - 문장 전체 수식','4블록 1회차',[
 sc('① 문장 전체를 수식',['목적 ⇒ " ~하기 위해서 "','to + @v ( @ad ) 가 문장 전체를 수식']),
 sc('② To + v 의 위치',['To + @v @ad , @S + @v','!이동 사용 가능  ( 콤마 ✗ )','@S + @v + to + @v @ad']),
 sc('③ 예문 1',['앞에 와도 / 뒤에 와도 OK'],ex=[E('To+enter+college,^ad I^S_S had+to+study^V_V math+hard.','대학에 가기 위해서, 나는 수학을 열심히 공부해야 했다.',size=28),E('Syd^S_S ate^V_V some+food to+be+healthy.^ad','Syd는 건강해지기 위해서 음식을 좀 먹었다.',size=34)]),
 Q('____ find treasures, he needs a map.','(보물을 찾기 위해서, 그는 지도가 필요하다.)',['To','In','For'],0,'목적 ⇒ To + v ( ~하기 위해서 )'),
 sc('④ In order to + v',['In order to + @v @ad , @S + @v','!이동해서 사용 가능  ( 콤마 ✗ )','목적 ⇒ " ~하기 위해서 "']),
 sc('⑤ 예문 2',None,ex=[E('In+order+to+make+new+friends,^ad he^S_S should+be^V_V kind.','새 친구를 사귀기 위해서, 그는 친절해야 한다.',size=24),E('I^S_S earned^V_V a+lot+of+money in+order+to+buy+a+house.^ad','나는 집을 사기 위해서 많은 돈을 벌었다.',size=22)]),
 sc('⑥ 예문 3',None,ex=E('In+order+to+clean+the+car,^ad Syd^S_S bought^V_V a+mop.','차를 청소하기 위해서, Syd는 대걸레를 샀다.',size=23)),
 Q('I earned a lot of money ____ buy a house.','(나는 집을 사기 위해서 많은 돈을 벌었다.)',['in order to','in order','for to'],0,'In order to + v = ~하기 위해서'),
 sc('핵심 정리',['목적 ⇒ " ~하기 위해서 "','To + v / In order to + v ⇒ 문장 전체 수식','!위치 이동 가능 (뒤에서는 콤마 ✗)'],hold=2)],11)
