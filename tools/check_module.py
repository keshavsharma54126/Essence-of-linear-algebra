"""Checks one module's source:  python tools/check_module.py <slug> [--online]

Structure, one-correct-answer MCQs, figures defined, coding problems verified (solution passes, starter fails),
final tests well formed and verified, the module's own checks.py, and (with --online) every link resolves.
Exits 1 on any problem and lists them all."""
import html.parser, json, os, re, runpy, subprocess, sys, urllib.parse, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
exec(open(os.path.join(ROOT, 'tools', 'runner.py')).read())  # defines _la_run
VOID = {'br', 'img', 'input', 'hr', 'meta', 'link', 'source', 'wbr', 'col', 'area', 'base', 'embed', 'param', 'track'}


class Node:
    def __init__(self, tag, attrs, parent):
        self.tag, self.attrs, self.parent, self.children, self.text = tag, dict(attrs), parent, [], ''
    def find_all(self, pred):
        out = []
        for c in self.children:
            if pred(c): out.append(c)
            out += c.find_all(pred)
        return out
    def all_text(self):
        return self.text + ''.join(c.all_text() for c in self.children)
    def cls(self):
        return (self.attrs.get('class') or '').split()


class Tree(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.root = Node('root', [], None); self.cur = self.root
    def handle_starttag(self, tag, attrs):
        n = Node(tag, attrs, self.cur); self.cur.children.append(n)
        if tag not in VOID: self.cur = n
    def handle_endtag(self, tag):
        c = self.cur
        while c is not self.root and c.tag != tag: c = c.parent
        if c is not self.root: self.cur = c.parent
    def handle_data(self, data):
        self.cur.text += data


def parse(s):
    t = Tree(); t.feed(s); return t.root


def norm(s):
    return re.sub(r'\s+', ' ', s).strip().lower()


def main():
    slug = sys.argv[1]; online = '--online' in sys.argv
    d = os.path.join(ROOT, 'src', 'modules', slug)
    errs, links = [], []
    E = errs.append
    m = json.load(open(os.path.join(d, 'module.json'), encoding='utf-8'))
    for k in ('number', 'title', 'short', 'lede', 'playlists', 'resources'):
        if k not in m: E('module.json: missing "%s"' % k)
    for p in m.get('playlists', []): links.append(('module.json playlist', p.get('url', '')))
    for r in m.get('resources', []): links.append(('module.json resource', r.get('url', '')))

    files = sorted(f for f in os.listdir(os.path.join(d, 'chapters')) if f.endswith('.html'))
    if len(files) < 6: E('only %d chapters (need at least 6)' % len(files))
    figs_js = open(os.path.join(d, 'figures.js'), encoding='utf-8').read()
    chapter_ids, used_probs, used_figs = [], [], []
    n_q = 0
    for i, f in enumerate(files):
        cid = 'ch%d' % (i + 1); chapter_ids.append(cid)
        src = open(os.path.join(d, 'chapters', f), encoding='utf-8').read()
        tree = parse(src)
        secs = tree.find_all(lambda n: n.tag == 'section' and 'chapter' in n.cls())
        if len(secs) != 1: E('%s: expected exactly one <section class="chapter">, found %d' % (f, len(secs))); continue
        s = secs[0]; where = '%s (%s)' % (f, cid)
        if s.attrs.get('id') != cid: E('%s: section id must be "%s" (chapters are numbered in file-name order)' % (where, cid))
        for a in ('data-toc', 'data-group', 'data-progress'):
            if a not in s.attrs: E('%s: section is missing %s' % (where, a))
        has = lambda pred: bool(s.find_all(pred))
        vids = s.find_all(lambda n: n.tag == 'a' and 'vid' in n.cls())
        if not vids: E('%s: no video link (<a class="vid">)' % where)
        for v in vids: links.append((where + ' video', v.attrs.get('href', '')))
        for a in s.find_all(lambda n: n.tag == 'a' and (n.attrs.get('href') or '').startswith('http')):
            if 'vid' not in a.cls(): links.append((where + ' link', a.attrs['href']))
        for name, pred in [('tldr paragraph', lambda n: 'tldr' in n.cls()), ('worked example box', lambda n: {'box', 'example'} <= set(n.cls())),
                           ('misconceptions box', lambda n: {'box', 'miscon'} <= set(n.cls())), ('ML & deep learning box', lambda n: {'box', 'ml'} <= set(n.cls())),
                           ('figure', lambda n: n.tag == 'figure' and 'fig' in n.cls()), ('quiz score div', lambda n: 'quizscore' in n.cls() and n.attrs.get('data-sec') == cid),
                           ('"mark as done" checkbox', lambda n: n.tag == 'input' and n.attrs.get('data-done') == cid)]:
            if not has(pred): E('%s: missing %s' % (where, name))
        for fig in s.find_all(lambda n: n.tag == 'figure' and 'fig' in n.cls()):
            key = fig.attrs.get('data-fig', '')
            used_figs.append(key)
            if not re.search(r'FIG\.%s\s*=\s*function' % re.escape(key), figs_js): E('%s: figure "%s" is not defined in figures.js' % (where, key))
            if not fig.find_all(lambda n: n.tag == 'figcaption'): E('%s: figure "%s" has no <figcaption>' % (where, key))
        qs = s.find_all(lambda n: n.tag == 'div' and 'q' in n.cls())
        if len(qs) < 5: E('%s: only %d practice questions (need at least 5)' % (where, len(qs)))
        n_q += len(qs)
        for k, q in enumerate(qs):
            qw = '%s Q%d' % (where, k + 1)
            if q.attrs.get('data-l') not in ('1', '2', '3', '4'): E('%s: data-l must be 1-4' % qw)
            ols = q.find_all(lambda n: n.tag == 'ol' and 'opts' in n.cls())
            if len(ols) != 1: E('%s: needs exactly one <ol class="opts">' % qw); continue
            lis = [c for c in ols[0].children if c.tag == 'li']
            if len(lis) < 4: E('%s: only %d options (need 4)' % (qw, len(lis)))
            if sum('data-c' in li.attrs for li in lis) != 1: E('%s: must have exactly one correct option (data-c)' % qw)
            texts = [norm(li.all_text()) for li in lis]
            if len(set(texts)) != len(texts): E('%s: options are not all different' % qw)
            if not q.find_all(lambda n: 'sol' in n.cls()): E('%s: missing worked solution <div class="sol">' % qw)
        for cp in s.find_all(lambda n: 'codeprob' in n.cls()): used_probs.append((cid, cp.attrs.get('data-prob')))
    if len(used_figs) != len(set(used_figs)): E('figure keys are reused across chapters: each figure needs its own key')
    r = subprocess.run(['node', '--check', os.path.join(d, 'figures.js')], capture_output=True, text=True)
    if r.returncode: E('figures.js has a syntax error:\n' + r.stderr[-600:])

    # ---------- coding problems ----------
    def verify(p, where):
        T = json.dumps(p['tests'])
        s1 = json.loads(_la_run(p['solution'], T)); s2 = json.loads(_la_run(p['starter'], T))
        n_ok = sum(t['ok'] for t in s1['tests']); n_st = sum(t['ok'] for t in s2['tests'])
        if s1['error'] or n_ok != len(p['tests']) or not p['tests']:
            E('%s %s: reference solution fails: %s %s' % (where, p['id'], s1['error'] or '', [t for t in s1['tests'] if not t['ok']][:2]))
        if n_st == len(p['tests']): E('%s %s: the starter code already passes every test' % (where, p['id']))
    P = runpy.run_path(os.path.join(d, 'problems.py'))['P']
    ids = [p['id'] for p in P]
    if len(ids) != len(set(ids)): E('problems.py: duplicate ids')
    for p in P:
        for k in ('id', 'ch', 'title', 'prompt', 'starter', 'solution', 'tests'):
            if k not in p: E('problems.py %s: missing "%s"' % (p.get('id'), k))
        if not p['id'].startswith(slug + '-'): E('problems.py %s: id must start with "%s-"' % (p['id'], slug))
        if p.get('ch') not in chapter_ids: E('problems.py %s: ch "%s" is not a chapter' % (p['id'], p.get('ch')))
        verify(p, 'problems.py')
    for cid, pid in used_probs:
        match = [p for p in P if p['id'] == pid]
        if not match: E('%s: codeprob "%s" is not in problems.py' % (cid, pid))
        elif match[0]['ch'] != cid: E('%s: codeprob "%s" belongs to %s in problems.py' % (cid, pid, match[0]['ch']))
    unused = set(ids) - {pid for _, pid in used_probs}
    if unused: E('problems.py: defined but not placed in any chapter: %s' % sorted(unused))

    # ---------- final tests ----------
    TESTS = runpy.run_path(os.path.join(d, 'tests.py'))['TESTS']
    if len(TESTS) < 3: E('tests.py: only %d final tests (need at least 3)' % len(TESTS))
    stems, code_ids = set(), set(ids)
    n_tq = n_tc = 0
    for ti, t in enumerate(TESTS):
        tw = 'tests.py test %d' % (ti + 1)
        qs = t.get('questions', []); n_tq += len(qs)
        if len(qs) < 15: E('%s: only %d questions (need at least 15)' % (tw, len(qs)))
        if not any(q.get('kind') == 'multi' for q in qs): E('%s: needs multi-concept questions' % tw)
        if not isinstance(t.get('minutes'), int): E('%s: "minutes" must be an integer' % tw)
        for qi, q in enumerate(qs):
            qw = '%s Q%d' % (tw, qi + 1)
            if q.get('kind') not in ('single', 'multi'): E('%s: kind must be single or multi' % qw)
            chs = q.get('chs', [])
            if not chs or any(c not in chapter_ids for c in chs): E('%s: chs %s must list valid chapter ids' % (qw, chs))
            if q.get('kind') == 'multi' and len(set(chs)) < 2: E('%s: a multi-concept question must list 2+ chapters' % qw)
            if q.get('ch') != (chs[0] if chs else None): E('%s: "ch" must equal chs[0]' % qw)
            opts = q.get('opts', [])
            if len(opts) != 4 or len({norm(o) for o in opts}) != 4: E('%s: needs exactly 4 different options (correct one first)' % qw)
            if not q.get('stem') or not q.get('exp'): E('%s: needs a stem and a worked explanation' % qw)
            if norm(q.get('stem', '')) in stems: E('%s: duplicate question stem' % qw)
            stems.add(norm(q.get('stem', '')))
        code = t.get('code', []); n_tc += len(code)
        if len(code) < 2: E('%s: needs at least 2 coding problems' % tw)
        if not any(c.get('kind') == 'multi' for c in code): E('%s: needs a multi-concept coding problem' % tw)
        for c in code:
            if c.get('id') in code_ids: E('%s: coding id %s is reused' % (tw, c.get('id')))
            code_ids.add(c.get('id'))
            if not str(c.get('id', '')).startswith(slug + '-'): E('%s: coding id %s must start with "%s-"' % (tw, c.get('id'), slug))
            if c.get('kind') not in ('single', 'multi') or not c.get('chs') or any(x not in chapter_ids for x in c.get('chs', [])):
                E('%s %s: needs kind and valid chs' % (tw, c.get('id')))
            verify(c, tw)

    # ---------- the module's own answer checks ----------
    py = os.path.join(ROOT, '.venv', 'bin', 'python')
    r = subprocess.run([py if os.path.exists(py) else sys.executable, os.path.join(d, 'checks.py')], capture_output=True, text=True, cwd=d)
    if r.returncode: E('checks.py failed:\n' + (r.stdout + r.stderr)[-1500:])

    # ---------- links ----------
    if online:
        seen = set()
        for where, url in links:
            if not url or url in seen: continue
            seen.add(url)
            ok, why = check_link(url)
            if not ok: E('%s: link does not resolve: %s (%s)' % (where, url, why))

    print('module %s: %d chapters, %d practice questions, %d coding problems, %d tests (%d MCQs, %d coding), %d links%s'
          % (slug, len(files), n_q, len(P), len(TESTS), n_tq, n_tc, len({u for _, u in links}), ' checked online' if online else ''))
    if errs:
        print('%d PROBLEM(S):' % len(errs))
        for e in errs: print('  - ' + e)
        sys.exit(1)
    print('module %s: all checks passed' % slug)


def check_link(url):
    try:
        u = urllib.parse.urlparse(url)
        if 'youtube.com' in u.netloc or 'youtu.be' in u.netloc:
            api = 'https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote(url, safe='')
            with urllib.request.urlopen(urllib.request.Request(api, headers={'User-Agent': 'Mozilla/5.0'}), timeout=20) as r:
                return r.status == 200, 'youtube oembed %d' % r.status
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0 (Macintosh) linkcheck'})
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status < 400, 'HTTP %d' % r.status
    except urllib.error.HTTPError as e:
        if e.code in (403, 429, 406):  # sites that block scripts but exist
            return True, 'HTTP %d (blocks scripts)' % e.code
        return False, 'HTTP %d' % e.code
    except Exception as e:
        return False, type(e).__name__ + ': ' + str(e)[:80]


if __name__ == '__main__':
    main()
