import json, runpy
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_LA = os.path.join(_ROOT, 'src', 'linear-algebra')
exec(open(os.path.join(_ROOT, 'tools', 'runner.py')).read())
P = runpy.run_path(os.path.join(_LA, 'problems.py'))['P']
bad = 0
for p in P:
    T = json.dumps(p['tests'])
    s = json.loads(_la_run(p['solution'], T)); st = json.loads(_la_run(p['starter'], T))
    sp = sum(t['ok'] for t in s['tests']); stp = sum(t['ok'] for t in st['tests'])
    flag = '' if (s['error'] is None and sp == len(p['tests']) and stp < len(p['tests'])) else '  <-- PROBLEM'
    if flag: bad += 1
    print(f"{p['id']:6} solution {sp}/{len(p['tests'])} err={s['error']}  starter {stp}/{len(p['tests'])} err={st['error']}{flag}")
    if flag: print([t for t in s['tests'] if not t['ok']])
print('problems:', len(P), 'bad:', bad)
import sys
_path = os.path.join(_LA, 'data', 'problems.json')
if '--write' in sys.argv:
    json.dump(P, open(_path, 'w'), ensure_ascii=False)
    print('wrote', _path)
else:
    same = json.dumps(P, ensure_ascii=False) == open(_path, encoding='utf-8').read()
    print('chapter coding-problem data matches problems.py:', 'yes' if same else 'NO (run make data)')
    if not same: bad += 1
sys.exit(1 if bad else 0)
