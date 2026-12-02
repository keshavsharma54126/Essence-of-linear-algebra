"""Recompute every numeric answer in the chapters and the final tests. Must exit 0."""
import math
import numpy as np

d = lambda f, x, h=1e-6: (f(x + h) - f(x - h)) / (2 * h)
close = lambda a, b, tol=1e-6: abs(a - b) < tol

# ---------------- Chapter 1 ----------------
assert close((9 - 1) / 2, 4)                                  # Q1 average velocity
assert close(d(lambda x: 3 * x + 2, 10), 3)                   # Q2
h = 1e-3; assert close(((2 + h)**2 - 4) / h, 4 + h)           # Q3 secant slope 4+h
assert close((1.1**2 - 1) / 0.1, 2.1)                         # Q4 forward difference
assert close(5 - 0.1 * 2 * (5 - 3), 4.6)                      # Q5 descent step
assert close(7 + (-3) * 0.05, 6.85)                           # Q6 linear approximation
assert close((1.1**3 - 0.9**3) / 0.2, 3.01)                   # Q7 symmetric difference
assert close((1.1**3 - 1) / 0.1, 3.31)                        # Q7 forward comparison
assert close(d(lambda x: x * x, 3), 6, 1e-5) and close(3.01**2, 9.0601)  # worked example

# ---------------- Chapter 2 ----------------
assert close(d(lambda x: x**5, 1.3), 5 * 1.3**4, 1e-5)        # Q1 power rule spot check
assert close(d(math.sin, 0), 1)                                 # Q2
assert close(d(lambda x: 3 * x * x + 2 * x - 7, 1), 8, 1e-5)    # Q3
assert close(d(lambda x: 1 / x, 2), -0.25)                      # Q4
assert close(2 * 3 * 0.01, 0.06) and close(3.01**2 - 9, 0.0601)  # Q5 square
assert close(d(math.sqrt, 4), 0.25)                             # Q6
assert close(d(lambda x: math.sin(x) + math.cos(x), math.pi / 4), 0)  # Q7 flat at pi/4
assert close(math.sin(math.pi / 4) + math.cos(math.pi / 4), math.sqrt(2))
f2 = lambda x: 3 * x**4 - 5 * x**2 + 2 * math.sqrt(x) + math.sin(x)
assert close(d(f2, 1), 12 - 10 + 1 + math.cos(1), 1e-5) and close(12 - 10 + 1 + math.cos(1), 3.540, 1e-3)  # worked example

# ---------------- Chapter 3 ----------------
sig = lambda z: 1 / (1 + math.exp(-z))
assert close(d(lambda x: math.sin(x * x), 1.2), 2 * 1.2 * math.cos(1.44))   # Q1
assert close(d(lambda x: x * x * math.sin(x), 0.8), 1.6 * math.sin(0.8) + 0.64 * math.cos(0.8))  # Q2
assert close(d(lambda x: (3 * x + 1)**2, 0), 6, 1e-5)                         # Q3
assert close(d(sig, 0), 0.25)                                                 # Q4
assert close(d(lambda x: (x * x + 1)**3, 1), 24, 1e-5)                        # Q5
assert abs(0.25**10 - 9.5e-7) < 1e-8                                          # Q6
L3 = lambda w, x, y: (sig(w * x) - y)**2
assert close(d(lambda w: L3(w, 2, 0), 0), 0.5)                                # Q7
assert close(d(lambda w: L3(w, 2, 1), 0), -0.5)                               # worked example

# ---------------- Chapter 4 ----------------
assert close((2**1e-7 - 1) / 1e-7, math.log(2), 1e-6) and close(math.log(3), 1.0986, 1e-4)
assert close(d(lambda x: math.exp(3 * x), 0.4), 3 * math.exp(1.2), 1e-5)    # Q1
assert close(d(math.log, 2), 0.5)                                            # Q2
assert close(d(lambda x: 2**x, 3), 8 * math.log(2), 1e-5) and close(8 * math.log(2), 5.55, 0.01)  # Q3
assert close(d(lambda z: math.log(1 + math.exp(z)), 0), 0.5)                 # Q4
sm = lambda z: np.exp(np.array(z) - max(z)) / np.exp(np.array(z) - max(z)).sum()
assert np.allclose(sm([0, math.log(3)]), [0.25, 0.75])                        # Q5
assert np.allclose(sm([1, 2, 3]), sm([6, 7, 8]))                              # Q6 shift invariance
assert close(d(lambda x: x**x, 1), 1, 1e-5)                                   # Q7
p4 = sm([2, 1, 0]); assert np.allclose(p4, [0.665, 0.245, 0.090], atol=1e-3)  # worked example
assert close(math.exp(2) + math.e + 1, 11.107, 1e-3) and close(-2 + math.log(math.exp(2) + math.e + 1), 0.408, 1e-3)

