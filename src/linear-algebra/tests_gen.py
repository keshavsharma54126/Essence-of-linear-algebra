"""Generate 10 full-length tests (25 MCQs each). Every computed answer is cross-checked with numpy."""
import random, json, math, os
_HERE = os.path.dirname(os.path.abspath(__file__))
from fractions import Fraction as F
import numpy as np

MI = '−'
def fs(x):
    if isinstance(x, str): return x
    if isinstance(x, F):
        if x.denominator == 1: x = x.numerator
        else: return (MI if x < 0 else '') + '%d/%d' % (abs(x.numerator), x.denominator)
    if isinstance(x, (float, np.floating)):
        if abs(x - round(x)) < 1e-9: x = int(round(x))
        else: return ('%g' % x).replace('-', MI)
    return str(int(x)).replace('-', MI)
def vs(v): return '(' + ', '.join(fs(x) for x in v) + ')'
def mh(M):
    n = len(M[0])
    return '<span class="mat"><span class="mg" style="grid-template-columns:repeat(%d,auto)">%s</span></span>' % (n, ''.join('<span>%s</span>' % fs(c) for r in M for c in r))
def cv(v): return mh([[x] for x in v])
def B(s): return '<b>%s</b>' % s
def ri(rng, a, b, nz=False):
    while True:
        x = rng.randint(a, b)
        if not (nz and x == 0): return x
def rv(rng, n, a, b, nz=False):
    while True:
        v = [ri(rng, a, b) for _ in range(n)]
        if not (nz and all(x == 0 for x in v)): return v
def pv(rng, v, k=8):
    out = []
    for _ in range(k):
        w = list(v); i = rng.randrange(len(w)); w[i] += rng.choice([-2, -1, 1, 2]); out.append(w)
    return out
def mul(M, v): return [sum(M[i][j] * v[j] for j in range(len(v))) for i in range(len(M))]
def mm(A, Bm): return [[sum(A[i][k] * Bm[k][j] for k in range(len(Bm))) for j in range(len(Bm[0]))] for i in range(len(A))]
def T(M): return [list(r) for r in zip(*M)]
def det2(M): return M[0][0] * M[1][1] - M[0][1] * M[1][0]
def det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)
def cross(a, b): return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]
def dot(a, b): return sum(x * y for x, y in zip(a, b))
def chk(a, b): assert np.allclose(np.array(a, dtype=float), np.array(b, dtype=float)), (a, b)
def unimod(rng):
    while True:
        x, y = ri(rng, -2, 2), ri(rng, -2, 2)
        if x or y: break
    M = [[1 + x * y, x], [y, 1]]
    if rng.random() < .5: M = [M[1], M[0]]
    if rng.random() < .5: M = [[-M[0][0], M[0][1]], [-M[1][0], M[1][1]]]
    assert abs(det2(M)) == 1
    return M
def inv2i(M):  # integer inverse of a unimodular matrix
    d = det2(M); return [[M[1][1] * d, -M[0][1] * d], [-M[1][0] * d, M[0][0] * d]]
def coef(c, sym, first=False):
    if c == 0: return ''
    s = sym if abs(c) == 1 else fs(abs(c)) + sym
    if first: return (MI if c < 0 else '') + s
    return (' − ' if c < 0 else ' + ') + s
def poly(cs):
    names = ['', 'x', 'x²', 'x³', 'x⁴']; out = ''
    for k, c in enumerate(cs):
        if c == 0: continue
        sym = names[k]
        if k == 0: t = fs(abs(c))
        else: t = sym if abs(c) == 1 else fs(abs(c)) + sym
        out += ((MI if c < 0 else '') if not out else (' − ' if c < 0 else ' + ')) + t
    return out or '0'
def sqrt_str(n):
    if n == 0: return '0'
    k, m = 1, n
    for f in range(int(math.isqrt(n)), 1, -1):
        if n % (f * f) == 0: k, m = f, n // (f * f); break
    if m == 1: return str(k)
    return ('%d√%d' % (k, m)) if k > 1 else '√%d' % m

def Q(ch, stem, correct, cands, exp):
    opts = [correct]
    for d in cands:
        if d not in opts: opts.append(d)
        if len(opts) == 4: break
    assert len(opts) == 4, ('not enough distractors', stem, opts)
    return dict(ch=ch, stem=stem, opts=opts, exp=exp)

# ------------------------------------------------------------------ generators
def g_combo(r):
    v, w = rv(r, 2, -5, 5, True), rv(r, 2, -5, 5, True); a, b = ri(r, -3, 3, True), ri(r, -3, 3, True)
    ans = [a * v[i] + b * w[i] for i in range(2)]; chk(ans, a * np.array(v) + b * np.array(w))
    c = [vs([a * v[i] - b * w[i] for i in range(2)]), vs([b * v[i] + a * w[i] for i in range(2)])] + [vs(x) for x in pv(r, ans)]
    return Q('ch1', 'Let %s = %s and %s = %s. What is %s%s?' % (B('v'), vs(v), B('w'), vs(w), coef(a, B('v'), True), coef(b, B('w'))), vs(ans), c,
             '%s·%s + %s·%s = %s + %s = %s.' % (fs(a), vs(v), fs(b), vs(w), vs([a * x for x in v]), vs([b * x for x in w]), vs(ans)))
def g_norm(r):
    base = r.choice([(3, 4), (5, 12), (6, 8), (8, 15), (7, 24), (1, 2, 2), (2, 3, 6), (1, 4, 8), (4, 4, 7), (2, 6, 9), (2, 10, 11)])
    v = [x * r.choice([-1, 1]) for x in base]; r.shuffle(v); S = sum(x * x for x in v); L = math.isqrt(S); assert L * L == S
    c = [str(sum(abs(x) for x in v)), str(S), str(L + 1), str(L - 1), '√' + str(sum(abs(x) for x in v))]
    return Q('ch1', 'What is the length of %s = %s?' % (B('v'), vs(v)), str(L), c, '|%s| = √(%s) = √%d = %d.' % (B('v'), ' + '.join(fs(x) + '²' for x in v), S, L))
def g_dep(r):
    a = ri(r, -4, 4, True); t = r.choice([-3, -2, 2, 3]); k = ri(r, -5, 5, True); b, c = t * a, t * k
    assert a * c - k * b == 0
    cand = [fs(-k), fs(c), fs(k + 1), fs(k - 1), fs(b)]
    return Q('ch2', 'For which value of k are (%s, k) and (%s, %s) linearly dependent?' % (fs(a), fs(b), fs(c)), fs(k), cand,
             'Dependent ⇔ the determinant is 0: %s·%s − k·%s = 0, so k = %s. Check: (%s, %s) = %s·(%s, %s).' % (fs(a), fs(c), fs(b), fs(k), fs(b), fs(c), fs(t), fs(a), fs(k)))
def g_coords(r):
    while True:
        b1, b2 = rv(r, 2, -3, 3, True), rv(r, 2, -3, 3, True)
        if det2([[b1[0], b2[0]], [b1[1], b2[1]]]) in (-1, 1, 2, -2, 3, -3): break
    while True:
        al, be = ri(r, -3, 3), ri(r, -3, 3)
        if al and be and al != be: break
    v = [al * b1[i] + be * b2[i] for i in range(2)]
    chk(np.linalg.solve(np.array([b1, b2]).T, v), [al, be])
    c = [vs([be, al]), vs([-al, be]), vs([al, -be]), vs(v)] + [vs(x) for x in pv(r, [al, be])]
    return Q('ch2', 'Write %s = %s in the basis %s = %s, %s = %s. Which (a, b) gives %s = a%s + b%s?' % (B('v'), vs(v), B('b₁'), vs(b1), B('b₂'), vs(b2), B('v'), B('b₁'), B('b₂')),
             vs([al, be]), c, '%s·%s + %s·%s = %s. Because b₁, b₂ form a basis, this pair is the only one.' % (fs(al), vs(b1), fs(be), vs(b2), vs(v)))
def g_matvec2(r):
    while True:
        M = [rv(r, 2, -4, 4), rv(r, 2, -4, 4)]; v = rv(r, 2, -3, 3, True)
        if M != T(M) and v[0] != v[1]: break
    ans = mul(M, v); chk(ans, np.array(M) @ v)
    c = [vs(mul(T(M), v)), vs(mul(M, v[::-1])), vs([-x for x in ans])] + [vs(x) for x in pv(r, ans)]
    return Q('ch3', 'Compute %s%s.' % (mh(M), cv(v)), vs(ans), c,
             '%s·%s + %s·%s = %s (combine the columns).' % (fs(v[0]), vs(T(M)[0]), fs(v[1]), vs(T(M)[1]), vs(ans)))
def g_images(r):
    while True:
        c1, c2 = rv(r, 2, -3, 3, True), rv(r, 2, -3, 3, True); x, y = ri(r, -3, 3, True), ri(r, -3, 3, True)
        if c1 != c2 and x != y: break
    ans = [x * c1[i] + y * c2[i] for i in range(2)]; chk(ans, np.array([c1, c2]).T @ [x, y])
    wrong = [x * c1[0] + y * c1[1], x * c2[0] + y * c2[1]]
    c = [vs([x * c2[i] + y * c1[i] for i in range(2)]), vs(wrong), vs([c1[0] + c2[0], c1[1] + c2[1]])] + [vs(z) for z in pv(r, ans)]
    return Q('ch3', 'A linear transformation T sends î → %s and ĵ → %s. Where does it send (%s, %s)?' % (vs(c1), vs(c2), fs(x), fs(y)), vs(ans), c,
             'T(x, y) = x·T(î) + y·T(ĵ) = %s·%s + %s·%s = %s.' % (fs(x), vs(c1), fs(y), vs(c2), vs(ans)))
