/* 전체 검사: 모든 정답 문장의 모양 검사 + 학생이 쓸 만한 변형 채점 + 콤마·시제·단어 빠짐은 오답인지 */
const B=require('./build.js'),G=require('./grade.js'),fs=require('fs');let N=0,bad=0,T=0;const P={};
for(const f of fs.readdirSync(__dirname+'/src')){const I=B.load(__dirname+'/src/'+f);const seen={};let c={};I.forEach(it=>{c[it.l]=(c[it.l]||0)+1;if(seen[it.k])console.log('겹침',f,it.k);seen[it.k]=1;if(it.h.some(h=>!h))console.log('빈 힌트',it.k);
 const all=[...new Set(it.a.flatMap(G.mkExp).map(x=>x.replace(/\s+/g,' ').replace(/ ([.,?])/g,'$1').trim()))];T+=all.length;
 all.forEach(x=>{const w=x.toLowerCase();if(/\ba [aeiou]/.test(w)&&!/\ba (use|uni|one)/.test(w)||/\ban [^aeiouh]/.test(w)||/\b(\w+) \1\b/.test(w)&&!/that that|had had/.test(w)||/,,|, ,|\.\./.test(w)||/[{}|~#@%&;=\/]/.test(w)||/\bto (to|a|the)\b [a-z]+ (to|the)\b/.test(w)&&0){P[f]=(P[f]||0)+1;if(P[f]<12)console.log('모양',f,x)}});
 const pick=all.length>40?all.filter((_,i)=>i%Math.ceil(all.length/40)===0):all;
 pick.forEach(x=>{const V=[x,x.toLowerCase().replace(/[.?]/g,''),x.toUpperCase()+'  ',x.replace(/ /,''),x.replace(/ /g,''),x.replace(/ /g,'  '),x.replace(/,/g,' ,'),x.replace(/, /g,','),x.replace(/,/g,'，').replace(/\./g,'!'),x.replace(/\b(do|does|did|is|are|was|were|could|should|must) not\b/gi,"$1n’t").replace(/\bcan not\b/gi,'cannot').replace(/\bwill not\b/gi,"won't"),x.replace(/\bcan not\b/gi,"can’t").replace(/\b(I) am\b/gi,"$1'm").replace(/\b(he|she|it|that) is\b/gi,"$1's").replace(/\b(they|we|you) are\b/gi,"$1're").replace(/\b(I|you|he|she|it|we|they) will\b/gi,"$1'll"),x.replace(/(Tom|Mina|Syd|dream|plan|name|teacher|store|movie) is\b/g,"$1's")];
  V.forEach(v=>{N++;if(G.mkOk(it,v)!==1){bad++;if(bad<20)console.log('억울',it.k,'|',v)}});
  if(/,/.test(x)){const n=x.replace(/,/g,'');N++;const r=G.mkOk(it,n);if(r===0){bad++;console.log('콤마표시 안됨',n)}}
  else{const w=x.split(' ');if(w.length>4){const y=[...w];y[Math.floor(w.length/2)]+=',';N++;const r=G.mkOk(it,y.join(' '));if(r===0){bad++;console.log('콤마표시 안됨',y.join(' '))}}}});
 const w=it.z.split(' ');for(let i=0;i<w.length;i++){const y=w.filter((_,k)=>k!==i).join(' ');if(G.mkOk(it,y)===1&&!all.map(q=>G.mkNz(q)[0]).includes(G.mkNz(y)[0])){bad++;console.log('빠졌는데 정답',y)}}
 });console.log(f,I.length,JSON.stringify(c))}

const mix=x=>x;console.log('정답 문장 모두',T,'· 채점 시험',N,'· 어긋남',bad);