# ---------------- Chapter 5 ----------------
lim = lambda g, a, h=1e-5: (g(a + h) + g(a - h)) / 2
assert close(lim(lambda x: (x * x - 4) / (x - 2), 2), 4)                     # Q1
assert close(lim(lambda x: math.sin(x) / x, 0), 1)                           # Q2
assert close((3 * 1e8**2 + 1) / (1e8**2 + 5), 3)                             # Q3
assert close(lim(lambda x: (math.exp(x) - 1) / x, 0), 1, 1e-5)               # Q4
assert close((abs(1e-6) - 0) / 1e-6, 1) and close((abs(-1e-6) - 0) / -1e-6, -1)  # Q5
assert close(0.03 / 3, 0.01) and abs(3 * 0.0099) < 0.03 and not abs(3 * 0.0101) < 0.03  # Q6
assert close(lim(lambda x: (1 - math.cos(x)) / x**2, 0, 1e-3), 0.5, 1e-6)    # Q7
assert close((1 / (2 + 1e-7) - 1 / 2) / 1e-7, -1 / 4, 1e-6)                  # worked example

# ---------------- Chapter 6 ----------------
def mid(f, a, b, n=20000):
    dx = (b - a) / n
    return sum(f(a + (k + 0.5) * dx) for k in range(n)) * dx
assert close(mid(lambda x: x, 0, 2), 2)                                      # Q1
assert close(mid(lambda x: x * x, 0, 1), 1 / 3)                              # Q2
assert close(mid(math.sin, 0, math.pi), 2) and close(mid(math.sin, 0, 2 * math.pi), 0)  # Q3
A6 = lambda x: mid(lambda t: t * t, 0, x); assert close(d(A6, 2, 1e-4), 4, 1e-5) and close(A6(2), 8 / 3)  # Q4
assert close(mid(lambda x: x * 0.25, 0, 4), 2) and close(0.25 * 4, 1)        # Q5
assert close((0 + 1) / 2 + (1 + 4) / 2, 3) and close(mid(lambda x: x * x, 0, 2), 8 / 3)  # Q6 trapezoid
assert close(mid(lambda x: 3 * x * x, 0, 1), 1) and close(mid(lambda x: x * 3 * x * x, 0, 1), 0.75)  # Q7
assert close(mid(lambda x: 2 * x, 0, 1), 1) and close(mid(lambda x: 2 * x, 0, 0.5), 0.25)  # worked example
assert close(mid(lambda x: 2 * x * x, 0, 1), 2 / 3) and close(mid(lambda x: 2 * x**3, 0, 1), 0.5) and close(0.5 - 4 / 9, 1 / 18)

# ---------------- Chapter 7 ----------------
d2 = lambda f, x, h=1e-4: (f(x + h) - 2 * f(x) + f(x - h)) / h**2
assert close(d2(lambda x: x**3, 2), 12, 1e-4)                                # Q1
assert d2(lambda x: 5 * x * x / 2, 0) > 0                                    # Q2 (f''=5>0 -> min)
assert close(d2(math.cos, 0), -1, 1e-4) and close(1 - 0.01 / 2, math.cos(0.1), 1e-4)  # Q3
assert close(1 + 0.1 + 0.005, 1.105) and close(math.exp(0.1), 1.10517, 1e-5)  # Q4
assert close(0 - (2 * 0 - 4) / 2, 2)                                         # Q5 Newton
assert close(-1 / math.factorial(3), -1 / 6)                                 # Q6
assert close(0.1 - 0.005 + 0.001 / 3, 0.09533, 1e-5) and close(math.log(1.1), 0.0953102, 1e-6)  # Q7
assert close(2 / (3 * math.pi) - 1 / 6, 0.0455, 1e-4)                         # worked example GELU constant
xs = np.linspace(-6, 6, 20001); Phi = 0.5 * (1 + np.array([math.erf(t / math.sqrt(2)) for t in xs]))
gelu_t = xs * 0.5 * (1 + np.tanh(math.sqrt(2 / math.pi) * (xs + 0.044715 * xs**3)))
assert np.max(np.abs(xs * Phi - gelu_t)) < 0.0005                           # "within about 0.0005"

