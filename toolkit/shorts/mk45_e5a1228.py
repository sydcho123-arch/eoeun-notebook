exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-28 초5A <R.P S - 뒤쪽>
add('e5a_1228','초5 A반','2026-12-28','관계대명사','R.P S - 뒤쪽','5블록 4회차',[
 sc('R.P @S - 뒤쪽',['R.P @S ⇒ R.P 문장 안에 @S 가 없음','!선행 @n 이 main 문장의 뒤쪽에 있어요','who ( 사람 ) / which ( 사람 외 )']),
 sc('① 두 문장에서 같은 단어 찾기',None,ex=[E('Syd^S_S bought^V_V a+box.^n','main',size=34),E('A+box^S_S was^V_V so+dirty.','R.P',size=34)],post=['!같은 단어 a box ⇒ 선행 @n']),
 sc('② 합치기',['a box ⇒ 사람 외 ⇒ which'],ex=[E('Syd^S_S bought^V_V a+box^n [which^R.P-S_R was+so+dirty].','Syd는 매우 더러웠던 상자를 샀다.',size=25)]),
 Q('Syd bought a box ____ was so dirty.','(Syd는 매우 더러웠던 상자를 샀다.)',['who','which','whom'],1,'a box ( 사람 외 ) ⇒ which'),
 sc('③ 선행 @n 이 사람일 때',['The man hired a worker.  ( main )','A worker needed a lot of money.  ( R.P )','a worker ⇒ 사람 ⇒ who'],ex=[E('The+man^S_S hired^V_V a+worker^n [who^R.P-S_R needed+a+lot+of+money].','그 남자는 많은 돈이 필요했던 일꾼을 고용했다.',size=21)]),
 Q('The man hired a worker ____ needed a lot of money.','(그 남자는 많은 돈이 필요했던 일꾼을 고용했다.)',['which','whom','who'],2,'a worker ( 사람 ) ⇒ who'),
 sc('④ 열쇠 문장 합치기',['She found a key.  ( main )','A key could open the house.  ( R.P )','a key ⇒ 사람 외 ⇒ which'],ex=[E('She^S_S found^V_V a+key^n [which^R.P-S_R could+open+the+house].','그녀는 그 집을 열 수 있었던 열쇠를 찾았다.',size=23)]),
 sc('⑤ 학생 문장 합치기',['Syd loved to teach students.  ( main )','Students studied English hard.  ( R.P )','students ⇒ 사람 ⇒ who'],ex=[E('Syd^S_S loved^V_V to+teach students^n [who^R.P-S_R studied+English+hard].','Syd는 영어를 열심히 공부한 학생들을 가르치는 것을 매우 좋아했다.',size=20)]),
 Q('She found a key ____ the house.','(그녀는 그 집을 열 수 있었던 열쇠를 찾았다.)',['which could open','which a key could open','who could open'],0,'which 가 @S 역할 ⇒ a key 를 또 쓰지 않아요'),
 sc('핵심 정리',['① 두 문장에서 같은 단어 ⇒ 선행 @n','② R.P 문장의 @S ⇒ who / which 로 바꾸기','③ 선행 @n 바로 뒤에 붙이기'],hold=2)],13)
