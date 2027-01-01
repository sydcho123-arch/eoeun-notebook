import re,os,sys,shutil,json
from PIL import Image,ImageDraw,ImageFont
# 사용법: python3 sync.py need|build|prune <반코드> "<반 이름>" "<짧은이름>" <라이브 index.html> <저장소 폴더>
# 2027-01-01부터: 앱 본체는 play.html(이름은 꼭 play.html). index.html 은 가로 틀이라 안 바꿈.
# 2026-12-09부터: <라이브 index.html> 자리에 data.js를 넘기면 저장소의 data.js만 갱신(index.html은 그대로).
#   매일 밤에는 data.js 모드가 기본. 앱 index.html을 받을 수 있을 때(4MB 이하)는 index.html 모드도 함께 돌려 게임 코드도 맞춤.
mode,code,label,short,live,repo=sys.argv[1:7]
if mode=='prune':
    # 2026-12-12 선생님 승인: 저장소 a/ 안에서 어떤 html·js·json·css에도 이름이 안 나오는 옛 파일을 정리.
    # build 다음에 돌린다. 'apply'를 붙여야 실제로 지우고, 없으면 목록만 보여 준다.
    # 안전장치: data.js가 깨졌거나, 지울 것이 a/ 파일의 40% 넘게 또는 150개 넘게 나오면 아무것도 지우지 않고 멈춘다.
    apply=len(sys.argv)>7 and sys.argv[7]=='apply'
    dj=f'{repo}/data.js'
    if not os.path.exists(dj): sys.exit('PRUNE 멈춤: data.js 없음')
    t=open(dj,encoding='utf-8').read()
    if not t.startswith('window.NB_DATA = '): sys.exit('PRUNE 멈춤: data.js 형식이 다름')
    json.loads(t[len('window.NB_DATA = '):].rstrip().rstrip(';'))
    txt=''
    for root,ds,fs in os.walk(repo):
        if '/.git' in root or root==f'{repo}/a' or root.startswith(f'{repo}/a/'): continue
        for f in fs:
            if f.endswith(('.html','.js','.json','.css','.webmanifest')):
                txt+=open(os.path.join(root,f),encoding='utf-8',errors='ignore').read()
    files=sorted(os.listdir(f'{repo}/a'))
    orph=[f for f in files if f not in txt and f.split('.')[0] not in txt]
    size=sum(os.path.getsize(f'{repo}/a/{f}') for f in orph)
    print('\n'.join(orph))
    if orph and (len(orph)>150 or len(orph)>len(files)*0.4):
        sys.exit(f'PRUNE 멈춤: 지울 것이 너무 많음 {len(orph)}/{len(files)} — 사람이 확인할 것')
    if apply:
        for f in orph: os.remove(f'{repo}/a/{f}')
    print(('PRUNED' if apply else 'WOULD_PRUNE'),len(orph),'files',round(size/1e6,1),'MB',file=sys.stderr)
    sys.exit(0)
s=open(live,encoding='utf-8').read()
ids=sorted(set(re.findall(r'/_blob/([0-9a-f]{32})',s)))
os.makedirs(f'{repo}/a',exist_ok=True)
have={os.path.splitext(f)[0]:f for f in os.listdir(f'{repo}/a')}
miss=[i for i in ids if i not in have]
if mode=='need':
    print('\n'.join(miss));print('MISSING',len(miss),file=sys.stderr);sys.exit(0)
if miss: sys.exit('missing %d: 먼저 read_asset으로 받아 a/<id>.<확장자> 로 넣기'%len(miss))
if os.path.basename(live) in ('sets.js','img.js','game.js'):  # 2026-12-14부터 index.html을 나눈 파일들
    s=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'a/'+have[m.group(1)],s)
    open(f'{repo}/'+os.path.basename(live),'w',encoding='utf-8').write(s)
    print('ok',os.path.basename(live),len(ids),'assets');sys.exit(0)
if s.startswith('window.NB_DATA = '):
    json.loads(s[len('window.NB_DATA = '):].rstrip().rstrip(';'))  # 깨진 파일이면 여기서 멈춤
    s=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'a/'+have[m.group(1)],s)
    open(f'{repo}/data.js','w',encoding='utf-8').write(s)
    print('ok data.js',len(ids),'assets');sys.exit(0)
if 'const DATA = {' in s:
    sys.exit('이 index.html에 아직 DATA가 들어 있습니다(예전 방식). data.js로 나눈 앱만 받습니다')