# ---------------- Chapter 8 ----------------
def ngrad(f, x, h=1e-6):
    x = np.asarray(x, float); g = np.zeros_like(x)
    for i in range(x.size):
        e = np.zeros_like(x); e[i] = h; g[i] = (f(x + e) - f(x - e)) / (2 * h)
    return g
assert np.allclose(ngrad(lambda v: v[0]**2 * v[1] + math.sin(v[1]), [1, 3]), [6, 1 + math.cos(3)], atol=1e-6)  # Q1 (+ intro example)
assert np.allclose(ngrad(lambda v: v[0]**2 + v[1]**2, [1, 2]), [2, 4], atol=1e-6)        # Q2
assert close(np.dot([3, 4], [0.6, 0.8]), 5)                                             # Q3
assert close(np.dot([3, 4], [0.8, -0.6]), 0) and close(np.dot([3, 4], [-0.6, -0.8]), -5)  # Q4
g8 = ngrad(lambda v: v[0]**2 + 3 * v[1]**2, [1, 1]); assert np.allclose(g8, [2, 6], atol=1e-6)
assert np.allclose(np.array([1, 1]) - 0.1 * g8, [0.8, 0.4], atol=1e-6)                   # Q5, worked example
assert close(np.linalg.norm([2, 6]), math.sqrt(40)) and close(math.sqrt(40), 6.32, 0.01) and close(np.dot([2, 6], [3, -1]), 0)
assert close(0.8**2 + 3 * 0.4**2, 1.12) and close(1 + 3 * 1, 4)
assert np.allclose(ngrad(lambda v: math.exp(v[0]) * math.sin(v[1]), [0, 0]), [0, 1], atol=1e-6)  # Q6
assert np.allclose(ngrad(lambda w: (w[0] + 2 * w[1] - 3)**2, [0, 0]), [-6, -12], atol=1e-5)  # Q7

# ---------------- Chapter 9 ----------------
def njac(F, x, h=1e-6):
    x = np.asarray(x, float); cols = []
    for j in range(x.size):
        e = np.zeros_like(x); e[j] = h; cols.append((np.asarray(F(x + e)) - np.asarray(F(x - e))) / (2 * h))
    return np.stack(cols, axis=1)
assert njac(lambda v: np.array([v[0] + v[1] + v[2], v[0] * v[1]]), [1, 2, 3]).shape == (2, 3)  # Q1
A9 = np.array([[1., 2], [3, 4]]); assert np.allclose(njac(lambda v: A9 @ v, [0.5, -2]), A9, atol=1e-6)  # Q2
assert close(d(lambda t: t**2 + (2 * t)**2, 1), 10, 1e-5)                                  # Q3
J9 = njac(lambda v: np.array([v[0]**2, v[0] * v[1]]), [1, 2]); assert np.allclose(J9, [[2, 0], [2, 1]], atol=1e-6)  # Q4
assert close(np.linalg.det(J9), 2, 1e-5)                                                    # Q5
assert np.allclose(njac(lambda v: np.maximum(v, 0), [2, -1, 0.5]), np.diag([1, 0, 1]), atol=1e-6)  # Q7
Jp = njac(lambda v: np.array([v[0] * np.cos(v[1]), v[0] * np.sin(v[1])]), [2, 0])            # worked example
assert np.allclose(Jp, [[1, 0], [0, 2]], atol=1e-6) and close(np.linalg.det(Jp), 2, 1e-5)

# ---------------- Chapter 10 ----------------
def nhess(f, x, h=1e-4):
    x = np.asarray(x, float); n = x.size; E = np.eye(n) * h; H = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            H[i, j] = (f(x + E[i] + E[j]) - f(x + E[i] - E[j]) - f(x - E[i] + E[j]) + f(x - E[i] - E[j])) / (4 * h * h)
    return H
