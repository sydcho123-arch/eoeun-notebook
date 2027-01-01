# patch.py <sets.js>  2027-01-01 17:31 선생님: 서술형 채점 — 이름·명사+'s(=is) 정답, 'd have = would have, 「줄여 쓰세요」는 줄인 답만 정답
import sys
f=sys.argv[1];s=open(f,encoding='utf-8').read()
if 'NS0101' in s: sys.exit('이미 있음')
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
R('.replace(/\'ll\\b/g," will").replace(/\\b(it|he|she|','.replace(/\'ll\\b/g," will").replace(/\'d have\\b/g," would have").replace(/\\b(it|he|she|')
R('var x=nz(v);if(!x)return false;return A.some(function(a){return nz(a)===x})}',
  'var x=nz(v);if(!x)return false;/* NS0101: Syd\'s happy = Syd is happy (정답과 똑같아질 때만이라 「~의」와 안 섞임) */var X=[x],P=x.split("\'s "),k=P.length-1;if(k>0&&k<5)for(var b=1;b<(1<<k);b++){var t=P[0],g=1;for(var q=0;q<k;q++){var y=(b>>q)&1;if(y&&/[sxz]$/.test(P[q]))g=0;t+=(y?" is ":"\'s ")+P[q+1]}if(g)X.push(t)}return A.some(function(a){return X.indexOf(nz(a))>=0})}')
R('if(!chkW(v,A))return false;','if(!chkW(v,A))return false;/* 「줄여 쓰세요」는 줄인 답만 */if(/줄여 쓰|줄임말로/.test(it.q)&&it.ans.every(function(a){return/\'/.test(a)})&&!/[\'\\u2018\\u2019\\u00b4`\\uff07]/.test(v))return false;')
open(f,'w',encoding='utf-8').write(s)
