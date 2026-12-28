// 새/옛 sets.js 채점 비교
const fs=require('fs');const c=process.argv[2],dir=process.argv[3];
let src=fs.readFileSync('/home/claude/chk/run.js','utf8');src=src.slice(0,src.indexOf('let tot=0'));
src=src.replace("const A=process.argv.slice(2);","").replace("const fs=require('fs'),A=process.argv.slice(2);","const A=['"+dir+"/"+c+"/sets.js','"+c+"'];");
if(!/const A=\[/.test(src))throw 'x';
src=src.replace(/^/,"const fs=require('fs');");
src+=`;{const m=s.match(/var __FA=(\\{.*\\});\\n/);global.__FA=m?JSON.parse(m[1]):{}}`;
const J=JSON.parse(fs.readFileSync('fa.json','utf8'));
src+=`
let ok=0,no=[],wr=[],reg=0,tot=0;
const norm=q=>String(q).replace(/_{4,}/g,"___").replace(/\\s*\\n?\\(틀린 곳을 고쳐 쓰세요\\)\\s*$/,"");
const FA=J.FA[c];const seen=new Set();
SETS.forEach(S=>(S.items||[]).forEach(it=>{if(!it.w)return;tot++;it.ans.forEach(a=>{if(!chkQ(it,a))reg++});const e=FA[norm(it.q)];if(!e)return;seen.add(norm(it.q));e.forEach(v=>{chkQ(it,v)?ok++:no.push(v)});
 e.forEach(v=>{const w=v.split(' ');for(const x of [w.slice(1).join(' '),w[0]+' x '+w.slice(1).join(' ')])if(chkQ(it,x))wr.push([it.q,x])});if(chkQ(it,it.q))wr.push([it.q,'문제 그대로'])}));
if(c=='e5b'){let suf='';for(const l of fs.readFileSync('src5b.txt','utf8').trim().split('\\n')){if(l[0]=='@'){suf={'@NL':'\\n(틀린 곳을 고쳐 쓰세요)','@SP':' (틀린 곳을 고쳐 쓰세요)','@':''}[l];continue}
 const [q,a]=l.split('|');const it={q:q+suf,w:1,ans:[a]};tot++;if(!chkQ(it,a))reg++;const e=FA[norm(it.q)];if(!e){no.push('키없음 '+q);continue}seen.add(norm(it.q));e.forEach(v=>chkQ(it,v)?ok++:no.push(v));if(chkQ(it,q))wr.push([q,'그대로'])}}
console.log(c,'서술형',tot,'원래정답 거부',reg,'새정답 인정',ok,'거부',no.length,no.slice(0,50).join(' | '),'틀린답 인정',JSON.stringify(wr),'못찾은키',Object.keys(FA).filter(k=>!seen.has(k)));
`;
if(c=='e5b')src+=`for(const [q,a,v] of [["A: Does she live here?\\nB: Yes, she ( ).\\n( ) 안에 알맞은 말을 쓰세요.","does","Yes, she does."],["A: Do they live here?\\nB: No, they ( ).\\n( ) 안에 알맞은 말을 쓰세요.","don't","No, they don't."],["A: Does Syd read a book?\\nB: No, he ( ).\\n( ) 안에 알맞은 말을 쓰세요.","doesn't","No, he doesn't."],["My friends ( ) hungry.\\n(나의 친구들은 배고팠다.)\\n( ) 안에 알맞은 beⓥ 를 쓰세요.","were","My friends were hungry."],["다음 문장을 부정문으로 바꿔 쓰세요. ( )\\nThey live here.","They don't live here.","They do not live here."],["다음 문장을 부정문으로 바꿔 쓰세요. ( )\\nHe wants a pen.","He doesn't want a pen.","He does not want a pen."]])console.log('  ',v,chkQ({q,w:1,ans:[a]},v),chkQ({q,w:1,ans:[a]},'No, '+a))`;
new Function('require','process','console','J','c',src)(require,process,console,J,c);