assert np.allclose(nhess(lambda v: v[0]**2 + 3 * v[1]**2, [1, 1]), [[2, 0], [0, 6]], atol=1e-5)  # Q1
Hxy = nhess(lambda v: v[0] * v[1], [0, 0]); assert np.allclose(sorted(np.linalg.eigvalsh(Hxy)), [-1, 1], atol=1e-5)  # Q2
H10 = nhess(lambda v: v[0]**2 + v[0] * v[1] + v[1]**2, [0, 0]); assert np.allclose(sorted(np.linalg.eigvalsh(H10)), [1, 3], atol=1e-5)  # Q3, worked example
assert np.all(np.linalg.eigvalsh([[-3, 1], [1, -2]]) < 0)                                  # Q4 correct one is a max
assert min(np.linalg.eigvalsh([[-3, 4], [4, -2]])) < 0 < max(np.linalg.eigvalsh([[-3, 4], [4, -2]]))
assert np.all(np.linalg.eigvalsh([[3, 1], [1, 2]]) > 0)
f10 = lambda v: v[0]**2 + 3 * v[1]**2; dd = np.array([0.1, -0.1])
assert close(4 + np.dot([2, 6], dd) + 0.5 * dd @ np.diag([2, 6]) @ dd, 3.64) and close(f10([1.1, 0.9]), 3.64)  # Q5
assert close(2 / 6, 1 / 3)                                                                  # Q6
assert np.allclose(np.array([1, 1]) - np.linalg.solve([[2, 1], [1, 2]], [3, 3]), [0, 0])  # Q7
assert np.allclose(sorted(np.linalg.eigvalsh([[2, 3], [3, 2]])), [-1, 5]) and close(np.linalg.det([[2, 3], [3, 2]]), -5)  # worked example saddle

# ---------------- Chapter 11 ----------------
x11 = np.array([3., -1, 2]); assert np.allclose(ngrad(lambda w: w @ x11, [0.3, 0.1, -2]), x11, atol=1e-6)  # Q1
X11 = np.array([[1., 0], [1, 1], [1, 2]]); y11 = np.array([1., 2, 2])
assert np.allclose(ngrad(lambda w: np.sum((X11 @ w - y11)**2), [0.4, -0.7]), 2 * X11.T @ (X11 @ np.array([0.4, -0.7]) - y11), atol=1e-5)  # Q2 formula
A11 = np.array([[2., 1], [1, 3]]); assert np.allclose(ngrad(lambda v: v @ A11 @ v, [1, 1]), [6, 8], atol=1e-6) and close(np.ones(2) @ A11 @ np.ones(2), 7)  # Q3
def ce(z, k): z = np.asarray(z, float); return -z[k] + np.log(np.sum(np.exp(z)))
assert np.allclose(ngrad(lambda z: ce(z, 0), [0, 0, 0]), [-2 / 3, 1 / 3, 1 / 3], atol=1e-6)  # Q4
assert np.allclose(np.outer([1, 2], [3, 0, 1]), [[3, 0, 1], [6, 0, 2]])                      # Q5
W5 = np.zeros((2, 3)); Lw = lambda Wf: np.dot([1, 2], Wf.reshape(2, 3) @ np.array([3., 0, 1]))
assert np.allclose(ngrad(Lw, W5.ravel()).reshape(2, 3), [[3, 0, 1], [6, 0, 2]], atol=1e-6)
An = np.array([[0., 1], [0, 0]]); assert np.allclose(ngrad(lambda v: v @ An @ v, [1, 2]), [2, 1], atol=1e-6) and np.allclose(2 * An @ [1, 2], [4, 0])  # Q6
lam = 0.7; wr = np.linalg.solve(X11.T @ X11 + lam * np.eye(2), X11.T @ y11)               # Q7 ridge
assert np.allclose(ngrad(lambda w: np.sum((X11 @ w - y11)**2) + lam * w @ w, wr), 0, atol=1e-5)
assert np.allclose(2 * X11.T @ (-y11), [-10, -12]) and np.allclose(X11.T @ X11, [[3, 3], [3, 5]]) and np.allclose(X11.T @ y11, [5, 6])  # worked example
w11 = np.linalg.solve(X11.T @ X11, X11.T @ y11); assert np.allclose(w11, [7 / 6, 0.5]) and np.allclose(X11 @ w11 - y11, [1 / 6, -1 / 3, 1 / 6])

