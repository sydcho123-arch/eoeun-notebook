exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('e6a_rpo','초6 A반','2026-11-17','관계대명사','R.P ⓞ (목적격)','3블록 3회차',[
 sc('① R.P ⓞ 란?',['R.P @O ⇒ R.P 문장에 @O가 없음','!같은 @n 2개 ⇒ 선행 @n']),
 sc('② 두 문장 찾기',None,ex=[E('They^S_S bought^V_V a+new+car.^O','① main 문장',size=36),E('I^S_S wanted+to+buy^V_V a+new+car.^O','② R.P 문장',size=36)]),
 sc('③ 뒤쪽 모양',['@S + @v + @O + [ @S + @v + (@O) ]','!R.P 문장의 @O는 생략돼요','~R.P 문장이 선행 @n을 수식해요']),
 sc('④ 합치기 1',None,ex=[E('They+bought+a+new+car^n_W [which^R.P-O_R I+wanted+to+buy].','그들은 내가 사고 싶었던 새 차를 샀다.',size=22)]),
 sc('⑤ 합치기 2',None,ex=[E('Syd+needs+a+table^n_W [which^R.P-O_R my+father+made].','Syd는 우리 아버지가 만드신 탁자가 필요하다.',size=22),E('She+helped+an+old+guy^n_W [whom^R.P-O_R the+people+bothered].','그녀는 사람들이 괴롭혔던 한 노인을 도왔다.',size=22)]),
 Q('The table ____ my father made is old.','(우리 아버지가 만드신 탁자는 낡았다.)',['who','which','whom'],1,'사람 외 → which / 사람 → whom'),
 sc('핵심 정리',['R.P @O ⇒ R.P 문장에 @O가 없음','!같은 @n 2개 ⇒ 선행 @n','which (사람 외) / whom (사람)'],hold=2)],11)
