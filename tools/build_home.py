"""Builds the site-wide files from the list of modules: the home page (index.html), the service worker (sw.js)
and the app manifest (manifest.webmanifest). Called from build.py (full builds only, never with --module)."""
import hashlib, html, json, os, re, runpy

# Shown as "Planned" until the module's folder exists.
PLANNED = [
    dict(slug='calculus', number=2, title='Calculus & Backpropagation', topics=['Derivatives, gradients, the chain rule', 'Jacobians, Hessians, matrix calculus', 'Capstone: build a tiny autodiff engine and train a network']),
    dict(slug='probability', number=3, title='Probability, Statistics & Information Theory', topics=["Gaussians, Bayes' rule, MLE and MAP", 'Entropy, cross-entropy, KL divergence', 'Why MSE and cross-entropy are the losses we use']),
    dict(slug='optimization', number=4, title='Optimization', topics=['Gradient descent, momentum, RMSProp, Adam', 'Convexity, saddle points, L1 vs L2', 'Optimizers racing on live loss surfaces']),
    dict(slug='linear-algebra-2', number=5, title='Linear Algebra II', topics=['Orthogonality, QR, the SVD', 'PCA, low-rank approximation, pseudoinverse', 'Tensors, einsum and broadcasting']),
    dict(slug='deep-learning', number=6, title='Deep Learning & Transformer Math', topics=['Backprop by hand, initialization, normalization', 'Attention, multi-head, positional encodings', 'Capstone: a tested mini attention block']),
]
LA = dict(slug='linear-algebra', number=1, title='Linear Algebra', ns='la-', chapters=16, figures=18, questions=370, python=53, tests=10,
          short="All 16 chapters of 3Blue1Brown's <em>Essence of Linear Algebra</em>: vectors, matrices as transformations, determinants, inverses, "
                "dot and cross products, change of basis, eigenvectors, and abstract vector spaces, each linked to where it shows up in ML.")
E = lambda s: html.escape(s, quote=True)


def module_stats(m):
    d = m['dir']
    srcs = [open(os.path.join(d, 'chapters', f), encoding='utf-8').read() for f in m['chapter_files']]
    P = runpy.run_path(os.path.join(d, 'problems.py'))['P']
    T = runpy.run_path(os.path.join(d, 'tests.py'))['TESTS']
    return dict(slug=m['slug'], number=m['number'], title=m['title'], ns=m['slug'] + '-', chapters=len(srcs),
                figures=sum(len(re.findall(r'data-fig="', s)) for s in srcs),
                questions=sum(len(re.findall(r'<div class="q" data-l=', s)) for s in srcs) + sum(len(t['questions']) for t in T),
                python=len(P) + sum(len(t.get('code', [])) for t in T), tests=len(T), short=E(m['short']))


def card(mod, live):
    if not live:
        return ('      <div class="card soon">\n        <span class="tag planned">Planned</span>\n        <div class="num">MODULE %d</div>\n'
                '        <h3>%s</h3>\n        <ul>%s</ul>\n      </div>') % (mod['number'], E(mod['title']), ''.join('<li>%s</li>' % E(t) for t in mod['topics']))
    return ('      <div class="card live" data-ns="%s" data-total="%d">\n        <span class="tag live">Available now</span>\n        <div class="num">MODULE %d</div>\n'
            '        <h3>%s</h3>\n        <div>%s</div>\n'
            '        <div class="ui" style="font-size:13px"><span class="ptxt">0 / %d chapters done</span><div class="bar"><span></span></div></div>\n'
            '        <div class="foot"><a class="btn primary open" href="%s/">Open</a><span class="muted ui" style="font-size:13px">%d chapters · %d tests</span></div>\n'
            '      </div>') % (mod['ns'], mod['chapters'], mod['number'], E(mod['title']), mod['short'], mod['chapters'], mod['slug'], mod['chapters'], mod['tests'])


