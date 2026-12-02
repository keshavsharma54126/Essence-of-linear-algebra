"""Frozen-content guard for the Linear Algebra module.

The linear algebra CONTENT must never change: chapter text, figures, questions, answers, solutions,
coding problems and their tests, and the final tests. Paths, headings, navigation and the
install/offline wiring around it may change.

    python tools/frozen.py check  [page.html]   # compare a built page against the snapshot (default: linear-algebra/index.html)
    python tools/frozen.py snapshot page.html --i-mean-to-change-frozen-content
                                                 # (re)create the snapshot; only when a content change is explicitly wanted
"""
import hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAP = os.path.join(ROOT, 'frozen', 'linear-algebra.json')
DEFAULT_PAGE = os.path.join(ROOT, 'linear-algebra', 'index.html')
PWA_START = '/* ============================== PWA: install + offline'
PWA_END = '/* ============================== TOC + progress'


def between(s, start, end, name):
    i = s.find(start)
    if i < 0: raise SystemExit('could not find start of %s' % name)
    j = s.find(end, i + len(start))
    if j < 0: raise SystemExit('could not find end of %s' % name)
    return s[i + len(start):j]


def extract(html):
    parts = {}
    parts['main'] = re.sub(r'\s+', ' ', between(html, '<main id="main">', '</main>', 'main content')).strip()
    scripts = re.findall(r'<script>(.*?)</script>', html, re.S)
    if len(scripts) != 1: raise SystemExit('expected exactly one inline <script>, found %d' % len(scripts))
    js = scripts[0]
    parts['problems'] = between(js, 'const PROBLEMS=', ';\nconst RUNNER_PY=', 'chapter coding problems')
    parts['runner'] = between(js, 'const RUNNER_PY=', ';\nconst PYO=', 'Python grader')
    parts['tests'] = between(js, 'const TESTS=', ';\nconst chName=', 'final tests')
    # all code except the install/offline block, whose file paths may change when the page moves
    i, j = js.find(PWA_START), js.find(PWA_END)
    if i < 0 or j < 0: raise SystemExit('could not find the PWA block markers')
    parts['code'] = js[:i] + js[j:]
    return parts


def digest(s):
    return hashlib.sha256(s.encode('utf-8')).hexdigest()


def first_difference(a, b):
    n = next((k for k in range(min(len(a), len(b))) if a[k] != b[k]), min(len(a), len(b)))
    return n, a[max(0, n - 120):n + 120], b[max(0, n - 120):n + 120]


def check(page):
    snap = json.load(open(SNAP))
    now = extract(open(page, encoding='utf-8').read())
    bad = 0
    for k, ref in snap['parts'].items():
        cur = now.get(k, '')
        if digest(cur) == snap['sha256'][k]:
            print('  ok   %-9s %s…' % (k, snap['sha256'][k][:12]))
            continue
        bad += 1
        n, was, is_ = first_difference(ref, cur)
        print('  FAIL %-9s changed at character %d' % (k, n))
        print('       frozen : …%s…' % was.replace('\n', '\\n'))
        print('       now    : …%s…' % is_.replace('\n', '\\n'))
    print('frozen linear-algebra content: %s' % ('UNCHANGED' if not bad else '%d part(s) CHANGED' % bad))
    return 0 if not bad else 1


def snapshot(page):
    parts = extract(open(page, encoding='utf-8').read())
    os.makedirs(os.path.dirname(SNAP), exist_ok=True)
    json.dump({'note': 'Frozen Linear Algebra content. Do not edit by hand; see tools/frozen.py.',
               'sha256': {k: digest(v) for k, v in parts.items()}, 'parts': parts},
              open(SNAP, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('snapshot written:', SNAP, {k: len(v) for k, v in parts.items()})


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'check'
    if cmd == 'check':
        sys.exit(check(sys.argv[2] if len(sys.argv) > 2 else DEFAULT_PAGE))
    if cmd == 'snapshot':
        if '--i-mean-to-change-frozen-content' not in sys.argv:
            raise SystemExit('refusing: the linear algebra content is frozen. Pass --i-mean-to-change-frozen-content only for an explicitly requested content change.')
        snapshot(sys.argv[2])
        sys.exit(0)
    raise SystemExit(__doc__)