def g_frombasis(r):
    while True:
        c1, c2 = rv(r, 2, -4, 4, True), rv(r, 2, -4, 4, True)
        if c1[1] != c2[0] and c1 != c2 and c1 != [-x for x in c2]: break
    M = [[c1[0], c2[0]], [c1[1], c2[1]]]
    c = [mh(T(M)), mh([[c2[0], c1[0]], [c2[1], c1[1]]]), mh([[c1[1], c2[1]], [c1[0], c2[0]]]), mh([[-c1[0], c2[0]], [-c1[1], c2[1]]])]
    return Q('ch3', 'T sends î → %s and ĵ → %s. What is its matrix?' % (vs(c1), vs(c2)), mh(M), c, 'The landing spots are the columns: first column %s, second column %s.' % (vs(c1), vs(c2)))
KNOWN = [('rotates the plane 90° counter-clockwise', [[0, -1], [1, 0]]), ('rotates the plane 90° clockwise', [[0, 1], [-1, 0]]), ('rotates the plane 180°', [[-1, 0], [0, -1]]),
         ('reflects across the x-axis', [[1, 0], [0, -1]]), ('reflects across the y-axis', [[-1, 0], [0, 1]]), ('reflects across the line y = x', [[0, 1], [1, 0]]),
         ('reflects across the line y = −x', [[0, -1], [-1, 0]]), ('projects onto the x-axis', [[1, 0], [0, 0]]), ('projects onto the y-axis', [[0, 0], [0, 1]]),
         ('shears horizontally, sending ĵ to (2, 1)', [[1, 2], [0, 1]]), ('shears vertically, sending î to (1, 2)', [[1, 0], [2, 1]]), ('triples x-coordinates and keeps y-coordinates', [[3, 0], [0, 1]])]
def g_known(r):
    i = r.randrange(len(KNOWN)); d, M = KNOWN[i]; others = [m for j, (_, m) in enumerate(KNOWN) if j != i]; r.shuffle(others)
    return Q('ch3', 'Which matrix %s?' % d, mh(M), [mh(m) for m in others], 'Check where î and ĵ land: î → %s and ĵ → %s, so those are the columns.' % (vs(T(M)[0]), vs(T(M)[1])))
def g_matmul(r):
    while True:
        A, Bm = [rv(r, 2, -3, 3), rv(r, 2, -3, 3)], [rv(r, 2, -3, 3), rv(r, 2, -3, 3)]
        if mm(A, Bm) != mm(Bm, A) and det2(A) != 0: break
    ans = mm(A, Bm); chk(ans, np.array(A) @ np.array(Bm))
    c = [mh(mm(Bm, A)), mh([[A[i][j] * Bm[i][j] for j in range(2)] for i in range(2)]), mh(T(ans)), mh(mm(T(A), Bm))]
    return Q('ch4', 'Compute %s%s.' % (mh(A), mh(Bm)), mh(ans), c,
             'Column 1 = A·%s = %s; column 2 = A·%s = %s.' % (vs(T(Bm)[0]), vs(T(ans)[0]), vs(T(Bm)[1]), vs(T(ans)[1])))
def g_order(r):
    while True:
        (da, A), (db, Bm) = r.sample(KNOWN, 2)
        if mm(Bm, A) != mm(A, Bm): break
    ans = mm(Bm, A); chk(ans, np.array(Bm) @ np.array(A))
    c = [mh(mm(A, Bm)), mh([[A[i][j] + Bm[i][j] for j in range(2)] for i in range(2)]), mh([[A[i][j] * Bm[i][j] for j in range(2)] for i in range(2)]), mh(T(ans))]
    return Q('ch4', 'First apply A = %s (it %s), then B = %s (it %s). Which single matrix does both?' % (mh(A), da, mh(Bm), db), mh(ans), c,
             'A acts first, so the product is BA (read right to left). BA = %s.' % mh(ans))
def g_prodcol(r):
    while True:
        A, Bm = [rv(r, 2, -3, 3), rv(r, 2, -3, 3)], [rv(r, 2, -3, 3), rv(r, 2, -3, 3)]
        if mm(A, Bm) != mm(Bm, A): break
    AB = mm(A, Bm); ans = T(AB)[1]; chk(ans, (np.array(A) @ np.array(Bm))[:, 1])
    c = [vs(T(mm(Bm, A))[1]), vs(AB[1]), vs(T(A)[1]), vs(T(Bm)[1])] + [vs(x) for x in pv(r, ans)]
    return Q('ch4', 'A = %s, B = %s. What is the <em>second column</em> of AB?' % (mh(A), mh(Bm)), vs(ans), c,
             'Column 2 of AB = A·(column 2 of B) = A·%s = %s.' % (vs(T(Bm)[1]), vs(ans)))
def g_matvec3(r):
    while True:
        M = [rv(r, 3, -3, 3) for _ in range(3)]; v = rv(r, 3, -2, 2, True)
        if M != T(M): break
    ans = mul(M, v); chk(ans, np.array(M) @ v)
    c = [vs(mul(T(M), v)), vs([-x for x in ans])] + [vs(x) for x in pv(r, ans)]
    return Q('ch5', 'Compute %s%s.' % (mh(M), cv(v)), vs(ans), c,
             '%s = %s.' % (' + '.join('%s·%s' % (fs(v[j]), vs(T(M)[j])) for j in range(3)), vs(ans)))
ROT3 = [('rotates space 90° about the x-axis, turning the y-axis toward the z-axis', [[1, 0, 0], [0, 0, -1], [0, 1, 0]]),
        ('rotates space 90° about the y-axis, turning the z-axis toward the x-axis', [[0, 0, 1], [0, 1, 0], [-1, 0, 0]]),
        ('rotates space 90° about the z-axis, turning the x-axis toward the y-axis', [[0, -1, 0], [1, 0, 0], [0, 0, 1]]),
        ('rotates space 180° about the z-axis', [[-1, 0, 0], [0, -1, 0], [0, 0, 1]]),
        ('rotates space 180° about the x-axis', [[1, 0, 0], [0, -1, 0], [0, 0, -1]]),
        ('reflects space across the xy-plane (z → −z)', [[1, 0, 0], [0, 1, 0], [0, 0, -1]]),
        ('reflects space across the yz-plane (x → −x)', [[-1, 0, 0], [0, 1, 0], [0, 0, 1]]),
        ('flattens space onto the xy-plane', [[1, 0, 0], [0, 1, 0], [0, 0, 0]]),
        ('doubles every z-coordinate and leaves x and y alone', [[1, 0, 0], [0, 1, 0], [0, 0, 2]])]
def g_rot3(r):
    i = r.randrange(len(ROT3)); d, M = ROT3[i]
    others = [m for j, (_, m) in enumerate(ROT3) if j != i]; r.shuffle(others)
    c = ([mh(T(M))] if T(M) != M else []) + [mh(m) for m in others]
    return Q('ch5', 'Which matrix %s?' % d, mh(M), c,
             'Follow the basis vectors: î → %s, ĵ → %s, k̂ → %s. Those are the columns.' % tuple(vs(x) for x in T(M)))
def g_det2(r):
    while True:
        a, b, c, d = [ri(r, -6, 6) for _ in range(4)]
        if a * d - b * c != 0 and b * c != 0: break
    ans = a * d - b * c; chk(ans, np.linalg.det([[a, b], [c, d]]))
    cand = [fs(a * d + b * c), fs(b * c - a * d), fs(a * c - b * d), fs(a * b - c * d), fs(ans + 1), fs(ans - 2)]
    return Q('ch6', 'det %s = ?' % mh([[a, b], [c, d]]), fs(ans), cand, '(%s)(%s) − (%s)(%s) = %s − %s = %s.' % (fs(a), fs(d), fs(b), fs(c), fs(a * d), fs(b * c), fs(ans)))
def g_det3(r):
    while True:
        M = [rv(r, 3, -3, 3) for _ in range(3)]; d = det3(M)
        if d != 0: break
    chk(d, np.linalg.det(M)); (a, b, c), (dd, e, f), (g, h, i) = M
    plus = a * (e * i - f * h) + b * (dd * i - f * g) + c * (dd * h - e * g)
    cand = [fs(-d), fs(plus), fs(d + 2), fs(d - 3), fs(d + 6)]
    return Q('ch6', 'det %s = ?' % mh(M), fs(d), cand,
             'Expand along the top row: %s·(%s) − %s·(%s) + %s·(%s) = %s.' % (fs(a), fs(e * i - f * h), fs(b), fs(dd * i - f * g), fs(c), fs(dd * h - e * g), fs(d)))
def g_area(r):
    while True:
        M = [rv(r, 2, -4, 4), rv(r, 2, -4, 4)]; d = det2(M)
        if d != 0 and abs(d) != 1: break
    S = r.choice([2, 3, 4, 5, F(1, 2), F(3, 2)]); shape = r.choice(['triangle', 'circle', 'blob', 'square'])
    ans = abs(d) * S; chk(float(ans), abs(np.linalg.det(M)) * float(S))
    cand = [fs(d * S), fs(S), fs(abs(d) + S), fs(d * d * S), fs(F(S) / abs(d))]
    return Q('ch6', 'A %s of area %s is transformed by %s. What is its new area?' % (shape, fs(S), mh(M)), fs(ans), cand,
             'det = %s, so every area is multiplied by |det| = %d: %s × %d = %s.' % (fs(d), abs(d), fs(S), abs(d), fs(ans)))
