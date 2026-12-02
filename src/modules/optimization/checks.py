"""Recompute every numeric answer in the Optimization chapters and final tests. Must exit 0."""
import numpy as np
from math import ceil, log, cos, pi, sqrt, exp, sinh, cosh, tanh

close = lambda a, b, tol=1e-9: np.allclose(np.asarray(a, dtype=float), np.asarray(b, dtype=float), atol=tol)
mse = lambda p, y: float(np.mean((np.asarray(p, float) - np.asarray(y, float)) ** 2))
eig = lambda A: np.sort(np.linalg.eigvalsh(np.asarray(A, dtype=float)))
def gd(grad, x, lr, n):
    x = np.array(x, dtype=float)
    for _ in range(n): x = x - lr * grad(x)
    return x
def soft(z, t): return np.sign(z) * max(abs(z) - t, 0.0)
def cosine(t, T, hi=1.0, lo=0.0): return lo + 0.5 * (hi - lo) * (1 + cos(pi * t / T))

# ---------------- Chapter 1 ----------------
X5 = np.array([-2, -1, 0, 1, 2.]); Y5 = np.array([-1.9, -0.4, 0.6, 1.5, 2.9])
w_ls = np.sum(X5 * Y5) / np.sum(X5 ** 2); b_ls = Y5.mean()
assert close([w_ls, b_ls], [1.15, 0.54])                                   # figure + coding test: best line
assert abs(mse(1.15 * X5 + 0.54, Y5) - 0.0214) < 1e-12                       # coding test
L1 = lambda w: 0.5 * ((w - 1) ** 2 + (2 * w - 3) ** 2)
assert close([L1(1), L1(2), L1(1.4)], [0.5, 1, 0.1]) and abs(7 / 5 - 1.4) < 1e-12   # worked example
assert abs(min(np.linspace(0, 3, 30001), key=L1) - 1.4) < 1e-9
assert mse([2, 4], [1, 4]) == 0.5                                           # Q2
assert min(np.linspace(-5, 10, 15001), key=lambda w: (w - 3) ** 2 + 1) == 3  # Q3
assert abs(min(np.linspace(-5, 10, 15001), key=lambda w: (w - 2) ** 2 + (w - 4) ** 2) - 3) < 1e-9   # Q4
mae = lambda c: np.mean(np.abs(c - np.array([1, 2, 9])))
cs = np.linspace(0, 10, 10001)
assert abs(cs[np.argmin([mae(c) for c in cs])] - 2) < 1e-9 and abs(np.mean([1, 2, 9]) - 4) < 1e-12   # Q7
assert abs(mae(2) - 8 / 3) < 1e-12 and abs(mae(4) - 10 / 3) < 1e-12

# ---------------- Chapter 2 ----------------
g2 = lambda p: np.array([2 * p[0], 6 * p[1]]); f2 = lambda p: p[0] ** 2 + 3 * p[1] ** 2
p1 = gd(g2, [2, 1], 0.1, 1); p2 = gd(g2, [2, 1], 0.1, 2)
assert close(p1, [1.6, 0.4]) and close(p2, [1.28, 0.16])                   # worked example, Q4
assert close([f2([2, 1]), f2(p1), f2(p2)], [7, 3.04, 1.7152])
assert close(g2([1, 2]), [2, 12])                                          # Q1
assert close(gd(lambda x: 2 * x, [3], 0.1, 1), [2.4])                       # Q3
assert abs(0.01 * (3 ** 2 + 4 ** 2) - 0.25) < 1e-12                          # Q5
assert close([gd(lambda w: 2 * (w - 5), [1], 0.25, k)[0] for k in (1, 2, 3)], [3, 4, 4.5])   # Q7
# figure: Himmelblau minima need lr below ~0.19-0.31 (checked: caption says 0.2-0.3)
def himm_hess(u, v, h=1e-4):
    H = lambda x, y: (x * x + y - 11) ** 2 + (x + y * y - 7) ** 2; f = lambda a, b: H(2 * a, 2 * b) / 50
    fxx = (f(u + h, v) - 2 * f(u, v) + f(u - h, v)) / h / h; fyy = (f(u, v + h) - 2 * f(u, v) + f(u, v - h)) / h / h
    fxy = (f(u + h, v + h) - f(u + h, v - h) - f(u - h, v + h) + f(u - h, v - h)) / 4 / h / h
    return eig([[fxx, fxy], [fxy, fyy]])[-1]
