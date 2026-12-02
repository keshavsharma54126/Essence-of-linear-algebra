"""Build the site from src/.  Usage:  python build.py [output_path_for_linear_algebra_page]"""
import re, json, runpy, os, sys
ROOT = os.path.dirname(os.path.abspath(__file__))
LA = os.path.join(ROOT, 'src', 'linear-algebra') + os.sep
FILES = {'p1_head.html': 'head.html', 'p2_featured.html': 'featured.html', 'p3_ch1_6.html': 'chapters-01-06.html', 'p4_ch7_11.html': 'chapters-07-11.html', 'p5_ch12_16.html': 'chapters-12-16.html', 'p6_engine.js': 'engine.js', 'js_quiz.js': 'quiz.js', 'js_code.js': 'code.js', 'p9_figs3.js': 'figures-3.js', 'js_tests.js': 'tests.js', 'p7_figs1.js': 'figures-1.js', 'p8_figs2.js': 'figures-2.js'}
def rd(f):
    if f == 'runner.py': return open(os.path.join(ROOT, 'tools', 'runner.py')).read()
    return open(LA + FILES.get(f, f)).read()
def rd_shared(f):
    return open(os.path.join(ROOT, 'src', 'shared', f), encoding='utf-8').read()
m = runpy.run_path(LA + 'mcq.py'); Q, ML = m['Q'], m['ML']
# extra stem rewrites
Q['ch14'][2] = ('Why does the 90° rotation <m>0 −1; 1 0</m> have no real eigenvalues?', Q['ch14'][2][1])
Q['ch14'][5] = ('If A<b>v</b> = λ<b>v</b>, then <b>v</b> is also an eigenvector of A² and (when A is invertible) of A⁻¹. With which eigenvalues?', Q['ch14'][5][1])
Q['ch16'][4] = ('Do the solutions of f″ + f = 0 form a vector space? If so, name a basis.', Q['ch16'][4][1])
PROBS = json.load(open(LA + 'data/problems.json'))

def one(s, a, b):
    assert s.count(a) == 1, (a[:60], s.count(a)); return s.replace(a, b)

p1, p2 = rd('p1_head.html'), rd('p2_featured.html')
body = rd('p3_ch1_6.html') + rd('p4_ch7_11.html') + rd('p5_ch12_16.html')

# ---------- pieces from the old featured sections ----------
lt_sec = p2[p2.index('<section class="chapter" id="q-lt"'):]
lt_piece = lt_sec[lt_sec.index('<h3>1. A transformation is a function you can watch</h3>'):lt_sec.index('<div class="box miscon">')]
det_sec = p2[p2.index('<section class="chapter" id="q-det"'):p2.index('<section class="chapter" id="q-lt"')]
det_piece = det_sec[det_sec.index('<p>Put the two vectors in as the columns of a matrix:</p>'):det_sec.index('<h3>Check yourself</h3>')]
det_piece = det_piece.replace('<h3>', '<h4 class="sub">').replace('</h3>', '</h4>')

# ---------- chapter 3 ----------
body = re.sub(r'<p>This chapter is the one you asked about.*?<figure class="fig" data-fig="guess">',
              lambda _: lt_piece + '<h3>Practise reading matrices</h3>\n  <figure class="fig" data-fig="guess">', body, count=1, flags=re.S)
# ---------- chapter 6 ----------
body = one(body, '<a href="#q-det">Your question #1</a> above proves that this factor is ad − bc for <m>a b; c d</m>.',
           'Further down you\'ll see why, for <m>a b; c d</m>, this factor is exactly ad − bc, and why it works for <em>any</em> two vectors.')
body = one(body, '<div class="box example"><h4><span class="tag">Worked example</span>2×2 and 3×3',
           '<h3 id="det-area">Why the determinant is ad − bc: the parallelogram area, for any two vectors</h3>\n' + det_piece +
           '<div class="box example"><h4><span class="tag">Worked example</span>2×2 and 3×3')
body = one(body, "(That's your question #1 again.)", '(Chapter 6 proves this.)')
assert 'q-det' not in body and 'q-lt' not in body and 'question #' not in body.lower(), 'leftover featured refs'

