"""Builds every module in src/modules/<slug>/ into <slug>/index.html, using the same shell, engine and styles as the
(frozen) Linear Algebra page. Called from build.py, which passes the shared pieces in `ctx`.

A module folder contains:
  module.json      number, title, short, lede, playlists, resources, credits, minutes_per_test
  chapters/*.html  one <section class="chapter" id="chN" ...> per file, in file-name order
  figures.js       FIG.<key> = function(fig){...} for every data-fig used in the chapters
  problems.py      P = [ {id, ch, title, prompt, starter, solution, tests:[{name, code}]} , ... ]
  tests.py         TESTS = [ {title, minutes, questions:[...], code:[...]} , ... ]
  checks.py        asserts every computed answer (run by `make check`)
  cheat.html, glossary.html   optional <section class="extra"> blocks
"""
import json, os, re, runpy, subprocess

def list_modules(root, include_hidden=False):
    base = os.path.join(root, 'src', 'modules')
    out = []
    if not os.path.isdir(base): return out
    for slug in sorted(os.listdir(base)):
        mj = os.path.join(base, slug, 'module.json')
        if (slug.startswith('_') and not include_hidden) or not os.path.isfile(mj): continue
        meta = json.load(open(mj, encoding='utf-8'))
        meta['slug'] = slug
        meta['dir'] = os.path.join(base, slug)
        cdir = os.path.join(base, slug, 'chapters')
        meta['chapter_files'] = sorted(f for f in os.listdir(cdir) if f.endswith('.html')) if os.path.isdir(cdir) else []
        out.append(meta)
    return sorted(out, key=lambda m: m.get('number', 99))

def katex_batch(root, strings):
    if not strings: return []
    r = subprocess.run(['node', os.path.join(root, 'tools', 'katex_render.mjs')], input=json.dumps(strings).encode('utf-8'),
                       capture_output=True)
    if r.returncode != 0:
        raise SystemExit('Math rendering failed:\n' + r.stderr.decode('utf-8', 'replace'))
    return json.loads(r.stdout.decode('utf-8'))

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

def namespaced(js, ns):
    for key in ('quiz', 'done', 'tests', 'solved'):
        js = js.replace("'la-%s'" % key, "'%s%s'" % (ns, key))
    return js.replace("'la-code-'", "'%scode-'" % ns)