lims = [2 / himm_hess(a / 2, b / 2) for a, b in [(3, 2), (-2.805118, 3.131312), (-3.779310, -3.283186), (3.584428, -1.848126)]]
assert 0.18 < min(lims) and max(lims) < 0.32

# ---------------- Chapter 3 ----------------
assert abs(1 - 2 * 0.25 - 0.5) < 1e-12                                       # Q1
assert abs(1 - 2 * 1.2 - (-1.4)) < 1e-12                                     # Q2
assert abs(2 / 4 - 0.5) < 1e-12                                              # Q3: f = 2x^2, f'' = 4
assert 50 / 2 == 25                                                          # Q4
assert abs((25 - 1) / (25 + 1) - 0.923) < 1e-3 and abs(1 - 2 * 2 / 52 - 24 / 26) < 1e-12 and abs(1 - 50 * 2 / 52 + 24 / 26) < 1e-12   # Q6
assert close(eig([[3, 1], [1, 3]]), [2, 4]) and 2 / 4 == 0.5                  # Q5
assert close([abs(1 - 0.019), abs(1 - 1.9)], [0.981, 0.9])                   # Q7
# worked example
assert ceil(log(1000) / log(1 / 0.9)) == 66 and ceil(log(1000) / log(11 / 9)) == 35
assert abs(2 / 11 - 0.1818) < 1e-4 and abs(9 / 11 - 0.818) < 1e-3
x = gd(lambda v: np.diag([1, 10.]) @ v, [1, 1], 0.1, 66); assert abs(x[0]) < 1e-3 and abs(gd(lambda v: np.diag([1, 10.]) @ v, [1, 1], 0.1, 65)[0]) > 1e-3

# ---------------- Chapter 4 ----------------
assert 50000 // 100 == 500                                                   # Q1
assert np.mean([3, 7]) == 5                                                  # Q3
assert sqrt(16 / 64) == 0.5                                                  # Q4
assert ceil(1000 / 32) == 32 and 1000 // 32 == 31                            # Q6
assert 0.1 * 1024 / 256 == 0.4                                               # Q7
gs = [2, -1, 4, 3]; pairs = [(a, b) for i, a in enumerate(gs) for b in gs[i + 1:]]
assert np.mean(gs) == 2 and np.mean([(a + b) / 2 for a, b in pairs]) == 2 and sorted((a + b) / 2 for a, b in pairs) == [0.5, 1, 1.5, 2.5, 3, 3.5]   # worked example

# ---------------- Chapter 5 ----------------
def mom_v(gs, beta):
    v, out = 0.0, []
    for g in gs: v = beta * v + g; out.append(v)
    return out
assert close(mom_v([2, 2, 2], 0.9), [2, 3.8, 5.42]) and abs(2 / (1 - 0.9) - 20) < 1e-9   # worked example
assert abs(1 / (1 - 0.9) - 10) < 1e-9                                         # Q1
assert close(mom_v([4, 4, 4], 0.5), [4, 6, 7])                               # Q3
assert abs(1 / (1 - 0.99) - 100) < 1e-9                                       # Q4
assert close(mom_v([1, -1], 0.9), [1, -0.1])                                 # Q5
# Q6: averaged form with eta equals summed form with eta*(1-beta)
def path_avg(g, x, eta, beta, n):
    v = 0.0
    for _ in range(n): v = beta * v + (1 - beta) * g(x); x = x - eta * v
    return x