# ---------- per chapter: ML box, MCQ options, code problems, quiz score ----------
def do_chapter(sec, cid):
    sec = one(sec, '<h3>Practice</h3>', '<div class="box ml"><h4><span class="tag">In ML &amp; deep learning</span>Where this shows up</h4>' + ML[cid] + '</div>\n  <h3>Practice <span class="h3note">(pick one answer per question)</span></h3>')
    starts = [mm.start() for mm in re.finditer(r'<div class="q" data-l="\d">', sec)]
    assert len(starts) == len(Q[cid]), (cid, len(starts), len(Q[cid]))
    for idx in reversed(range(len(starts))):
        s = starts[idx]
        stem, opts = Q[cid][idx]
        assert sum(o.startswith('*') for o in opts) == 1, (cid, idx)
        si = sec.index('<div class="sol">', s)
        ol = '<ol class="opts">' + ''.join('<li data-c>' + o[1:] + '</li>' if o.startswith('*') else '<li>' + o + '</li>' for o in opts) + '</ol>'
        sec = sec[:si] + ol + sec[si:]
        if stem:
            ps = sec.index('<p>', s); pe = sec.index('</p>', ps)
            assert pe < si, (cid, idx)
            sec = sec[:ps] + '<p>' + stem + sec[pe:]
    probs = [p for p in PROBS if p['ch'] == cid]
    code = ''
    if probs:
        code = '<h3>Code it <span class="h3note">(optional: real Python runs in your browser and is graded by test cases)</span></h3>\n' + \
               ''.join('<div class="codeprob" data-prob="%s"></div>\n' % p['id'] for p in probs)
    sec = one(sec, '<label class="donebox">', '<div class="quizscore" data-sec="%s"></div>\n  %s  <label class="donebox">' % (cid, code))
    return sec

for n in range(1, 17):
    cid = 'ch%d' % n
    a = body.index('<section class="chapter" id="%s"' % cid); b = body.index('</section>', a)
    body = body[:a] + do_chapter(body[a:b], cid) + body[b:]

# ---------- final tests section ----------
TESTS = json.load(open(LA + 'data/tests.json'))
body = one(body, '<!-- ===================== CHEAT SHEET ===================== -->', '''<!-- ===================== FINAL TESTS ===================== -->
<section class="extra" id="tests" data-toc="10 full-length tests" data-group="Final tests">
  <h2>Final tests</h2>
  <p>Ten full-length tests, each covering all 16 chapters and testing ideas both <b>one at a time</b> and <b>in combination</b>:</p>
  <ul>
    <li><b>Part A</b>: 20 single-concept multiple-choice questions (calculations, conceptual and ML questions).</li>
    <li><b>Part B</b>: 5 multi-concept multiple-choice questions that need two or three chapters at once, such as eigenvalues with determinants, projections with linear systems, or transformations with areas.</li>
    <li><b>Part C</b>: 3 Python coding problems (1 single-concept, 2 multi-concept, many ML-flavoured), graded by test cases.</li>
  </ul>
  <p>All questions are new (none repeat the chapter quizzes) and each multiple-choice question has exactly one correct answer. There's an optional 75-minute timer. When you submit you get your score out of 28, single- vs multi-concept and chapter-by-chapter breakdowns, worked answers, and the reference code. Your best score for each test is saved in this browser.</p>
  <div id="testHub" class="testgrid"></div>
  <div id="testRun" hidden></div>
</section>

<!-- ===================== CHEAT SHEET ===================== -->''')

# ---------- social share card + favicon ----------
import urllib.parse
SITE = 'https://learnlinearalgebra.vercel.app/'
TITLE = 'Linear Algebra, Visually: an interactive guide to Essence of Linear Algebra'
DESC = ("All 16 chapters of 3Blue1Brown's Essence of Linear Algebra, with draggable figures, 370 quiz questions, "
        "53 Python problems graded in your browser, ML and deep-learning links, and 10 full-length tests. Free, one HTML file.")
ALT = ('Banner: "Linear Algebra, Visually". A transformed grid with the basis vectors i-hat and j-hat spanning a shaded parallelogram '
       'whose area is the determinant, the determinant and eigenvector formulas, and the feature list.')
FAV = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="15" fill="#1d1d1f"/>'
       '<path d="M14 50 L44 40 L34 14 L4 24 Z" fill="#ff9230" fill-opacity=".3" stroke="#ff9230" stroke-width="2.5" transform="translate(8 0)"/>'
       '<path d="M22 50 L50 40" stroke="#4ad968" stroke-width="6" stroke-linecap="round"/><path d="M22 50 L12 24" stroke="#ff6165" stroke-width="6" stroke-linecap="round"/></svg>')
