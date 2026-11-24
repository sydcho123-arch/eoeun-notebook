import json
SE=[ # wh,v,rest,be,C,ko,vs
("When","start","","is","important","언제 시작할지는 중요하다.","starts"),
("What","eat","","is","difficult","무엇을 먹을지는 어렵다.","eats"),
("Where","go","","is","a problem","어디로 갈지는 문제이다.","goes"),
("How","use"," it","is","easy","그것을 어떻게 사용할지는 쉽다.","uses"),
("When","leave","","is","important","언제 떠날지는 중요하다.","leaves"),
("What","buy","","is","difficult","무엇을 살지는 어렵다.","buys"),
("Where","meet","","is","a secret","어디서 만날지는 비밀이다.","meets"),
("How","cook"," the meal","is","hard","그 음식을 어떻게 요리할지는 어렵다.","cooks"),
("What","say","","is","important","무엇을 말할지는 중요하다.","says"),
("When","call"," her","is","a problem","언제 그녀에게 전화할지는 문제이다.","calls"),
("Where","sit","","is","easy","어디에 앉을지는 쉽다.","sits"),
("What","do","","is","important","무엇을 할지는 중요하다.","does"),
("When","start","","was","a problem","언제 시작할지는 문제였다.","starts"),
("Where","go","","was","a secret","어디로 갈지는 비밀이었다.","goes"),
]
OE=[ # S,V,wh,v,rest,ko,vs
("I","know","when","start","","나는 언제 시작할지 안다.","starts"),
("Syd","wants to know","where","go","","Syd는 어디로 갈지 알고 싶어 한다.","goes"),
("She","wondered","what","buy","","그녀는 무엇을 살지 궁금했다.","buys"),
("I","don't know","what","say","","나는 무엇을 말할지 모른다.","says"),
("Jack","wants to know","when","leave","","잭은 언제 떠날지 알고 싶어 한다.","leaves"),
("Mina","doesn't know","how","cook","","미나는 어떻게 요리할지 모른다.","cooks"),
("They","wonder","what","eat","","그들은 무엇을 먹을지 궁금해한다.","eats"),
("He","knows","where","meet","","그는 어디서 만날지 안다.","meets"),
("We","know","how","use"," it","우리는 그것을 어떻게 사용할지 안다.","uses"),
("Tom","wondered","where","sit","","톰은 어디에 앉을지 궁금했다.","sits"),
("I","want to know","when","call"," her","나는 언제 그녀에게 전화할지 알고 싶다.","calls"),
("She","doesn't know","what","do","","그녀는 무엇을 할지 모른다.","does"),
("He","asked me","how","use"," it","그는 나에게 그것을 어떻게 사용할지 물었다.","uses"),
("We","asked her","where","meet","","우리는 그녀에게 어디서 만날지 물었다.","meets"),
("I","asked him","when","start","","나는 그에게 언제 시작할지 물었다.","starts"),
("Sam","asked them","what","buy","","샘은 그들에게 무엇을 살지 물었다.","buys"),
]
def s_ok(e): return f"{e[0]} to {e[1]}{e[2]} {e[3]} {e[4]}."
def s_w1(e): return f"{e[0]} to {e[1]}{e[2]} {e[4]}."
def s_w2(e): return f"{e[0]} {e[1]}{e[2]} {e[3]} {e[4]}."
def s_w3(e): return f"{e[0]} to {e[6]}{e[2]} {e[3]} {e[4]}."
def s_w4(e): return f"{e[0]} to {e[1]}{e[2]} {'are' if e[3]=='is' else 'were'} {e[4]}."
def o_ok(e): return f"{e[0]} {e[1]} {e[2]} to {e[3]}{e[4]}."
def o_w1(e): return f"{e[0]} {e[1]} {e[2]} {e[3]}{e[4]}."
def o_w2(e): return f"{e[0]} {e[1]} {e[2]} to {e[6]}{e[4]}."
def o_w3(e): return f"{e[0]} {e[1]} to {e[2]} {e[3]}{e[4]}."
def o_w4(e): return f"{e[0]} {e[1]} {e[2]} {e[3]} to{e[4]}."
OKS={s_ok(e) for e in SE}|{o_ok(e) for e in OE}
def put(lst,q,c,wr,e,h='알맞은 것을 골라요'):
    n=len(wr)+1; k=put.cnt.get(n,0)%n; put.cnt[n]=put.cnt.get(n,0)+1
    o=list(wr); o.insert(k,c); lst.append({'q':q,'o':o,'a':k,'e':e,'h':h})