if "fr.src='play.html'" in s: sys.exit('index.html 은 2027-01-01부터 가로 틀입니다. 앱 본체는 play.html 을 넘기세요(틀은 저장소 것을 그대로 둠)')
PLAY=os.path.basename(live)=='play.html'  # 2027-01-01: 앱 본체가 play.html
if not PLAY: sys.exit('옛 index.html 은 더 이상 올리지 않습니다. 앱 본체 play.html 을 넘기세요 (tools/wide0101/읽기.md)')
s=re.sub(r'/_blob/([0-9a-f]{32})',lambda m:'a/'+have[m.group(1)],s)
head=f'''<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="apple-mobile-web-app-title" content="{short}">
<link rel="manifest" href="manifest.json">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="icon" href="icon-192.png">
'''
assert s.count('</title>')==1
s=s.replace('</title>','</title>\n'+head,1)
tail='''<div id="pwaTip" style="display:none;position:fixed;left:10px;right:10px;bottom:12px;z-index:2147483000;background:#2f5d50;color:#fff;border-radius:14px;padding:12px 14px 12px;font:15px/1.5 -apple-system,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.3)"><b id="pwaT" style="display:block;font-size:16px;margin-bottom:4px"></b><span id="pwaB"></span><button id="pwaX" type="button" style="position:absolute;right:8px;top:6px;border:0;background:none;color:#fff;font-size:20px">✕</button></div>
<script>(function(){try{if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(function(){})}catch(e){}
try{var ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),sa=window.navigator.standalone===true||matchMedia('(display-mode: standalone)').matches;if(sa||(window.__SH&&window.__SH.sa))return;var k=/KAKAOTALK/i.test(ua),t=document.getElementById('pwaTip'),T=document.getElementById('pwaT'),B=document.getElementById('pwaB');
if(k){T.textContent='⚠️ 카카오톡 안에서는 캐릭터·기록이 저장되지 않아요';B.innerHTML=ios?'오른쪽 아래 <b>공유(⬆) 또는 ⋯</b> → <b>Safari로 열기</b>를 누른 뒤, 홈 화면에 추가해서 써 주세요.':'오른쪽 위 <b>⋮</b> → <b>다른 브라우저로 열기</b>(크롬)를 누른 뒤, 홈 화면에 추가해서 써 주세요.'}
else if(ios){var n=0;try{n=+localStorage.getItem('pwaN')||0;localStorage.setItem('pwaN',n+1)}catch(e){}T.textContent='📲 홈 화면에 추가해서 쓰세요';B.innerHTML='아래 <b>공유(⬆)</b> 버튼 → <b>홈 화면에 추가</b> → <b>추가</b>. 그 다음부터는 바탕화면 아이콘으로 열면 캐릭터·기록이 안전하게 저장돼요.'}
else return;t.style.display='block';document.getElementById('pwaX').onclick=function(){t.style.display='none'}}catch(e){}})();</script>
'''
i=s.rfind('</body>')
s=s[:i]+tail+s[i:]
open(f'{repo}/play.html','w',encoding='utf-8').write(s)
json.dump({"name":label+" 수업 필기장","short_name":short,"start_url":"./","scope":"./","display":"standalone","background_color":"#2f5d50","theme_color":"#2f5d50","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"}]},open(f'{repo}/manifest.json','w'),ensure_ascii=False)
F='/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc'
for sz in (180,192,512):
    if os.path.exists(f'{repo}/icon-{sz}.png'): continue
    im=Image.new('RGB',(sz,sz),'#2f5d50');d=ImageDraw.Draw(im)
    d.rounded_rectangle([sz*.06,sz*.06,sz*.94,sz*.94],radius=sz*.12,outline='#c8a46a',width=max(3,sz//30))
    f=ImageFont.truetype(F,int(sz*.30),index=1)
    w=d.textbbox((0,0),short,font=f);d.text(((sz-(w[2]-w[0]))/2-w[0],(sz-(w[3]-w[1]))/2-w[1]-sz*.04),short,font=f,fill='#fff')
    f2=ImageFont.truetype(F,int(sz*.11),index=1);t='필기장';w=d.textbbox((0,0),t,font=f2)
    d.text(((sz-(w[2]-w[0]))/2-w[0],sz*.70),t,font=f2,fill='#f3d27a')
    im.save(f'{repo}/icon-{sz}.png')
open(f'{repo}/.nojekyll','w').close()
print('ok',len(ids),'assets')