def path_sum(g, x, eta, beta, n):
    v = 0.0
    for _ in range(n): v = beta * v + g(x); x = x - eta * v
    return x
assert abs(path_avg(lambda x: 3 * x - 1, 2.0, 0.1, 0.9, 40) - path_sum(lambda x: 3 * x - 1, 2.0, 0.01, 0.9, 40)) < 1e-12
# Q7: heavy-ball stability boundary eta*lambda < 2(1+beta)
def hb_radius(eta, lam, beta):
    M = np.array([[1 + beta - eta * lam, -beta], [1, 0]]); return max(abs(np.linalg.eigvals(M)))
assert abs(2 * 1.9 / 10 - 0.38) < 1e-12 and hb_radius(0.379, 10, 0.9) < 1 and hb_radius(0.381, 10, 0.9) > 1
assert hb_radius(0.749, 4, 0.5) < 1 and hb_radius(0.751, 4, 0.5) > 1          # test 1 multi Q1 (0.75)

# ---------------- Chapter 6 ----------------
assert abs(1 / (1 - 0.9) - 10) < 1e-9                                         # Q1
assert abs(0.1 * 2 ** 2 - 0.4) < 1e-12 and abs(2 / sqrt(0.4) - 3.162) < 1e-3   # Q3
def adam_first(g, b1=0.9, b2=0.999, correct=True):
    m = (1 - b1) * g; v = (1 - b2) * g * g
    if correct: m /= (1 - b1); v /= (1 - b2)
    return m / sqrt(v)
assert abs(adam_first(0.5) - 1) < 1e-12 and abs(adam_first(-300) + 1) < 1e-12  # Q4, worked example
assert abs(adam_first(0.5, correct=False) - 3.162) < 1e-3                     # Q7, worked example
assert close([0.1 * 0.5, 0.001 * 0.25, 0.05 / 0.1, 0.00025 / 0.001], [0.05, 0.00025, 0.5, 0.25])
assert abs(1 / (1 - 0.999 ** 10) - 100.5) < 0.1                               # Q6
def adam_steps(g, n, b1=0.9, b2=0.999):
    m = v = 0.0
    for t in range(1, n + 1):
        m = b1 * m + (1 - b1) * g; v = b2 * v + (1 - b2) * g * g
    return (m / (1 - b1 ** n)) / sqrt(v / (1 - b2 ** n))
assert abs(adam_steps(100, 500) - 1) < 1e-9 and abs(adam_steps(0.01, 500) - 1) < 1e-9   # Q5
v = 0.0; raw = []
for t, gg in enumerate([5, 5, 5], 1): v = 0.9 * v + 0.1 * gg; raw.append(v)
assert close(raw, [0.5, 0.95, 1.355])                                         # coding test values

# ---------------- Chapter 7 ----------------
assert close(eig([[2, 1], [1, 2]]), [1, 3])                                   # worked example (b), Q3
f7 = lambda x: x ** 4 / 4 - x ** 2
assert f7(0) == 0 and (f7(-1) + f7(1)) / 2 == -0.75                           # worked example (c), Q5
assert 12 * 0 ** 2 - 4 == -4                                                  # Q4: f = x^4 - 2x^2
assert close(eig([[1, 2], [2, 1]]), [-1, 3])                                  # Q6
for a, b in [(-3, 2), (0.5, 4.0)]:                                            # worked example (a)
    assert abs((a * a + b * b) / 2 - ((a + b) / 2) ** 2 - (a - b) ** 2 / 4) < 1e-12
xs = np.linspace(-1, 1, 201); assert np.any(np.diff(xs ** 3, 2) < 0)         # Q7: x * x^2 = x^3 not convex

