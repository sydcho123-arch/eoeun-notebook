#!/usr/bin/env python3
"""밤 자동 갱신용: 클래스저널(JSON 폴더)과 반 앱 HTML을 비교하고, 빠진 회차를 채운 새 HTML을 만든다.

사용법 (2026-12-09부터 앱 자료는 data.js — Artifact read path="data.js")
  python3 nightly.py check <code> <data.js> <journal_dir>
  python3 nightly.py patch <code> <data.js> <journal_dir> <out/data.js>
  (예전 방식처럼 DATA가 든 index.html을 넘겨도 됨)

journal_dir 안에는 ArtifactData list(out_dir=...)로 받은
  classSessions/<code>_c*.json, classNotebooks/<code>_*.json, classes/<code>.json 이 있어야 한다.

patch가 자동으로 고치는 것: 저널에 있고 앱에 없는 회차(진도·숙제)만 추가.
그 밖의 차이(필기장, 교재, 진도 문구 차이, 중복)는 check 결과로만 알려 주고 손으로 판단한다.
개인 정보(출결·이름·점수)는 읽지도 넣지도 않는다.
"""
import json, glob, os, re, sys
from collections import Counter

MARK = 'const DATA = '

MARK_JS = 'window.NB_DATA = '

def load_app(path):
    """반 앱의 자료 읽기. 2026-12-09부터 자료는 data.js(window.NB_DATA = {...};)에 있음.
    data.js를 넘기는 것이 기본이고, 예전처럼 DATA가 들어 있는 index.html도 읽을 수 있음."""
    h = open(path, encoding='utf8').read()
    if h.startswith(MARK_JS):
        i = len(MARK_JS)
    else:
        i = h.find(MARK)
        if i < 0:
            raise SystemExit('DATA 없음: ' + path)
        i += len(MARK)
        if h[i:i+1] != '{':
            raise SystemExit('이 앱은 자료가 data.js에 있습니다. index.html 대신 data.js를 넘기세요: ' + path)
    d, end = json.JSONDecoder().raw_decode(h, i)
    return d, h, i, end

def norm(t):
    out = []
    for l in (t or '').split('\n'):
        l = re.sub(r'^\s*\d+\.\s*', '', l).strip()
        l = re.sub(r'^([^:\-]+?)\s*-\s*', r'\1: ', l) if ' - ' in l[:20] else l
        if not l or re.match(r'^[^:]+:\s*$', l):
            continue
        out.append(l)
    return '\n'.join(out)

def journal_sessions(code, jd):
    res = []
    for f in sorted(glob.glob(f'{jd}/classSessions/{code}_c*.json')):
        s = json.load(open(f, encoding='utf8'))
        for x in s.get('sessions', []):
            if x.get('seq') is None or x.get('status') == 'canceled_full':
                continue
            res.append((s['cycleIndex'], x))
    return res

def check(code, app, jd):
    d, *_ = load_app(app)
    out = {'missing': [], 'diff': [], 'dup': [], 'nb_missing': [], 'nb_dup': [], 'books': None}
    blocks = {b['index']: {s['seq']: s for s in b['sessions']} for b in d['blocks']}
    for b in d['blocks']:
        ds = [s['date'] for s in b['sessions']]; sq = [s['seq'] for s in b['sessions']]
        if len(set(ds)) != len(ds) or len(set(sq)) != len(sq):
            out['dup'].append(b['index'])
    for ci, x in journal_sessions(code, jd):
        a = blocks.get(ci, {}).get(x['seq'])
        if not a:
            if (x.get('lessonNote') or x.get('homeworkNote')):
                out['missing'].append((ci, x['seq'], x['date']))
            continue
        if a['date'] != x['date'] or norm(a.get('lesson')) != norm(x.get('lessonNote')):
            out['diff'].append((ci, x['seq'], x['date']))
    titles = {(n['date'], n['title']) for n in d['notebooks']}
    for k, v in Counter((n['date'], n['title']) for n in d['notebooks']).items():
        if v > 1: out['nb_dup'].append(k)
    for f in sorted(glob.glob(f'{jd}/classNotebooks/{code}_*.json')):
        n = json.load(open(f, encoding='utf8'))
        t = n.get('title') or ''
        if not any(dd == n['date'] and (tt == t or tt.endswith(t.lstrip('<'))) for dd, tt in titles):
            out['nb_missing'].append((os.path.basename(f), n['date'], t, len(n.get('pages', []))))
    cj = json.load(open(f'{jd}/classes/{code}.json', encoding='utf8'))
    jb = sorted(b.get('name') for b in (cj.get('books') or {}).values() if isinstance(b, dict))
    ab = sorted(b['name'] for b in d['books'])
    if jb != ab:
        out['books'] = {'app': ab, 'journal': jb}
    out['pending_books'] = [(p.get('date'), p.get('type'), p.get('name')) for p in cj.get('pendingBooks', []) or [] if not p.get('applied')]
    return out

def patch(code, app, jd, dst):
    d, h, i, end = load_app(app)
    compact = h[i:end] == json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    added = []
    blocks = {b['index']: b for b in d['blocks']}
    for ci, x in journal_sessions(code, jd):
        if not (x.get('lessonNote') or x.get('homeworkNote')):
            continue
        b = blocks.get(ci)
        if b is None:
            b = {'index': ci, 'sessions': []}; d['blocks'].append(b); blocks[ci] = b
        if any(s['seq'] == x['seq'] for s in b['sessions']):
            continue
        b['sessions'].append({'seq': x['seq'], 'date': x['date'], 'lesson': x.get('lessonNote') or '', 'homework': x.get('homeworkNote') or ''})
        b['sessions'].sort(key=lambda z: z['seq'])
        added.append((ci, x['seq'], x['date']))
    d['blocks'].sort(key=lambda b: b['index'])
    if not added:
        print('NOCHANGE'); return
    sep = (',', ':') if compact else None
    open(dst, 'w', encoding='utf8').write(h[:i] + json.dumps(d, ensure_ascii=False, separators=sep) + h[end:])
    print('ADDED', json.dumps(added, ensure_ascii=False))

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'check':
        print(json.dumps(check(*sys.argv[2:5]), ensure_ascii=False, indent=1))
    elif m == 'patch':
        patch(*sys.argv[2:6])
