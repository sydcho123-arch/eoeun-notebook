#!/usr/bin/env python3
# 단어 문제 만들기 v2: python3 build.py src/g1l5.txt out/g1l5.json
# V|단어|품사|영영풀이|뜻|살짝 틀린 풀이   Y|go went gone;…(동사 변화)   K|관계|a - b;…   #not a b c(풀이가 헷갈리는 단어)
# P·G·S·A·T·B|문제|정답|오답4(;)|해설   R|다른 쌍|나머지 넷|해설   W|문장|정답들(;)|해설
import sys,json,random,re,collections,os
src,out=sys.argv[1:3];rnd=random.Random('v2'+os.path.basename(src))
L=[l.rstrip('\n') for l in open(src,encoding='utf-8') if l.strip()]
V=[];Q=collections.defaultdict(list);NX=[];bad=[];warn=[];title='';Y=[];K=collections.OrderedDict()
for l in L:
    if l.startswith('#title '):title=l[7:];continue
    if l.startswith('#not '):NX.append(set(l[5:].split()));continue
    if l[0]=='#':continue
    p=[x.strip() for x in l.split('|')]
    if p[0]=='V':
        if len(p) not in(5,6) or p[2] not in('v','n','adj','adv'):bad.append(l);continue
        V.append(p[1:]+['']*(6-len(p)));continue
    if p[0]=='Y':
        for t in p[1].split(';'):
            t=t.split()
            if len(t)!=3:bad.append(l);continue
            Y.append(t)
        continue
    if p[0]=='K':
        K.setdefault(p[1],[]).extend(x.strip() for x in p[2].split(';'));continue
    if p[0]=='W':
        if len(p)!=4:bad.append(l);continue
        Q['W'].append((p[1],p[2].split(';'),p[3]));continue
    if p[0]=='R':
        if len(p)!=4 or len(p[2].split(';'))!=4:bad.append(l);continue
        Q['R'].append((p[1],[x.strip() for x in p[2].split(';')],p[3]));continue
    if len(p)!=5 or len(p[3].split(';'))!=4 or p[0] not in 'PGSATB':bad.append(l);continue
    Q[p[0]].append((p[1],p[2],[x.strip() for x in p[3].split(';')],p[4]))
if bad:print(src,'형식 틀림',*bad,sep='\n');sys.exit(1)
HD={'S':'밑줄 친 말과 뜻이 가장 비슷한 것은?','A':'밑줄 친 말과 뜻이 반대인 것은?','T':'빈칸에 들어갈 말로 가장 알맞은 것은?','B':'빈칸에 들어갈 말로 가장 알맞은 것은?'}
RQ=['다음 중 두 단어의 관계가 나머지와 다른 하나는?','짝지어진 두 단어의 관계가 나머지 넷과 다른 것은?']
items=[];SEEN=set()
def add(t,q,ans,w,e,**k):
    o=[ans]+list(w);key=(q,tuple(sorted(o)))
    if len(o)!=5 or len(set(x.lower() for x in o))!=5:bad.append((t,q,o))
    if key in SEEN:return False
    SEEN.add(key);rnd.shuffle(o);items.append(dict(q=q,o=o,a=o.index(ans),e=e,x=t,**k));return True
def n(t):return sum(i['x']==t for i in items)
for t in 'PG':
    for q,a,w,e in Q[t]:add(t,q if '____' not in q else '빈칸에 알맞은 형태는?\n'+q,a,w,e)
# ── 동사 변화 자동 ──
def rg(v):return v+'d' if v.endswith('e') else v[:-1]+'ied' if v.endswith('y') and v[-2] not in 'aeiou' else v+'ed'
IRD={'get','sit','run','swim','put','cut','begin','win','hit','forget','set','let','shut','dig','quit'}
def dbl(v,p):return v in IRD or (p==v+v[-1]+'ed')
def ing(v,p):
    if v in('lie','die','tie'):return v[:-2]+'ying'
    if dbl(v,p):return v+v[-1]+'ing'
    if v.endswith('e') and not v.endswith(('ee','oe','ye')) and v!='be':return v[:-1]+'ing'
    return v+'ing'
def bad3(y):
    v,p,q=y;r=[]
    if rg(v)!=p and p!=v+v[-1]+'ed':
        if p!=q and v not in('get','show','prove','hide','bite','forget','beat','wake'):r+=[(v,p,p)]*2
        if p!=q and q!=v and v not in('show','prove'):r.append((v,q,q))
        r.append((v,rg(v),rg(v)))
    elif p==v+v[-1]+'ed':r.append((v,v+'ed',v+'ed'))
    elif v.endswith('y') and v[-2] not in 'aeiou':r.append((v,v+'ed',v+'ed'))
    elif v.endswith('y'):r.append((v,v[:-1]+'ied',v[:-1]+'ied'))
    return r
def badi(y):
    v,p,q=y;g=ing(v,p)
    if dbl(v,p):return v+'ing'
    if v in('lie','die','tie'):return v+'ing'
    if v.endswith('e') and g==v[:-1]+'ing':return v+'ing'
    if re.search(r'[^aeiou][aeiou]{1,2}[tnpdrlk]$',v):return v+v[-1]+'ing'
    if v.endswith('y'):return v[:-1]+'ing'
    return None