# ---------------- Chapter 8 ----------------
f8 = lambda x, y: x ** 3 - 3 * x + y ** 2
assert close([3 * 1 - 3, 3 * 1 - 3], [0, 0]) and f8(1, 0) == -2 and f8(-1, 0) == 2   # worked example
assert close(eig([[6, 0], [0, 2]]), [2, 6]) and close(eig([[-6, 0], [0, 2]]), [-6, 2])   # worked example, Q7
assert close(eig([[2, 4], [4, 2]]), [-2, 6])                                  # Q4
d = np.array([0.1, 0.1]); assert abs(0.5 * d @ np.diag([4, -2]) @ d - 0.01) < 1e-12   # Q5
assert 0.5 ** 10 == 1 / 1024                                                  # Q6
assert close(eig([[0.5, 0.6], [0.6, 0.5]]), [-0.1, 1.1]) and close(eig([[0.5, 0.4], [0.4, 0.5]]), [0.1, 0.9])   # figure caption: saddle once c > 0.5

# ---------------- Chapter 9 ----------------
assert abs(1 - 0.1 * 0.01 - 0.999) < 1e-12                                    # Q1
assert abs(3 / (1 + 2) - 1) < 1e-12                                           # Q3
assert abs(soft(0.7, 0.5) - 0.2) < 1e-12 and soft(0.3, 0.5) == 0              # Q4
ws = np.linspace(-1, 5, 60001)
for lam, ans in [(3, 0.0), (2.9, 0.1), (1, 2.0), (4, 0.0)]:                    # Q5, worked example
    w_best = ws[np.argmin(0.5 * (ws - 3) ** 2 + lam * np.abs(ws))]
    assert abs(w_best - ans) < 1e-3 and abs(soft(3, lam) - ans) < 1e-12
assert close([3 / 2, 3 / 5], [1.5, 0.6])                                       # worked example (L2)
x9 = np.array([1, 2.]); y9 = np.array([1, 3.])
assert abs(x9 @ y9 / (x9 @ x9 + 2) - 1) < 1e-12 and abs(x9 @ y9 / (x9 @ x9) - 1.4) < 1e-12   # Q6

# ---------------- Chapter 10 ----------------
t = np.linspace(-5, 15, 200001)
assert abs(np.max(t * (10 - t)) - 25) < 1e-6                                   # Q2
assert abs(t[np.argmin(t ** 2 + (2 - t) ** 2)] - 1) < 1e-4                      # Q3
assert close(np.array([3, 4]) / 5, [0.6, 0.8])                                 # Q4
assert close(np.clip([1.5, -0.2], 0, 1), [1, 0])                               # Q5
assert abs(2.1 ** 2 / 2 - 2 ** 2 / 2 - 0.205) < 1e-12 and abs(2 * 0.1 - 0.2) < 1e-12   # Q6
xb = t[(t <= 1)]; assert abs(xb[np.argmin((xb - 3) ** 2)] - 1) < 1e-9 and 2 * (1 - 3) + 4 == 0   # Q7
# worked example: min x^2 + y^2 s.t. x + 2y = 5 -> (1, 2), lambda 2, f = 5, f*(c) = c^2/5
yy = np.linspace(-3, 5, 800001); xx = 5 - 2 * yy; k = np.argmin(xx ** 2 + yy ** 2)
assert abs(xx[k] - 1) < 1e-4 and abs(yy[k] - 2) < 1e-4 and abs(xx[k] ** 2 + yy[k] ** 2 - 5) < 1e-6
assert abs(2 * 5 / 5 - 2) < 1e-12