esc_attr = lambda s: s.replace('&', '&amp;').replace('"', '&quot;')
META_TMPL = '''<meta name="description" content="%(d)s">
<link rel="canonical" href="%(pu)s">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%(fav)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="%(sn)s">
<meta property="og:title" content="%(t)s">
<meta property="og:description" content="%(d)s">
<meta property="og:url" content="%(pu)s">
<meta property="og:image" content="%(iu)s">
<meta property="og:image:secure_url" content="%(iu)s">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="%(a)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="%(t)s">
<meta name="twitter:description" content="%(d)s">
<meta name="twitter:image" content="%(iu)s">
<meta name="twitter:image:alt" content="%(a)s">'''
def share_meta(page_url, image_url, title, desc, alt, site_name='Math for ML'):
    return META_TMPL % dict(d=esc_attr(desc), pu=page_url, iu=image_url, t=esc_attr(title), a=esc_attr(alt), sn=esc_attr(site_name), fav=urllib.parse.quote(FAV, safe=''))
LA_URL = SITE + 'linear-algebra/'
META = share_meta(LA_URL, SITE + 'og-image.jpg', TITLE, DESC, ALT)
old_desc = p1[p1.index('<meta name="description"'):]
old_desc = old_desc[:old_desc.index('>') + 1]
p1 = one(p1, old_desc, META)

# ---------- design system (design.md): shared stylesheet with Heroicons, icon buttons ----------
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import icons
os.makedirs(os.path.join(ROOT, 'assets', 'ds'), exist_ok=True)
open(os.path.join(ROOT, 'assets', 'ds', 'ds.css'), 'w', encoding='utf-8').write(icons.fill_css(rd_shared('ds.css')))
def with_icons(s):
    import re as _re
    return _re.sub(r'__IC_([a-z0-9-]+)__', lambda m: icons.svg(m.group(1)), s)
DS_HEAD = '<link rel="preload" href="{p}assets/fonts/inter-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="{p}assets/ds/ds.css">\n'
p1 = one(p1, '</style>\n</head>', '</style>\n' + DS_HEAD.format(p='../') + '</head>')

# ---------- location inside the Math for ML site (around the frozen content) ----------
p1 = one(p1, '<title>Linear Algebra, Visually</title>', '<title>Linear Algebra, Visually · Math for ML</title>')
p1 = one(p1, '<div class="brand">Linear Algebra, Visually</div>', '<div class="brand"><a href="../" class="homelink" title="All modules">Math for ML</a> <span class="crumb">/ Linear Algebra</span></div>')
p1 = one(p1, '@media print{', '.homelink{color:inherit;text-decoration:none}.homelink:hover{color:var(--acc)}.crumb{color:var(--muted);font-weight:500}\n@media print{')

# ---------- PWA: manifest, Apple tags, install button ----------
p1 = one(p1, '<meta name="twitter:image:alt"', '''<link rel="manifest" href="../manifest.webmanifest">
<link rel="apple-touch-icon" href="../icons/apple-touch-icon.png">
<link rel="stylesheet" href="../assets/game/game.css">
<script src="../assets/game/game.js" defer></script>
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Math for ML">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="twitter:image:alt"''')
p1 = one(p1, '<button class="iconbtn" id="themeBtn"', '''<button class="iconbtn" id="installBtn" hidden aria-label="Install this app">__IC_arrow-down-tray__<span class="lbl">Install app</span></button>
  <button class="iconbtn" id="themeBtn"''')
p1 = one(p1, '<div class="scrim" id="scrim"></div>', '''<div class="scrim" id="scrim"></div>
<div id="installHelp" class="installhelp box" hidden role="dialog" aria-label="How to install">
  <h4>Install this app</h4>
  <p><b>iPhone / iPad (Safari):</b> tap the <b>Share</b> button (the square with an arrow), then <b>Add to Home Screen</b>.</p>
  <p><b>Android (Chrome):</b> open the ⋮ menu and choose <b>Install app</b> or <b>Add to Home screen</b>.</p>
  <p><b>Desktop (Chrome / Edge):</b> click the install icon at the right end of the address bar, or ⋮ menu → <b>Install</b>.</p>
  <p class="muted">Once installed it opens in its own window and works offline. Coding problems work offline after you've run Python once while online.</p>
  <button type="button" class="btn primary">Got it</button>
</div>''')
p1 = one(p1, '@media print{', '''.installhelp{position:fixed;top:56px;right:12px;z-index:60;width:min(360px,calc(100vw - 24px));font:14.5px/1.5 ui-sans-serif,system-ui,sans-serif;margin:0}
.installhelp p{margin:6px 0}
#installBtn{border-color:var(--acc);color:var(--acc);font-weight:600}
@media (max-width:520px){#installBtn .lbl{display:none}}
@media (display-mode:standalone){#installBtn{display:none!important}}
@media print{''')

