"""Recompute every numeric answer in the chapters and tests of Module 6. Must exit 0."""
import math
import numpy as np
from math import comb, erf, exp, log, sqrt, pi, cos, sin

def close(a, b, tol=1e-3):
    return np.allclose(np.asarray(a, dtype=float), np.asarray(b, dtype=float), atol=tol)

relu = lambda z: np.maximum(0, z)
sig = lambda z: 1 / (1 + np.exp(-z))
def softmax(z):
    z = np.asarray(z, dtype=float); e = np.exp(z - z.max()); return e / e.sum()
gelu = lambda x: x * 0.5 * (1 + erf(x / sqrt(2)))
nparams = lambda sizes: sum(a * b + b for a, b in zip(sizes[:-1], sizes[1:]))

# ---------------- Chapter 1 ----------------
W1 = np.array([[1, -1], [2, 0]]); b1 = np.array([0, -1]); x = np.array([1, 2])
z = W1 @ x + b1; assert list(z) == [-1, 1]                          # worked example
h = relu(z); assert list(h) == [0, 1]
assert np.array([1, 1]) @ h + 0.5 == 1.5
assert nparams([2, 2, 1]) == 9
assert nparams([3, 5]) == 20                                         # Q2
assert relu(np.dot([2, -1, 0.5], [1, 3, 2]) + 1) == 1                # Q3
assert nparams([784, 16, 16, 10]) == 13002                           # Q4
assert 784*16 + 16*16 + 16*10 == 12960
assert 1 + 3 + comb(3, 2) == 7                                       # Q7

# ---------------- Chapter 2 ----------------
h1 = lambda x1, x2: relu(x1 + x2); h2 = lambda x1, x2: relu(x1 + x2 - 1); xor = lambda a, b: h1(a, b) - 2 * h2(a, b)
assert [xor(0, 0), xor(1, 0), xor(0, 1), xor(1, 1)] == [0, 1, 1, 0]   # XOR construction
assert xor(2, 0) == 0                                                 # Q5
assert sig(0) == 0.5 and sig(0) * (1 - sig(0)) == 0.25               # worked example, Q2, Q3
zs = np.linspace(-10, 10, 20001); assert abs((sig(zs) * (1 - sig(zs))).max() - 0.25) < 1e-9
assert close(sig(2), 0.881) and close(sig(2) * (1 - sig(2)), 0.105)
assert close(1 - np.tanh(2)**2, 0.071) and close(np.tanh(2), 0.964)
assert close(0.25**10, 9.5e-7, 1e-8)                                  # Q4
assert close(gelu(1), 0.841) and close(gelu(-1), -0.159)              # worked, Q6
g = np.array([gelu(v) for v in np.linspace(-3, 0, 30001)]); assert close(g.min(), -0.17, 0.005) and close(np.linspace(-3, 0, 30001)[g.argmin()], -0.75, 0.01)
assert 1 * 1 + (-2) * (-1) - 4 == -1                                  # Q7 (max pre-activation)
assert relu(1 + -1) != relu(1) + relu(-1)

# ---------------- Chapter 3 ----------------
p = softmax([2, 1, 0]); assert close(p, [0.665, 0.245, 0.090]) and close(np.exp([2, 1, 0]).sum(), 11.107)   # worked example
assert close(-log(p[0]), 0.408) and close(p - [1, 0, 0], [-0.335, 0.245, 0.090]) and close(-log(p[2]), 2.408)
assert close(softmax([0, 0, 0, 0]), [0.25] * 4)                       # Q1
assert close(softmax([1, 1 + log(3)]), [0.25, 0.75])                  # Q3
assert close(log(27), 3.30, 0.005) and close(math.log2(27), 4.75, 0.005)   # Q4
assert close(np.array([0.7, 0.2, 0.1]) - [0, 0, 1], [0.7, 0.2, -0.9])  # Q5
assert softmax(np.array([3, 1, 0]) / 0.01)[0] > 0.999                 # Q6
for a, b in [(1.0, 2.0), (-3.0, 0.5)]: assert close(softmax([a, b])[0], sig(a - b), 1e-12)   # Q7
assert close(log(4), 1.386)                                           # figure readout