# ---------------- Chapter 11 ----------------
xs = [0.5]
for _ in range(4): x = xs[-1]; xs.append(x - (1 - 1 / x) / (1 / x ** 2))
assert close(xs[:4], [0.5, 0.75, 0.9375, 0.99609375]) and abs(xs[4] - 0.9999847412) < 1e-9   # worked example
assert close([1 - x for x in xs], [0.5, 0.25, 0.0625, 0.00390625, 0.0000152587890625])
assert abs(1.5 - 6 * (1.5 - 2) / 6 - 2) < 1e-12                                # Q2
assert abs(0 - (exp(0) - 2) / exp(0) - 1) < 1e-12                               # Q3
assert close(np.array([2, 1]) - np.linalg.solve(np.diag([2, 10.]), [4, 10]), [0, 0])   # Q4
assert (10 ** 6) ** 2 == 10 ** 12                                               # Q6
fd = lambda x: x ** 3 - 2 * x; fdd = lambda x: 3 * x * x - 2; f11 = lambda x: x ** 4 / 4 - x ** 2
x1 = 0.5 - fd(0.5) / fdd(0.5)
assert abs(x1 + 0.2) < 1e-12 and f11(x1) > f11(0.5) and abs(f11(0.5) + 0.234375) < 1e-12 and abs(f11(-0.2) + 0.0396) < 1e-12   # Q7
# figure caption: log cosh Newton step x - sinh(x)cosh(x) diverges past about 1.09
nt = lambda x: x - tanh(x) * cosh(x) ** 2
assert abs(nt(1.0)) < 1.0 and abs(nt(1.12)) > 1.12
# figure: Newton from (-1.2, 1) on Rosenbrock reaches (1, 1) within ~5 steps
def rb_newton(p):
    x, y = p; g = np.array([-2 * (1 - x) - 400 * x * (y - x * x), 200 * (y - x * x)])
    H = np.array([[2 - 400 * y + 1200 * x * x, -400 * x], [-400 * x, 200.]]); return p - np.linalg.solve(H, g)
p = np.array([-1.2, 1.0])
for _ in range(5): p = rb_newton(p)
assert close(p, [1, 1], 1e-4)

# ---------------- Chapter 12 ----------------
assert abs(0.1 * 0.1 ** 2 - 0.001) < 1e-15                                     # Q1
assert close(np.array([6, 8]) * 5 / 10, [3, 4])                                # Q2
assert abs(cosine(500, 1000, 1e-3) - 5e-4) < 1e-15                             # Q3
assert abs(6e-4 * 500 / 2000 - 1.5e-4) < 1e-15                                 # Q4
assert abs(cosine(250, 1000) - 0.8536) < 1e-4                                  # Q5
assert abs(0.1 * 0.95 ** 20 - 0.03585) < 1e-5                                  # Q6
g12 = np.array([0.5, 12]); gc = g12 * 3 / np.linalg.norm(g12)
assert close(gc, [0.1249, 2.9974], 1e-4) and close(np.clip(g12, -3, 3), [0.5, 3])   # Q7
assert abs(3e-4 * 50 / 100 - 1.5e-4) < 1e-15 and abs(cosine(450, 900, 3e-4) - 1.5e-4) < 1e-15 and abs(cosine(900, 900, 3e-4)) < 1e-15   # worked example
assert close(np.array([3, 4]) / 5, [0.6, 0.8])

