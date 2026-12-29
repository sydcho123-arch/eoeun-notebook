exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-29 초6A <used to + v>
add('e6a_1229','초6 A반','2026-12-29','조동사','used to + v','4블록 7회차',[
 sc('used to + @v',['① be @v + used + to + @v','② be @v + used + to + @v -ing','③ used to / would + @v','!모양이 비슷해도 뜻이 달라요']),
 sc('① @S 는 @v 로 사용된다',['@S ( stuff ) + be @v + used + to + @v','be @v + used ⇒ 수동태','@S 는 행동을 받는 대상','!to + @v ( 원형 )'],ex=[E('This+pen^S_S is+used^V_V to write^V a+letter.','이 펜은 편지를 쓰는 데 사용된다.',size=30)]),
 Q('His bat is used to ____ Syd.','(그의 방망이는 Syd를 치는 데 사용된다.)',['hit','hitting','hits'],0,'be @v + used + to + @v ( 원형 )'),
 sc('② @S 는 익숙하다',['@S ( alive ) + be @v + used + to + @v -ing','get + used + to + @v -ing','be @v + accustomed + to + @v -ing','!to 는 P ⇒ 뒤에 @v -ing ( @n )'],ex=[E('Syd^S_S gets+used+to^V_V traveling^V-ing(n) to+Japan.','Syd는 일본으로 여행하는 데 익숙하다.',size=26)]),
 Q('I am used to ____ a big truck.','(나는 큰 트럭을 운전하는 데 익숙하다.)',['drive','driving','drives'],1,'to ( P ) + @v -ing ( @n )'),
 Q('They are accustomed to ____ a test.','(그들은 시험을 보는 데 익숙하다.)',['take','taken','taking'],2,'be @v + accustomed + to + @v -ing'),
 sc('③ 과거에 ~이곤 했다',['@S ( alive ) + used to ( m.v ) + @v','used to + be @v + C ( @n / @a )'],ex=[E('I^S_S used+to^m.v play^V the+guitar.','나는 기타를 연주하곤 했다.',size=30),E('Syd^S_S used+to^m.v be^V sick.^a','Syd는 아프곤 했다.',size=30)]),
 sc('③ would',['@S ( alive ) + would ( m.v ) + @v','would 뒤에는 action @v','!love / like / think / believe ( X )'],ex=[E('She^S_S would^m.v study^V science.','그녀는 과학을 공부하곤 했다.',size=30)]),
 Q('Syd used to ____ a doctor.','(Syd는 과거에 의사이곤 했다.)',['is','be','being'],1,'used to ( m.v ) + be @v + C'),
 sc('핵심 정리',['be used to + @v ⇒ 사용된다','be ( get ) used to + @v -ing ⇒ 익숙하다','used to / would + @v ⇒ 이곤 했다'],hold=2)],5)
