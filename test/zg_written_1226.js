const fs=require('fs');const s=fs.readFileSync('out/m1c/sets.js','utf8');const i=s.indexOf('function chkW(');let l=s.slice(i,s.indexOf('\n',i));eval(l+';global.chkW=chkW');let n=0;
for(const b of 'to con rp what wh form mv'.split(' '))for(const x of JSON.parse(fs.readFileSync('bank/'+b+'.json')))if(x.w){n++;for(const a of x.ans)if(!chkW(a+' ',x.ans))console.log('거절',b,a);if(!x.H&&chkW(x.q,x.ans))console.log('틀린 문장이 통과',b,x.q);const L=x.q.split('\n').pop();if(x.T&&chkW(L,x.ans))console.log('통과',L)}
console.log('서술형',n,'개 채점 확인')