# ---------- head / hero ----------
p1 = one(p1, '<span id="progTxt">0 / 18</span>', '<span id="progTxt">0 / 16</span>')
p1 = one(p1, '''    <a class="pill" href="#q-det">Why the determinant is an area</a>
    <a class="pill" href="#q-lt">How matrices move vectors</a>''', '''    <a class="pill" href="#det-area">Why the determinant is an area</a>
    <a class="pill" href="#ch3">How matrices move vectors</a>''')
p1 = one(p1, '<a class="pill" href="#cheat">Cheat sheet</a>', '<a class="pill" href="#tests">10 final tests (MCQ + coding)</a>\n    <a class="pill" href="#cheat">Cheat sheet</a>')
CSS_TESTS = r'''
[hidden]{display:none!important}
.testgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr));gap:12px;margin:16px 0}
.tcard{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px;box-shadow:var(--shadow);display:flex;flex-direction:column;gap:6px;font:14px ui-sans-serif,system-ui,sans-serif}
.tcard .btn{align-self:flex-start;margin-top:4px}
.tc-n{font-size:18px;font-weight:700}.tc-m{color:var(--muted);font-size:13px}
.tbar{position:sticky;top:49px;z-index:5;display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center;padding:10px 14px;margin:10px 0;background:var(--card);border:1px solid var(--line);border-radius:12px;box-shadow:var(--shadow);font:14px ui-sans-serif,system-ui,sans-serif}
.ttimer{margin-left:auto;font:700 16px ui-monospace,SFMono-Regular,Menlo,monospace;font-variant-numeric:tabular-nums}
.ttimer.low{color:var(--bad)}
.tq{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 16px;margin:12px 0}
.tq.ok{border-left:4px solid var(--good)}.tq.no{border-left:4px solid var(--bad)}
.tq-h{display:flex;gap:10px;align-items:center;font:600 13px ui-sans-serif,system-ui,sans-serif;color:var(--muted)}
.tq-ch{color:var(--muted);text-decoration:none;font-weight:500}.tq-ch:hover{color:var(--acc)}
.tq-h,.cp-head{flex-wrap:wrap}
.tq-chs{font:500 12.5px ui-sans-serif,system-ui,sans-serif}
.kbadge{font:700 11px ui-sans-serif,system-ui,sans-serif;letter-spacing:.04em;text-transform:uppercase;padding:2px 8px;border-radius:99px;border:1.5px solid currentColor;white-space:nowrap}
.kbadge.single{color:var(--l2)}.kbadge.multi{color:var(--w)}
h3.tpart{margin:26px 0 4px;padding-top:10px;border-top:1px solid var(--line)}
.tq-s{margin:6px 0 2px}
.tq-e{margin-top:8px;padding-top:8px;border-top:1px dashed var(--line);font-size:15.5px}
.tq-e .good{color:var(--good);font-weight:700}.tq-e .bad{color:var(--bad);font-weight:700}.tq-e .warn{color:var(--warn);font-weight:700}
.tres .tscore{font:700 34px ui-sans-serif,system-ui,sans-serif}.tres .tscore span{font-size:18px;color:var(--muted)}
.tres summary{cursor:pointer;font:600 14px ui-sans-serif,system-ui,sans-serif;color:var(--acc);margin:6px 0}
.tres .good{color:var(--good);font-weight:700}.tres .warn{color:var(--warn);font-weight:700}
'''
p1 = one(p1, '@media print{', CSS_TESTS + '@media print{')
p1 = one(p1, 'Try each one before opening the solution.</li>',
 'Every question is multiple choice with exactly one right answer. Pick one, press <b>Check answer</b>, and the full worked solution opens.</li>\n      <li><b>Code it (optional):</b> each chapter ends with Python problems, many of them machine-learning flavoured. Write your code in the box and press <b>Submit</b> to run it against test cases. Python runs in your browser; the first run downloads it (about 10–20 seconds, internet needed).</li>')
