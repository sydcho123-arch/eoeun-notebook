exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-30 초5A <R.P - O>
add('e5a_1230','초5 A반','2026-12-30','관계대명사','R.P - O','5블록 5회차',[
 sc('R.P - @O',['main :  @S + @v + @O','R.P :  @S + @v + ( @O )','!R.P 문장의 @O = main 의 @S 또는 @O','선행 @n 는 P.n ( 대명사 ) 로 사용 불가']),
 sc('R.P @O 의 앞쪽 - 두 문장',['같은 단어 ⇒ 선행 @n  Syd'],ex=[E('Syd^S_S drove^V_V a+big+truck.','main',size=32),E('We^S_S hated^V_V Syd.^O','R.P',size=32)]),
 sc('① 합치기',['Syd [ we hated ( Syd ) ] drove a big truck.','( Syd ) ⇒ whom ⇒ R.P 문장 맨 앞으로'],ex=[E('Syd^S_S [whom^R.P-O_R we+hated] drove^V_V a+big+truck.','우리가 미워했던 Syd는 큰 트럭을 운전했다.',size=23)]),
 Q('Syd ____ we hated drove a big truck.','(우리가 미워했던 Syd는 큰 트럭을 운전했다.)',['which','whom','him'],1,'Syd ( 사람 ) + @O 역할 ⇒ whom'),
 sc('② The people',['The people lived in Daejeon.  ( main )','Syd helped the people.  ( R.P )','the people ⇒ 사람 ⇒ whom'],ex=[E('The+people^S_S [whom^R.P-O_R Syd+helped] lived^V_V in+Daejeon.','Syd가 도와준 그 사람들은 대전에 살았다.',size=22)]),
 Q('The people whom Syd ____ lived in Daejeon.','(Syd가 도와준 그 사람들은 대전에 살았다.)',['helped them','helped the people','helped'],2,'whom 이 @O 역할 ⇒ @O 를 또 쓰지 않아요'),
 sc('③ A dog',['A dog was so smart.  ( main )','Syd raised a dog.  ( R.P )','a dog ⇒ 사람 외 ⇒ which'],ex=[E('A+dog^S_S [which^R.P-O_R Syd+raised] was^V_V so+smart.','Syd가 기른 개는 매우 똑똑했다.',size=26)]),
 Q('A dog ____ Syd raised was so smart.','(Syd가 기른 개는 매우 똑똑했다.)',['which','whom','it'],0,'A dog ( 사람 외 ) ⇒ which'),
 sc('핵심 정리',['R.P @O ⇒ R.P 문장 안에 @O 가 없음','사람 ⇒ whom / 사람 외 ⇒ which','!R.P 는 that 변경 가능','선행 @n 는 P.n 사용 불가'],hold=2)],7)
