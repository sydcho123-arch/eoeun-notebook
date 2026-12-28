import re,hashlib,os,sys
ONE="function one1(id){var d=(CH.ITEMDB&&CH.ITEMDB[id])||{};return !!(d.slot||d.hid||d.hsell||/^enh/.test(id)||(CH.gradeOf&&CH.gradeOf(id)))}CH.one1=one1;"
R=[
("/* 회복약·약초 계열은 한 칸에 10개까지 (2026-11-20 #4) */","/* 12-29 00:20 선생님: 약초·회복약·장비 모두 같은 것은 한 칸에 99개까지. 장비·강화의 물약·보스 아이템(one1)은 「전부」 없이 1개씩 다룸 */"),
("function stk(id){var d=CH.ITEMDB&&CH.ITEMDB[id];if(d&&!d.slot&&(/^potion/.test(id)||d.heal||/약초/.test(d.nm||'')))return 10;return d&&(d.tier||d.mat)&&!d.slot?99:STK}CH.stk=stk;","function stk(id){return CH.ITEMDB&&CH.ITEMDB[id]?99:STK}CH.stk=stk;"+ONE),
("if(w._mg!==6){w._mg=6;","if(w._mg!==7){w._mg=7;"),
("""<button type="button" data-wq="all">전부</button>':'')+""","""'+(one1(sit.id)?'':'<button type="button" data-wq="all">전부</button>'):'')+"""),
("같은 물건은 한 칸에 숫자로 쌓여요.","같은 물건은 한 칸에 99개까지 쌓여요."),
("if(c.checked)SELL[id]=cnt[id];else delete SELL[id];re()","if(c.checked)SELL[id]=CH.one1(id)?1:cnt[id];else delete SELL[id];re()"),
("ord.forEach(function(id){if(!(CH.ITEMDB[id]||{}).hsell)SELL[id]=cnt[id]})","ord.forEach(function(id){if(!(CH.ITEMDB[id]||{}).hsell)SELL[id]=CH.one1(id)?Math.max(1,SELL[id]||0):cnt[id]})"),
("Object.keys(SELL).forEach(function(id){SELL[id]=cnt[id]});re()","Object.keys(SELL).forEach(function(id){if(!CH.one1(id))SELL[id]=cnt[id]});re()"),
("""<span class="slgq"><button type="button" data-g10="'+id+'">＋10</button><button type="button" data-gall="'+id+'">전부</button></span>""","""'+(CH.one1(id)?'':'<span class="slgq"><button type="button" data-g10="'+id+'">＋10</button><button type="button" data-gall="'+id+'">전부</button></span>')+'"""),
]
def do(s,w):
    for a,b in R:
        if w=='h2a' and 'slgq' in a and 'data-gall' not in s: continue
        assert s.count(a)==1,(w,s.count(a),a[:60]); s=s.replace(a,b)
    return s
def ver(h,g):
    m=re.findall(r'game\.js\?v=[0-9A-Za-z]+',h);assert len(set(m))==1,m
    return h.replace(m[0],'game.js?v='+hashlib.sha256(g.encode()).hexdigest()[:10])
if __name__=='__main__':
    for c in os.listdir('live'):
        os.makedirs('up/'+c,exist_ok=True);h=open(f'live/{c}/index.html',encoding='utf-8').read()
        if c=='h2a': h=do(h,c)
        else:
            g=do(open(f'live/{c}/game.js',encoding='utf-8').read(),c);h=ver(h,g);open(f'up/{c}/game.js','w',encoding='utf-8').write(g)
        open(f'up/{c}/index.html','w',encoding='utf-8').write(h);print(c,'ok')
    for r in ('e6a','e6b','m1a','m1c','m2'):
        d=f'/home/claude/eoeun-{r}';os.makedirs('git/'+r,exist_ok=True)
        g=do(open(d+'/game.js',encoding='utf-8').read(),'git '+r);h=ver(open(d+'/index.html',encoding='utf-8').read(),g)
        open(f'git/{r}/game.js','w',encoding='utf-8').write(g);open(f'git/{r}/index.html','w',encoding='utf-8').write(h)
