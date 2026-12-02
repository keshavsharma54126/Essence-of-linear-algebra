"""Recompute every numeric answer in the chapters (worked examples and practice questions) and the final tests.
Must exit 0. Uses numpy and the standard library only."""
import math
from fractions import Fraction as Fr
from itertools import product
import numpy as np

def close(a, b, tol=1e-3):
    return abs(a - b) <= tol
Phi = lambda z: 0.5 * (1 + math.erf(z / math.sqrt(2)))
gpdf = lambda x, m, s: math.exp(-0.5 * ((x - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))
log2 = math.log2
H = lambda p: -sum(x * log2(x) for x in p if x > 0)
KL2 = lambda p, q: sum(a * log2(a / b) for a, b in zip(p, q) if a > 0)
KLe = lambda p, q: sum(a * math.log(a / b) for a, b in zip(p, q) if a > 0)
CE2 = lambda p, q: -sum(a * log2(b) for a, b in zip(p, q) if a > 0)
binom = lambda k, n, p: math.comb(n, k) * p**k * (1 - p)**(n - k)
def softmax(z, T=1.0):
    z = np.asarray(z, float) / T; e = np.exp(z - z.max()); return e / e.sum()
dice = list(product(range(1, 7), repeat=2))
P2 = lambda ev: Fr(sum(1 for a, b in dice if ev(a, b)), 36)

# ---------------- chapter 1 ----------------
assert P2(lambda a, b: a + b == 7) == Fr(1, 6)                                    # worked example
assert P2(lambda a, b: a == 6 or b == 6) == Fr(11, 36) == 1 - Fr(25, 36)          # worked example
assert P2(lambda a, b: a + b == 7 or a == b) == Fr(1, 3)                          # worked example
assert P2(lambda a, b: a + b == 8 or a == b) == Fr(10, 36)                        # worked example
assert Fr(3, 6) == Fr(1, 2)                                                       # Q1
assert close(1 - 0.3, 0.7)                                                        # Q2
assert P2(lambda a, b: a + b == 8) == Fr(5, 36)                                   # Q3
assert close(0.5 + 0.4 - 0.2, 0.7) and close(0.5 * 0.4, 0.2)                      # Q4
assert Fr(sum(1 for s in product([0, 1], repeat=3) if sum(s) == 2), 8) == Fr(3, 8)  # Q5
assert close(0.3 * 0.2, 0.06)                                                     # Q6
assert close(1 - (5 / 6) ** 4, 0.518) and close((5 / 6) ** 4, 0.482) and close(4 / 6, 0.667)  # Q7

# ---------------- chapter 2 ----------------
post = lambda pr, se, sp: pr * se / (pr * se + (1 - pr) * (1 - sp))
assert close(post(0.01, 0.9, 0.95), 90 / 585) and close(90 / 585, 0.1538, 1e-4)  # text: 10 000 people
assert close(0.9 / 0.05, 18) and close(18 / 117, 90 / 585, 1e-9)                 # odds form
assert close(324 / 423, 0.766)                                                    # two tests
assert close(0.2 * 0.4 + 0.01 * 0.6, 0.086, 1e-9) and close(0.08 / 0.086, 0.930)  # worked example
assert close(0.12 / 0.4, 0.3, 1e-9)                                               # Q1
assert close(0.6 * 0.02 + 0.4 * 0.05, 0.032, 1e-9)                                # Q3
assert close(0.4 * 0.05 / 0.032, 0.625, 1e-9) and close(0.6 * 0.02 / 0.032, 0.375, 1e-9)  # Q4
pH = Fr(2, 3) * Fr(1, 2) + Fr(1, 3); assert Fr(1, 3) / pH == Fr(1, 2)              # Q5
assert close(post(0.02, 0.99, 0.99), 198 / 296) and close(198 / 296, 0.669)       # Q6
o = 18 * 18 / 99; assert close(o / (1 + o), 0.766)                                # Q7

# ---------------- chapter 3 ----------------
assert close(0.95**10, 0.599) and close(binom(9, 10, 0.95), 0.315) and close(0.95**10 + binom(9, 10, 0.95), 0.914)  # worked ex.
assert close(10 * 0.95 * 0.05, 0.475, 1e-9) and close(math.sqrt(0.475), 0.69, 0.005)
assert close(binom(50, 100, 0.5), 0.08, 0.002)                                    # misconception
assert close(math.sqrt(0.9 * 0.1 / 1000), 0.0095, 0.0005)                         # ML box: ±1%
assert close(1 - 0.1 - 0.2 - 0.3, 0.4, 1e-9)                                      # Q2
assert close(binom(2, 4, 0.5), 0.375, 1e-12)                                      # Q3
assert close(20 * 0.25, 5) and close(20 * 0.25 * 0.75, 3.75, 1e-12)               # Q4
assert close(0.9**10, 0.349)                                                      # Q5
assert max((p * (1 - p), p) for p in np.linspace(0, 1, 101)) == (0.25, 0.5)       # Q6
assert close(binom(4, 5, 0.8) + binom(5, 5, 0.8), 0.73728, 1e-9)                  # Q7

# ---------------- chapter 4 ----------------
die = np.arange(1, 7)
assert close(die.mean(), 3.5) and close((die**2).mean(), 91 / 6) and close((die**2).mean() - 3.5**2, 35 / 12, 1e-9)  # worked ex.
assert close(math.sqrt(35 / 12), 1.71, 0.005) and close(2 * 35 / 12, 5.83, 0.005) and close(2 * 35 / 12 / 4, 1.46, 0.005)
assert close(0.5 * 0 + 0.5 * 10, 5)                                               # Q1
assert 3 * 4 + 2 == 14                                                            # Q2
assert 2**2 * 3 == 12                                                             # Q3
v, p = np.array([1, 2, 3]), np.array([0.2, 0.5, 0.3]); m = v @ p
assert close(m, 2.1, 1e-9) and close((v**2) @ p, 4.9, 1e-9) and close((v**2) @ p - m * m, 0.49, 1e-9)  # Q4
assert 4 + 9 + 2 * (-3) == 7                                                      # Q5
x = np.array([-1, 0, 1]); assert close(np.mean(x * x**2) - np.mean(x) * np.mean(x**2), 0)  # Q6
assert close(math.sqrt(100 * 4 / 100**2), 0.2, 1e-12)                             # Q7

# ---------------- chapter 5 ----------------
assert close(math.exp(-4.5), 0.011, 0.001)                                        # "about 1% of its peak"
assert close(Phi(1) - Phi(-1), 0.683) and close(Phi(2) - Phi(-2), 0.954) and close(Phi(3) - Phi(-3), 0.997)  # 68-95-99.7
assert close(1 - Phi(2), 0.023, 0.0005) and close(Phi(-1.5), 0.067, 0.0005)       # worked example
assert close(gpdf(170, 170, 10), 0.040, 0.0005)
assert close(1 / 4, 0.25)                                                         # Q1
assert close(1 / 0.5, 2)                                                          # Q4
assert close(1 - Phi((130 - 100) / 15), 0.023, 0.0005)                            # Q5
xs = np.linspace(0, 6, 600001); assert close(36 / 12, 3) and close(np.mean(xs**2) - np.mean(xs)**2, 3, 1e-3)  # Q6
assert close(gpdf(0, 0, 0.1), 3.99, 0.005) and close(gpdf(0, 0, 1), 0.399, 0.0005)  # Q7

# ---------------- chapter 6 ----------------
d1 = np.ones(6) / 6; d2 = np.convolve(d1, d1)                                     # sums 2..12 at index 0..10
assert close(d2[4 - 2], 3 / 36, 1e-12)                                            # worked example
assert close(math.sqrt(35 / 12) / 10, 0.171, 0.0005) and close(3.5 + 2 * math.sqrt(35 / 12) / 10, 3.84, 0.005)
assert 2 + 3 == 5                                                                 # Q1
assert close(math.sqrt(1 + 4), 2.24, 0.005)                                       # Q2
assert Fr(1, 2) * Fr(1, 3) * 2 == Fr(1, 3)                                        # Q3
assert (1 + 2, 4 + 9) == (3, 13)                                                  # Q4
assert close(math.sqrt(100 * 0.25), 5)                                            # Q5
assert close(10 / math.sqrt(25), 2)                                               # Q6
assert close(math.sqrt(0.25 / (4 * 100)) * 2, math.sqrt(0.25 / 100))              # Q7: 4x data halves the error
assert close(math.sqrt(3**2 + 4**2), 5)                                           # misconception

# ---------------- chapter 7 ----------------
S = np.array([[3., 1], [1, 3]]); w, V = np.linalg.eigh(S)
assert np.allclose(w, [2, 4]) and close(1 / 3, S[0, 1] / math.sqrt(S[0, 0] * S[1, 1]))  # worked example
assert np.allclose(np.abs(V[:, 1]), [1 / math.sqrt(2)] * 2) and close(math.sqrt(2), 1.41, 0.005)
assert close(math.sqrt(4), 2)                                                     # Q1
assert np.allclose(np.linalg.eigvalsh([[2, 1], [1, 2]]), [1, 3])                  # Q3
assert close(2 / (2 * 3), 1 / 3)                                                  # Q4
A = np.array([[2, 0], [1, 1]]); assert np.allclose(A @ A.T, [[4, 2], [2, 2]]) and np.allclose(A.T @ A, [[5, 1], [1, 1]])  # Q5
assert np.linalg.eigvalsh([[1, 2], [2, 1]]).min() < 0 and np.allclose(np.linalg.eigvalsh([[1, 2], [2, 1]]), [-1, 3])  # Q6
for M in ([[2, 1], [1, 2]], [[1, 0], [0, 0]], [[5, -2], [-2, 1]]): assert np.linalg.eigvalsh(M).min() >= -1e-12
xq = np.array([2., 1]); assert close(xq @ np.linalg.solve([[4, 0], [0, 1]], xq), 2) and close(math.sqrt(5), 2.24, 0.005)  # Q7

# ---------------- chapter 8 ----------------
L = lambda t, h, n: t**h * (1 - t)**(n - h)
th = np.linspace(0, 1, 100001); assert close(th[np.argmax(L(th, 7, 10))], 0.7, 1e-4)  # peak at 0.7
assert close(math.factorial(7) * math.factorial(3) / math.factorial(11), 1 / 1320, 1e-12)  # area 1/1320
assert 0.5**1000 < 1e-300                                                         # underflow remark
assert close(L(0.7, 7, 10), 0.00222, 0.00001) and close(0.5**10, 0.000977, 1e-6)  # worked example
assert close(L(0.7, 7, 10) / 0.5**10, 2.28, 0.005)                                # worked example, Q5
assert close(-7 * math.log(0.7) - 3 * math.log(0.3), 6.109, 0.001)
assert close(12 / 20, 0.6)                                                        # Q1
dd = np.array([2., 4, 9]); assert close(dd.mean(), 5) and close(dd.var(), 26 / 3, 1e-12) and close(np.median(dd), 4)  # Q3, Q4
assert close(dd.var(ddof=1), 13) and close(math.sqrt(26 / 3), 2.94, 0.005)
lam = np.linspace(0.01, 3, 299001); assert close(lam[np.argmax(3 * np.log(lam) - 6 * lam)], 0.5, 1e-4)  # Q7

# ---------------- chapter 9 ----------------
MAP = lambda h, t, a, b: (h + a - 1) / (h + t + a + b - 2)
assert close(11 / 12, 0.917) and close(49 / 52, 0.942)                            # rule of succession
assert close(MAP(3, 0, 2, 2), 0.8, 1e-12) and close((3 + 2) / (3 + 4), 0.714)     # worked example
assert close(MAP(300, 0, 2, 2), 0.997, 0.0005)
assert close(MAP(9, 1, 4, 4), 0.75, 1e-12)                                        # figure default (caption)
assert close(MAP(8, 2, 3, 3), 10 / 14, 1e-12) and close((8 + 3) / (10 + 6), 11 / 16, 1e-12)  # Q3
assert close(MAP(7, 3, 1, 1), 0.7, 1e-12)                                         # Q2 (flat prior = MLE)
ws = np.linspace(-2, 4, 600001)
assert close(ws[np.argmin((ws - 3)**2 + 2 * ws**2)], 1, 1e-4)                     # Q6
assert close(ws[np.argmin((ws - 0.4)**2 + 1 * np.abs(ws))], 0, 1e-4)               # Q7
assert close(ws[np.argmin((ws - 1.5)**2 + np.abs(ws))], 1.0, 1e-4)                 # soft threshold in the figure default

# ---------------- chapter 10 ----------------
assert close(H([0.5, 0.25, 0.125, 0.125]), 1.75, 1e-12)                            # worked example
assert close(0.5 * 1 + 0.25 * 2 + 0.125 * 3 * 2, 1.75, 1e-12)
assert close(1 / math.log(2), 1.443, 0.0005)                                       # 1 nat in bits
assert close(-log2(1 / 8), 3)                                                     # Q1
assert close(H([0.5, 0.5]), 1)                                                    # Q2
assert close(H([1 / 32] * 32), 5)                                                 # Q3
assert close(H([0.5, 0.25, 0.25]), 1.5) and close(log2(3), 1.585)                 # Q4
assert close(H([0.9, 0.1]), 0.469) and close(-log2(0.9), 0.152)                   # Q5
assert close(H([0.8, 0.2]), 0.72, 0.005) and close(-log2(0.8), 0.32, 0.005) and close(-log2(0.2), 2.32, 0.005)  # Q6
assert close(1 - H([0.9, 0.1]), 0.531)                                            # Q7

# ---------------- chapter 11 ----------------
assert close(CE2([0.5, 0.5], [0.9, 0.1]), 1.737) and close(KL2([0.5, 0.5], [0.9, 0.1]), 0.737)  # worked example
assert close(KL2([0.9, 0.1], [0.5, 0.5]), 0.531) and close(0.9 * log2(1.8), 0.763) and close(0.1 * log2(0.2), -0.232)
assert close(KL2([0.3, 0.7], [0.3, 0.7]), 0)                                      # Q1
assert close(CE2([1, 0], [0.25, 0.75]), 2) and close(-log2(0.75), 0.415)          # Q3
assert close(KL2([0.5, 0.5], [0.25, 0.75]), 0.208) and close(CE2([0.5, 0.5], [0.25, 0.75]), 1.208)  # Q4
assert close(KL2([0.25, 0.75], [0.5, 0.5]), 0.189) and close(H([0.25, 0.75]), 0.811)  # Q5
assert close(H([0.7, 0.2, 0.1]), 1.157)                                           # Q7

# ---------------- chapter 12 ----------------
q = softmax([2, 1, 0])
assert np.allclose(q, [0.665, 0.245, 0.090], atol=5e-4) and close(np.exp([2, 1, 0]).sum(), 11.107)  # worked example
assert close(-math.log(q[0]), 0.408) and close(-math.log(q[2]), 2.408)
assert np.allclose(q - [1, 0, 0], [-0.335, 0.245, 0.090], atol=5e-4)
assert close(softmax([2, 1, 0], 0.5)[0], 0.867) and close(softmax([2, 1, 0], 2)[0], 0.506)  # worked example, Q6
assert np.allclose(softmax([0, 0, 0, 0]), 0.25)                                   # Q2
assert close(-math.log(0.25), 1.386)                                              # Q3
assert np.allclose(np.array([0.7, 0.2, 0.1]) - [0, 1, 0], [0.7, -0.8, 0.1])       # Q5
assert close(math.exp(2), 7.39, 0.005)                                            # Q7

# ---------------- final test 1 ----------------
assert Fr(13 + 4 - 1, 52) == Fr(4, 13)                                            # Q1
assert 1 - Fr(1, 8) == Fr(7, 8)                                                   # Q2
assert close(0.27 / 0.55, 0.491) and close(0.9 * 0.3 + 0.4 * 0.7, 0.55, 1e-12)    # Q3
assert close(binom(3, 6, 0.5), 0.3125, 1e-12) and close(1 / 64, 0.0156, 1e-4)     # Q5
assert close(100 * 0.1 * 0.9, 9, 1e-12)                                           # Q6
assert close(np.mean(np.arange(1, 5)**2), 7.5) and close(np.mean(np.arange(1, 5))**2, 6.25)  # Q7
assert close(2 * 3 * 1.5, 9)                                                      # Q8
assert close(Phi(2) - Phi(-2), 0.954)                                             # Q10
assert close(6 / 8, 0.75)                                                         # Q13
assert close(log2(6), 2.585)                                                      # Q14
assert close(-math.log(0.8), 0.223) and close(-math.log(0.2), 1.609)              # Q15
assert close(1000 * 0.05 * 0.8 + 1000 * 0.95 * 0.02, 59, 1e-9) and close(40 / 59, 0.678)  # Q16
assert close(math.sqrt(400 * 0.25), 10) and close(1 - Phi((220 - 200) / 10), 0.023, 0.0005)  # Q17
assert close(0.5 * 2 * 1, 1)                                                      # Q18
assert close(np.mean([1, 2, 6]), 3) and close(np.median([1, 2, 6]), 2)            # Q19
assert close(CE2([0.25] * 4, [0.5, 0.25, 0.125, 0.125]), 2.25) and close(KL2([0.25] * 4, [0.5, 0.25, 0.125, 0.125]), 0.25)  # Q20

# ---------------- final test 2 ----------------
assert P2(lambda a, b: a % 2 == 0 and b % 2 == 0) == Fr(1, 4)                     # Q1
assert close(0.6 + 0.5 - 0.6 * 0.5, 0.8, 1e-12)                                   # Q2
assert close(post(0.01, 0.99, 0.99), 0.5, 1e-9)                                   # Q3
assert close(8 * 0.25, 2)                                                         # Q4
assert 2 + 3 == 5                                                                 # Q6
xx = np.random.default_rng(0).normal(size=100); assert close(np.corrcoef(xx, -3 * xx + 1)[0, 1], -1, 1e-9)  # Q7
assert close((13 - 10) / math.sqrt(4), 1.5)                                       # Q8
assert close((2 + 10) / 2, 6) and close((10 - 2)**2 / 12, 5.333)                  # Q9
assert close(8 / math.sqrt(16), 2)                                                # Q10
assert Fr(1, 6)**3 == Fr(1, 216)                                                  # Q11
assert np.allclose(np.linalg.eigvalsh([[5, 4], [4, 5]]), [1, 9])                  # Q12
assert close((0 + 1) / (8 + 2), 0.1)                                              # Q13
assert close(H([0.5, 0.5, 0, 0]), 1)                                              # Q14
assert close(KL2([1, 0], [0.5, 0.5]), 1)                                          # Q15
assert close(1 - 0.9**3, 0.271, 1e-9)                                             # Q16
v3 = np.array([4., 6, 8]); assert close(v3.var(), 8 / 3, 1e-12) and close((10 - 6) / math.sqrt(8 / 3), 2.45, 0.005) and close((10 - 6) / math.sqrt(v3.var(ddof=1)), 2)  # Q17
u = np.array([1, 1]); assert close(u @ np.array([[2, 1], [1, 3]]) @ u, 7)         # Q19
assert close(math.log(50000), 10.82, 0.005) and close(log2(50000), 15.61, 0.005)  # Q20

# ---------------- final test 3 ----------------
assert close(0.8**3, 0.512, 1e-12)                                                # Q1
assert close(0.5 * 0.2 / 0.25, 0.4, 1e-12)                                        # Q2
assert close(6 / (6 + 4), 0.6)                                                    # Q3
assert close(binom(2, 5, 0.4), 0.3456, 1e-12)                                     # Q4
assert close(10 * 3.5, 35)                                                        # Q5
assert close(np.var([-1, 1]), 1)                                                  # Q6
assert close(Phi(-1), 0.159)                                                      # Q7
assert close(2 * 0.3 * 0.7, 0.42, 1e-12) and close(0.3 * 0.3, 0.09, 1e-12)        # Q8
assert close(np.mean([3, 5, 7, 9]), 6)                                            # Q10
assert close(MAP(0, 2, 2, 2), 0.25, 1e-12) and close((0 + 2) / (2 + 4), 1 / 3)   # Q11
assert close(-log2(0.01), 6.64, 0.005)                                            # Q13
assert close(-math.log(math.exp(-1)), 1, 1e-12) and close(math.exp(-1), 0.368)   # Q14
assert np.allclose(softmax(np.log([1, 2, 3, 4])), [0.1, 0.2, 0.3, 0.4])          # Q15
assert close(10 * 0.3 * 0.7, 2.1, 1e-12)                                          # Q16
assert close(0.64 / (0.64 + 0.25), 0.719)                                         # Q17
assert close(np.var(np.random.default_rng(0).normal(size=(400000, 4)).mean(axis=1)), 0.25, 0.005)  # Q18
assert np.allclose(np.linalg.eigvalsh([[1, 0.9], [0.9, 1]]), [0.1, 1.9]) and close(math.sqrt(0.1), 0.316)  # Q19
pt = softmax([2, 0]); assert close(KLe(pt, [0.5, 0.5]), 0.328) and close(KLe(pt, [0.5, 0.5]), 0.3278133, 1e-7)  # Q20, t3b test

print('probability checks: ok')