def build_site(ctx, modules):
    root = ctx['ROOT']
    built = {m['slug']: module_stats(m) for m in modules}
    live = [LA] + [built[s] for s in sorted(built, key=lambda s: built[s]['number'])]
    all_mods = sorted([dict(LA, live=True)] + [dict(built[p['slug']], live=True) if p['slug'] in built else dict(p, live=False) for p in PLANNED],
                      key=lambda x: x['number'])
    tot = {k: sum(x[k] for x in live) for k in ('figures', 'questions', 'python', 'tests', 'chapters')}
    stats = ''.join('<span class="pill">%s</span>' % s for s in (
        '%d modules live' % len(live) if len(live) > 1 else '1 module live', '%d chapters' % tot['chapters'], '%d interactive figures' % tot['figures'],
        '{:,} quiz questions'.format(tot['questions']), '%d Python problems' % tot['python'], '%d full-length tests' % tot['tests']))
    cards = '\n'.join(card(m, m['live']) for m in all_mods)
    path = '<i>→</i>'.join('<span%s>%s</span>' % (' class="on"' if m['live'] else '', E(m['title'])) for m in all_mods)

    home = open(os.path.join(root, 'src', 'home', 'index.html'), encoding='utf-8').read()
    for k, v in {'{{META}}': ctx['HOME_META'], '{{TOKENS}}': ctx['TOKENS'], '{{PWA_JS}}': ctx['PWA'].replace('__SW_PATH__', 'sw.js'),
                 '{{STATS}}': stats, '{{MODULE_CARDS}}': cards, '{{PATH}}': path}.items():
        assert home.count(k) == 1, k
        home = home.replace(k, v)
    open(os.path.join(root, 'index.html'), 'w', encoding='utf-8').write(home)

    # game layer: copy the worker and styles, fill in the module list, build the profile page
    gdir = os.path.join(root, 'assets', 'game'); os.makedirs(gdir, exist_ok=True)
    for f in ('db-worker.js', 'game.css'):
        open(os.path.join(gdir, f), 'w', encoding='utf-8').write(open(os.path.join(root, 'src', 'game', f), encoding='utf-8').read())
    reg = [{'slug': m['slug'], 'ns': m['ns'], 'title': m['title'], 'chapters': m['chapters'], 'path': m['slug'] + '/'} for m in live]
    game = open(os.path.join(root, 'src', 'game', 'game.js'), encoding='utf-8').read()
    assert game.count('const MODULES = __MODULES__;') == 1
    open(os.path.join(gdir, 'game.js'), 'w', encoding='utf-8').write(game.replace('const MODULES = __MODULES__;', 'const MODULES = ' + json.dumps(reg, ensure_ascii=False) + ';'))
    prof = open(os.path.join(root, 'src', 'profile', 'index.html'), encoding='utf-8').read()
    for k, v in {'{{META}}': ctx['PROFILE_META'], '{{TOKENS}}': ctx['TOKENS'], '{{PWA_JS}}': ctx['PWA'].replace('__SW_PATH__', '../sw.js')}.items():
        assert prof.count(k) == 1, k
        prof = prof.replace(k, v)
    os.makedirs(os.path.join(root, 'profile'), exist_ok=True)
    open(os.path.join(root, 'profile', 'index.html'), 'w', encoding='utf-8').write(prof)

    # service worker: every page, plus the files every page needs offline
    pages = ['./', 'profile/'] + ['%s/' % m['slug'] for m in live]
    fonts = sorted('assets/katex/fonts/' + f for f in os.listdir(os.path.join(root, 'assets', 'katex', 'fonts')) if f.endswith('.woff2'))
    assets = ['manifest.webmanifest', 'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-192.png', 'icons/maskable-512.png',
              'icons/apple-touch-icon.png', 'assets/katex/katex.min.css', 'assets/game/game.js', 'assets/game/game.css', 'assets/game/db-worker.js',
              'assets/sqlite/sqlite3.mjs', 'assets/sqlite/sqlite3.wasm'] + fonts
    version = 'mfml-core-' + hashlib.sha1(json.dumps([pages, assets]).encode()).hexdigest()[:10]
    sw = open(os.path.join(root, 'src', 'shared', 'sw.template.js'), encoding='utf-8').read()
    sw = sw.replace('__VERSION__', version).replace('__PAGES__', json.dumps(pages)).replace('__ASSETS__', json.dumps(assets, indent=2))
    open(os.path.join(root, 'sw.js'), 'w', encoding='utf-8').write(sw)

    # manifest: a shortcut for each live module
    manifest = {
        'id': './', 'name': 'Math for ML', 'short_name': 'Math for ML',
        'description': 'The math behind machine learning and deep learning, made visual: draggable figures, quizzes with worked solutions, Python graded in your browser, and full-length tests.',
        'start_url': './', 'scope': './', 'display': 'standalone', 'orientation': 'any', 'background_color': '#111318', 'theme_color': '#111318',
        'lang': 'en', 'categories': ['education', 'productivity'],
        'icons': [{'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
                  {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
                  {'src': 'icons/maskable-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'maskable'},
                  {'src': 'icons/maskable-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'}],
        'shortcuts': [{'name': m['title'], 'short_name': m['title'][:24], 'url': m['slug'] + '/',
                       'icons': [{'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'}]} for m in live],
        'screenshots': [{'src': 'og-math-for-ml.jpg', 'sizes': '1200x630', 'type': 'image/jpeg', 'form_factor': 'wide',
                         'label': 'Math for ML: interactive figures, quizzes, Python problems and full-length tests'}]}
    open(os.path.join(root, 'manifest.webmanifest'), 'w', encoding='utf-8').write(json.dumps(manifest, indent=2, ensure_ascii=False) + '\n')
    print('built home page, sw.js and manifest: %d live modules, %d chapters, %d figures, %d questions, %d python problems, %d tests'
          % (len(live), tot['chapters'], tot['figures'], tot['questions'], tot['python'], tot['tests']))
