#!/usr/bin/env python3
"""밤 자동 갱신용: 클래스저널(JSON 폴더)과 반 앱 HTML을 비교하고, 빠진 회차를 채운 새 HTML을 만든다.

사용법 (2026-12-09부터 앱 자료는 data.js — Artifact read path="data.js")
  python3 nightly.py check <code> <data.js> <journal_dir>
  python3 nightly.py patch <code> <data.js> <journal_dir> <out/data.js>
  python3 nightly.py sched <code> <data.js> <journal_dir> <out/data.js> <오늘 YYYY-MM-DD>   (보강 칸·달력)
  (예전 방식처럼 DATA가 든 index.html을 넘겨도 됨)

journal_dir 안에는 ArtifactData list(out_dir=...)로 받은
  classSessions/<code>_c*.json, classNotebooks/<code>_*.json, classes/<code>.json 이 있어야 한다.
  sched 명령은 students/<id>.json, closures/<id>.json 도 씀(없으면 그 부분만 빠짐).

patch가 자동으로 고치는 것: 저널에 있고 앱에 없는 회차(진도·숙제)만 추가.
그 밖의 차이(필기장, 교재, 진도 문구 차이, 중복)는 check 결과로만 알려 주고 손으로 판단한다.
개인 정보(출결·점수)는 넣지 않는다. 예외: 보강 칸(sched)의 학생 이름은 선생님 결정(2026-11-06)에 따라 표시.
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

def _t(a, b):
    return f'{a}~{b}' if a and b else (a or b or '')

def sched_events(code, d, jd, today):
    """클래스저널 → 앱 보강 칸(sched). 규칙: 프로젝트 문서 claude/notebook-schedule-sync-rule.md
    개인 보강은 학생 이름 그대로 표시(선생님 11/6 결정). 오늘 이상 날짜만."""
    cj = json.load(open(f'{jd}/classes/{code}.json', encoding='utf8'))
    studs = {}
    for f in glob.glob(f'{jd}/students/*.json'):
        st = json.load(open(f, encoding='utf8'))
        if st.get('classId') == code:
            studs[os.path.basename(f)[:-5]] = st
    def blk(orig):
        for b in d.get('blocks', []):
            for x in b.get('sessions', []):
                if x.get('date') == orig:
                    return f"{b['index']}블록 {x['seq']}회"
        return ''
    ev = []
    for x in cj.get('extraSessions') or []:
        if (x.get('date') or '') >= today:
            ev.append({'kind': 'extra', 'date': x['date'], 'start': x.get('start', ''), 'end': x.get('end', ''),
                       'time': _t(x.get('start'), x.get('end')), 'names': [], 'allClass': True,
                       'reason': '', 'orig': '', 'blk': '', 'note': x.get('note', '')})
    for x in cj.get('scheduleOverrides') or []:
        if (x.get('date') or '') >= today:
            ev.append({'kind': 'override', 'date': x['date'], 'start': x.get('start', ''), 'end': x.get('end', ''),
                       'time': _t(x.get('start'), x.get('end')), 'names': [], 'allClass': True,
                       'reason': '', 'orig': '', 'blk': '', 'note': x.get('note', '')})
    grp = {}
    for f in sorted(glob.glob(f'{jd}/classSessions/{code}_c*.json')):
        s = json.load(open(f, encoding='utf8'))
        for se in s.get('sessions', []):
            for sid, a in (se.get('attendance') or {}).items():
                ab = (a or {}).get('absence') or {}
                if not ab.get('type') or ab.get('type') == 'unexcused' or ab.get('makeupAttended'):
                    continue
                md = ab.get('makeupDate') or ''
                if md < today:
                    continue
                k = (md, ab.get('makeupTime') or '', se['date'])
                grp.setdefault(k, []).append(sid)
    for (md, tm, orig), sids in grp.items():
        names = sorted((studs.get(i) or {}).get('name') or '' for i in sids)
        names = [n for n in names if n]
        allc = bool(studs) and set(sids) >= set(studs)
        st, en = (tm.split('~') + [''])[:2] if '~' in tm else ('', '')
        ev.append({'kind': 'makeup', 'date': md, 'start': st, 'end': en, 'time': tm, 'names': [] if allc else names,
                   'allClass': allc, 'reason': '보강', 'orig': orig, 'blk': blk(orig), 'note': ''})
    for sid, st in studs.items():
        for x in ((st.get('newMakeup') or {}).get('sessions') or []):
            if not x.get('done') and (x.get('date') or '') >= today:
                tm = x.get('time') or ''
                a, b = (tm.split('~') + [''])[:2] if '~' in tm else ('', '')
                ev.append({'kind': 'newmk', 'date': x['date'], 'start': a, 'end': b, 'time': tm,
                           'names': [st.get('name', '')], 'allClass': False, 'reason': '신규 보강', 'orig': '', 'blk': '', 'note': ''})
    for f in glob.glob(f'{jd}/closures/*.json'):
        c = json.load(open(f, encoding='utf8'))
        if not c.get('done') and (c.get('date') or '') >= today:
            ev.append({'kind': 'closure', 'date': c['date'], 'start': '', 'end': '', 'time': '', 'names': [],
                       'allClass': True, 'reason': '휴강', 'orig': '', 'blk': '', 'note': c.get('note', '')})
    ev.sort(key=lambda e: (e['date'], e['start'], e['kind']))
    return ev

def sched(code, app, jd, dst, today):
    """보강 칸(sched)을 저널 기준으로 다시 만들고, 보강 날짜를 달력(cal)에 합침(지우지 않음)."""
    d, h, i, end = load_app(app)
    compact = h[i:end] == json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    new = sched_events(code, d, jd, today)
    old_s = d.get('sched') or []
    cal = d.get('cal') or []
    have = {(c.get('kind'), c.get('date'), c.get('start')) for c in cal}
    cal_add = []
    for e in new:
        if e['kind'] in ('makeup', 'newmk', 'extra') and ('mk', e['date'], None) not in have:
            cal_add.append({'kind': 'mk', 'label': '보강', 'date': e['date']}); have.add(('mk', e['date'], None))
    if new == old_s and not cal_add:
        print('NOCHANGE', len(new)); return
    d['sched'] = new
    d['cal'] = cal + cal_add
    sep = (',', ':') if compact else None
    open(dst, 'w', encoding='utf8').write(h[:i] + json.dumps(d, ensure_ascii=False, separators=sep) + h[end:])
    print('SCHED', json.dumps([[e['kind'], e['date'], e['time'], ','.join(e['names']) or ('반 전체' if e['allClass'] else '')] for e in new], ensure_ascii=False), 'CAL+', len(cal_add))

if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'check':
        print(json.dumps(check(*sys.argv[2:5]), ensure_ascii=False, indent=1))
    elif m == 'patch':
        patch(*sys.argv[2:6])
    elif m == 'sched':
        sched(*sys.argv[2:7])