put.cnt={}
OX=['O 맞아요','X 틀려요']
def ox(lst,q,t,e,h='맞는 말일까요?'): lst.append({'q':q,'o':OX,'a':0 if t else 1,'e':e,'h':h})
RS='S 자리 ⇒ 의문사 + to + v + be v … (~할지는)'
RO='O 자리 ⇒ S + know · want to know · ask · wonder + 의문사 + to + v (~할지를)'
QOK='다음 중 어법상 알맞은 문장은?'; QBAD='다음 중 어법상 틀린 문장은?'
WHK={"When":"언제","Where":"어디서","What":"무엇","How":"어떻게"}
ING=lambda v:v
def sb(e): return f"____ to {e[1]}{e[2]} {e[3]} {e[4]}."
def ob(e): return f"{e[0]} {e[1]} ____ to {e[3]}{e[4]}."
def other(wh,k): 
    l=[w for w in ["When","Where","What","How"] if w!=wh]; return l[k%3],l[(k+1)%3]
# ===== 2지 35
B2=[]
for i,e in enumerate(SE[:4]): put(B2,f"빈칸에 알맞은 의문사는?\n{sb(e)}\n({e[5]})",e[0],[other(e[0],i)[0]],f"{s_ok(e)} → {e[5]}",'우리말 뜻을 보아요')
for i,e in enumerate(OE[:4]): put(B2,f"빈칸에 알맞은 의문사는?\n{ob(e)}\n({e[5]})",e[2],[other(e[2].capitalize(),i)[0].lower()],f"{o_ok(e)} → {e[5]}",'우리말 뜻을 보아요')
for e in SE[4:9]: put(B2,f"빈칸에 알맞은 말은?\n{e[0]} to {e[1]}{e[2]} ____ {e[4]}.\n({e[5]})",e[3],['are' if e[3]=='is' else 'were'],f"{s_ok(e)} → to + v 가 S 이면 단수 취급",'to + v 는 단수예요')
for e in SE[9:13]: put(B2,f"빈칸에 알맞은 말은?\n{e[0]} to {e[1]}{e[2]} ____ {e[4]}.\n({e[5]})",e[3],['are' if e[3]=='is' else 'were'],f"{s_ok(e)} → to + v 가 S 이면 단수 취급",'to + v 는 단수예요')
for e in OE[4:9]: put(B2,f"빈칸에 알맞은 말은?\n{e[0]} {e[1]} {e[2]} ____ {e[3]}{e[4]}.\n({e[5]})",'to',['at'],f"{o_ok(e)} → 의문사 + to + v",'의문사 뒤를 봐요')
for e in OE[9:11]: put(B2,f"빈칸에 알맞은 말은?\n{e[0]} {e[1]} {e[2]} to ____{e[4]}.\n({e[5]})",e[3],[e[6]],f"{o_ok(e)} → to 뒤에는 v ( 원형 )",'to 뒤를 봐요')
for s,t,x in [("의문사 + to + v 는 n 용법으로 쓰인다.",1,"의문사 + to + v ⇒ n 용법"),
("의문사 + to + v 가 S 자리에 오면 '~할지는' 으로 해석한다.",1,"S 자리 ⇒ ~할지는"),
("의문사 + to + v 가 O 자리에 오면 '~할지를' 로 해석한다.",1,"O 자리 ⇒ ~할지를"),
("의문사 + to + v 는 S 자리에는 쓸 수 없다.",0,"S 자리 / O 자리 / C 자리 모두 가능"),
("know 뒤에 의문사 + to + v 를 쓸 수 있다.",1,"know · want to know · ask · wonder 뒤 ⇒ O 자리"),
("의문사 + to + v 가 S 자리에 오면 뒤에 be v 가 온다.",1,RS)]: ox(B2,s,t,x)
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{s_ok(SE[0])}",1,RS)
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{s_w1(SE[1])}",0,f"{s_ok(SE[1])} ← 뒤에 be v 가 필요해요")
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{o_ok(OE[0])}",1,RO)
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{o_w1(OE[1])}",0,f"{o_ok(OE[1])} ← 의문사 뒤에 to 가 필요해요")
ox(B2,f"다음 문장은 어법상 알맞을까요?\n{o_w2(OE[2])}",0,f"{o_ok(OE[2])} ← to 뒤에는 v ( 원형 )")
B2=B2[:35]
# ===== 3지 35
B3=[]
for i,e in enumerate(SE[4:8]): put(B3,f"빈칸에 알맞은 의문사는?\n{sb(e)}\n({e[5]})",e[0],list(other(e[0],i)),f"{s_ok(e)} → {e[5]}",'우리말 뜻을 보아요')
for i,e in enumerate(OE[4:8]): put(B3,f"빈칸에 알맞은 의문사는?\n{ob(e)}\n({e[5]})",e[2],[x.lower() for x in other(e[2].capitalize(),i+1)],f"{o_ok(e)} → {e[5]}",'우리말 뜻을 보아요')
for e in OE[:8]: put(B3,f"빈칸에 알맞은 말은?\n{e[0]} {e[1]} {e[2]} to ____{e[4]}.\n({e[5]})",e[3],[e[6],e[3]+'ing' if not e[3].endswith('e') else e[3][:-1]+'ing'],f"{o_ok(e)} → to 뒤에는 v ( 원형 )",'to 뒤를 봐요')
POS=['S 자리','O 자리','C 자리']
for e in SE[:3]+SE[12:13]: put(B3,f"{s_ok(e)}\n문장에서 '{e[0]} to {e[1]}{e[2]}' 는 어떤 자리일까요?",'주어 (S) 자리',['목적어 (O) 자리','보어 (C) 자리'],f"{e[0]} to {e[1]}{e[2]} 뒤에 be v ({e[3]}) 가 있으므로 S 자리",'뒤에 be v 가 있어요')
for e in OE[:2]+OE[12:13]+OE[10:11]: put(B3,f"{o_ok(e)}\n문장에서 '{e[2]} to {e[3]}{e[4]}' 는 어떤 자리일까요?",'목적어 (O) 자리',['주어 (S) 자리','보어 (C) 자리'],f"{e[1]} 뒤에 오므로 O 자리",'know · ask · wonder 뒤')
for i,e in enumerate(SE[8:11]): put(B3,f'"{e[5]}"\n의 영어 표현은?',f"{e[0]} to {e[1]}{e[2]}",[f"{SE[i][0]} to {SE[i][1]}{SE[i][2]}",f"{SE[i+3][0]} to {SE[i+3][1]}{SE[i+3][2]}"],f"{s_ok(e)} → {e[5]}",None)
for e in SE[3:6]: put(B3,QOK,s_ok(e),[s_w1(e),s_w3(e)],f"{s_ok(e)} → {RS}",None)
for e in OE[3:8]: put(B3,QOK,o_ok(e),[o_w1(e),o_w3(e)],f"{o_ok(e)} → {RO}",None)
B3=B3[:35]
# ===== 4지 25
B4=[]
for e in SE[:8]: put(B4,QOK,s_ok(e),[s_w1(e),s_w2(e),s_w3(e)],f"{s_ok(e)} → {RS}",None)
for e in OE[:8]: put(B4,QOK,o_ok(e),[o_w1(e),o_w2(e),o_w3(e)],f"{o_ok(e)} → {RO}",None)
for e in SE[8:12]: put(B4,f'"{e[5]}"\n에 알맞은 영어 문장은?',s_ok(e),[s_w1(e),s_w2(e),s_w4(e)],f"{s_ok(e)} → {e[5]}",None)
for e in OE[8:13]: put(B4,f'"{e[5]}"\n에 알맞은 영어 문장은?',o_ok(e),[o_w1(e),o_w2(e),o_w4(e)],f"{o_ok(e)} → {e[5]}",None)
B4=B4[:25]
# ===== 5지 25
B5=[]
for i in range(10):
    if i%2==0:
        e=SE[i%14]; bad=[s_w1,s_w2,s_w3,s_w4][(i//2)%4](e); fix=s_ok(e)
    else:
        e=OE[i%16]; bad=[o_w1,o_w2,o_w3,o_w4][(i//2)%4](e); fix=o_ok(e)
    oth=[s_ok(SE[(i+2)%14]),s_ok(SE[(i+7)%14]),o_ok(OE[(i+3)%16]),o_ok(OE[(i+9)%16])]
    put(B5,QBAD,bad,oth,f"{bad} → 틀려요. 알맞은 문장: {fix}",'틀린 문장을 하나 골라요')
for i in range(10):
    if i%2==0: e=SE[(i+4)%14]; c=s_ok(e); rule=RS
    else: e=OE[(i+5)%16]; c=o_ok(e); rule=RO
    oth=[s_w1(SE[(i+1)%14]),s_w3(SE[(i+6)%14]),o_w1(OE[(i+2)%16]),o_w3(OE[(i+7)%16])]
    put(B5,QOK,c,oth,f"{c} → {rule}",None)
for i in range(5):
    if i%2==0: e=SE[[12,13,2][i//2]]; c=s_ok(e); ko=e[5]; oth=[s_w1(e),s_w2(e),s_w4(e),o_ok(OE[i])]
    else: e=OE[13+i%3]; c=o_ok(e); ko=e[5]; oth=[o_w1(e),o_w2(e),o_w4(e),s_ok(SE[i])]
    put(B5,f'"{ko}"\n에 알맞은 영어 문장은?',c,oth,f"{c} → {ko}",None)
B5=B5[:25]
# ===== 서술형 25
W=[]
def wq(s,a,why): W.append({'q':f'{s}\n(틀린 곳을 고쳐 쓰세요)','w':1,'o':[],'a':0,'ans':[a],'e':f'{s} → 알맞은 문장: {a}  ({why})'})
for e in SE[:4]: wq(s_w1(e),s_ok(e),'S 자리에는 be v 가 필요')
for e in SE[4:7]: wq(s_w2(e),s_ok(e),'의문사 + to + v')
for e in SE[7:10]: wq(s_w3(e),s_ok(e),'to 뒤에는 v ( 원형 )')
for e in SE[10:12]: wq(s_w4(e),s_ok(e),'to + v 가 S 이면 단수')
for e in OE[:3]: wq(o_w1(e),o_ok(e),'의문사 + to + v')
for e in OE[3:6]: wq(o_w2(e),o_ok(e),'to 뒤에는 v ( 원형 )')
for e in OE[6:9]: wq(o_w3(e),o_ok(e),'의문사 + to + v 순서')
for e in OE[9:13]: wq(o_w4(e),o_ok(e),'의문사 + to + v 순서')
W=W[:25]
full=B2+B3+B4+B5+W
print(len(B2),len(B3),len(B4),len(B5),len(W),len(full))
assert (len(B2),len(B3),len(B4),len(B5),len(W))==(35,35,25,25,25),'counts'
from collections import Counter
print('dups',[q for q,c in Counter(it['q'] for it in full).items() if c>1])
for it in full:
    if it.get('w'): continue
    assert len(set(it['o']))==len(it['o']),it
    sent=[o for o in it['o'] if o.endswith('.') and len(o)>14 and '____' not in o and o.isascii()]
    h=it['q'].split('\n')[0]
    if sent and '틀린' in h:
        for k,o in enumerate(it['o']): assert (k==it['a'])==(o not in OKS),(it['q'],o)
    elif sent and '알맞은' in h and '영어' not in it['q']:
        for k,o in enumerate(it['o']): assert (k==it['a'])==(o in OKS),(it['q'],o)
    elif sent: assert it['o'][it['a']] in OKS,it
for it in full:
    if it.get('w'): assert all(a in OKS for a in it['ans']) and it['q'].split('\n')[0] not in OKS,it
json.dump(full,open('bank2.json','w'),ensure_ascii=False)
open('blind2.txt','w').write('\n'.join(f"[{i}] {it['q']}\n"+''.join(f"  {j}) {o}\n" for j,o in enumerate(it['o'])) for i,it in enumerate(full)))
print('ok')