# ---------------- Chapter 12 ----------------
x1, w1, x2, w2, b, y = 2, -0.5, 1, 1.5, 0.25, 1                                   # worked example + figure
s12 = x1 * w1 + x2 * w2 + b; o12 = math.tanh(s12); L12 = (o12 - y)**2
assert close(s12, 0.75) and close(o12, 0.6351, 1e-4) and close(L12, 0.1331, 1e-4)
gs = (1 - o12**2) * 2 * (o12 - y)
assert close(2 * (o12 - y), -0.7298, 1e-4) and close(1 - o12**2, 0.5966, 1e-4) and close(gs, -0.4353, 1e-4)
Lf = lambda w1_, w2_, b_, x1_=x1: (math.tanh(x1_ * w1_ + x2 * w2_ + b_) - y)**2
assert close(d(lambda t: Lf(t, w2, b), w1), -0.8707, 1e-4) and close(d(lambda t: Lf(w1, t, b), w2), -0.4353, 1e-4)
assert close(d(lambda t: Lf(w1, w2, t), b), -0.4353, 1e-4) and close(d(lambda t: Lf(w1, w2, b, t), x1), 0.2177, 1e-4)
assert close(w2 * gs, -0.6530, 1e-4)
assert close(-2 * 5, -10)                                                          # Q2
assert close(d(lambda a: a * a, 3), 6)                                             # Q3
assert close((1 - math.tanh(0.5)**2) * 2, 1.573, 1e-3) and close(math.tanh(0.5), 0.4621, 1e-4)  # Q4
assert close(3 * -0.4, -1.2) and close(-1 * -0.4, 0.4)                             # Q6

# ================= Final test 1 =================
assert close(d(lambda x: x * x - 3 * x, 2), 1) and close(4 - 6, -2)                   # Q1
assert close((8 - 0) / 2, 4) and close(d(lambda x: x**3, 2), 12, 1e-5)                # Q2
assert close(d(lambda x: 4 * x**3 - x, 1), 11, 1e-5)                                  # Q3
assert close(d(math.cos, math.pi / 2), -1)                                            # Q4
assert close(d(lambda x: (2 * x + 1)**5, 0), 10, 1e-5)                                # Q5
assert close(d(lambda x: x * x * (x + 1), 1), 5, 1e-5)                                # Q6
assert close(d(lambda x: math.log(3 * x), 2), 0.5)                                    # Q7
assert close(d(lambda x: math.exp(-x * x), 1), -2 / math.e) and close(-2 / math.e, -0.736, 1e-3)  # Q8
assert close(lim(lambda x: math.sin(3 * x) / x, 0), 3)                                # Q9
assert close(mid(lambda x: 1 / x, 1, math.e), 1)                                      # Q10
assert close(1 / math.factorial(3), 1 / 6)                                            # Q11
assert close(np.linalg.norm(ngrad(lambda v: 3 * v[0] + 4 * v[1], [0.2, 0.9])), 5)     # Q12
assert close(d(lambda t: math.cos(t) * math.sin(t), 0), 1)                            # Q13
assert np.allclose(nhess(lambda v: v[0]**3 + v[1]**2, [1, 0]), [[6, 0], [0, 2]], atol=1e-5)  # Q14
At1 = np.array([[1., 2], [0, 1]]); assert np.allclose(ngrad(lambda v: v @ At1 @ v, [1, 0]), [2, 2], atol=1e-6)  # Q15
assert close(d(lambda x: sig(2 * x), 0), 0.5)                                         # Q16
assert np.allclose(np.array([0, 0]) - 0.25 * np.array([2 * (0 - 1), 2 * (0 + 2)]), [0.5, -1])  # Q17
assert close(mid(lambda x: x * 2 * math.exp(-2 * x), 0, 40, 200000), 0.5)              # Q18
dl = sm([0, math.log(3)]) - np.array([1, 0]); assert np.allclose(dl, [-0.75, 0.75])   # Q19
assert np.allclose(np.outer(dl, [2, -1]), [[-1.5, 0.75], [1.5, -0.75]])
assert np.allclose(np.zeros(2) - np.linalg.solve(np.diag([2., 4]), [-2, -4]), [1, 1])   # Q20