p1 = one(p1, 'practice questions that start easy and get hard.</p>', 'multiple-choice questions that start easy and get hard, an "in machine learning" note, and optional Python coding problems with automatic tests.</p>')
CSS = r'''
.h3note{font:400 14px ui-sans-serif,system-ui,sans-serif;color:var(--muted)}
h4.sub{font-size:18px;margin:22px 0 6px}
.box.ml{border-left:4px solid var(--s)}
.box.ml p{margin:6px 0}
.choices{display:grid;gap:7px;margin:10px 0 4px}
.choice{display:flex;gap:10px;align-items:center;padding:8px 12px;border:1.5px solid var(--line);border-radius:10px;cursor:pointer;background:var(--bg);line-height:1.45}
.choice:hover{border-color:var(--acc)}
.choice input{flex:0 0 auto;accent-color:var(--acc);width:16px;height:16px;margin:0}
.choice.right{border-color:var(--good);background:color-mix(in srgb,var(--good) 12%,var(--bg))}
.choice.wrong{border-color:var(--bad);background:color-mix(in srgb,var(--bad) 12%,var(--bg))}
.choice:has(input:disabled){cursor:default}
.qrow{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:8px 0 2px;font:14px ui-sans-serif,system-ui,sans-serif}
.qrow .good{color:var(--good);font-weight:700}.qrow .bad{color:var(--bad);font-weight:700}.qrow .warn{color:var(--warn);font-weight:700}
.quizscore{margin-top:16px;font:15px ui-sans-serif,system-ui,sans-serif;color:var(--ink2)}
.codeprob{background:var(--card);border:1px solid var(--line);border-radius:14px;margin:14px 0;box-shadow:var(--shadow);overflow:hidden}
.cp-head{display:flex;align-items:center;gap:10px;padding:12px 16px 0;flex-wrap:wrap}
.cp-head h4{margin:0;font-size:16.5px}
.cp-tag{font:700 11px ui-sans-serif,system-ui,sans-serif;letter-spacing:.06em;text-transform:uppercase;padding:2px 8px;border-radius:6px;background:var(--acc-soft);color:var(--acc)}
.cp-solved{font:700 12px ui-sans-serif,system-ui,sans-serif;color:var(--good)}
.cp-prompt{padding:4px 16px 2px;font-size:16px}
.cp-prompt code,.cp-out code{font:14px ui-monospace,SFMono-Regular,Menlo,monospace;background:var(--bg2);padding:1px 5px;border-radius:5px}
:root{--hl-k:#a626a4;--hl-s:#3f8f3e;--hl-n:#b76b01;--hl-c:#80868f;--hl-f:#2f6bd8;--hl-b:#0184bc;--hl-fc:#3a62b8}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--hl-k:#d38cf0;--hl-s:#98c379;--hl-n:#e5a66d;--hl-c:#7f8694;--hl-f:#6cb4f5;--hl-b:#56c2cf;--hl-fc:#8fb6ee}}
:root[data-theme="dark"]{--hl-k:#d38cf0;--hl-s:#98c379;--hl-n:#e5a66d;--hl-c:#7f8694;--hl-f:#6cb4f5;--hl-b:#56c2cf;--hl-fc:#8fb6ee}
.tk-k{color:var(--hl-k);font-weight:600}.tk-s{color:var(--hl-s)}.tk-n{color:var(--hl-n)}.tk-c{color:var(--hl-c);font-style:italic}.tk-f{color:var(--hl-f);font-weight:600}.tk-b{color:var(--hl-b)}.tk-fc{color:var(--hl-fc)}
.cp-wrap{position:relative;margin:8px 16px}
textarea.cp-ed,pre.cp-hl{font:14px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;tab-size:4;-moz-tab-size:4;padding:10px 12px;border:1px solid var(--line);border-radius:10px;white-space:pre;word-wrap:normal;overflow-wrap:normal;letter-spacing:0;margin:0}
pre.cp-hl{position:absolute;inset:0;overflow:hidden;pointer-events:none;background:var(--canvas);color:var(--ink);border-color:transparent}
textarea.cp-ed{position:relative;display:block;width:100%;min-height:220px;resize:vertical;background:transparent;color:transparent;-webkit-text-fill-color:transparent;caret-color:var(--ink);overflow:auto}
textarea.cp-ed::selection{background:color-mix(in srgb,var(--acc) 35%,transparent);-webkit-text-fill-color:transparent}
textarea.cp-ed:focus{outline:2px solid var(--acc);outline-offset:0}
.cp-ctrl{display:flex;flex-wrap:wrap;gap:8px;align-items:center;padding:0 16px 12px;font:13px ui-sans-serif,system-ui,sans-serif;color:var(--muted)}
.cp-out{border-top:1px solid var(--line);background:var(--bg2);padding:10px 16px;font:14px ui-sans-serif,system-ui,sans-serif}
.cp-out:empty{display:none}
.cp-out pre{font:13px/1.45 ui-monospace,SFMono-Regular,Menlo,monospace;white-space:pre-wrap;margin:6px 0;padding:8px 10px;background:var(--canvas);border:1px solid var(--line);border-radius:8px;max-height:260px;overflow:auto}
.cp-out .t{margin:3px 0}.cp-out .ok{color:var(--good);font-weight:700}.cp-out .no{color:var(--bad);font-weight:700}.cp-out .msg{color:var(--ink2)}
.cp-sol{padding:0 16px 12px}
.cp-sol summary{cursor:pointer;font:600 13.5px ui-sans-serif,system-ui,sans-serif;color:var(--acc)}
.cp-sol pre{font:13px/1.45 ui-monospace,SFMono-Regular,Menlo,monospace;white-space:pre;overflow:auto;padding:10px 12px;background:var(--canvas);border:1px solid var(--line);border-radius:8px}
'''
p1 = one(p1, '@media print{', CSS + '@media print{')

