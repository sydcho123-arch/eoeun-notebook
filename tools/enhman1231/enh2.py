import sys,hashlib,os,re
# 사용: enh2.py <폴더>  (12-31 20:28 선생님 「전부 시작」) — nerf.py 대신 이것 하나만. patch.py 가 들어간 판에 씀
#  1) 4강·5강 수치 내림  2) 부여 효과 4강 1.5배·5강 2배  3) 장비 단계별 강화 비용  4) 설명서 강화 3쪽
d=sys.argv[1];H=os.path.dirname(os.path.abspath(__file__));G=d+'/game.js' if os.path.exists(d+'/game.js') else d+'/index.html';s=open(G,encoding='utf-8').read()
rd=lambda f:open(H+'/'+f,encoding='utf-8').read()
if 'function enhCost' in s: sys.exit('이미 있음')
def R(a,b,c=1):
    global s
    assert s.count(a)==c,(s.count(a),a[:90]);s=s.replace(a,b)
R(rd('man.js'),rd('man2.js'));R(rd('diff.js'),rd('diff2.js'))
R("var ENH={wp:{atk:[0,1,3,5,9,20]},hd:{def:[0,.5,1,2,3.5,6]},bd:{def:[0,.5,1,2,3.5,6]},gl:{atk:[0,.5,1,2,4,10]},bt:{agi:[0,1,1.5,2,2.5,5],luk:[0,1,1.5,2,2.5,5]}};",
  "/* 12-31 20:19 선생님: 4강·5강이 너무 세서 모든 스탯 내림 */var ENH={wp:{atk:[0,1,3,5,7.5,12.5]},hd:{def:[0,.5,1,2,3,4.5]},bd:{def:[0,.5,1,2,3,4.5]},gl:{atk:[0,.5,1,2,3,6]},bt:{agi:[0,1,1.5,2,2.3,3.5],luk:[0,1,1.5,2,2.3,3.5]}};")
R("ENH.sh={def:[0,1,2,3.5,5.5,9],blk:[0,1,2,3,4,6]}","ENH.sh={def:[0,1,2,3.5,5,7],blk:[0,1,2,3,3.5,5]}")
# 부여 효과: 4강 1.5배 · 5강 2배
R("return n>=5?2:n>=3?1.5:1}","return n>=5?2:n>=4?1.5:1}")
R("강화 +3이면 1.5배, +5면 2배 (사거리","강화 +4면 1.5배, +5면 2배 (12-31 20:25 선생님: 1.5배를 3강→4강으로) (사거리")
R("/* 강화 창: +3 · +5 안내 */","/* 강화 창: +4 · +5 안내 */")
R("if(n===3)t+=' · ✨ 부여 효과 1.5배'","if(n===4)t+=' · ✨ 부여 효과 1.5배'")
R("<b>강화 +3</b>이면 부여 효과 <b>1.5배</b>, <b>+5</b>면 <b>2배</b>","<b>강화 +4</b>면 부여 효과 <b>1.5배</b>, <b>+5</b>면 <b>2배</b>")
# 장비 단계별 비용
R("ENHSTAR=[0,50,100,200,400,800];","""ENHSTAR=[0,45,90,150,250,400];
/* 12-31 20:28 선생님: 강화 비용을 장비마다 다르게 — 1 처음 · 2 보통 · 3 중간(기준) · 4 최고급 · 5 특별한(가게에서 안 파는) 장비 */
var ENHGC=[0,[0,25,55,90,150,240],[0,35,70,120,200,320],[0,45,90,150,250,400],[0,55,110,180,300,480],[0,65,125,210,350,560]],ENHGN=['','처음 장비','보통 장비','중간 장비','최고급 장비','특별한 장비'];
function enhGr(id){var m=/^(wp|ab|hd|bd|gl|bt|sh|ah|aa|ag)([1-4])$/.exec(id||''),n;if(!m)return 5;n=+m[2];return m[1]==='wp'||m[1]==='ab'?n:n<4?[0,1,3,4][n]:5}
function enhGrN(id){return ENHGN[enhGr(id)]}
function enhCost(id,n){return ENHGC[enhGr(id)][n]}""")
R("ENHSTAR.splice(0,ENHSTAR.length,0,45,90,180,375,750)","ENHSTAR.splice(0,ENHSTAR.length,0,45,90,150,250,400)")
R("<span>⭐'+ENHSTAR[n]+'</span><span>'+n+'단계 재료","<span>⭐'+ENHGC[1][n]+'~'+ENHGC[5][n]+'</span><span>'+n+'단계 재료")
R("okS=s.pt>=ENHSTAR[nx]","cst=enhCost(it.id,nx),okS=s.pt>=cst")
R("""'">⭐'+ENHSTAR[nx]+'</span>""","""'">⭐'+cst+'</span>""")
R("if(ST().pt<ENHSTAR[n]){CH.sfx('deny');X.toast('⭐ 별이 부족해요 (⭐'+ENHSTAR[n]+' 필요)')","if(ST().pt<enhCost(id,n)){CH.sfx('deny');X.toast('⭐ 별이 부족해요 (⭐'+enhCost(id,n)+' 필요)')")
R("쓰는 것: ⭐'+ENHSTAR[n]+' · ⚡1","쓰는 것: ⭐'+enhCost(id,n)+' · ⚡1")
R("X.spend(ENHSTAR[n],'🔮 '","X.spend(enhCost(id,n),'🔮 '")
print('남은 ENHSTAR',s.count('ENHSTAR'))
open(G,'w',encoding='utf-8').write(s)
if G.endswith('index.html'): print('ok',d,'한 파일');sys.exit()
i=open(d+'/index.html',encoding='utf-8').read();h=hashlib.sha256(s.encode()).hexdigest()[:10];i,n=re.subn(r'game\.js\?v=[0-9a-f]{10}','game.js?v='+h,i);assert n>=1;open(d+'/index.html','w',encoding='utf-8').write(i);print('ok',d,h)