# ---------------- Chapter 4 ----------------
W1 = np.array([[1, -1], [0.5, 1]]); b1 = np.array([2, 0]); x = np.array([1, 2]); v = np.array([2, -1]); c = 0.5; t = 1
z = W1 @ x + b1; h = relu(z); y = v @ h + c; L = 0.5 * (y - t)**2
assert close(z, [1, 2.5]) and y == 0 and L == 0.5                     # worked example forward
dy = y - t; dv = dy * h; dh = dy * v; dz = dh * (z > 0); dW1 = np.outer(dz, x); dx = W1.T @ dz
assert dy == -1 and close(dv, [-1, -2.5]) and close(dh, [-2, 1]) and close(dz, [-2, 1])
assert close(dW1, [[-2, -4], [1, 2]]) and close(dx, [-1.5, 3])
assert close(v - 0.1 * dv, [2.1, -0.75]) and close(c - 0.1 * dy, 0.6)
# check the hand gradient numerically
def L_of(W1_, v_, c_):
    return 0.5 * (v_ @ relu(W1_ @ x + b1) + c_ - t)**2
num = np.zeros((2, 2))
for i in range(2):
    for j in range(2):
        E = np.zeros((2, 2)); E[i, j] = 1e-6; num[i, j] = (L_of(W1 + E, v, c) - L_of(W1 - E, v, c)) / 2e-6
assert close(num, dW1, 1e-5)
assert 2 * 3 == 6                                                     # Q2
assert close(np.array([3, 3, 3]) * (np.array([-1, 2, 0.5]) > 0), [0, 3, 3])   # Q3
assert (0.5 - 1) * 0.25 * 2 == -0.25                                  # Q5
w = 3; assert 1 * 2 + 2 * (2 * w) == 14                               # Q6

# ---------------- Chapter 5 ----------------
assert close(sqrt(2 / 256), 0.0884) and close(256 * 0.01 * 0.5, 1.28) and close(1.28**20, 139, 0.5) and close(sqrt(1.28**20), 11.8, 0.05)   # worked
assert close(256 * 0.05**2 * 0.5, 0.32) and close(0.32**20, 1.3e-10, 0.05e-10)
assert close(100 * 0.01 * 1, 1)                                       # Q1
assert close(sqrt(2 / 50), 0.2) and close(sqrt(1 / 50), 0.14, 0.005)  # Q2
assert close(2 / (100 + 300), 0.005)                                  # Q3
assert close(1.1**50, 117.4, 0.1)                                     # Q4
rng = np.random.default_rng(0); zz = rng.standard_normal(1_000_000); assert close(np.mean(relu(zz)**2), 0.5, 0.005)   # Q5
assert close(400 * 0.05**2 * 0.5, 0.5) and close(0.5**10, 0.001, 0.0001) and close(sqrt(0.5**10), 0.031, 0.001) and close(sqrt(2 / 400), 0.071, 0.001)   # Q7
# figure: Xavier with n_in = n_out = 100 gives std 0.1, He 0.141
assert close(sqrt(2 / 200), 0.1) and close(sqrt(2 / 100), 0.141)

# ---------------- Chapter 6 ----------------
def ln(x, g=1, b=0):
    x = np.asarray(x, dtype=float); return g * (x - x.mean()) / x.std() + b
xr = np.array([2, 4, 6, 8]); assert xr.mean() == 5 and xr.var() == 5 and close(xr.std(), 2.236)   # worked
assert close(ln(xr), [-1.342, -0.447, 0.447, 1.342]) and close(ln(xr, 2, 1), [-1.683, 0.106, 1.894, 3.683])
assert close(ln([12, 14, 16, 18]), ln(xr), 1e-12) and close(ln([20, 40, 60, 80]), ln(xr), 1e-12)
assert close(ln([1, 3]), [-1, 1])                                     # Q1
assert close(ln([10, 20, 30]), [-1.22, 0, 1.22], 0.005) and close(np.std([10, 20, 30]), 8.165)   # Q3
assert 2 * 0.5 + 1 == 2                                               # Q4
rms = sqrt((9 + 16) / 2); assert close(rms, 3.536) and close(np.array([3, 4]) / rms, [0.849, 1.131])   # Q5
xq = np.array([1.0, 5.0, 2.0, -3.0]); assert close(ln(3 * xq + 5), ln(xq), 1e-12)   # Q7
assert 2 * 768 == 1536