# ---------- JS ----------
p6 = rd('p6_engine.js')
old_q = p6[p6.index("const LV={1:"):p6.index("/* ============================== theme")]
p6 = p6.replace(old_q, rd('js_quiz.js') + '\n')
code_js = rd('js_code.js').replace('__PROBLEMS__', json.dumps([{k: p[k] for k in ('id', 'title', 'prompt', 'starter', 'solution', 'tests')} for p in PROBS], ensure_ascii=False).replace('</', '<\\/')) \
                          .replace('__RUNNER__', json.dumps(rd('runner.py')))
p9 = rd('p9_figs3.js')
tests_js = rd('js_tests.js').replace('__TESTS__', json.dumps(TESTS, ensure_ascii=False).replace('</', '<\\/'))
PWA_JS = r'''/* ============================== PWA: install + offline ============================== */
(function(){const tb=document.getElementById('themeBtn');if(!tb||!window.MutationObserver)return;const IC=__THEME_ICONS__;
  const fix=()=>{const m=/(Auto|Light|Dark)\s*$/.exec(tb.textContent.trim());if(!m||tb.querySelector('svg'))return;tb.innerHTML=IC[m[1]]+'<span class="lbl">'+m[1]+'</span>';};
  fix();new MutationObserver(fix).observe(tb,{childList:true,characterData:true,subtree:true});})();
(function(){
  const btn=$('#installBtn'),help=$('#installHelp');if(!btn||!help)return;let deferred=null;
  const web=/^https?:$/.test(location.protocol);
  const standalone=(window.matchMedia&&matchMedia('(display-mode: standalone)').matches)||navigator.standalone===true;
  const ios=/iphone|ipad|ipod/i.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
  if(web&&'serviceWorker' in navigator){window.addEventListener('load',()=>{navigator.serviceWorker.register('__SW_PATH__').catch(e=>console.warn('Service worker registration failed:',e));});}
  window.addEventListener('beforeinstallprompt',e=>{e.preventDefault();deferred=e;if(!standalone)btn.hidden=false;});
  window.addEventListener('appinstalled',()=>{btn.hidden=true;help.hidden=true;deferred=null;});
  if(web&&ios&&!standalone)btn.hidden=false;
  btn.addEventListener('click',async()=>{
    if(deferred){const d=deferred;deferred=null;d.prompt();try{const c=await d.userChoice;if(c&&c.outcome==='accepted')btn.hidden=true;}catch(e){}}
    else help.hidden=!help.hidden;});
  $('button',help).addEventListener('click',()=>{help.hidden=true;});
  document.addEventListener('keydown',e=>{if(e.key==='Escape')help.hidden=true;});
})();
'''
PWA_JS = PWA_JS.replace('__THEME_ICONS__', json.dumps({'Auto': icons.svg('computer-desktop'), 'Light': icons.svg('sun'), 'Dark': icons.svg('moon')}))
p1 = with_icons(p1)
p9 = one(p9, '/* ============================== TOC + progress', code_js + '\n' + tests_js + '\n' + PWA_JS.replace('__SW_PATH__', '../sw.js') + '\n/* ============================== TOC + progress')
p9 = one(p9, "$$('input[data-done]').forEach(c=>{c.checked=done.includes(c.dataset.done);});}", "$$('input[data-done]').forEach(c=>{c.checked=done.includes(c.dataset.done);});updateScores();}")

