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

print('deep-learning checks: ok')