def build_module(m, ctx):
    root, slug, d = ctx['ROOT'], m['slug'], m['dir']
    ns = slug + '-'
    chapters = [open(os.path.join(d, 'chapters', f), encoding='utf-8').read() for f in m['chapter_files']]
    extras = [open(os.path.join(d, f), encoding='utf-8').read() for f in ('cheat.html', 'glossary.html') if os.path.isfile(os.path.join(d, f))]
    P = runpy.run_path(os.path.join(d, 'problems.py'))['P']
    TESTS = runpy.run_path(os.path.join(d, 'tests.py'))['TESTS']
    n = len(chapters)

    # ---------- hero, tests section, resources, footer ----------
    pl = ''.join('<a class="vid" href="%s" target="_blank" rel="noopener"><span class="play"></span>%s</a> ' % (esc(p['url']), esc(p['title'])) for p in m.get('playlists', []))
    hero = ('<section class="hero" id="top" data-toc="Start here" data-group="Welcome">\n'
            '  <div class="chno">Module %d</div>\n  <h1>%s</h1>\n  <p class="lede">%s</p>\n'
            '  <div class="pillrow">%s</div>\n'
            '  <div class="box"><h4>How to use this module</h4><ul>'
            '<li><b>Watch, then play.</b> Chapters link to the best videos on each idea. Watch, then come back and drag the figure until it feels obvious.</li>'
            '<li><b>Questions get harder as you go:</b> <span class="badge lv1">Warm-up</span> <span class="badge lv2">Practice</span> <span class="badge lv3">Think</span> <span class="badge lv4">Challenge</span>. Pick one answer, press <b>Check answer</b>, and the worked solution opens.</li>'
            '<li><b>Code it:</b> Python runs in your browser and is graded by test cases. The first run downloads Python (internet needed once).</li>'
            '<li><b>Your progress is saved in this browser.</b> Tick "mark as done" at the end of each chapter.</li></ul></div>\n'
            '</section>\n') % (m['number'], esc(m['title']), m['lede'], pl)
    tests_sec = ('<section class="extra" id="tests" data-toc="Final tests" data-group="Final tests">\n  <h2>Final tests</h2>\n'
                 '  <p>%d full-length tests covering the whole module, with single-concept and multi-concept questions and Python problems graded by test cases. '
                 'You get a score, a chapter-by-chapter breakdown and the worked answer to every question. Your best score is saved in this browser.</p>\n'
                 '  <div id="testHub" class="testgrid"></div>\n  <div id="testRun" hidden></div>\n</section>\n') % len(TESTS)
    res = ''.join('<a class="r%s" href="%s" target="_blank" rel="noopener"><strong>%s</strong><span>%s</span></a>' %
                  (' top' if r.get('top') else '', esc(r['url']), esc(r['title']), r.get('note', '')) for r in m.get('resources', []))
    res_sec = ('<section class="extra" id="next" data-toc="Where to go next" data-group="Reference">\n  <h2>Where to go next</h2>\n'
               '  <div class="res">%s</div>\n</section>\n') % res
    footer = '<footer>%s</footer>\n' % m.get('credits', 'Part of Math for ML. Videos are linked, not copied; all explanations, figures and questions here are original.')

    # ---------- math typesetting (one batch) ----------
    strings = [hero] + chapters + extras + [p['prompt'] for p in P]
    for t in TESTS:
        for q in t['questions']:
            strings += [q['stem']] + list(q['opts']) + [q['exp']]
        for c in t.get('code', []):
            strings.append(c['prompt'])
    out = iter(katex_batch(root, strings))
    hero = next(out); chapters = [next(out) for _ in chapters]; extras = [next(out) for _ in extras]
    for p in P: p['prompt'] = next(out)
    for t in TESTS:
        for q in t['questions']:
            q['stem'] = next(out); q['opts'] = [next(out) for _ in q['opts']]; q['exp'] = next(out)
        for c in t.get('code', []): c['prompt'] = next(out)

    # ---------- scripts ----------
    keep = ('id', 'title', 'prompt', 'starter', 'solution', 'tests')
    code_js = ctx['CODE_TMPL'].replace('__PROBLEMS__', json.dumps([{k: p[k] for k in keep} for p in P], ensure_ascii=False).replace('</', '<\\/')) \
                              .replace('__RUNNER__', json.dumps(ctx['RUNNER']))
    tests_js = open(os.path.join(root, 'src', 'shared', 'module-tests.js'), encoding='utf-8').read() \
        .replace('__TESTS__', json.dumps(TESTS, ensure_ascii=False).replace('</', '<\\/'))
    figures_js = open(os.path.join(d, 'figures.js'), encoding='utf-8').read()
    tail = ctx['TOC_TAIL'].replace('/* ============================== TOC + progress',
                                   code_js + '\n' + tests_js + '\n' + ctx['PWA'].replace('__SW_PATH__', '../sw.js') + '\n/* ============================== TOC + progress', 1)
    script = namespaced(ctx['ENGINE'] + '\n/* ====== module figures ====== */\n' + figures_js + '\n' + tail, ns)

    # ---------- page ----------
    page_url = ctx['SITE'] + slug + '/'
    image = ctx['SITE'] + m.get('og_image', 'og-math-for-ml.jpg')
    meta = ctx['share_meta'](page_url, image, '%s · Math for ML' % m['title'], m['short'], 'Banner for Math for ML: %s.' % m['title'])
    top = ctx['BODY_TOP'].replace('<span class="crumb">/ Linear Algebra</span>', '<span class="crumb">/ %s</span>' % esc(m['title'])) \
                         .replace('<span id="progTxt">0 / 16</span>', '<span id="progTxt">0 / %d</span>' % n)
    html = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            '<title>%s · Math for ML</title>\n%s\n<link rel="manifest" href="../manifest.webmanifest">\n<link rel="apple-touch-icon" href="../icons/apple-touch-icon.png">\n'
            '<meta name="mobile-web-app-capable" content="yes">\n<meta name="apple-mobile-web-app-capable" content="yes">\n'
            '<meta name="apple-mobile-web-app-title" content="Math for ML">\n<meta name="apple-mobile-web-app-status-bar-style" content="default">\n'
            '<link rel="stylesheet" href="../assets/katex/katex.min.css">\n<link rel="stylesheet" href="../assets/game/game.css">\n<script src="../assets/game/game.js" defer></script>\n<style>\n%s\n'
            '.katex{font-size:1.06em}.katex-display{overflow-x:auto;overflow-y:hidden;padding:4px 0;margin:10px 0}\n'
            '.hero .chno{margin-top:6px}.pillrow .vid{margin:0 6px 6px 0}main p code,main li code,.box code{overflow-wrap:anywhere}\n</style>\n%s</head>\n%s\n') % (esc(m['title']), meta, ctx['CSS'], ctx['DS_HEAD'].format(p='../'), top)
    assert script.lstrip().startswith('<script>')
    html += hero + '\n'.join(chapters) + tests_sec + '\n'.join(extras) + res_sec + footer + '</div></main></div>\n' + script
    os.makedirs(os.path.join(root, slug), exist_ok=True)
    open(os.path.join(root, slug, 'index.html'), 'w', encoding='utf-8').write(html)
    return {'slug': slug, 'bytes': len(html), 'chapters': n, 'problems': len(P), 'tests': len(TESTS)}

def build_all(ctx, only=None):
    built = []
    for m in list_modules(ctx['ROOT'], include_hidden=bool(only)):
        if only and m['slug'] != only: continue
        info = build_module(m, ctx)
        print('built module %(slug)s: %(chapters)d chapters, %(problems)d coding problems, %(tests)d tests, %(bytes)d bytes' % info)
        built.append(info)
    if only and not built:
        raise SystemExit('no module named %r in src/modules/' % only)
    return built