out = p1 + body + p6 + rd('p7_figs1.js') + rd('p8_figs2.js') + p9
ARGS = sys.argv[1:]
MODULE_ONLY = ARGS[ARGS.index('--module') + 1] if '--module' in ARGS else None
POS = [a for i, a in enumerate(ARGS) if not a.startswith('--') and (i == 0 or ARGS[i - 1] != '--module')]
OUT = POS[0] if POS else os.path.join(ROOT, 'linear-algebra', 'index.html')
if not MODULE_ONLY:
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, 'w').write(out)
print('built', len(out), 'bytes; questions', sum(len(v) for v in Q.values()), 'problems', len(PROBS))

# ============================== home page (Math for ML) ==============================
HOME_TITLE = 'Math for ML: the math behind machine learning, made visual'
HOME_DESC = ("Free, interactive lessons on the math behind machine learning and deep learning: draggable figures, quizzes with worked "
             "solutions, Python graded in your browser, and full-length tests. Starts with all of Linear Algebra; calculus, "
             "probability, optimization and transformer math are next.")
HOME_ALT = ('Banner: "Math for ML". A transformed grid with the basis vectors i-hat and j-hat spanning a shaded parallelogram, '
            'a gradient formula and a Python attention function, with the list of modules.')
head_src = rd('head.html')
TOKENS = head_src[head_src.index('<style>') + len('<style>'):head_src.index('*{box-sizing:border-box}')].strip()
HOME_META = share_meta(SITE, SITE + 'og-math-for-ml.jpg', HOME_TITLE, HOME_DESC, HOME_ALT)

# ============================== modules ==============================
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import build_modules
_figs3 = rd('figures-3.js')
MOD_CTX = dict(DS_HEAD=DS_HEAD, ROOT=ROOT, SITE=SITE, share_meta=share_meta, ENGINE=p6, CODE_TMPL=rd('code.js'), RUNNER=rd('runner.py'), PWA=PWA_JS,
               CSS=p1[p1.index('<style>') + len('<style>'):p1.index('</style>')],
               BODY_TOP=p1[p1.index('<body>'):p1.index('<main id="main"><div class="wrap">') + len('<main id="main"><div class="wrap">')],
               TOC_TAIL=_figs3[_figs3.index('/* ============================== init figures'):].replace(
                   "$$('input[data-done]').forEach(c=>{c.checked=done.includes(c.dataset.done);});}",
                   "$$('input[data-done]').forEach(c=>{c.checked=done.includes(c.dataset.done);});updateScores();}"))
SKIP_MODULES = os.environ.get('MFML_SKIP_MODULES') == '1'   # test the site shell while modules are still being written
MODULES = [] if (SKIP_MODULES and not MODULE_ONLY) else build_modules.build_all(MOD_CTX, only=MODULE_ONLY)
if not MODULE_ONLY and not POS:
    import build_home
    PROFILE_META = share_meta(SITE + 'profile/', SITE + 'og-math-for-ml.jpg', 'Your profile · Math for ML', 'Your level, XP, streak, quests and achievements in Math for ML, stored in a local SQLite database on your device.', HOME_ALT)
    build_home.build_site(dict(ROOT=ROOT, HOME_META=HOME_META, PROFILE_META=PROFILE_META, TOKENS=TOKENS, PWA=PWA_JS, DS_HEAD=DS_HEAD, with_icons=with_icons),
                          [] if SKIP_MODULES else build_modules.list_modules(ROOT))

