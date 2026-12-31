import sys
def fix(f,R):
    s=open(f).read()
    for a,b in R:
        assert s.count(a)==1,(s.count(a),a);s=s.replace(a,b)
    open(f,'w').write(s)
