"""Heroicons v2 (outline, MIT, vendored in src/shared/icons) for the design system: inline SVG and CSS mask data URIs."""
import os, re, urllib.parse
DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'src', 'shared', 'icons')
STROKE = '1.35'   # design.md: Heroicons outline at 1.35 stroke

def paths(name):
    s = open(os.path.join(DIR, name + '.svg'), encoding='utf-8').read()
    return ''.join(re.findall(r'<path[^>]*/>', s))

def svg(name, cls='ic'):
    return ('<svg class="%s" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="%s" aria-hidden="true" focusable="false">%s</svg>'
            % (cls, STROKE, paths(name)))

def mask(name):
    raw = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#000" stroke-width="%s">%s</svg>' % (STROKE, paths(name))
    return 'url("data:image/svg+xml,%s")' % urllib.parse.quote(raw, safe=' /=:,.-')

def fill_css(css):
    """Replace icon(name) placeholders in a stylesheet with mask data URIs."""
    return re.sub(r'icon\(([a-z0-9-]+)\)', lambda m: mask(m.group(1)), css)

def all_icons():
    return {f[:-4]: paths(f[:-4]) for f in sorted(os.listdir(DIR)) if f.endswith('.svg')}