J=' - '.join
if Y:
    Bd=[y for y in Y if bad3(y)];g=0
    while n('P')<16 and g<400:
        g+=1
        if n('P')%2:
            y=rnd.choice(Bd);b=rnd.choice(bad3(y));ot=rnd.sample([z for z in Y if z!=y],4)
            add('P','다음 중 동사의 변화가 잘못 짝지어진 것은?',J(b),[J(z) for z in ot],f'{y[0]}의 알맞은 변화는 {J(y)}')
        else:
            y=rnd.choice([z for z in Y if z[1]!=rg(z[0])] or Y);ot=rnd.sample([z for z in Bd if z!=y],4)
            add('P','다음 중 동사의 변화가 바르게 짝지어진 것은?',J(y),[J(rnd.choice(bad3(z))) for z in ot],'알맞은 변화: '+', '.join(J(z) for z in [y]+ot[:2])+' …')
    while n('P')<22 and g<900:
        g+=1;S1=[y for y in Y if y[1]==y[2] and y[1]!=rg(y[0]) and y[1]!=y[0]];D1=[y for y in Y if y[1]!=y[2]]
        k=n('P')%3
        if k==0 and len(D1)>0 and len(S1)>3:
            y=rnd.choice(D1);add('P','다음 중 과거형과 p.p.의 모양이 서로 다른 동사는?',y[0],[z[0] for z in rnd.sample(S1,4)],J(y)+'. 나머지는 과거형과 p.p.가 같다.')
        elif k==1 and len(D1)>3 and S1:
            y=rnd.choice(S1);add('P','다음 중 과거형과 p.p.의 모양이 서로 같은 동사는?',y[0],[z[0] for z in rnd.sample(D1,4)],J(y)+'. 나머지는 과거형과 p.p.가 다르다.')
        else:
            y=rnd.choice(Bd);b=bad3(y)[-1];add('P','다음 중 동사의 과거형이 잘못된 것은?',b[0]+' - '+b[1],[z[0]+' - '+z[1] for z in rnd.sample([z for z in Y if z!=y],4)],f'{y[0]}의 과거형은 {y[1]}이다. {J(y)}')
    Bi=[y for y in Y if badi(y)];g=0
    while n('G')<14 and g<400:
        g+=1
        if n('G')%2:
            y=rnd.choice(Bi);add('G','다음 중 동사의 -ing형이 잘못된 것은?',y[0]+' - '+badi(y),[z[0]+' - '+ing(z[0],z[1]) for z in rnd.sample([z for z in Y if z!=y],4)],f'{y[0]}의 -ing형은 {ing(y[0],y[1])}이다.')
        else:
            y=rnd.choice(Bi);ot=rnd.sample([z for z in Bi if z!=y],4);add('G','다음 중 동사의 -ing형이 바르게 짝지어진 것은?',y[0]+' - '+ing(y[0],y[1]),[z[0]+' - '+badi(z) for z in ot],'알맞은 형태: '+', '.join(ing(z[0],z[1]) for z in [y]+ot))
for t in 'SATB':
    for q,a,w,e in Q[t]:
        if t in 'SA' and '{{' not in q:bad.append(q)
        if t in 'TB' and q.count('____')!=1:bad.append(q)
        add(t,HD[t]+'\n'+q,a,w,e)
for i,(a,w,e) in enumerate(Q['R']):add('R',RQ[i%2],a,w,e)
# ── 관계 자동 ── 네 쌍은 같은 관계, 하나만 다른 관계
NM={'유의어':'유의어(비슷한 말)','반의어':'반의어(반대말)'}
CL=[('명사 - 형용사','동사 - 명사'),('동사 - 명사','동사 - 사람')]# 서로 헷갈릴 수 있어 같이 쓰지 않음
if K:
    big=[k for k in K if len(K[k])>=4];g=0;used=collections.Counter()
    while n('R')<26 and g<3000:
        g+=1;m=rnd.choice(big);o=rnd.choice([k for k in K if k!=m and (k,m) not in CL and (m,k) not in CL])
        HP=[x for x in [('유의어','반의어'),('반의어','유의어'),('형용사 - 부사','명사 - 형용사'),('명사 - 형용사','형용사 - 부사'),('원급 - 비교급','동사 - 사람'),('동사 - 사람','원급 - 비교급'),('유의어','동사 - 명사'),('동사 - 명사','유의어'),('원형 - 과거형','단수 - 복수'),('반의어','형용사 - 부사')] if x[0] in big and x[1] in K]
        if HP and g<1500 and rnd.random()<.65:m,o=rnd.choice(HP)
        a=min(rnd.sample(K[o],min(4,len(K[o]))),key=lambda x:used[x]);w=sorted(rnd.sample(K[m],len(K[m])),key=lambda x:used[x])[:4]
        W0=[x for p in [a]+w for x in p.split(' - ')]
        if len(set(W0))<10 or used[a]>=2:continue
        if add('R',RQ[n('R')%2],a,w,f"{a}는 「{NM.get(o,o)}」, 나머지는 「{NM.get(m,m)}」 관계이다."):
            used[a]+=1
            for x in w:used[x]+=1
