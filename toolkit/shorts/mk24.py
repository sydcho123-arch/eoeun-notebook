exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('e5a_dcon','초5 A반','2026-11-18','접속사','등위 (Con)','4블록 1회차',[
 sc('① Con 이란?',['Con ⇒ @S + @v 를 추가해 주는 단어','@S + @v + Con + @S + @v','!main 문장 + Con 문장']),
 sc('② 등위 Con 의 종류',['and ⇒ 더하다  ( + )','or ⇒ 둘 중 하나  ( / )','but ⇒ 반전  ( ↔ )']),
 sc('③ and / or 예문',['and ( + ) / or ( / )'],ex=[E('Syd^S_S needs^V_V an+apple and^Con fixes^V_V a+car.','Syd는 사과가 필요하고 차를 고친다.',size=30),E('They^S_S will+drink^V_V water or^Con tea.','그들은 물이나 차를 마실 것이다.',size=34)]),
 sc('④ but 예문',['but ( ↔ ) 반전'],ex=E('Jane^S_S has^V_V much+money, but^Con she^S_S has^V_V no+friend.','Jane은 돈이 많지만, 친구가 없다.',size=26)),
 sc('⑤ 특징 ① 같은 대상 생략',['앞에서부터 같은 대상은 생략'],ex=[E('Syd^S_S found^V_V a+key and^Con a+pen.','(he) (found) 생략 · Syd는 열쇠와 펜을 찾았다.',size=34),E('The+man^S_S cooked^V_V the+pasta and^Con pizza.','(he) (cooked) 생략 · 그 남자는 파스타와 피자를 요리했다.',size=28)]),
 sc('⑥ 특징 ① 예문 ③',['and 뒤 S 만 생략'],ex=E('A+doctor^S_S cured^V_V a+cat and^Con raised^V_V a+dog.','(she) 생략 · 의사는 고양이를 치료하고 개를 키웠다.',size=28)),
 Q('Syd found a key and (  ) a pen. 생략 가능한 말은?','(Syd는 열쇠를 찾았고 펜을 찾았다.)',['he found','found a','he'],0,'같은 대상 (he) (found) 는 생략'),
 sc('⑦ 특징 ② 시제는 일치',['양쪽 문장의 시제는 일치','!과거 ≠ 현재 ✗'],ex=[E('Syd^S_S earned^V_V some+money or^Con plays^V_V soccer.','과거 ≠ 현재  (plays ✗)',size=28),E('Syd^S_S earned^V_V some+money or^Con played^V_V soccer.','과거 = 과거  (played ○)',size=28)]),
 sc('⑧ 특징 ② 예문',['과거 = 과거'],ex=[E('I^S_S bought^V_V a+table or^Con sold^V_V a+computer.','나는 탁자를 샀거나 컴퓨터를 팔았다.',size=28),E('Syd^S_S made^V_V a+robot or^Con took^V_V a+rest.','Syd는 로봇을 만들었거나 휴식을 취했다.',size=30)]),
 Q('I bought a table or ____ a computer.','(나는 탁자를 샀거나 컴퓨터를 팔았다.)',['sells','sold','sell'],1,'bought(과거) = sold(과거)'),
 sc('⑨ 특징 ③ 콤마',['Con 뒤에 @S + @v 가 나오면','!콤마( , )를 사용한다'],ex=[E('They^S_S liked^V_V an+animal, but^Con their+father^S_S didn’t+buy^V_V a+dog.','그들은 동물을 좋아했지만, 아버지는 개를 사지 않았다.',size=22),E('My+mom^S_S washed^V_V a+car, and^Con her+son^S_S drove^V_V it.','엄마는 차를 닦았고, 아들은 그것을 운전했다.',size=24)]),
 sc('⑩ 특징 ③ 예문',['but 뒤에 S + v ⇒ 콤마'],ex=E('We^S_S drew^V_V a+man, but^Con he^S_S didn’t+like^V_V our+painting.','우리는 한 남자를 그렸지만, 그는 우리 그림을 좋아하지 않았다.',size=24)),
 Q('Con 뒤에 S + v 가 나오면 Con 앞에는?','',['콤마 ( , )','마침표 ( . )','아무것도 안 씀'],0,'S + v 가 나오면 콤마를 사용'),
 sc('핵심 정리',['등위 Con : and ( + ) · or ( / ) · but ( ↔ )','① 앞에서부터 같은 대상 생략','② 양쪽 문장의 시제는 일치','③ Con 뒤에 S + v 가 나오면 콤마'],hold=2)],12)