# ================= Final test 2 =================
assert close(9 + 6 * (0 - 3), -9) and close(d(lambda x: x * x, 3), 6)                  # Q1 tangent y = 6x - 9
assert close(d(lambda x: 5 / x**2, 1), -10, 1e-5)                                     # Q2
assert close(d(lambda x: math.sin(x) + x**3, 0), 1)                                   # Q3
assert close(d(lambda x: math.sin(math.cos(x)), 0), 0)                                # Q4
assert close(d(lambda x: x / (x + 1), 1), 0.25)                                       # Q5
assert close(d(lambda x: math.log(x * x + 1), 1), 1)                                  # Q6
assert np.allclose(sm([2, 2, 2, 2]), 0.25)                                            # Q7
assert close(lim(lambda x: (math.exp(2 * x) - 1) / x, 0), 2, 1e-5)                    # Q8
assert 50 * math.exp(-50) < 1e-15                                                     # Q9
assert close(mid(math.exp, 0, 1), math.e - 1) and close(math.e - 1, 1.718, 1e-3)      # Q10
assert close(mid(lambda x: math.exp(-x), 0, 1), 1 - math.exp(-1)) and close(1 - math.exp(-1), 0.632, 1e-3)  # Q11
assert close(0.2 - 0.2**3 / 6, 0.19867, 1e-5) and close(math.sin(0.2), 0.198669, 1e-6)  # Q12
assert close(np.dot(ngrad(lambda v: v @ v, [1, 1]), [1, 0]), 2) and close(np.linalg.norm([2, 2]), 2.83, 0.01)  # Q13
assert close(np.linalg.det(njac(lambda v: np.array([v[0] + v[1], v[0] - v[1]]), [0.3, 0.2])), -2, 1e-6)  # Q14
assert close(d(lambda a: a * 5 + a, 2), 6)                                            # Q16
H17 = nhess(lambda v: v[0]**2 + 2 * v[0] * v[1] - v[1]**2, [0, 0]); assert close(np.linalg.det(H17), -8, 1e-3)  # Q17
assert close(1.1 / 2.1, 0.524, 1e-3) and close(math.exp(0.1) / (1 + math.exp(0.1)), 0.525, 1e-3)  # Q18
Ec = lambda c: mid(lambda x: 0.5 * (x - c)**2, 0, 2, 4000); assert close(d(Ec, 1, 1e-4), 0, 1e-6)  # Q19
assert np.allclose(nhess(lambda w: np.sum((X11 @ w - y11)**2), [0.1, 0.2]), [[6, 6], [6, 10]], atol=1e-4)  # Q20

# ================= Final test 3 =================
assert close(d(lambda x: x**1.5, 4), 3)                                               # Q2
assert close(d(lambda x: 1 / (x * x + 1), 1), -0.5)                                   # Q3
assert close(d(lambda x: 10**x, 0), math.log(10)) and close(math.log(10), 2.303, 1e-3)  # Q4
assert close(-math.log(0.5 * 0.25), math.log(8)) and close(math.log(8), 2.079, 1e-3)  # Q5
assert close(((2 + 1e-7)**3 - 8) / 1e-7, 12, 1e-5)                                    # Q6
assert close(mid(lambda x: x**3, -1, 1), 0)                                           # Q7
assert close((3 - 2) / 4, 0.25)                                                       # Q8
assert close(d2(lambda x: d(lambda t: math.exp(2 * t), x, 1e-4), 0), 8, 1e-3)         # Q9
assert np.allclose(ngrad(lambda v: v[0] * math.exp(v[1]), [1, 0]), [1, 1], atol=1e-6)  # Q10
assert np.allclose(njac(lambda v: 1 / (1 + np.exp(-v)), [0, 0]), np.diag([0.25, 0.25]), atol=1e-7)  # Q11
assert close(4 / 1, 4)                                                                # Q12
assert np.allclose(ngrad(lambda v: v @ v, [1, -2]), [2, -4], atol=1e-6)               # Q13
assert close(d(lambda a: (a + 2) * -3, 1), -3)                                        # Q14
assert close(d(lambda w: (w * 3 - 4)**2, 2), 12, 1e-5)                                # Q16
assert close(2 / 4, 0.5)                                                              # Q17
assert np.allclose(np.array([[1, 2], [3, 4]]).T @ [1, -1], [-2, -2])                   # Q18
assert np.allclose(ngrad(lambda x: np.dot([1, -1], np.array([[1, 2], [3, 4]]) @ x), [0.3, 0.4]), [-2, -2], atol=1e-6)
bce = lambda z, y: -(y * math.log(sig(z)) + (1 - y) * math.log(1 - sig(z))); assert close(d(lambda z: bce(z, 1), 0), -0.5)  # Q19
assert close(lim(lambda x: (math.exp(x) - 1 - x) / x**2, 0, 1e-4), 0.5, 1e-4)         # Q20

print('calculus checks: ok')