def g_detprops(r):
    n = r.choice([2, 3]); p, q = ri(r, -4, 4, True), ri(r, -3, 3, True)
    var = r.choice(['kAB', 'inv', 'T'])
    if var == 'kAB':
        k = r.choice([2, 3, -2]); ans = k ** n * p * q
        cand = [fs(k * p * q), fs(n * k * p * q), fs(k ** n * (p + q)), fs(-ans), fs(k ** (5 - n) * p * q)]
        return Q('ch6', 'A and B are %d×%d with det A = %s and det B = %s. What is det(%sAB)?' % (n, n, fs(p), fs(q), fs(k)), fs(ans), cand,
                 'Scaling an n×n matrix by k multiplies det by kⁿ, and determinants multiply: %s^%d·%s·%s = %s.' % (fs(k), n, fs(p), fs(q), fs(ans)))
    if var == 'inv':
        ans = F(q, p); cand = [fs(F(p, q)), fs(-ans), fs(q - p), fs(p * q), fs(F(1, p * q))]
        return Q('ch6', 'det A = %s and det B = %s. What is det(A⁻¹B)?' % (fs(p), fs(q)), fs(ans), cand, 'det(A⁻¹) = 1/det A, so det(A⁻¹B) = %s/%s = %s.' % (fs(q), fs(p), fs(ans)))
    ans = p * q * q; cand = [fs(p * p * q), fs(2 * p * q), fs(p * q), fs(-ans), fs(p + q * q)]
    return Q('ch6', 'det A = %s and det B = %s. What is det(Aᵀ B²)?' % (fs(p), fs(q)), fs(ans), cand, 'det(Aᵀ) = det A and det(B²) = (det B)²: %s·%s² = %s.' % (fs(p), fs(q), fs(ans)))
def g_detzero(r):
    while True:
        a, b, k = ri(r, -4, 4, True), ri(r, -4, 4, True), ri(r, -6, 6, True)
        if (a * k) % b == 0: c = a * k // b; break
    assert a * k - b * c == 0
    cand = [fs(-k), fs(b * c), fs(k + 1), fs(k - 2), fs(c)]
    return Q('ch6', 'For which k does %s have determinant 0?' % mh([[a, b], [c, 'k']]), fs(k), cand,
             'det = %s·k − %s·%s = 0, so k = %s/%s = %s.' % (fs(a), fs(b), fs(c), fs(b * c), fs(a), fs(k)))
def g_inv2(r):
    while True:
        M = unimod(r)
        if M not in ([[1, 0], [0, 1]], [[-1, 0], [0, 1]], [[1, 0], [0, -1]], [[-1, 0], [0, -1]]): break
    Mi = inv2i(M); chk(Mi, np.linalg.inv(M)); (a, b), (c, d) = M
    cand = [mh([[d, b], [c, a]]), mh([[a, -b], [-c, d]]), mh([[-x for x in row] for row in Mi]), mh(T(Mi)), mh(M)]
    return Q('ch7', 'What is the inverse of %s?' % mh(M), mh(Mi), cand,
             'det = %s, so A⁻¹ = (1/%s)%s = %s. Check: A·A⁻¹ = I.' % (fs(det2(M)), fs(det2(M)), mh([[d, -b], [-c, a]]), mh(Mi)))
def g_solve2(r):
    while True:
        M = [rv(r, 2, -4, 4), rv(r, 2, -4, 4)]; x = rv(r, 2, -4, 4, True)
        if det2(M) != 0 and x[0] != x[1] and x[0] != -x[1]: break
    b = mul(M, x); chk(np.linalg.solve(M, b), x)
    (a1, a2), (a3, a4) = M
    c = [vs(x[::-1]), vs([-x[0], x[1]]), vs(b), vs([x[0], -x[1]])] + [vs(z) for z in pv(r, x)]
    return Q('ch7', 'Solve %sx %s = %s and %sx %s = %s.' % (fs(a1), coef(a2, 'y'), fs(b[0]), fs(a3), coef(a4, 'y'), fs(b[1])) if a1 != 0 and a3 != 0 else
             'Solve %s%s = %s.' % (mh(M), cv(['x', 'y']), cv(b)), '(x, y) = ' + vs(x), ['(x, y) = ' + z for z in c],
             'Check: %s·%s gives %s. (det = %s ≠ 0, so this is the only solution.)' % (mh(M), cv(x), vs(b), fs(det2(M))))
def g_rank(r):
    rk = r.choice([1, 2, 2, 3])
    while True:
        if rk == 1:
            u, v = rv(r, 3, -2, 2, True), rv(r, 3, -3, 3, True); M = [[u[i] * v[j] for j in range(3)] for i in range(3)]
        elif rk == 2:
            u1, v1, u2, v2 = rv(r, 3, -2, 2, True), rv(r, 3, -2, 2, True), rv(r, 3, -2, 2, True), rv(r, 3, -2, 2, True)
            M = [[u1[i] * v1[j] + u2[i] * v2[j] for j in range(3)] for i in range(3)]
        else:
            M = [rv(r, 3, -3, 3) for _ in range(3)]
        if np.linalg.matrix_rank(M) == rk and max(abs(x) for row in M for x in row) <= 9: break
    why = {1: 'Every row is a multiple of one row, so all outputs lie on one line.', 2: 'det = 0, but two of the rows are independent, so the outputs fill a plane.',
           3: 'det = %s ≠ 0, so nothing is squashed.' % fs(det3(M))}[rk]
    return Q('ch7', 'What is the rank of %s?' % mh(M), str(rk), ['0', '1', '2', '3'], 'Rank %d. %s' % (rk, why))
