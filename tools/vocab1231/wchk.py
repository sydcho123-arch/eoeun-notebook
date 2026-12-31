import sys,re
for f in sys.argv[1:]:
    for l in open(f):
        l=l.rstrip('\n')
        if not l.startswith('W|'): continue
        p=l.split('|'); words=set(re.findall(r"[a-z'-]+",p[1].lower()))
        for a in p[2].split(';'):
            if a.lower() in words: print(f[-8:],a,'<<',p[1][:90])