# ======================================================================== final tests
# Test 1
assert abs(mse([1, 2, 3], [2, 2, 5]) - 5 / 3) < 1e-12
assert np.mean([2, 4, 9]) == 5
assert close([2 * 1 * 2, 1 + 1], [4, 2])
assert gd(lambda x: 2 * (x - 1), [3], 0.25, 1)[0] == 2
assert abs(2 / 10 - 0.2) < 1e-12
assert close(gd(lambda v: np.diag([4, 1.]) @ v, [1, 1], 0.25, 2), [0, 0.5625])
assert ceil(10000 / 64) == 157
assert np.mean([6, -1]) == 2.5
assert close(mom_v([1, 1], 0.8), [1, 1.8])
assert abs(0.01 * 100 - 1) < 1e-12
assert close(eig([[2, 3], [3, 2]]), [-1, 5])
assert abs(soft(-1.2, 0.5) + 0.7) < 1e-12
yy = np.linspace(-3, 5, 800001); xx = (5 - yy) / 2; k = np.argmin(xx ** 2 + yy ** 2)
assert abs(xx[k] - 2) < 1e-4 and abs(yy[k] - 1) < 1e-4
assert 1 - (1 + 1) / (1 + 3) == 0.5
assert abs(cosine(750, 1000) - 0.1464) < 1e-4
assert abs(1e-3 / 1000 - 1e-6) < 1e-18
assert abs(2 - 0.1 * (0.5 + 0.5 * 2) - 1.85) < 1e-12
assert np.mean([1, 3, 2, 6]) == 3 and np.mean([3, 6]) == 4.5
# Test 2
assert 3 * 5 + 3 == 18
assert close([2 * (0 - 1), 2 * (0 + 2)], [-2, 4])
assert abs(0.1 * (1 + 4) - 0.5) < 1e-12
assert close(eig([[5, 2], [2, 2]]), [1, 6])
assert close(gd(lambda x: 2 * x, [4], 0.75, 2), [1])
assert sqrt(16 / 256) == 0.25
assert close(mom_v([2, -2, 2], 0.5), [2, -1, 1.5])
assert abs(1 / (1 - 0.81) - 5.263) < 1e-3
assert abs(adam_steps(-0.02, 3000) + 1) < 1e-9
assert close(eig([[2, 0], [0, 0]]), [0, 2])
xr = np.array([1, 1, 2.]); yr = np.array([2, 0, 4.]); assert abs(xr @ yr / (xr @ xr + 4) - 1) < 1e-12
assert close(np.clip([2, -3], -1, 1), [1, -1])
assert abs(1 - 4 / 12 - 2 / 3) < 1e-12
assert abs(0.05 / 2 ** 3 - 0.00625) < 1e-15
assert abs(99 / 101 - 0.980) < 1e-3
m1 = 0.1 * 1; m2 = 0.9 * m1 + 0.1 * 3; assert abs(m2 - 0.39) < 1e-12 and abs(m2 / 0.19 - 2.0526) < 1e-4
assert 3 / (1 + 2) == 1
assert abs(1 + 0.1 * 2 - 1.2) < 1e-12 and abs(1 - 0.1 * 2 - 0.8) < 1e-12
# Test 3
assert min(2 * (w + 1) ** 2 + 3 for w in np.linspace(-3, 1, 4001)) == 3
assert np.dot([3, 4], [4, -3]) == 0
assert 2 / 8 == 0.25
assert abs((9 - 1) / (9 + 1) - 0.8) < 1e-12 and abs(1 - 0.2 * 1 - 0.8) < 1e-12 and abs(1 - 0.2 * 9 + 0.8) < 1e-12
assert sqrt(9 / 36) == 0.5
assert abs(1 / (1 - 0.95) - 20) < 1e-9
assert abs(1 / (1 - 0.98) - 50) < 1e-9
assert 3 + 1 * (5 - 2) == 6
assert np.all(eig([[2, -2], [-2, 6]]) > 0) and close(eig([[2, -2], [-2, 6]]), [4 - 2 * sqrt(2), 4 + 2 * sqrt(2)])
assert abs(0.99 ** 100 - 0.366) < 1e-3
th = np.linspace(0, 2 * pi, 100001); assert abs(np.max(sqrt(2) * (np.cos(th) + np.sin(th))) - 2) < 1e-8
assert (10 ** 4) ** 2 == 10 ** 8
assert abs(1e-3 * 100 / 500 - 2e-4) < 1e-18
assert abs(1 - 0.06 * 0.5 - 0.97) < 1e-12 and abs(1 - 0.06 * 40 + 1.4) < 1e-12
xp = 0.0
for _ in range(3): xp = float(np.clip(xp - 0.25 * 2 * (xp - 2), 0, 1))
assert xp == 1
assert 1 - (100 * 1) / 100 == 0 and abs(1 - 0.001 * adam_first(100.0) - 0.999) < 1e-12
print('optimization checks: ok')