def red(v):
    g = math.gcd(*[abs(x) for x in v]) or 1; v = [x // g for x in v]
    for x in v:
        if x != 0:
            if x < 0: v = [-y for y in v]
            break
    return v
def g_null(r):
    while True:
        row = rv(r, 2, -4, 4, True); k = ri(r, -3, 3, True)
        if row[0] and row[1] and abs(row[0]) != abs(row[1]): break
    M = [row, [k * row[0], k * row[1]]]; n = red([row[1], -row[0]]); col = red([row[0], k * row[0]]); rw = red(row)
    chk(mul(M, n), [0, 0])
    c = ['The line through %s' % vs(rw), 'The line through %s' % vs(col), 'Only the zero vector', 'The whole plane']
    return Q('ch7', 'What is the null space of %s?' % mh(M), 'The line through %s' % vs(n), c,
             'Row 2 is %s × row 1, so we only need %s·x %s = 0, which gives the line through %s. Check: %s%s = (0, 0).' % (fs(k), fs(row[0]), coef(row[1], 'y'), vs(n), mh(M), cv(n)))
def g_solvable(r):
    while True:
        row = rv(r, 2, -3, 3, True); k = ri(r, -3, 3, True)
        if row[0] and row[1]: break
    M = [row, [k * row[0], k * row[1]]]; col = [row[0], k * row[0]]
    on = r.random() < .5
    if on:
        t = ri(r, -3, 3, True); b = [t * col[0], t * col[1]]
    else:
        while True:
            b = rv(r, 2, -6, 6, True)
            if b[0] * k != b[1]: break
    ans = 'Infinitely many' if on else 'None'
    return Q('ch7', 'How many solutions does %s<b>x</b> = %s have?' % (mh(M), cv(b)), ans, ['None', 'Exactly one', 'Infinitely many', 'Exactly two'],
             'det = 0 and the column space is the line through %s. %s' % (vs(red(col)), ('%s is on that line, so there are infinitely many solutions (add any null-space vector to one solution).' % vs(b)) if on else ('%s is not on that line, so no input lands on it.' % vs(b))))
def g_shape(r):
    m, n, p = r.sample([2, 3, 4, 5, 10, 64, 128], 3)
    if r.random() < .7:
        return Q('ch8', 'A is %d×%d and B is %d×%d. What is the shape of AB?' % (m, n, n, p), '%d×%d' % (m, p), ['%d×%d' % (p, m), '%d×%d' % (n, n), '%d×%d' % (m, n), 'Not defined'],
                 'B maps %dD → %dD, then A maps %dD → %dD, so AB maps %dD → %dD: %d×%d.' % (p, n, n, m, p, m, m, p))
    q = r.choice([x for x in [2, 3, 4, 5, 10, 64, 128] if x not in (m, n, p)])
    return Q('ch8', 'A is %d×%d and B is %d×%d. What is the shape of AB?' % (m, n, q, p), 'Not defined', ['%d×%d' % (m, p), '%d×%d' % (q, n), '%d×%d' % (m, q), '%d×%d' % (n, p)],
             'B outputs %d-dimensional vectors, but A needs %d-dimensional inputs, so AB is not defined.' % (q, n))
def g_layer(r):
    a, b = r.sample([10, 32, 64, 128, 256, 512, 784, 1024], 2)
    if r.random() < .5:
        return Q('ch8', 'A fully connected layer maps %d inputs to %d outputs. What shape is its weight matrix W (with y = W<b>x</b> + <b>b</b>)?' % (a, b), '%d×%d' % (b, a),
                 ['%d×%d' % (a, b), '%d×%d' % (b, b), '%d×%d' % (a, a)], 'W must take %d-dimensional inputs (columns) to %d-dimensional outputs (rows): %d×%d.' % (a, b, b, a))
    ans = a * b + b
    return Q('ch8', 'How many trainable parameters (weights + biases) does a dense layer from %d inputs to %d outputs have?' % (a, b), '{:,}'.format(ans),
             ['{:,}'.format(a * b), '{:,}'.format((a + 1) * (b + 1)), '{:,}'.format(a + b), '{:,}'.format(a * b + a)], '%d×%d weights + %d biases = %s.' % (b, a, b, '{:,}'.format(ans)))
def g_nonsq(r):
    if r.random() < .5:
        M = [rv(r, 2, -3, 3) for _ in range(3)]; v = rv(r, 2, -3, 3, True)
    else:
        M = [rv(r, 3, -3, 3) for _ in range(2)]; v = rv(r, 3, -2, 2, True)
    ans = mul(M, v); chk(ans, np.array(M) @ v)
    c = [vs([-x for x in ans])] + [vs(x) for x in pv(r, ans)] + ['Not defined']
    return Q('ch8', 'Compute %s%s.' % (mh(M), cv(v)), vs(ans), c, '%s = %s. A %d×%d matrix gives %d numbers.' % (' + '.join('%s·%s' % (fs(v[j]), vs(T(M)[j])) for j in range(len(v))), vs(ans), len(M), len(v), len(M)))
def g_dot(r):
    a, b = rv(r, 3, -5, 5, True), rv(r, 3, -5, 5, True); ans = dot(a, b)
    cand = ['(%s)' % ', '.join(fs(a[i] * b[i]) for i in range(3)), fs(-ans), fs(ans + 2), fs(sum(a) + sum(b)), fs(ans - 4)]
    return Q('ch9', '%s · %s = ?' % (vs(a), vs(b)), fs(ans), cand, ' + '.join('(%s)(%s)' % (fs(a[i]), fs(b[i])) for i in range(3)) + ' = %s.' % fs(ans))
def g_perpk(r):
    while True:
        a1, a2, b1, b2 = [ri(r, -4, 4) for _ in range(4)]; a3 = r.choice([-2, -1, 1, 2]); s = a1 * b1 + a2 * b2
        if s % a3 == 0 and s != 0: k = -s // a3; break
    cand = [fs(-k), fs(k + 1), fs(s), fs(k - 2)]
    return Q('ch9', 'For which k are (%s, %s, %s) and (%s, %s, k) perpendicular?' % (fs(a1), fs(a2), fs(a3), fs(b1), fs(b2)), fs(k), cand,
             'Need the dot product to be 0: %s + %s·k = 0, so k = %s.' % (fs(s), fs(a3), fs(k)))
PY = [(3, 4), (4, 3), (5, 0), (0, 5), (5, 12), (12, 5), (6, 8), (8, 6), (8, 15), (0, 2), (2, 0)]
def g_cos(r):
    while True:
        u = [x * r.choice([-1, 1]) for x in r.choice(PY)]; w = [x * r.choice([-1, 1]) for x in r.choice(PY)]
        if dot(u, w) != 0: break
    lu, lw = math.isqrt(dot(u, u)), math.isqrt(dot(w, w)); ans = F(dot(u, w), lu * lw)
    chk(float(ans), np.dot(u, w) / np.linalg.norm(u) / np.linalg.norm(w))
    cand = [fs(-ans), fs(dot(u, w)), fs(F(dot(u, w), lu + lw)), fs(1 - ans), fs(F(lu * lw, dot(u, w)))]
    return Q('ch9', 'What is cos θ for the angle θ between %s and %s?' % (vs(u), vs(w)), fs(ans), cand,
             'cos θ = (u·w)/(|u||w|) = %s/(%d·%d) = %s.' % (fs(dot(u, w)), lu, lw, fs(ans)))
def g_proj(r):
    v = [x * r.choice([-1, 1]) for x in r.choice([(3, 4), (4, 3), (0, 2), (2, 0), (5, 12), (6, 8)])]
    while True:
        w = rv(r, 2, -5, 5, True)
        if dot(v, w) != 0: break
    L = math.isqrt(dot(v, v)); ans = F(dot(v, w), L)
    cand = [fs(dot(v, w)), fs(F(dot(v, w), L * L)), fs(-ans), fs(ans + 1)]
    return Q('ch9', 'What is the signed length of the projection of %s = %s onto the line through %s = %s?' % (B('w'), vs(w), B('v'), vs(v)), fs(ans), cand,
             '(v·w)/|v| = %s/%d = %s.' % (fs(dot(v, w)), L, fs(ans)))
def g_cross(r):
    while True:
        a, b = rv(r, 3, -3, 3, True), rv(r, 3, -3, 3, True); c = cross(a, b)
        if any(c) and c[1] != 0: break
    chk(c, np.cross(a, b))
    cand = [vs([-x for x in c]), vs([a[i] * b[i] for i in range(3)]), vs([c[0], -c[1], c[2]]), vs([c[2], c[1], c[0]])]
    return Q('ch10', '%s × %s = ?' % (vs(a), vs(b)), vs(c), cand,
             '(%s·%s − %s·%s, %s·%s − %s·%s, %s·%s − %s·%s) = %s.' % tuple([fs(a[1]), fs(b[2]), fs(a[2]), fs(b[1]), fs(a[2]), fs(b[0]), fs(a[0]), fs(b[2]), fs(a[0]), fs(b[1]), fs(a[1]), fs(b[0]), vs(c)]))
def g_crossarea(r):
    while True:
        a, b = rv(r, 3, -3, 3, True), rv(r, 3, -3, 3, True); c = cross(a, b); n = dot(c, c)
        if n > 0: break
    chk(math.sqrt(n), np.linalg.norm(np.cross(a, b)))
    tri = r.random() < .4; s = sqrt_str(n); ans = ('½·' + s if s[0] != '0' else '0') if tri else s
    if tri and math.isqrt(n) ** 2 == n: ans = fs(F(math.isqrt(n), 2))
    cand = [str(n), sqrt_str(n) if tri else '½·' + s, sqrt_str(n + 2), ('½·' if tri else '') + sqrt_str(n + 5), str(2 * n)]
    return Q('ch10', 'What is the area of the %s with corners at the origin, %s and %s?' % ('triangle' if tri else 'parallelogram spanned by vectors from the origin', vs(a), vs(b)) if tri else
             'What is the area of the parallelogram spanned by %s and %s?' % (vs(a), vs(b)), ans, cand,
             '%s × %s = %s, whose length is √%d = %s%s.' % (vs(a), vs(b), vs(c), n, s, ' Half of that is the triangle.' if tri else ''))
def g_plane(r):
    while True:
        p0, p1, p2 = rv(r, 3, -2, 2), rv(r, 3, -2, 2), rv(r, 3, -2, 2)
        nrm = cross([p1[i] - p0[i] for i in range(3)], [p2[i] - p0[i] for i in range(3)])
        if any(nrm) and sum(1 for x in nrm if x) >= 2: break
    nv = red(nrm); d = dot(nv, p0)
    def eq(n, d):
        s = ''
        for c, nm in zip(n, 'xyz'):
            if c: s += coef(c, nm, not s)
        return s + ' = ' + fs(d)
    for p in (p1, p2): assert dot(nv, p) == d
    alt = [nv[1], nv[0], nv[2]] if nv[1] != nv[0] else [nv[0], -nv[1], nv[2]]
    cand = [eq(nv, d + 1), eq(alt, dot(alt, p0)), eq(nv, -d) if d else eq(nv, 2), eq([nv[0], nv[1], -nv[2]] if nv[2] else [-nv[0], nv[1], nv[2]], d)]
    return Q('ch10', 'Which equation describes the plane through %s, %s and %s?' % (vs(p0), vs(p1), vs(p2)), eq(nv, d), cand,
             'A normal is (p₁ − p₀) × (p₂ − p₀) = %s, i.e. %s. Plugging in p₀ gives %s.' % (vs(nrm), vs(nv), fs(d)))
def g_triple(r):
    while True:
        u, v, w = rv(r, 3, -2, 2, True), rv(r, 3, -2, 2, True), rv(r, 3, -2, 2, True); d = dot(u, cross(v, w))
        if d != 0: break
    chk(d, np.linalg.det(np.array([u, v, w])))
    cand = [str(abs(d) + 1), str(2 * abs(d)), str(abs(d) + 3), str(abs(d - 1)) if abs(d - 1) != abs(d) else '0']
    return Q('ch11', 'What is the volume of the box (parallelepiped) with edges %s, %s and %s?' % (vs(u), vs(v), vs(w)), str(abs(d)), cand,
             'Volume = |u·(v × w)|. v × w = %s, and u·(v × w) = %s, so the volume is %d.' % (vs(cross(v, w)), fs(d), abs(d)))
def g_dual(r):
    while True:
        v, w = rv(r, 3, -3, 3, True), rv(r, 3, -3, 3, True); p = cross(v, w)
        if any(p): break
    for _ in range(3):
        x = np.random.default_rng().integers(-5, 6, 3); chk(np.linalg.det(np.column_stack([x, v, w])), np.dot(p, x))
    cand = [vs([-x for x in p]), vs([v[i] * w[i] for i in range(3)]), vs([v[i] + w[i] for i in range(3)]), vs([p[0], -p[1], p[2]])]
    return Q('ch11', 'Fix %s = %s and %s = %s. For every %s, det[%s %s %s] = %s·%s. What is %s?' % (B('v'), vs(v), B('w'), vs(w), B('x'), B('x'), B('v'), B('w'), B('p'), B('x'), B('p')), vs(p), cand,
             'By duality, p = v × w = %s.' % vs(p))
def g_cramer2(r):
    while True:
        A = [rv(r, 2, -4, 4), rv(r, 2, -4, 4)]; x = rv(r, 2, -4, 4, True); D = det2(A)
        if D != 0 and abs(D) <= 15 and x[0] != x[1] and A[0][0] and A[1][0]: break
    b = mul(A, x); which = r.choice([0, 1])
    Ai = [[b[0], A[0][1]], [b[1], A[1][1]]] if which == 0 else [[A[0][0], b[0]], [A[1][0], b[1]]]
    num = det2(Ai); assert F(num, D) == x[which]
    nm = 'xy'[which]
    cand = [fs(x[1 - which]), fs(num), fs(-x[which]), fs(D)]
    return Q('ch12', 'Use Cramer\'s rule to find %s in: %sx %s = %s, %sx %s = %s.' % (nm, fs(A[0][0]), coef(A[0][1], 'y'), fs(b[0]), fs(A[1][0]), coef(A[1][1], 'y'), fs(b[1])), fs(x[which]), cand,
             'det A = %s. Replace column %d by b: det%s = %s. So %s = %s/%s = %s.' % (fs(D), which + 1, mh(Ai), fs(num), nm, fs(num), fs(D), fs(x[which])))
def g_cramer3(r):
    while True:
        A = [rv(r, 3, -2, 2) for _ in range(3)]; x = rv(r, 3, -2, 2, True); D = det3(A)
        if D != 0 and len(set(x)) == 3: break
    b = mul(A, x); A3 = [[A[i][0], A[i][1], b[i]] for i in range(3)]; num = det3(A3); assert F(num, D) == x[2]
    chk(np.linalg.solve(A, b), x)
    cand = [fs(x[0]), fs(x[1]), fs(-x[2]), fs(num)]
    return Q('ch12', 'For A = %s and <b>b</b> = %s, find only z in A%s = <b>b</b>.' % (mh(A), cv(b), cv(['x', 'y', 'z'])), fs(x[2]), cand,
             'z = det(A with column 3 replaced by b)/det A = %s/%s = %s.' % (fs(num), fs(D), fs(x[2])))
def g_toours(r):
    while True:
        b1, b2 = rv(r, 2, -3, 3, True), rv(r, 2, -3, 3, True); c = rv(r, 2, -3, 3, True)
        if det2([[b1[0], b2[0]], [b1[1], b2[1]]]) != 0 and c[0] != c[1]: break
    ans = [c[0] * b1[i] + c[1] * b2[i] for i in range(2)]; chk(ans, np.array([b1, b2]).T @ c)
    cand = [vs([c[1] * b1[i] + c[0] * b2[i] for i in range(2)]), vs(c), vs([c[0] * b1[0] + c[1] * b1[1], c[0] * b2[0] + c[1] * b2[1]])] + [vs(z) for z in pv(r, ans)]
    return Q('ch13', 'Jennifer\'s basis is %s = %s, %s = %s (in our coordinates). She describes a vector as %s. What is it in our coordinates?' % (B('b₁'), vs(b1), B('b₂'), vs(b2), vs(c)), vs(ans), cand,
             '%s·%s + %s·%s = %s.' % (fs(c[0]), vs(b1), fs(c[1]), vs(b2), vs(ans)))
def g_tohers(r):
    while True:
        A = unimod(r); c = rv(r, 2, -3, 3, True)
        if c[0] != c[1] and A[0][1] != A[1][0]: break
    b1, b2 = T(A); v = mul(A, c); chk(np.linalg.solve(A, v), c)
    cand = [vs(mul(A, v)), vs(c[::-1]), vs(v), vs(mul(T(inv2i(A)), v))] + [vs(z) for z in pv(r, c)]
    return Q('ch13', 'Jennifer\'s basis is %s = %s, %s = %s. Our vector %s: what are her coordinates for it?' % (B('b₁'), vs(b1), B('b₂'), vs(b2), vs(v)), vs(c), cand,
             'Solve c₁b₁ + c₂b₂ = %s (multiply by A⁻¹): c = %s. Check: %s·%s + %s·%s = %s.' % (vs(v), vs(c), fs(c[0]), vs(b1), fs(c[1]), vs(b2), vs(v)))
def eigmat(r):
    while True:
        P = unimod(r); l1, l2 = r.sample(range(-3, 7), 2)
        M = mm(mm(P, [[l1, 0], [0, l2]]), inv2i(P))
        if M[0][1] != 0 and M[1][0] != 0 and max(abs(x) for row in M for x in row) <= 12: return M, P, l1, l2
def g_eig(r):
    M, P, l1, l2 = eigmat(r); hi, lo = max(l1, l2), min(l1, l2); chk(sorted(np.linalg.eigvals(M).real), [lo, hi])
    f = lambda a, b: '%s and %s' % (fs(max(a, b)), fs(min(a, b)))
    cand = [f(M[0][0], M[1][1]), f(hi + 1, lo - 1), f(-hi, -lo), f(M[0][0] + M[1][1], det2(M)), f(hi, -lo)]
    m = F(M[0][0] + M[1][1], 2)
    return Q('ch14', 'What are the eigenvalues of %s?' % mh(M), f(hi, lo), cand,
             'Trace = %s, det = %s. λ² − %sλ + %s = 0 gives λ = %s and %s (mean %s, distance %s).' % (fs(M[0][0] + M[1][1]), fs(det2(M)), fs(M[0][0] + M[1][1]), fs(det2(M)), fs(hi), fs(lo), fs(m), fs(F(hi - lo, 2))))
def g_iseig(r):
    M, P, l1, l2 = eigmat(r); cols = T(P)
    if r.random() < .6:
        i = r.randrange(2); s = r.choice([1, -1, 2]); v = [s * x for x in cols[i]]; lam = [l1, l2][i]
        assert mul(M, v) == [lam * x for x in v]
        ans = 'Yes, with λ = %s' % fs(lam); other = [l1, l2][1 - i]
        cand = ['Yes, with λ = %s' % fs(other), 'No', 'Yes, with λ = %s' % fs(lam + 1), 'Yes, with λ = %s' % fs(-lam)]
        exp = '%s%s = %s = %s·%s.' % (mh(M), cv(v), vs(mul(M, v)), fs(lam), vs(v))
    else:
        while True:
            v = rv(r, 2, -2, 2, True); Mv = mul(M, v)
            if Mv[0] * v[1] - Mv[1] * v[0] != 0: break
        ans = 'No'; cand = ['Yes, with λ = %s' % fs(l1), 'Yes, with λ = %s' % fs(l2), 'Yes, with λ = 1', 'Yes, with λ = 0']
        exp = '%s%s = %s, which is not a multiple of %s.' % (mh(M), cv(v), vs(Mv), vs(v))
    return Q('ch14', 'Is %s an eigenvector of %s?' % (vs(v), mh(M)), ans, cand, exp)
def g_trieig(r):
    while True:
        d = r.sample(range(-4, 7), 3); M = [[d[0], ri(r, -4, 4), ri(r, -4, 4)], [0, d[1], ri(r, -4, 4)], [0, 0, d[2]]]
        if M[0][1] and M[1][2]: break
    if r.random() < .5: M = T(M)
    f = lambda xs: ', '.join(fs(x) for x in sorted(xs, reverse=True))
    cand = [f(M[0]), f([row[2] for row in M]), f([sum(d), 0, 0]), f([-x for x in d])]
    return Q('ch14', 'What are the eigenvalues of %s?' % mh(M), f(d), cand, 'The matrix is triangular, so det(M − λI) is the product of (diagonal − λ): the eigenvalues are the diagonal entries.')
def g_eigpow(r):
    M, P, l1, l2 = eigmat(r); var = r.choice(['sq', 'shift', 'scale']); f = lambda a, b: '%s and %s' % (fs(max(a, b)), fs(min(a, b)))
    if var == 'sq':
        ans = f(l1 * l1, l2 * l2); nm = 'M²'; cand = [f(2 * l1, 2 * l2), f(l1, l2), f(l1 + 2, l2 + 2), f(l1 * l1 + 1, l2 * l2 - 1)]; how = 'square them'
    elif var == 'shift':
        k = ri(r, 2, 5); ans = f(l1 + k, l2 + k); nm = 'M + %dI' % k; cand = [f(l1, l2), f(k * l1, k * l2), f(l1 + k, l2), f(l1 - k, l2 - k)]; how = 'add %d to each' % k
    else:
        k = r.choice([2, 3, -2]); ans = f(k * l1, k * l2); nm = '%sM' % fs(k); cand = [f(l1, l2), f(l1 + k, l2 + k), f(k * k * l1, k * k * l2), f(-l1, -l2)]; how = 'multiply each by %s' % fs(k)
    Mn = {'sq': np.array(M) @ np.array(M), 'shift': np.array(M) + (k if var == 'shift' else 0) * np.eye(2), 'scale': (k if var == 'scale' else 1) * np.array(M)}[var]
    chk(sorted(np.linalg.eigvals(Mn).real, reverse=True), [float(x) for x in ans.replace(MI, '-').split(' and ')])
    return Q('ch14', 'M = %s has eigenvalues %s. What are the eigenvalues of %s?' % (mh(M), f(l1, l2), nm), ans, cand, 'Same eigenvectors; %s: %s.' % (how, ans))
def g_trick(r):
    if r.random() < .65:
        M, P, l1, l2 = eigmat(r); m = F(M[0][0] + M[1][1], 2); p = det2(M); d = F(abs(l1 - l2), 2)
        ans = '%s and %s' % (fs(max(l1, l2)), fs(min(l1, l2)))
        cand = ['%s and %s' % (fs(m + d + 1), fs(m - d - 1)), '%s and %s' % (fs(M[0][0]), fs(M[1][1])), '%s ± %si' % (fs(m), fs(d)), '%s and %s' % (fs(-min(l1, l2)), fs(-max(l1, l2)))]
        exp = 'm = %s, p = %s, √(m² − p) = √%s = %s, so λ = %s ± %s.' % (fs(m), fs(p), fs(m * m - p), fs(d), fs(m), fs(d))
    else:
        while True:
            m, n, s = ri(r, -3, 4), ri(r, 1, 3), ri(r, -2, 2); t = r.choice([1, -1, 2, -2, 5, -5])
            if (-(n * n) - s * s) % t == 0: u = (-(n * n) - s * s) // t; break
        M = [[m + s, t], [u, m - s]]; ev = np.linalg.eigvals(M); chk(sorted(ev.imag), [-n, n]); chk(ev.real, [m, m])
        ni = '' if n == 1 else fs(n)
        ans = '%s ± %si' % (fs(m), ni) if m else '±%si' % ni
        cand = ['%s and %s' % (fs(m + n), fs(m - n)), ('%s ± %si' % (fs(-m), ni)) if m else '±%si' % fs(n + 1), '%s ± %si' % (fs(m), fs(n + 1)), '%s, repeated' % fs(m)]
        exp = 'm = %s, p = %s, m² − p = %s &lt; 0, so λ = %s ± i√%s = %s (complex: a rotation-like part).' % (fs(m), fs(det2(M)), fs(m * m - det2(M)), fs(m), fs(n * n), ans)
    return Q('ch15', 'Use the mean–product trick: what are the eigenvalues of %s?' % mh(M), ans, cand, exp)
def g_tracedet(r):
    l1, l2 = r.sample(range(-5, 9), 2); Tr, D = l1 + l2, l1 * l2; chk(sorted(np.roots([1, -Tr, D]).real), sorted([l1, l2])); f = lambda a, b: '%s and %s' % (fs(max(a, b)), fs(min(a, b)))
    cand = [f(Tr, D), f(-l1, -l2), f(l1 + 1, l2 + 1), f(F(Tr, 2), F(Tr, 2)) if l1 != l2 else f(0, Tr)]
    return Q('ch15', 'A 2×2 matrix has trace %s and determinant %s. What are its eigenvalues?' % (fs(Tr), fs(D)), f(l1, l2), cand,
             'm = %s, p = %s, d = √(m² − p) = %s, so λ = %s.' % (fs(F(Tr, 2)), fs(D), fs(F(abs(l1 - l2), 2)), f(l1, l2)))
def g_deriv(r):
    while True:
        c = rv(r, 4, -5, 5)
        if c[3] and c[2] and c[1]: break
    d = [c[1], 2 * c[2], 3 * c[3]]; chk(d, np.polynomial.polynomial.polyder(c))
    cand = [poly(c[1:]), poly([0, c[1], 2 * c[2], 3 * c[3]]), poly([c[1], c[2], c[3]][:2] + [3 * c[3]]), poly([0, c[0], F(c[1], 2), F(c[2], 3), F(c[3], 4)])]
    return Q('ch16', 'Using the derivative matrix on the basis 1, x, x², x³, what is D·f for f = %s?' % poly(c), poly(d), cand,
             'D·(%s) = (%s, 2·%s, 3·%s, 0) = (%s), i.e. %s.' % (', '.join(fs(x) for x in c), fs(c[1]), fs(c[2]), fs(c[3]), ', '.join(fs(x) for x in d + [0]), poly(d)))

SLOTS = [[g_combo, g_norm], [g_dep, g_coords], [g_matvec2, g_images], [g_frombasis, g_known], [g_matmul, g_prodcol], [g_order, g_matmul],
         [g_matvec3, g_rot3], [g_det2, g_det3], [g_det3, g_area], [g_area, g_detprops, g_detzero], [g_inv2, g_solve2], [g_rank, g_null, g_solvable],
         [g_shape, g_layer, g_nonsq], [g_dot, g_perpk], [g_cos, g_proj], [g_cross, g_crossarea, g_plane], [g_triple, g_dual], [g_cramer2, g_cramer3],
         [g_toours, g_tohers], [g_eig, g_iseig, g_trieig, g_eigpow], [g_trick, g_tracedet], [g_deriv]]

CONCEPT = [
 ('ch2', 'Three vectors in 3D all lie in one plane through the origin (no two parallel). Their span is…', ['*that plane', 'all of 3D space', 'a line', 'just the origin'], 'Every combination of them stays in the plane, and two non-parallel vectors in it already fill it.'),
 ('ch2', 'Which pair is a basis of the plane?', ['*(1, 2) and (2, 3)', '(1, 2) and (2, 4)', '(0, 0) and (1, 0)', '(3, −6) and (−1, 2)'], 'det[(1,2),(2,3)] = 3 − 4 = −1 ≠ 0, so they are independent. The others are dependent.'),
 ('ch3', 'Which map is linear?', ['*T(x, y) = (2y, x − y)', 'T(x, y) = (x + 1, y)', 'T(x, y) = (xy, y)', 'T(x, y) = (|x|, y)'], 'Only the first one is a combination of x and y with constant coefficients: matrix [0 2; 1 −1]. The others move the origin or fail scaling.'),
 ('ch3', 'A linear transformation of the plane must…', ['*keep the origin fixed and grid lines parallel and evenly spaced', 'keep every length the same', 'keep every angle the same', 'keep every area the same'], 'Lengths, angles and areas can all change (think of shears and stretches). Only the grid-structure rule is required.'),
 ('ch3', 'In a dense layer y = W<b>x</b> + <b>b</b>, what does column j of W represent?', ['*Where input feature j "pushes" the output: the image of the j-th basis vector', 'The output of neuron j', 'The bias of neuron j', 'The j-th training example'], 'W<b>x</b> = Σ xⱼ·(column j), so column j is what one unit of feature j contributes.'),
 ('ch4', 'Which pair of 2D transformations always commutes?', ['*Two rotations', 'A rotation and a shear', 'Two shears in different directions', 'A reflection and a rotation'], 'Rotating by α then β is the same as β then α: both rotate by α + β. The other pairs generally give different results in different orders.'),
 ('ch4', 'Two linear layers with no activation function between them are equivalent to…', ['*a single linear layer', 'a nonlinear layer', 'a ReLU layer', 'nothing simpler: they can\'t be combined'], 'W₂(W₁x) = (W₂W₁)x, a single matrix. That\'s why networks need nonlinearities.'),
 ('ch5', 'A 3×3 matrix has det 0. It sends 3D space onto…', ['*a plane, a line or the origin', 'all of 3D, flipped', 'a cube', 'a sphere'], 'Zero volume means space has been squashed into fewer dimensions.'),
 ('ch6', 'det A = −2. What happens to the unit square?', ['*It becomes a parallelogram of area 2 with its orientation flipped', 'It shrinks to area −2', 'Its area is halved', 'It is rotated by 180°'], '|det| is the area factor and the minus sign means flipped orientation.'),
 ('ch6', 'If det A = 0, which must be true?', ['*Some nonzero vector is sent to 0', 'A is the zero matrix', 'A is a rotation', 'Every vector is sent to 0'], 'A squashes space into fewer dimensions, so a whole line (at least) collapses onto the origin.'),
 ('ch7', 'A 5×5 matrix has rank 3. What is the dimension of its null space?', ['*2', '3', '5', '8'], 'Rank–nullity: 5 − 3 = 2.'),
 ('ch7', 'Ridge regression replaces XᵀX with XᵀX + λI. The main reason is to…', ['*make the matrix invertible and the solution stable', 'speed up matrix multiplication', 'make the determinant negative', 'remove the bias term'], 'Adding λI (λ > 0) shifts every eigenvalue up by λ, so none are zero and the system has a unique, stable solution.'),
 ('ch7', 'An invertible n×n matrix has which null space?', ['*Only the zero vector', 'A line', 'All of n-dimensional space', 'It has no null space at all'], 'Invertible means nothing is squashed, so only 0 maps to 0. The null space always contains 0.'),
 ('ch8', 'A 2×5 matrix maps…', ['*5-dimensional vectors to 2-dimensional vectors', '2D vectors to 5D vectors', '5D to 5D', '2D to 2D'], 'Columns = input dimension (5), rows = output dimension (2).'),
 ('ch8', 'Can the column space of a 3×2 matrix be all of 3D?', ['*No: two columns span at most a plane', 'Yes, if the entries are large enough', 'Yes, if the columns are independent', 'Only if its determinant is nonzero'], 'Two vectors can never span three dimensions.'),
 ('ch9', 'The cosine similarity of two embeddings is −1. They…', ['*point in exactly opposite directions', 'are perpendicular', 'are identical', 'both have length 1'], 'cos θ = −1 means θ = 180°.'),
 ('ch9', 'In transformer attention, the raw score between a query q and a key k is…', ['*q·k / √d', 'q × k', '|q| + |k|', 'q − k'], 'Scaled dot-product attention: scores are dot products divided by √d, then softmaxed.'),
 ('ch9', 'The decision boundary w·x + b = 0 of a linear classifier is…', ['*a line/plane perpendicular to w', 'a line parallel to w', 'a circle centred at w', 'always through the origin'], 'All points on it have the same dot product with w, so they form a line (plane) perpendicular to w. It passes through the origin only if b = 0.'),
 ('ch10', 'When does |v × w| = |v||w|?', ['*When v ⟂ w', 'When v ∥ w', 'When |v| = |w|', 'Always'], '|v × w| = |v||w| sin θ, which equals |v||w| exactly when θ = 90°.'),
 ('ch10', 'Which way does v × w point?', ['*Perpendicular to both v and w, by the right-hand rule', 'Along v + w', 'Along v − w', 'In the plane of v and w'], 'That\'s the defining geometric property of the cross product.'),
 ('ch11', 'x·(v × w) = 0 means…', ['*x lies in the plane spanned by v and w (or v, w are parallel)', 'x is perpendicular to v', 'x = v × w', 'x is a unit vector'], 'x·(v × w) is the volume of the box with edges x, v, w; zero volume means the box is flat.'),
 ('ch11', 'The gradient ∇L of a loss is best described as…', ['*the vector whose dot product with a small step d gives the change in loss', 'the loss divided by the weights', 'the cross product of the weights', 'the largest eigenvalue of the weights'], 'Duality: the linear map "change in loss" is represented by dotting with the gradient vector.'),
 ('ch12', 'Cramer\'s rule cannot be used when…', ['*det A = 0', 'b = 0', 'A is symmetric', 'A has negative entries'], 'It divides by det A.'),
 ('ch13', 'PCA can be described as…', ['*a change of basis to the eigenvectors of the covariance matrix', 'a 45° rotation of the data', 'computing an inverse matrix', 'a cross product of features'], 'The new coordinates are measured along the principal directions.'),
 ('ch13', 'M and A⁻¹MA represent…', ['*the same transformation in two coordinate systems', 'a transformation and its inverse', 'unrelated transformations', 'M and M²'], 'Translate in (A), apply M, translate back (A⁻¹).'),
 ('ch14', 'A matrix has eigenvalue 0. This means…', ['*it squashes some direction to 0, so det = 0', 'its eigenvector is the zero vector', 'it is the identity', 'it is invertible'], 'Av = 0·v = 0 for a nonzero v, so the null space is nontrivial.'),
 ('ch14', 'In an RNN, if the recurrent weight matrix has all |λ| &lt; 1, gradients through many time steps tend to…', ['*vanish', 'explode', 'stay exactly constant', 'become complex numbers'], 'Repeated multiplication shrinks every component by |λ|ⁿ → 0.'),
 ('ch14', 'Every 3D rotation (other than the identity) has an eigenvector with λ = 1. It lies along…', ['*the rotation axis', 'the x-axis', 'no direction', 'every direction'], 'Points on the axis don\'t move.'),
 ('ch15', 'At a critical point, the Hessian has eigenvalues 3 and −2. This point is…', ['*a saddle point', 'a minimum', 'a maximum', 'a flat region'], 'Curving up in one direction and down in another.'),
 ('ch16', 'Which of these is NOT a linear map on functions?', ['*f ↦ f²', 'f ↦ f′', 'f ↦ f(3)', 'f ↦ ∫₀¹ f(x) dx'], '(f + g)² ≠ f² + g² in general. The others respect addition and scaling.'),
]

def build(seed=20261130):
    r = random.Random(seed); concepts = list(CONCEPT); r.shuffle(concepts)
    tests, seen = [], set()
    for t in range(10):
        qs = []
        for si, slot in enumerate(SLOTS):
            gen = slot[(t + si) % len(slot)]
            for attempt in range(200):
                try:
                    q = gen(r)
                except AssertionError as e:
                    if 'not enough distractors' in str(e): continue
                    raise
                if q['stem'] not in seen: break
            seen.add(q['stem']); qs.append(q)
        for ch, stem, opts, exp in concepts[3 * t:3 * t + 3]:
            assert sum(o.startswith('*') for o in opts) == 1
            qs.append(dict(ch=ch, stem=stem, opts=[o[1:] for o in opts if o.startswith('*')] + [o for o in opts if not o.startswith('*')], exp=exp))
        qs.sort(key=lambda q: int(q['ch'][2:]))
        for q in qs:
            assert len(q['opts']) == 4 and len(set(q['opts'])) == 4, q
        tests.append(dict(title='Final test %d' % (t + 1), questions=qs))
    return tests


# ------------------------------------------------------------------ multi-concept generators
def QM(chs, stem, correct, cands, exp):
    q = Q(chs[0], stem, correct, cands, exp); q['chs'] = chs; q['kind'] = 'multi'; return q
def tri_area(P): return F(abs((P[1][0]-P[0][0])*(P[2][1]-P[0][1]) - (P[1][1]-P[0][1])*(P[2][0]-P[0][0])), 2)
def m_triarea(r):
    while True:
        M = [rv(r, 2, -3, 3), rv(r, 2, -3, 3)]; P = [rv(r, 2, -3, 3) for _ in range(3)]; d = det2(M); A0 = tri_area(P)
        if d not in (0, 1, -1) and A0 > 0: break
    ans = abs(d) * A0; img = [mul(M, p) for p in P]; assert tri_area(img) == ans
    chk(float(ans), abs(np.linalg.det(M)) * float(A0))
    cand = [fs(A0), fs(d * A0) if d < 0 else fs(2 * ans), fs(abs(d) + A0), fs(abs(d) * A0 * 2), fs(ans + 1)]
    return QM(['ch3', 'ch6'], 'The triangle with corners %s, %s, %s is transformed by M = %s. What is the area of the image?' % (vs(P[0]), vs(P[1]), vs(P[2]), mh(M)), fs(ans), cand,
              'Original area = ½|det(Q − P, R − P)| = %s. det M = %s, so the area is multiplied by %d: %s.' % (fs(A0), fs(d), abs(d), fs(ans)))
def m_detprod(r):
    while True:
        A, Bm = [rv(r, 2, -4, 4), rv(r, 2, -4, 4)], [rv(r, 2, -4, 4), rv(r, 2, -4, 4)]; a, b = det2(A), det2(Bm)
        if a and b and a + b != a * b: break
    ans = a * b; chk(ans, np.linalg.det(np.array(A) @ np.array(Bm)))
    S = [[A[i][j] + Bm[i][j] for j in range(2)] for i in range(2)]
    cand = [fs(a + b), fs(det2(S)), fs(-ans), fs(a * a * b)]
    return QM(['ch4', 'ch6'], 'Without multiplying the matrices out, find det(AB) for A = %s and B = %s.' % (mh(A), mh(Bm)), fs(ans), cand,
              'det A = %s and det B = %s. Area factors multiply under composition: det(AB) = %s.' % (fs(a), fs(b), fs(ans)))
def m_detshift(r):
    M, P, l1, l2 = eigmat(r); k = ri(r, -3, 4, True)
    while k in (l1, l2): k += 1
    ans = (l1 - k) * (l2 - k); chk(ans, np.linalg.det(np.array(M) - k * np.eye(2)))
    cand = [fs(l1 * l2 - k), fs(l1 * l2 - k * k), fs((l1 + k) * (l2 + k)), fs(-ans), fs(l1 + l2 - 2 * k)]
    return QM(['ch14', 'ch6'], 'M = %s has eigenvalues %s and %s. What is det(M − %sI)?' % (mh(M), fs(l1), fs(l2), fs(k)), fs(ans), cand,
              'M − %sI has eigenvalues %s − %s and %s − %s, and det = product of eigenvalues: (%s)(%s) = %s.' % (fs(k), fs(l1), fs(k), fs(l2), fs(k), fs(l1 - k), fs(l2 - k), fs(ans)))
def m_eigpowv(r):
    while True:
        M, P, l1, l2 = eigmat(r)
        if abs(l1) <= 3 and abs(l2) <= 3 and l1 not in (0, 1) and l2 not in (0,): break
    i = r.randrange(2); v = T(P)[i]; lam = [l1, l2][i]; n = r.choice([3, 4, 5])
    ans = [lam ** n * x for x in v]; chk(ans, np.linalg.matrix_power(M, n) @ v)
    cand = [vs([n * lam * x for x in v]), vs([lam * x for x in v]), vs([[l1, l2][1 - i] ** n * x for x in v]), vs(mul(M, v)), vs([lam ** (n - 1) * x for x in v])]
    return QM(['ch14', 'ch4'], 'M = %s. Given that %s is an eigenvector of M, compute M<sup>%d</sup>%s.' % (mh(M), vs(v), n, vs(v)), vs(ans), cand,
              'M%s = %s = %s·%s, so each application multiplies by %s: M<sup>%d</sup>v = %s<sup>%d</sup>·%s = %s.' % (vs(v), vs(mul(M, v)), fs(lam), vs(v), fs(lam), n, fs(lam), n, vs(v), vs(ans)))
def m_diag(r):
    while True:
        P = unimod(r); l1, l2 = r.sample(range(-3, 6), 2)
        if P != [[1, 0], [0, 1]]: break
    M = mm(mm(P, [[l1, 0], [0, l2]]), inv2i(P)); chk(M, np.array(P) @ np.diag([l1, l2]) @ np.linalg.inv(P))
    cand = [mh([[l1, 0], [0, l2]]), mh(mm(P, [[l1, 0], [0, l2]])), mh(mm(mm(inv2i(P), [[l1, 0], [0, l2]]), P)), mh(T(M)) if T(M) != M else mh([[l2, 0], [0, l1]])]
    return QM(['ch13', 'ch14'], 'M has eigenvectors %s (λ = %s) and %s (λ = %s). Which matrix is M = PDP⁻¹?' % (vs(T(P)[0]), fs(l1), vs(T(P)[1]), fs(l2)), mh(M), cand,
              'P = %s (eigenvectors as columns), D = %s, P⁻¹ = %s. Multiply out: M = %s. Check: M%s = %s·%s.' % (mh(P), mh([[l1, 0], [0, l2]]), mh(inv2i(P)), mh(M), vs(T(P)[0]), fs(l1), vs(T(P)[0])))
def m_lsq(r):
    while True:
        a = rv(r, 2, -3, 3, True); b = rv(r, 2, -4, 4, True)
        if dot(a, b) != 0 and a[0] * b[1] != a[1] * b[0]: break
    t = F(dot(a, b), dot(a, a)); ans = [t * x for x in a]; chk([float(x) for x in ans], np.dot(a, b) / np.dot(a, a) * np.array(a))
    cand = [vs([dot(a, b) * x for x in a]), vs(b), vs([F(dot(a, b), math.isqrt(dot(a, a))) * x for x in a]) if math.isqrt(dot(a, a)) ** 2 == dot(a, a) else vs([b[i] - ans[i] for i in range(2)]), vs([-x for x in ans]), vs([t * x for x in b])]
    return QM(['ch7', 'ch9'], 'The system x·%s = %s has no exact solution. What is the closest point to %s on the line through %s (the least-squares fit)?' % (cv(a), cv(b), vs(b), vs(a)), vs(ans), cand,
              'Project b onto a: (a·b / a·a)·a = (%s/%s)·%s = %s. The leftover b − p is perpendicular to a.' % (fs(dot(a, b)), fs(dot(a, a)), vs(a), vs(ans)))
def m_boxvol(r):
    while True:
        M = [rv(r, 3, -2, 2) for _ in range(3)]; d = det3(M)
        u, v, w = rv(r, 3, -2, 2, True), rv(r, 3, -2, 2, True), rv(r, 3, -2, 2, True); V0 = dot(u, cross(v, w))
        if d not in (0, 1, -1) and V0 != 0 and abs(d * V0) <= 60: break
    ans = abs(d * V0); img = [mul(M, x) for x in (u, v, w)]; assert abs(dot(img[0], cross(img[1], img[2]))) == ans
    cand = [str(abs(V0)), str(abs(d) + abs(V0)), str(abs(d)), str(2 * ans), str(ans + abs(d))]
    return QM(['ch11', 'ch6', 'ch5'], 'The box with edges %s, %s, %s is transformed by M = %s. What is the volume of the new box?' % (vs(u), vs(v), vs(w), mh(M)), str(ans), cand,
              'Original volume |u·(v × w)| = %d. det M = %s, so volumes scale by %d: %d.' % (abs(V0), fs(d), abs(d), ans))
def m_dep3(r):
    while True:
        a, b = rv(r, 3, -3, 3, True), rv(r, 3, -3, 3, True); p, q = ri(r, -3, 3), ri(r, -3, 3)
        alpha = a[0] * b[1] - a[1] * b[0]
        beta = det3([a, b, [p, q, 0]])
        if alpha and beta % alpha == 0: k = -beta // alpha; break
    assert det3([a, b, [p, q, k]]) == 0; chk(np.linalg.det([a, b, [p, q, k]]), 0)
    cand = [fs(-k), fs(k + 1), fs(k - 2), fs(alpha), '0' if k else '1']
    return QM(['ch2', 'ch6'], 'For which k are %s, %s and (%s, %s, k) linearly dependent?' % (vs(a), vs(b), fs(p), fs(q)), fs(k), cand,
              'Dependent ⇔ det = 0. Expanding, det = %s·k %s = 0, so k = %s.' % (fs(alpha), coef(beta, '') if beta else '+ 0', fs(k)))
def m_solvedot(r):
    while True:
        A = [rv(r, 2, -3, 3), rv(r, 2, -3, 3)]; x = rv(r, 2, -3, 3, True); c = rv(r, 2, -3, 3, True)
        if det2(A) not in (0,) and x[0] != x[1] and dot(x, c) != 0: break
    b = mul(A, x); ans = dot(x, c); chk(np.dot(np.linalg.solve(A, b), c), ans)
    cand = [fs(dot(b, c)), fs(-ans), fs(dot(x[::-1], c)), fs(ans + 2)]
    return QM(['ch7', 'ch9'], 'Let <b>x</b> solve %s<b>x</b> = %s. What is <b>x</b>·%s?' % (mh(A), cv(b), vs(c)), fs(ans), cand,
              'Solving gives x = %s. Then x·%s = %s.' % (vs(x), vs(c), fs(ans)))
def m_compose3(r):
    while True:
        (da, A), (db, Bm) = r.sample(ROT3, 2); v = rv(r, 3, -3, 3, True)
        if mul(Bm, mul(A, v)) != mul(A, mul(Bm, v)): break
    ans = mul(Bm, mul(A, v)); chk(ans, np.array(Bm) @ np.array(A) @ v)
    cand = [vs(mul(A, mul(Bm, v))), vs(mul(A, v)), vs(mul(Bm, v)), vs(v)]
    return QM(['ch5', 'ch4'], 'Take %s. First apply the map that %s, then the map that %s. Where does the vector end up?' % (vs(v), da, db), vs(ans), cand,
              'First map: %s → %s. Second map: → %s. (The product is BA, with A applied first.)' % (vs(v), vs(mul(A, v)), vs(ans)))
def m_lagrange(r):
    v, w = rv(r, 3, -3, 3, True), rv(r, 3, -3, 3, True); c = cross(v, w)
    ans = dot(v, v) * dot(w, w); assert dot(c, c) + dot(v, w) ** 2 == ans
    cand = [str(dot(c, c)), str(dot(v, w) ** 2), str(dot(v, v) + dot(w, w)), str(ans + dot(v, w))]
    return QM(['ch9', 'ch10'], 'For %s = %s and %s = %s, compute |%s × %s|² + (%s·%s)².' % (B('v'), vs(v), B('w'), vs(w), B('v'), B('w'), B('v'), B('w')), str(ans), cand,
              '|v × w|² = |v|²|w|² sin²θ and (v·w)² = |v|²|w|² cos²θ, so the sum is |v|²|w|² = %d·%d = %d. (Directly: %d + %d.)' % (dot(v, v), dot(w, w), ans, dot(c, c), dot(v, w) ** 2))
def m_symperp(r):
    while True:
        u = r.choice([(1, 1), (1, -1), (1, 2), (2, 1), (1, 3), (2, -1)]); l1, l2 = r.sample(range(-4, 7), 2); n2 = u[0] ** 2 + u[1] ** 2
        w = (-u[1], u[0])
        num = [[l1 * u[i] * u[j] + l2 * w[i] * w[j] for j in range(2)] for i in range(2)]
        if all(x % n2 == 0 for row in num for x in row): M = [[x // n2 for x in row] for row in num]; break
    chk(mul(M, list(u)), [l1 * x for x in u]); chk(mul(M, list(w)), [l2 * x for x in w])
    ans = '%s, with λ = %s' % (vs(w), fs(l2))
    cand = ['%s, with λ = %s' % (vs((u[1], u[0])), fs(l2)), '%s, with λ = %s' % (vs(w), fs(l1)), '%s, with λ = %s' % (vs((u[1], -u[0]) if (u[1], -u[0]) != w else (u[0], -u[1])), fs(l1)), '%s, with λ = %s' % (vs(u), fs(l2))]
    return QM(['ch9', 'ch14'], 'The symmetric matrix M = %s has eigenvector %s with λ = %s. Symmetric matrices have perpendicular eigenvectors. Which is the other eigenvector and eigenvalue?' % (mh(M), vs(u), fs(l1)), ans, cand,
              'The other eigenvector is perpendicular to %s, so try %s: M%s = %s = %s·%s. (Also trace %s = %s + %s.)' % (vs(u), vs(w), vs(w), vs(mul(M, list(w))), fs(l2), vs(w), fs(M[0][0] + M[1][1]), fs(l1), fs(l2)))
MULTI = [m_triarea, m_detprod, m_detshift, m_eigpowv, m_diag, m_lsq, m_boxvol, m_dep3, m_solvedot, m_compose3, m_lagrange, m_symperp]
SLOTS = [[g_combo, g_norm], [g_dep, g_coords], [g_matvec2, g_images, g_frombasis, g_known], [g_matmul, g_prodcol, g_order], [g_matvec3, g_rot3], [g_det2, g_det3],
         [g_area, g_detprops, g_detzero], [g_inv2, g_solve2, g_rank, g_null, g_solvable], [g_shape, g_layer, g_nonsq], [g_dot, g_perpk, g_cos, g_proj],
         [g_cross, g_crossarea, g_plane], [g_triple, g_dual], [g_cramer2, g_cramer3], [g_toours, g_tohers], [g_eig, g_iseig, g_trieig, g_eigpow], [g_trick, g_tracedet], [g_deriv]]

def build2(seed=20261130):
    import runpy
    r = random.Random(seed); concepts = list(CONCEPT); r.shuffle(concepts)
    _tc = runpy.run_path(os.path.join(_HERE, 'tests_code.py')); TP = {p['id']: p for p in _tc['TP']}; ASSIGN = _tc['ASSIGN']
    tests, seen = [], set()
    def gen_unique(gen):
        for attempt in range(300):
            try: q = gen(r)
            except AssertionError as e:
                if 'not enough distractors' in str(e): continue
                raise
            if q['stem'] not in seen: break
        seen.add(q['stem']); return q
    for t in range(10):
        qs = []
        for si, slot in enumerate(SLOTS):
            q = gen_unique(slot[(t + si) % len(slot)]); q['kind'] = 'single'; q['chs'] = [q['ch']]; qs.append(q)
        for ch, stem, opts, exp in concepts[3 * t:3 * t + 3]:
            qs.append(dict(ch=ch, chs=[ch], kind='single', stem=stem, opts=[o[1:] for o in opts if o.startswith('*')] + [o for o in opts if not o.startswith('*')], exp=exp))
        multis = [gen_unique(MULTI[(5 * t + k) % len(MULTI)]) for k in range(5)]
        qs.sort(key=lambda q: int(q['ch'][2:]))
        qs += multis
        for q in qs: assert len(q['opts']) == 4 and len(set(q['opts'])) == 4, q
        code = [{k: TP[i][k] for k in ('id', 'kind', 'chs', 'title', 'prompt', 'starter', 'solution', 'tests')} for i in ASSIGN[t]]
        tests.append(dict(title='Final test %d' % (t + 1), questions=qs, code=code))
    return tests

if __name__ == '__main__':
    tests = build2()
    json.dump(tests, open(os.path.join(_HERE, 'data', 'tests.json'), 'w'), ensure_ascii=False)
    from collections import Counter
    import re
    print('tests', len(tests), 'mcq', sum(len(t['questions']) for t in tests), 'unique', len({q['stem'] for t in tests for q in t['questions']}),
          'code', sum(len(t['code']) for t in tests))
    print('kinds per test', [Counter(q['kind'] for q in t['questions']) for t in tests][:2])
    print('chapters per test', [len({c for q in t['questions'] for c in q['chs']}) for t in tests])
    strip = lambda s: re.sub('<[^>]+>', ' ', s)
    for t in tests[:2]:
        for q in t['questions'][20:]:
            print(q['chs'], '|', strip(q['stem'])[:140], '|| ANS:', strip(q['opts'][0]), '| others:', [strip(o)[:30] for o in q['opts'][1:]])
        print([c['id'] for c in t['code']])
