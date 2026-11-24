exec(open('mk12.py').read().split("# ---------- 중1 B반 11/12")[0])
add('m1b_c3','중1 B반','2026-11-16','접속사','Con - 접속사','3블록 8회차',[
 sc('① Con의 기능',['@Con의 기능 ⇒ 문장을 붙여 준다','( @S + @v 가 추가돼요 )']),
 sc('② 형식 ★',['@Con + @S + @v , @S + @v','!콤마(,) 있음','앞 = Con 문장 / 뒤 = main 문장 (형식)'],ex=E('Because^Con Syd^S_S is^V_V ugly, I^S_S hate^V_V him.','Syd가 못생겼기 때문에, 나는 그를 싫어한다.',size=33)),
 sc('③ Con이 가운데에 올 때',['@S + @v + @Con + @S + @v','main 문장이 앞에 와요']),
 sc('④ Con의 종류',table={'head':['Con','뜻'],'rows':[['because','~때문에'],['if','~한다면'],['when','~할 때'],['after','~한 후에'],['before','~하기 전에']]}),
 sc('⑤ 예문',None,ex=[E('If^Con she^S_S is^V_V kind, I^S_S will+like^V_V her.','그녀가 친절하다면, 나는 그녀를 좋아하게 될 것이다.',size=38),E('After^Con a+boy^S_S finished^V_V his+work, he^S_S got^V_V tired.','한 소년이 일을 끝낸 후에, 그는 피곤해졌다.',size=25)]),
 Q('____ she is kind, I will like her.','(그녀가 친절하다면, 나는 그녀를 좋아하게 될 것이다.)',['If','After','Before'],0,'~한다면 → if'),
 sc('핵심 정리',['Con + S + V , S + V  (콤마 있음)','S + V + Con + S + V','!Con = 문장을 붙여 준다  (because · if · when · after · before)'],hold=2)],5)
add('m1b_c4','중1 B반','2026-11-16','접속사','that - Con','3블록 8회차',[
 sc('① V3 형식',['@S + @v + ( that ) + @S + @v','( that ) = @Con','( that ) + S + V ⇒ @O ( n절 )']),
 sc('② that은 생략 가능!',['!that 생략 가능  (뜻이 변하지 않아요)','( that ) 묶음 = O 자리 n절']),
 sc('③ 이런 V 뒤에 와요',['생각 / 의견 @v','think, believe, know, say, understand, realize, suggest …','!v 종류 암기 ★']),
 sc('④ 예문 1',None,ex=[E('Syd^S_S thought^V_V (that)^Con she^S_S was^V_V so+kind.','Syd는 그녀가 매우 친절하다고 생각했다.',size=30),E('I^S_S said^V_V (that)^Con a+woman^S_S loved^V_V him+so+much.','나는 한 여자가 그를 매우 사랑한다고 말했다.',size=27)]),
 sc('⑤ 예문 2',None,ex=[E('Jack^S_S knows^V_V (that)^Con Syd^S_S teaches^V_V students+well.','Jack은 Syd가 학생들을 잘 가르친다는 것을 안다.',size=25),E('They^S_S realized^V_V (that)^Con all+students^S_S were^V_V lazy.','그들은 모든 학생이 게으르다는 것을 깨달았다.',size=25)]),
 Q('Jack knows ____ Syd teaches students well.','(Jack은 Syd가 학생들을 잘 가르친다는 것을 안다.)',['that','of','to'],0,'know 뒤 O(n절) → that + S + V'),
 sc('핵심 정리',['S + V + ( that ) + S + V','that = Con / 생략 가능 (뜻이 X)','!that + S + V = O ( n절 )'],hold=2)],15)