def ok(w,v):return v[0]!=w[0] and not any(w[0] in s and v[0] in s for s in NX)
# ── 영영풀이 짝 (12-31 17:52 선생님) ── 한두 군데만 살짝 틀리게
VX=[v for v in V if v[4]]
if VX:
    if len(VX)<24:bad.append(('틀린 풀이 모자람',len(VX)))
    cu=collections.Counter()
    ww=rnd.sample(VX,10)
    for w in ww:
        c=sorted(rnd.sample([v for v in V if v[0]!=w[0]],len(V)-1),key=lambda v:cu[v[0]])[:4]
        for v in c:cu[v[0]]+=1
        add('X','단어와 영영풀이가 잘못 짝지어진 것은?',w[0]+' : '+w[4],[v[0]+' : '+v[2] for v in c],f'{w[0]}({w[3]}) = {w[2]}')
    for w in rnd.sample([v for v in V if v not in ww],10):
        c=sorted(rnd.sample([v for v in VX if v[0]!=w[0]],len(VX)-(w in VX)),key=lambda v:cu['x'+v[0]])[:4]
        for v in c:cu['x'+v[0]]+=1
        add('X','단어와 영영풀이가 바르게 짝지어진 것은?',w[0]+' : '+w[2],[v[0]+' : '+v[4] for v in c],f'{w[0]} = {w[3]}. 나머지 풀이는 한 군데씩 틀렸다.')
nd=250-len(items);ne=nd*2//5;nd-=ne
def pool(w):
    c=[v for v in V if v[1]==w[1] and ok(w,v)]
    if len(c)<4:c+=rnd.sample([v for v in V if v[1]!=w[1] and ok(w,v)],4-len(c)) if w[1]=='adv' else []
    return c
if nd<4 or nd>len(V) or ne>len(V):bad.append(f'영영풀이 수 이상 {nd}+{ne}, 단어 {len(V)}')
else:
    od=sorted(rnd.sample(V,len(V)),key=lambda v:v[0] in {i['o'][i['a']].split(' : ')[0] for i in items if i['x']=='X'})
    for w in od[:nd]:
        c=pool(w)
        if len(c)<4:bad.append(('풀이 오답 모자람',w[0]));continue
        add('D','다음 영영풀이에 알맞은 단어는?\n“'+w[2]+'”',w[0],[v[0] for v in rnd.sample(c,4)],w[0]+' = '+w[3])
    for w in od[::-1][:ne]:
        c=pool(w)
        if len(c)<4:bad.append(('풀이 오답 모자람',w[0]));continue
        add('E','단어 '+w[0]+'의 영영풀이로 알맞은 것은?',w[2],[v[2] for v in rnd.sample(c,4)],w[0]+' = '+w[3])
for q,a,e in Q['W']:
    b='____' in q
    if '{{' not in q:bad.append(q)
    h='' if len(a)<2 else ' ('+', '.join(a[1:5])+' 등도 정답)'
    items.append(dict(q=('밑줄 친 말과 뜻이 통하도록 빈칸에 알맞은 단어를 쓰세요.' if b else '밑줄 친 말과 뜻이 같은 단어를 쓰세요.')+' (힌트: '+a[0][0]+'로 시작하는 단어)\n'+q,w=1,o=[],a=0,ans=a,e=e+h,x='W'))
# ── 검사 ──
SY=collections.defaultdict(set)
for q,a,e in Q['W']:
    for x in a:SY[x.lower()]|={y.lower() for y in a}
for p in K.get('유의어',[]):
    a,b=p.lower().split(' - ');SY[a].add(b);SY[b].add(a)
for i in items:
    if i['x'] in 'TBS':
        a=i['o'][i['a']].lower();c=[o for o in i['o'] if o.lower()!=a and o.lower() in SY[a]]
        if c:print('  확인:',i['q'].split('\n')[1],'|',a,c)
    if i['x']=='A':
        u=re.search(r'\{\{(.*?)\}\}',i['q'])[1].lower()
        if u in [o.lower() for o in i['o']]:bad.append(('보기에 밑줄 단어',i['q']))
qq=collections.Counter(i['q'] for i in items if i['x'] in 'SATBW')
bad+=[('같은 문장',k) for k,v in qq.items() if v>1]
ab=collections.Counter(i['o'][i['a']].lower() for i in items if i['x'] in 'TB')
if [k for k,v in ab.items() if v>4]:print('  빈칸 정답이 5번 넘게:',[k for k,v in ab.items() if v>4])
c=collections.Counter(i['x'] for i in items);N=len(items)-c['W']
print(title,dict(c),'객관식',N,'주관식',c['W'],'자리',[x[1] for x in sorted(collections.Counter(i['a'] for i in items if i['x']!='W').items())])
if bad or N!=250 or c['W']!=50:print('!!!! 고칠 것',*bad,sep='\n');sys.exit(1)
json.dump(items,open(out,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print('통과',out)