# ---------------- Chapter 7 ----------------
w = np.array([-0.5, 0.2, -0.3])
assert close(np.prod(w), 0.03, 1e-12) and close(np.prod(1 + w), 0.42, 1e-12)   # worked
pairs = w[0]*w[1] + w[0]*w[2] + w[1]*w[2]; assert close(pairs, -0.01, 1e-12) and close(1 + w.sum() + pairs + np.prod(w), 0.42, 1e-12)
assert close(1 - 0.2, 0.8)                                            # Q1
assert close(0.5**20, 9.5e-7, 1e-8)                                   # Q3
assert close(1.05**20, 2.65, 0.005) and 0.05**20 < 1e-25              # Q4
assert 2**10 == 1024                                                  # Q7

# ---------------- Chapter 8 ----------------
def conv1d(x, k):
    x = np.asarray(x, dtype=float); m = len(k); return np.array([x[i:i+m] @ np.asarray(k, dtype=float) for i in range(len(x) - m + 1)])
outlen = lambda n, m, p, s: (n + 2 * p - m) // s + 1
assert close(conv1d([1, 2, 3, 4, 5], [1, 0, -1]), [-2, -2, -2]) and close(conv1d([1, 2, 3, 4, 5], [1/3] * 3), [2, 3, 4])   # worked
assert outlen(10, 3, 0, 1) == 8                                       # Q1
assert close(conv1d([0, 0, 1, 1, 1], [-1, 1]), [0, 1, 0, 0])          # Q2
assert 32 * 16 * 3 * 3 + 32 == 4640 and 32 * 16 * 9 == 4608           # Q3
assert outlen(32, 5, 2, 2) == 16                                      # Q4
assert (5 - 3 + 1) * 3 == 9                                           # Q5
assert 1 + 4 * (3 - 1) == 9                                           # Q7
assert 2 * 9 == 18 and 25 == 5 * 5
assert 998 * 1000 == 998000                                           # dense layer comparison (about a million)

# ---------------- Chapter 9 ----------------
cosim = lambda a, b: np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
assert close(cosim([1, 2], [2, 1]), 0.8) and close(cosim([3, 6], [1, 2]), 1)          # worked
t = np.array([3, 0]) - [1, 0] + [1, 1]; assert list(t) == [3, 1]
assert close(cosim(t, [3, 1.1]), 0.9996, 5e-5) and close(cosim(t, [2.8, -0.3]), 0.910)  # worked, Q5
assert close(np.dot(t, [3, 1.1]), 10.1) and close(np.dot([3, 1.1], [3, 1.1]), 10.21) and close(np.dot(t, [2.8, -0.3]), 8.1) and close(np.dot([2.8, -0.3], [2.8, -0.3]), 7.93)
assert cosim([1, 0], [0, 1]) == 0                                     # Q2
assert close(cosim([3, 4], [4, 3]), 0.96)                             # Q3
assert 50000 * 512 == 25_600_000                                      # Q4
rng = np.random.default_rng(1); d = 10000
cs = [cosim(rng.standard_normal(d), rng.standard_normal(d)) for _ in range(200)]
assert close(np.std(cs), 0.01, 0.002)                                 # Q7

# ---------------- Chapter 10 ----------------
q = np.array([1, 1.0]); Kk = np.array([[1, 0], [0, 2], [-1, 0.0]]); Vv = np.array([[1, 0], [0, 1], [1, 1.0]])
sc = Kk @ q; assert list(sc) == [1, 2, -1]                            # worked example
w = softmax(sc / sqrt(2)); assert close(sc / sqrt(2), [0.707, 1.414, -0.707]) and close(np.exp(sc / sqrt(2)), [2.028, 4.113, 0.493]) and close(np.exp(sc / sqrt(2)).sum(), 6.634)
assert close(w, [0.306, 0.620, 0.074]) and close(w @ Vv, [0.380, 0.694])
assert close(softmax(sc), [0.259, 0.705, 0.035], 0.001)
assert sqrt(64) == 8                                                  # Q3
rng = np.random.default_rng(0); dots = (rng.standard_normal((200000, 16)) * rng.standard_normal((200000, 16))).sum(1)
assert close(dots.std(), 4, 0.05)                                     # Q4
assert close(softmax([2, 2, -1e9]), [0.5, 0.5, 0])                    # Q5
ww = softmax([0, log(3)]); assert close(ww, [0.25, 0.75]) and close(ww @ np.array([[4, 0], [0, 4]]), [1, 3])   # Q6

