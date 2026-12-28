import sys
from t3x import *
with sync_playwright() as p:
    for k,c in enumerate(sys.argv[2:]):
        try: one(p,c,int(sys.argv[1])+k)
        except Exception as e: print(c,'시험 오류',str(e)[:300],flush=True)
