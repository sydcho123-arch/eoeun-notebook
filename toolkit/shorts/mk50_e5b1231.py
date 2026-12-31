exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
# 2026-12-31 초5B <past time - 과거시제>
add('e5b_1231','초5 B반','2026-12-31','시제','past time - 과거시제','5블록 2회차',[
 sc('past time - 과거시제',['과거시제 ⇒ 예전의 끝난 사건','!현재에 영향이 X']),
 sc('과거 @v 의 모양 3가지',['@S + @v ed','@S + @v ied','@S + @v ( 불규칙 )']),
 sc('① @v ed ( y 끝 )',['play ⇒ played','stay ⇒ stayed','enjoy ⇒ enjoyed'],ex=[E('She^S_S enjoyed^V_V eating+pizza.','그녀는 피자 먹는 것을 즐겼다.',size=32)]),
 Q('The man ____ at home.','(그 남자는 집에 머물렀다.)',['staied','stayed','stay'],1,'stay ⇒ stayed'),
 sc('② @v ied ( y 끝 )',['study ⇒ studied','try ⇒ tried','cry ⇒ cried','!y 가 없어지고 ied'],ex=[E('The+baby^S_S cried^V_V out.','그 아기는 크게 울었다.',size=34)]),
 Q('He ____ history.','(그는 역사를 공부했다.)',['studyed','study','studied'],2,'study ⇒ studied'),
 sc('③ @v ( y 끝 )',['say ⇒ said','pay ⇒ paid','!ed 를 붙이지 않아요']),
 Q('say 의 과거는?','(말하다 ⇒ 말했다)',['said','sayed','saied'],0,'say ⇒ said / pay ⇒ paid'),
 sc('모양이 바뀌는 @v',['do ⇒ did','go ⇒ went'],ex=[E('I^S_S did^V_V my+homework.','나는 나의 숙제를 했다.',size=34),E('Syd^S_S went^V_V to+school.','Syd는 학교에 갔다.',size=34)]),
 sc('핵심 정리',['과거시제 ⇒ 예전의 끝난 사건','played / stayed / enjoyed','studied / tried / cried','said / paid','!did / went'],hold=2)],7)