# ---------------- Chapter 11 ----------------
assert 512 // 8 == 64                                                 # Q1
assert 4 * 512**2 == 1_048_576                                        # Q3
assert np.zeros((2, 10, 64)).reshape(2, 10, 4, 16).transpose(0, 2, 1, 3).shape == (2, 4, 10, 16)   # Q4, worked
assert 8 * 1024**2 == 8_388_608                                       # Q5
assert 32 * 4096**2 == 536_870_912                                    # Q7
assert 4 * 64**2 == 16384 and 8 * 64**2 == 32768                      # worked example
blocks = 12 * 12 * 768**2; emb = 50257 * 768 + 1024 * 768
assert blocks == 84_934_656 and close(emb / 1e6, 39.4, 0.05) and close((blocks + emb) / 1e6, 124.3, 0.1)   # GPT-2 small
assert close(12 * 96 * 12288**2 / 1e9, 174, 0.1)                      # GPT-3
assert 4 * 12 * 12 == 576                                             # figure readout

# ---------------- Chapter 12 ----------------
R = lambda a: np.array([[cos(a), -sin(a)], [sin(a), cos(a)]])
dg = pi / 180
q = np.array([2, 1.0]); k = np.array([1, 1.0]); assert q @ k == 3   # worked example
assert close(R(90 * dg) @ k, [-1, 1]) and close(q @ R(90 * dg) @ k, -1)
q2, k5 = R(60 * dg) @ q, R(150 * dg) @ k
assert close(q2, [0.134, 2.232]) and close(k5, [-1.366, -0.366]) and close(q2 @ k5, -1) and close(q2[0] * k5[0], -0.183) and close(q2[1] * k5[1], -0.817)
for m in (0, 10): assert close((R(m * 30 * dg) @ q) @ (R((m + 3) * 30 * dg) @ k), -1)
assert close([sin(1), cos(1)], [0.841, 0.540])
assert 3 * 10 == 30                                                   # Q2
assert close((R(90 * dg) @ [1, 0]) @ (R(180 * dg) @ [0, 1]), -1)      # Q4
a_, b_ = 0.7, 2.1; assert close(R(a_).T @ R(b_), R(b_ - a_), 1e-12)   # Q5
assert close(10000 ** (-64 / 128), 0.01, 1e-12) and close(10000 ** (-126 / 128), 0.00012, 0.00001)   # Q6
assert relu(1.0 - 0.5) == 0.5 and relu(0.4 - 0.5) == 0                # Q7
P = np.array([[f(m * 10000 ** (-2 * i / 32)) for i in range(16) for f in (sin, cos)] for m in range(5)])
assert close(P[3] @ P[3], 16) and close(P[3] @ P[0], sum(cos(3 * 10000 ** (-2 * i / 32)) for i in range(16)), 1e-9)

# ================= Final test 1 =================
assert nparams([10, 20, 5]) == 325 and 10*20 + 20*5 == 300            # Q2
assert close(sig(log(3)), 0.75)                                       # Q3
assert 0.01 * -5 == -0.05                                             # Q4
assert close(softmax([log(1), log(2), log(5)]), [0.125, 0.25, 0.625]) # Q5
assert close(-log(0.5), 0.693) and close(math.log10(2), 0.301)        # Q6
assert close(sqrt(2 / 512), 0.0625, 1e-12) and close(sqrt(1 / 512), 0.0442)   # Q9
assert close(ln([0, 0, 6]), [-0.707, -0.707, 1.414]) and np.var([0, 0, 6]) == 8   # Q10
assert close(1.1 * 0.8 * 1.5, 1.32) and close(0.1 * -0.2 * 0.5, -0.01)        # Q11
assert close(conv1d([2, 0, 1, 3], [1, 2]), [2, 2, 7]) and close(conv1d([2, 0, 1, 3], [2, 1]), [4, 1, 5])   # Q12
assert close(cosim([1, 1], [-1, -1]), -1)                             # Q13
assert np.tril(np.ones((4, 4))).sum() == 10                           # Q14
assert close([sin(2 * pi / 2), cos(2 * pi / 2)], [0, -1])             # Q15
assert close(softmax([0, 0]) - [1, 0], [-0.5, 0.5])                   # Q16
Xx = np.array([[0, 0], [1, 1], [1, 0], [0, 1]]); yx = np.array([0, 0, 1, 1]); best = 0   # Q17: best linear classifier on XOR
for a in np.linspace(-1, 1, 41):
    for b in np.linspace(-1, 1, 41):
        for c in np.linspace(-1.5, 1.5, 31):
            best = max(best, np.mean(((Xx @ [a, b] + c) > 0) == yx))
