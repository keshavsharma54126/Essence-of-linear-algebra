import json, runpy
import os
_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_LA = os.path.join(_ROOT, 'src', 'linear-algebra')
exec(open(os.path.join(_ROOT, 'tools', 'runner.py')).read())
TP = runpy.run_path(os.path.join(_LA, 'tests_code.py'))['TP']
bad = 0
for p in TP:
    Tj = json.dumps(p['tests'])
    s = json.loads(_la_run(p['solution'], Tj)); st = json.loads(_la_run(p['starter'], Tj))
    sp = sum(t['ok'] for t in s['tests']); stp = sum(t['ok'] for t in st['tests']); n = len(p['tests'])
    okk = s['error'] is None and sp == n and stp < n
    if not okk: bad += 1
    print(f"{p['id']:5} {p['kind']:6} sol {sp}/{n} err={s['error']} starter {stp}/{n} err={st['error']}" + ('' if okk else '  <-- PROBLEM'))
    if not okk: print('   ', [t for t in s['tests'] if not t['ok']])
print('count', len(TP), 'bad', bad, 'ids unique', len({p['id'] for p in TP}) == len(TP))
import sys; sys.exit(1 if bad or len({p['id'] for p in TP}) != len(TP) else 0)
