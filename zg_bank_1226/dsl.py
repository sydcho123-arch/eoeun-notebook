import json,random,re
class Bank:
    def __init__(s,name): s.name=name;s.L=[];s.r=random.Random(name)
    def M(s,q,opts,e,h=None):            # opts[0] 이 정답 → 섞음
        o=opts[:];c=o[0];s.r.shuffle(o);s._a(q,o,o.index(c),e,h)
    def F(s,q,opts,a,e,h=None):
        if opts[0].endswith('개'): s._a(q,opts,a,e,h)  # 개수는 순서 고정
        else:
            c=opts[a];o=opts[:];s.r.shuffle(o);s._a(q,o,o.index(c),e,h)
    def _a(s,q,o,a,e,h):
        n=q.count('___')
        if n>1:
            if all(len(x.split(' – '))==n for x in o): o=[x.replace(' – ',' / ') for x in o]
            else: q=q.replace('___','(      )')
        d={"q":q,"o":o,"a":a,"e":e}
        if h:d["h"]=h
        s.L.append(d)
    def W(s,q,ans,e,H=1,T=0):
        d={"q":q,"w":1,"o":[],"a":0,"ans":ans if isinstance(ans,list) else [ans],"e":e}
        if H:d["H"]=1
        if T:d["H"]=1;d["T"]=1
        s.L.append(d)
    def save(s):
        import collections
        c=collections.Counter('w' if x.get('w') else len(x['o']) for x in s.L);print(s.name,len(s.L),dict(c))
        seen=set()
        for x in s.L:
            k=x['q']+'|'.join(x['o']);assert k not in seen,('중복',x['q']);seen.add(k)
            assert len(set(x['o']))==len(x['o']),('보기 중복',x['q'],x['o'])
            for o in x['o']: assert not o.startswith(('O ','X ')),o
            assert not re.search('[①-⑤]|번째 보기|첫 번째 문장',x['e']),x['e']
            assert '____' not in x['q'],x['q']
            if x.get('w'): assert x['ans'] and all(x['ans'])
        json.dump(s.L,open(s.name+'.json','w'),ensure_ascii=False,separators=(',',':'))
