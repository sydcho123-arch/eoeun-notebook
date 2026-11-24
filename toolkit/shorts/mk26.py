exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1a_tvad','중1 A반','2026-11-18','to부정사','To + v (ad)','3블록 1회차',[
 sc('① ad 는 무엇을 수식할까?',['ad ⇒ ( v / a / ad / 문장 전체 )','!를 수식한다']),
 sc('② a 를 수식하는 경우',['@S + @v + @C (a) + to + @v','!to + v (ad) ⇒ 앞의 a 수식']),
 sc('③ a 수식 예문',['감정·상태 a + to + v'],ex=[E('I^S_S am^beV_V happy^a to+study^ad math.','나는 수학을 공부해서 행복하다.',size=32),E('Syd^S_S is^beV_V pleased^a to+meet^ad you.','Syd는 너를 만나서 기쁘다.',size=32)]),
 sc('④ a 수식 예문 ②',['a ← to + v (ad)'],ex=[E('They^S_S are^beV_V excited^a to+play^ad games.','그들은 게임을 하게 되어 신이 난다.',size=30),E('She^S_S is^beV_V glad^a to+travel^ad to+Japan.','그녀는 일본으로 여행을 가게 되어 기쁘다.',size=28)]),
 Q('I am happy to study math. 에서 to study 가 수식하는 것은?','',['happy','I','math'],0,'to + v (ad) 가 앞의 a(happy) 수식'),
 sc('⑤ 목적 : ~하기 위해서',['To + @v , @S + @v','In order to + @v , @S + @v','!문장 전체 수식 · 뒤로 이동 가능 (콤마 X)']),
 sc('⑥ 목적 예문 (앞)',['To + v , S + v'],ex=E('To+buy+a+house,^ad Syd^S_S works^V_V so+hard.','집을 사기 위해서, Syd는 아주 열심히 일한다.',size=28)),
 sc('⑦ 목적 예문 (뒤)',['S + v ... to + v  (콤마 X)'],ex=E('My+mom^S_S studied^V_V history to+take+a+test.^ad','엄마는 시험을 보기 위해서 역사를 공부했다.',size=26)),
 Q('My mom studied history ___ to take a test. 빈칸은?','',['아무것도 안 씀','콤마 ( , )','마침표 ( . )'],0,'목적 to + v 가 뒤로 가면 콤마 X'),
 sc('⑧ In order to 예문',['In order to + v = to + v (목적)'],ex=[E('In+order+to+draw+a+picture+well,^ad Syd^S_S practiced^V_V drawing+a+lot.','그림을 잘 그리기 위해서, Syd는 그리기를 많이 연습했다.',size=20),E('I^S_S enter^V_V school in+order+to+learn+Korean.^ad','나는 한국어를 배우기 위해서 학교에 들어간다.',size=24)]),
 Q('To buy a house, Syd works so hard. 를 바꾼 것으로 알맞은 것은?','',['Syd works so hard to buy a house.','Syd works so hard, to buy a house.','Syd to buy a house works so hard.'],0,'뒤로 이동 가능 (콤마 X)'),
 sc('핵심 정리',['ad ⇒ v / a / ad / 문장 전체 수식','① a + to + v (ad) ⇒ a 수식','② 목적 (~하기 위해서) ⇒ 문장 전체 수식','To / In order to + v ⇒ 뒤로 이동 가능 (콤마 X)'],hold=2)],9)
