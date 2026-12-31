"""금요일 QR 백업에서 학생이 틀린 문제를 글로 뽑기 (오답노트 12-31)
사용: python3 wrong_list.py <반 저장소 폴더, 예 /home/claude/eoeun-m1a> <백업 json>  → 섹터별·대기 문제 목록(JSON) 출력
먼저 eoeun-tools/rank/qrtool.py read 로 QR 사진을 백업 json 으로 만든 뒤 사용. 기록 칸 = s.wn {w,s,k,c}
변형 문제를 넣을 때: 앱 sets.js 의 window.ONVAR = {"세트:번호":[문제,…]} (문제 모양은 세트와 같음) → 오답노트 판에 먼저 섞여 나옴"""
import sys,json,os,http.server,threading,functools
from playwright.sync_api import sync_playwright
repo,bk=sys.argv[1:3];o=json.load(open(bk,encoding='utf-8'));wn=o['s'].get('wn') or {'w':'','s':[]}
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
    def do_GET(s):
        if s.path.startswith('/sets.js'):
            t=open(repo+'/sets.js',encoding='utf-8').read().replace('window.__qzTabRender=tabRender;','window.__on={p:onParse,i:onItem};window.__qzTabRender=tabRender;',1).encode()
            s.send_response(200);s.send_header('Content-Type','text/javascript; charset=utf-8');s.end_headers();s.wfile.write(t);return
        super().do_GET()
S=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(H,directory=repo));threading.Thread(target=S.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto(f'http://127.0.0.1:{S.server_port}/index.html');g.wait_for_function('()=>window.__on',timeout=30000)
    f=lambda t:g.evaluate("t=>__on.p(t).map(r=>{const i=__on.i(r)||{};return {ref:r,q:i.q,o:i.o,ans:i.w?i.ans:(i.m||[i.a]).map(k=>(i.o||[])[k]),e:i.e}})",t)
    print(json.dumps({'반':o['c'],'이름':o['s'].get('nm'),'섹터':{str(x[0]):f(x[1]) for x in wn['s']},'모으는 중':f(wn['w'])},ensure_ascii=False,indent=1));b.close()
