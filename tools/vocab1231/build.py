#!/usr/bin/env python3
# 단어 문제 만들기: python3 build.py src/g1l4.txt out/g1l4.json   (형식은 src/g1l4.txt 참고)
import sys,json,random,re,collections
src,out=sys.argv[1:3];rnd=random.Random('vo'+src)
L=[l.rstrip('\n') for l in open(src,encoding='utf-8') if l.strip()]
V=[];Q=collections.defaultdict(list);NX=[];bad=[];title=''
POS={'v':'동사','n':'명사','adj':'형용사','adv':'부사','phr':'표현'}
for l in L:
    if l.startswith('#title '):title=l[7:];continue
    if l.startswith('#not '):NX.append(set(l[5:].split()));continue
    if l[0]=='#':continue
    p=[x.strip() for x in l.split('|')]
    if p[0]=='V':
        if len(p)!=5 or p[2] not in POS:bad.append(l);continue
        V.append(p[1:]);continue
    if p[0]=='W':
        if len(p)!=4:bad.append(l);continue
        Q['W'].append((p[1],p[2].split(';'),p[3]));continue
    if p[0]=='R':
        if len(p)!=4 or len(p[2].split(';'))!=4:bad.append(l);continue
        Q['R'].append((p[1],[x.strip() for x in p[2].split(';')],p[3]));continue
    if len(p)!=5 or len(p[3].split(';'))!=4:bad.append(l);continue
    Q[p[0]].append((p[1],p[2],[x.strip() for x in p[3].split(';')],p[4]))
if bad:print('형식 틀림',*bad,sep='\n');sys.exit(1)
HD={'S':'밑줄 친 말과 뜻이 가장 비슷한 것은?','A':'밑줄 친 말과 뜻이 반대인 것은?','T':'빈칸에 들어갈 말로 가장 알맞은 것은?','B':'빈칸에 들어갈 말로 가장 알맞은 것은?'}
RQ=['다음 중 두 단어의 관계가 나머지와 다른 하나는?','짝지어진 두 단어의 관계가 나머지 넷과 다른 것은?']
items=[]
def add(t,q,ans,w,e,**k):
    o=[ans]+list(w)
    if len(o)!=5 or len(set(x.lower() for x in o))!=5:bad.append((t,q,o))
    rnd.shuffle(o);items.append(dict(q=q,o=o,a=o.index(ans),e=e,x=t,**k))
for t in 'PG':
    for q,a,w,e in Q[t]:add(t,q if '____' not in q else '빈칸에 알맞은 형태는?\n'+q,a,w,e,z=1)
for t in 'SATB':
    for q,a,w,e in Q[t]:
        if t in 'SA' and '{{' not in q:bad.append(q)
        if t in 'TB' and q.count('____')!=1:bad.append(q)
        add(t,HD[t]+'\n'+q,a,w,e,**({'s':'교과서'} if t=='T' else {}))
for i,(a,w,e) in enumerate(Q['R']):add('R',RQ[i%2],a,w,e)
# 영영풀이 — 오답은 같은 품사에서. 헷갈릴 수 있는 짝(#not a b)은 빼기
nd=250-len(items);ne=max(12,nd*2//5);nd-=ne
def pool(w):
    c=[v for v in V if v[1]==w[1] and v[0]!=w[0] and not any(w[0] in n and v[0] in n for n in NX)]
    if len(c)<4:c+=[v for v in V if v[1]!=w[1] and v not in c and not any(w[0] in n and v[0] in n for n in NX)][:4-len(c)] if 0 else []
    return c
if nd>len(V) or ne>len(V) or nd<0:sys.exit(f'단어가 모자람: 영영풀이 {nd}+{ne}, 단어 {len(V)}')
for w in rnd.sample(V,nd):
    c=pool(w)
    if len(c)<4:bad.append(('풀이 오답 모자람',w[0]));continue
    add('D','다음 영영풀이에 알맞은 단어는?\n“'+w[2]+'”',w[0],[v[0] for v in rnd.sample(c,4)],w[0]+' = '+w[3])
for w in rnd.sample(V,ne):
    c=pool(w)
    if len(c)<4:bad.append(('풀이 오답 모자람',w[0]));continue
    add('E','단어 '+w[0]+'의 영영풀이로 알맞은 것은?',w[2],[v[2] for v in rnd.sample(c,4)],w[0]+' = '+w[3])
for q,a,e in Q['W']:
    b='____' in q
    if '{{' not in q:bad.append(q)
    h='' if len(a)<2 else ' ('+', '.join(a[1:5])+' 등도 정답)'
    items.append(dict(q=('밑줄 친 말과 뜻이 통하도록 빈칸에 알맞은 단어를 쓰세요.' if b else '밑줄 친 말과 뜻이 같은 단어를 쓰세요.')+' (힌트: '+a[0][0]+'로 시작하는 단어)\n'+q,w=1,o=[],a=0,ans=a,e=e+h,x='W'))
# 검사
K=collections.Counter((i['q'],'/'.join(sorted(i['o']))) for i in items);bad+=[('같은 문제',k) for k,n in K.items() if n>1]
SY=collections.defaultdict(set)
for q,a,e in Q['W']:
    for x in a:SY[x.lower()]|={y.lower() for y in a}
for i in items:
    if i['x'] in 'TB':
        a=i['o'][i['a']].lower();c=[o for o in i['o'] if o.lower()!=a and o.lower() in SY[a]]
        if c:print('비슷한 말 오답 확인:',i['q'].split('\n')[1],a,c)
c=collections.Counter(i['x'] for i in items);n=len(items)-c['W']
print(title,dict(c),'객관식',n,'주관식',c['W'],'정답 자리',sorted(collections.Counter(i['a'] for i in items if i['x']!='W').items()))
if bad or n!=250 or c['W']!=50:print('!!!! 고칠 것',*bad,sep='\n');sys.exit(1)
json.dump(items,open(out,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print('통과',out)