assert best == 0.75
assert close(softmax([2 / sqrt(2), 0])[0], 0.80, 0.005) and close(softmax([2, 0])[0], 0.88, 0.005)   # Q19
assert 12 * 256**2 == 786432 and 12 * 256**2 + 2 * 2 * 256 == 787456                    # Q20

# ================= Final test 2 =================
assert close(0.9 * 0.1, 0.09)                                         # Q2
assert close(np.exp(log(50)), 50)                                     # Q4
assert close(softmax([1, 0])[0], 0.731) and close(softmax([2, 0])[0], 0.881)   # Q5
assert close(np.array([[1, 2], [3, -1], [0, 4]]).sum(0), [4, 5])      # Q6
assert 18 * 1 == 18                                                   # Q7: d/dw (3w)^2 = 18w
assert close(sqrt(1 / 100), 0.1)                                      # Q8
assert 2**5 == 32                                                     # Q10
assert 4 * 8 * 5 + 4 == 164                                           # Q11
assert outlen(100, 7, 3, 1) == 100                                    # Q12
assert sqrt(256) == 16                                                # Q14
assert close(10000 ** (-32 / 64), 0.01, 1e-12)                        # Q15
assert sqrt(100) == 10                                                # Q16
assert close(1 / sqrt(24), 0.204) and close(1 / sqrt(12), 0.289)      # Q17
xs = np.array([1, 2, 3, 4.0]); assert close([xs[0:3].sum(), xs[1:4].sum()], [6, 9])     # Q18
kk = np.array([0.3, -0.7]); hh = 1e-6; Lk = lambda k: conv1d(xs, k).sum()
assert close([(Lk(kk + hh * e) - Lk(kk - hh * e)) / (2 * hh) for e in np.eye(2)], [6, 9], 1e-6)
assert 4 * np.tril(np.ones((8, 8))).sum() == 144 and np.tril(np.ones((8, 8))).sum() == 36   # Q19
v_ = np.array([3, 4]) / sqrt(12.5); assert close(v_, [0.849, 1.131]) and close(R(pi / 2) @ v_, [-1.131, 0.849])   # Q20

# ================= Final test 3 =================
assert close(gelu(3), 2.996) and close(3 * 0.99865, 2.996)            # Q2
assert close(-log(0.1), 2.303)                                        # Q4
assert close(softmax([5, 5, 6]), [0.212, 0.212, 0.576])               # Q5
y_ = 2 * 3 + 1; assert y_ == 7 and (y_ - 4) * 3 == 9                  # Q6
assert close(200 * 0.02 * 0.5, 2)                                     # Q7
assert 2**10 == 1024                                                  # Q9
assert (10 - 3 + 1) * 3 == 24                                         # Q10
assert close(cosim([1, 0, 1], [0, 1, 1]), 0.5)                        # Q11
assert close(softmax([1, 1, 1, 1]), [0.25] * 4)                       # Q12
assert 768 // 12 == 64                                                # Q13
assert (4 - 7) * 20 == -60                                            # Q14
assert 512 // 2 == 256                                                # Q15
assert 512 * 2048 + 2048 + 2048 * 512 + 512 == 2_099_712 and 8 * 512**2 == 2_097_152   # Q16
lg = np.array([[1, 0], [0, 1], [1, 1]]) @ np.array([1, 2]); assert list(lg) == [1, 2, 3] and close(softmax(lg), [0.090, 0.245, 0.665])   # Q17
assert 0.25**3 == 0.015625                                            # Q18
sc_ = [cos((2 - 5) * 60 * dg), cos((4 - 5) * 60 * dg)]; assert close(sc_, [-1, 0.5]) and close(softmax(sc_), [0.182, 0.818])   # Q19
assert close(ln(10 * xq), ln(xq), 1e-12)                              # Q20

print('deep-learning checks: ok')
