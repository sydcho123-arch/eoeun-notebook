exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1a_con','중1 A반','2026-11-20','접속사','@Con 의 종류 - when · while','3블록 2회차',[
 sc('① @Con + @S + @v',['@Con + @S + @v , @S + @v','!⇒ @S + @v + @Con + @S + @v']),
 sc('② when',['when ⇒ 시간 @Con ( 과거시제 )','when + @S + @v ed , @S + @v ed','( 과거 )          ( 과거 )']),
 sc('③ when 예문 ①②',['when + S + V ( 과거 ) , S + V ( 과거 )'],ex=[E('When^Con Syd^S_S got^V_V up+early, his+mom^S_S cooked^V_V food.','Syd가 일찍 일어났을 때, 그의 엄마는 음식을 요리했다.',size=28),E('When^Con I^S_S read^V_V books, she^S_S cleaned^V_V the+car.','내가 책을 읽었을 때, 그녀는 차를 청소했다.',size=32)]),
 sc('④ when 예문 ③',['S + V ( 과거 ) + when + S + V ( 과거 )'],ex=E('They^S_S met^V_V her when^Con I^S_S slept^V_V on+the+bed.','내가 침대에서 잤을 때 그들은 그녀를 만났다.',size=30)),
 sc('⑤ while',['while ⇒ 행동 ( 기간 )','( 과거시제 / 과거진행시제 )','while + @S + [ @v ed / be @v + @v-ing ]']),
 sc('⑥ while 예문 ①②',None,ex=[E('While^Con Syd^S_S was+drinking^V_V tea, his+son^S_S played^V_V games.','Syd가 차를 마시고 있는 동안, 그의 아들은 게임을 했다.',size=26),E('While^Con a+man^S_S was+washing^V_V the+dishes, she^S_S was+writing^V_V a+letter.','한 남자가 설거지를 하고 있는 동안, 그녀는 편지를 쓰고 있었다.',size=21)]),
 Q('____ Syd was drinking tea, his son played games.','(Syd가 차를 마시고 있는 동안, 그의 아들은 게임을 했다.)',['While','During','To'],0,'while + S + V ( 행동의 기간 )'),
 sc('⑦ while 예문 ③',None,ex=E('I^S_S was+studying^V_V history while^Con my+father^S_S was+watching^V_V TV.','내 아버지가 TV를 보고 계신 동안, 나는 역사를 공부하고 있었다.',size=24)),
 sc('⑧ During ( @P )',['During + @n , @S + @v .','@P ( 상황의 시간 )','!while 변경 불가   ( while ≠ during )']),
 sc('⑨ during 예문',None,ex=[E('During^P the+vacation, Syd^S_S traveled^V_V to+Japan.','휴가 동안, Syd는 일본으로 여행했다.',size=30),E('During^P the+party, she^S_S was+driving^V_V a+car.','파티 동안, 그녀는 차를 운전하고 있었다.',size=30)]),
 sc('핵심 정리',['when ⇒ 시간 @Con ( 과거 )','while ⇒ 행동 기간 ( 과거 / 과거진행 )','!during + @n ( @P )  →  while 변경 불가'],hold=2)],5)
