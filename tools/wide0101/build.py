#!/usr/bin/env python3
# 학생 반 앱 가로 화면 (2027-01-01 선생님 20:54 「모든 반 적용」)
# 옛 index.html → play.html(본체, 이름만 바뀜 + 세 군데 더함) + index.html(가로로 돌려 주는 틀). game.js·sets.js·data.js 는 안 건드림
# 쓰는 법: python3 -I build.py <옛 index.html> <새 폴더> "<보이는 반 이름>" [git <짧은이름>]   (git = 아이폰 깃허브 주소용: 홈 화면 이름·아이콘을 틀에도 넣음)
import sys,os,re
D=os.path.dirname(os.path.abspath(__file__))+'/';src,out,name=sys.argv[1:4];git=len(sys.argv)>4 and sys.argv[4]=='git'
s=open(src,encoding='utf8').read();rd=lambda f:open(D+f,encoding='utf8').read()
assert "fr.src='play.html'" not in s and 'wide39' not in s,'이미 가로판입니다'
def R(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
v='<meta name="viewport" content="width=device-width, initial-scale=1">\n'
R(v,v+'<script>'+rd('head.js')+'</script>\n')
if git:R('if(sa)return;var k=/KAKAOTALK/','if(sa||(window.__SH&&window.__SH.sa))return;var k=/KAKAOTALK/')
i=s.rindex('</body>');s=s[:i]+'<style id="wide39">'+rd('wide.css')+'</style>\n<script>'+rd('wide.js')+'</script>\n'+s[i:]
m='<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-status-bar-style" content="default">\n<meta name="apple-mobile-web-app-title" content="%s">\n<link rel="manifest" href="manifest-2027.json">\n<link rel="apple-touch-icon" href="icon-2027-180.png">\n<link rel="icon" href="icon-2027-192.png">\n'%sys.argv[5] if git else ''
f=rd('frame.html').replace('@@TITLE@@','<title>%s 수업 필기장</title>\n'%name).replace('@@META@@',m)
os.makedirs(out,exist_ok=True);open(out+'/play.html','w',encoding='utf8').write(s);open(out+'/index.html','w',encoding='utf8').write(f);print(name,'git' if git else '',len(s),len(f))
