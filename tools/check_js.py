"""Syntax-check every inline script and the service worker with Node."""
import os, re, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = ['index.html', os.path.join('linear-algebra', 'index.html')] + sorted(
    os.path.join(d, 'index.html') for d in os.listdir(ROOT) if os.path.isfile(os.path.join(ROOT, 'src', 'modules', d, 'module.json')) and os.path.isfile(os.path.join(ROOT, d, 'index.html')))
bad = 0
with tempfile.TemporaryDirectory() as tmp:
    targets = [('sw.js', os.path.join(ROOT, 'sw.js'))]
    for page in PAGES:
        html = open(os.path.join(ROOT, page), encoding='utf-8').read()
        for k, js in enumerate(re.findall(r'<script>(.*?)</script>', html, re.S)):
            path = os.path.join(tmp, '%s-%d.js' % (page.replace(os.sep, '_'), k))
            open(path, 'w', encoding='utf-8').write(js)
            targets.append(('%s script %d' % (page, k + 1), path))
    for name, path in targets:
        r = subprocess.run(['node', '--check', path], capture_output=True, text=True)
        print('  %s  %s' % ('ok  ' if r.returncode == 0 else 'FAIL', name))
        if r.returncode:
            bad += 1; print(r.stderr[-800:])
print('javascript syntax: %s' % ('ok' if not bad else '%d file(s) failed' % bad))
sys.exit(1 if bad else 0)
