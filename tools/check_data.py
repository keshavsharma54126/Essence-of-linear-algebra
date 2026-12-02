"""Check that the final-test generator reproduces the committed question data exactly (it is deterministic)."""
import json, os, runpy, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LA = os.path.join(ROOT, 'src', 'linear-algebra')
gen = runpy.run_path(os.path.join(LA, 'tests_gen.py'))
fresh = json.dumps(gen['build2'](), ensure_ascii=False)
committed = open(os.path.join(LA, 'data', 'tests.json'), encoding='utf-8').read()
ok = fresh == committed
print('final-test data reproducible from generators: %s' % ('yes' if ok else 'NO, the data differs from the generators'))
sys.exit(0 if ok else 1)
