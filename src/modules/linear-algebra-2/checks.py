"""Recompute every numeric answer in the chapters and final tests of Module 5. Must exit 0."""
import numpy as np
np.seterr(all="ignore")  # silence spurious BLAS floating-point warnings on some platforms
from math import sqrt
close = lambda a, b, tol=1e-9: np.allclose(np.asarray(a, dtype=float), np.asarray(b, dtype=float), atol=tol)

# ================= Chapter 1 =================
q1, q2 = np.array([0.6, 0.8]), np.array([-0.8, 0.6])
assert close([q1 @ q1, q2 @ q2, q1 @ q2], [1, 1, 0])                     # worked example: orthonormal
x = np.array([2, 1.])
assert close([q1 @ x, q2 @ x], [2, -1])                                    # worked example coords
assert close(2 * q1 - q2, x) and close(4 + 1, x @ x)                       # rebuild + Pythagoras
assert close(np.linalg.det(np.array([[0.6, -0.8], [0.8, 0.6]])), 1)       # det Q = 1
assert np.array([2, -1]) @ np.array([1, 2]) == 0                           # Q1
k = -1; assert np.array([1, k, 2]) @ np.array([3, 1, -1]) == 0             # Q2
Q = np.array([[1, 1], [1, -1]]) / sqrt(2); c = Q.T @ np.array([4, 2.])
assert close(c, [3 * sqrt(2), sqrt(2)]) and close(c @ c, 20)               # Q3
R = np.linalg.qr(np.random.default_rng(1).normal(size=(3, 3)))[0]; v = np.array([3, 4, 0.])
assert close(np.linalg.norm(R @ v), 5)                                     # Q4
for M, ok in [([[0.6, -0.8], [0.8, 0.6]], True), ([[1, 1], [-1, 1]], False), ([[0.6, 0.8], [0.8, 0.6]], False), ([[1, 0], [1, 1]], False)]:
    M = np.array(M); assert close(M.T @ M, np.eye(2)) == ok              # Q5
Qt = np.linalg.qr(np.random.default_rng(2).normal(size=(5, 2)))[0]
assert close(Qt.T @ Qt, np.eye(2)) and np.linalg.matrix_rank(Qt @ Qt.T) == 2   # Q6


# ================= Chapter 2 =================
def lsq(A, b): A = np.array(A, float); return np.linalg.solve(A.T @ A, A.T @ np.array(b, float))
A = np.array([[1, 0], [1, 1], [1, 2.]]); b = np.array([6, 0, 0.])
assert close(A.T @ A, [[3, 3], [3, 5]]) and close(A.T @ b, [6, 0])        # worked example
xh = lsq(A, b); assert close(xh, [5, -3])
e = b - A @ xh; assert close(A @ xh, [5, 2, -1]) and close(e, [1, -2, 1]) and close(e @ e, 6) and close(A.T @ e, [0, 0])
a = np.array([1, 0.]); bb = np.array([4, 3.]); assert close((a @ bb) / (a @ a) * a, [4, 0])        # Q1
a = np.array([1, 2.]); bb = np.array([3, 1.]); p = (a @ bb) / (a @ a) * a; assert close(p, [1, 2]) and close((bb - p) @ a, 0)  # Q2
a = np.array([1, 1.]); Pm = np.outer(a, a) / (a @ a); assert close(Pm, [[.5, .5], [.5, .5]]) and close(Pm @ Pm, Pm)  # Q3
xh = lsq(A, [1, 3, 4]); assert close(xh, [7 / 6, 1.5]) and close(A.T @ A, [[3, 3], [3, 5]])          # Q6
assert close(np.array([1, 3, 4]) - A @ xh, [-1 / 6, 1 / 3, -1 / 6])
Qs = np.linalg.qr(np.random.default_rng(5).normal(size=(10, 3)))[0]; assert close(np.trace(Qs @ Qs.T), 3)  # Q8

# ================= Chapter 3 =================
def gs(A):
    A = np.array(A, float); m, n = A.shape; Q = np.zeros((m, n)); R = np.zeros((n, n))
    for j in range(n):
        v = A[:, j].copy()
        for i in range(j): R[i, j] = Q[:, i] @ v; v -= R[i, j] * Q[:, i]
        R[j, j] = np.linalg.norm(v); Q[:, j] = v / R[j, j]
    return Q, R
Q, R = gs([[1, 1], [1, 0], [0, 1]])                                         # worked example
assert close(R, [[sqrt(2), 1 / sqrt(2)], [0, sqrt(1.5)]]) and close(Q[:, 1], np.array([1, -1, 2]) / sqrt(6))
assert close(R, [[1.414, 0.707], [0, 1.225]], 1e-3)
assert close(np.array([.5, -.5, 1]) @ np.array([1, 1, 0]), 0)
Q, R = gs([[3, 1], [4, 0]])
assert close(Q[:, 0], [0.6, 0.8])                                           # Q1
assert close(Q[:, 1], [0.8, -0.6]) and close(np.array([1, 0]) - 0.6 * Q[:, 0], [0.64, -0.48])   # Q2
assert close(R, [[5, 0.6], [0, 0.8]]) and close(abs(np.linalg.det([[3, 1], [4, 0]])), 4) and close(np.prod(np.diag(R)), 4)  # Q7

# ================= Chapter 4 =================
S = np.array([[2, 1], [1, 2.]]); l, Qe = np.linalg.eigh(S)
assert close(l, [1, 3]) and close(S @ [1, 1], [3, 3]) and close(S @ [1, -1], [1, -1])   # worked example
assert close(3 * np.full((2, 2), .5) + 1 * np.array([[.5, -.5], [-.5, .5]]), S)
S10 = np.linalg.matrix_power(S.astype(int), 10); assert (S10 == [[29525, 29524], [29524, 29525]]).all() and 3**10 == 59049  # worked ex + Q7
assert close(np.linalg.eigvals([[2, 1], [0, 1]]), [2, 1]) and close(np.array([[2, 1], [0, 1]]) @ [1, -1], [1, -1])  # misconception
assert close(sorted(np.linalg.eigvalsh([[0, 1], [1, 0]])), [-1, 1]) and close(sorted(np.linalg.eigvalsh([[1, 1], [1, 1]])), [0, 2])
S = np.array([[5, 2], [2, 2.]]); assert close(sorted(np.linalg.eigvalsh(S)), [1, 6])                     # Q2
assert close(S @ [2, 1], [12, 6]) and close(S @ [1, -2], [1, -2])                                         # Q3, Q4
xs = np.array([[np.cos(t), np.sin(t)] for t in np.linspace(0, 2 * np.pi, 20001)])
assert abs(max(np.einsum('ni,ij,nj->n', xs, S, xs)) - 6) < 1e-6 and close(np.array([1, 0]) @ S @ [1, 0], 5)  # Q8
A = np.random.default_rng(3).normal(size=(3, 2)); G = A.T @ A; assert G.shape == (2, 2) and close(G, G.T)  # Q6

# ================= Chapter 5 =================
S = np.array([[2, -1], [-1, 2.]]); xs = np.random.default_rng(0).normal(size=(1000, 2))
qf = lambda S, x: x @ S @ x
assert all(abs(qf(S, x) - (x[0]**2 + x[1]**2 + (x[0] - x[1])**2)) < 1e-9 for x in xs)   # worked example
assert close(np.linalg.det(S), 3) and close(np.linalg.eigvalsh(S), [1, 3]) and close(S @ [1, -1], [3, -3]) and close(S @ [1, 1], [1, 1])
L = np.linalg.cholesky(S); assert close(L, [[sqrt(2), 0], [-1 / sqrt(2), sqrt(1.5)]]) and close(1 / sqrt(3), 0.577, 1e-3)
assert close(qf(np.array([[1, 3], [3, 1.]]), np.array([1, -1.])), -4) and close(sorted(np.linalg.eigvalsh([[1, 3], [3, 1]])), [-2, 4])  # miscon + Q4
assert close(np.linalg.det([[1, 2], [2, 1]]), -3) and close(np.linalg.det(-np.eye(2)), 1)
S1 = np.array([[1, 2], [2, 5.]])
assert all(abs(qf(S1, x) - (x[0]**2 + 4 * x[0] * x[1] + 5 * x[1]**2)) < 1e-9 for x in xs)   # Q1
assert close(np.linalg.det(S1), 1) and min(np.linalg.eigvalsh(S1)) > 0                          # Q2
for bv in [-1.99, 0, 1.99]: assert min(np.linalg.eigvalsh([[1, bv], [bv, 4]])) > 0             # Q3
for bv in [-2, 2, 2.5]: assert min(np.linalg.eigvalsh([[1, bv], [bv, 4]])) <= 1e-12
assert close(qf(np.diag([4, 1.]), np.array([.5, 0])), 1) and close(qf(np.diag([4, 1.]), np.array([0, 1.])), 1)  # Q5
assert close((1 / sqrt(1)) / (1 / sqrt(9)), 3)                                                   # Q7
assert close(2 * S @ [1, 1], [2, 2])                                                             # Q8

# ================= Chapter 6 =================
A = np.array([[3, 0], [4, 5.]]); s = np.linalg.svd(A, compute_uv=False)
assert close(A.T @ A, [[25, 20], [20, 25]]) and close(s, [sqrt(45), sqrt(5)]) and close(s, [6.708, 2.236], 1e-3)   # worked ex
assert close(np.prod(s), 15) and close(abs(np.linalg.det(A)), 15)                                                  # Q2
v1, v2 = np.array([1, 1]) / sqrt(2), np.array([1, -1]) / sqrt(2)
assert close(A.T @ A @ v1, 45 * v1) and close(A.T @ A @ v2, 5 * v2)
u1, u2 = A @ v1 / s[0], A @ v2 / s[1]; assert close(u1, np.array([1, 3]) / sqrt(10)) and close(u2, np.array([3, -1]) / sqrt(10)) and close(u1 @ u2, 0)
assert close(sorted(np.linalg.eigvals(A)), [3, 5])
assert close(np.linalg.svd(np.diag([3, -2.]), compute_uv=False), [3, 2])                                          # Q1
assert close(np.linalg.svd([[0, 2], [0, 0]], compute_uv=False), [2, 0]) and close(np.linalg.eigvals([[0, 2], [0, 0]]), [0, 0])  # Q6 + miscon
assert close(np.linalg.norm(A, 2), sqrt(45)) and close(np.linalg.norm(A @ v1), sqrt(45)) and close(np.linalg.norm(A, 'fro'), sqrt(50))  # Q7
Ssym = np.array([[0.5, 3.5], [3.5, 0.5]]); assert close(sorted(np.linalg.eigvalsh(Ssym)), [-3, 4]) and close(np.linalg.svd(Ssym, compute_uv=False), [4, 3])  # Q8
U_, s_, Vt_ = np.linalg.svd(np.random.default_rng(4).normal(size=(5, 3))); assert U_.shape == (5, 5) and Vt_.shape == (3, 3)   # Q5

# ================= Chapter 7 =================
U_, _, Vt_ = np.linalg.qr(np.random.default_rng(6).normal(size=(3, 3)))[0], None, np.linalg.qr(np.random.default_rng(7).normal(size=(3, 3)))[0]
A = U_ @ np.diag([6, 3, 2.]) @ Vt_; s = np.linalg.svd(A, compute_uv=False); assert close(s, [6, 3, 2])
Uf, sf, Vf = np.linalg.svd(A); A1 = sf[0] * np.outer(Uf[:, 0], Vf[0]); A2 = A1 + sf[1] * np.outer(Uf[:, 1], Vf[1])
assert close(np.linalg.norm(A - A1, 2), 3) and close(np.linalg.norm(A - A1), sqrt(13)) and close(sqrt(13), 3.61, 0.01)   # worked ex, Q2, Q3
assert close(np.linalg.norm(A - A2, 2), 2) and close(np.linalg.norm(A - A2), 2)
assert close(36 / 49, 0.735, 1e-3) and close(45 / 49, 0.918, 1e-3)                                                      # Q4
assert 50 * (512 + 512 + 1) == 51250 and 512 * 512 == 262144 and close(51250 / 262144, 0.196, 1e-3)
assert 10 * (100 + 200 + 1) == 3010                                                                                       # Q1
assert 49 * 201 == 9849 < 10000 < 50 * 201 == 10050                                                                      # Q6
M = np.array([[3, 4], [6, 8.]]); assert close(np.linalg.svd(M, compute_uv=False), [5 * sqrt(5), 0]) and close(5 * sqrt(5), 11.18, 0.01)  # Q7
assert close(np.trace(M), 11) and close(np.linalg.norm(M), sqrt(125))

# ================= Chapter 8 =================
X = np.array([[2, 1], [-2, -1], [1, 2], [-1, -2.]]); assert close(X.mean(0), [0, 0])
assert close(X.T @ X, [[10, 8], [8, 10]]) and close(np.linalg.eigvalsh(X.T @ X), [2, 18])      # worked ex, Q7
s = np.linalg.svd(X, compute_uv=False); assert close(s, [sqrt(18), sqrt(2)]) and close(s**2 / 3, [6, 2 / 3]) and close(18 / 20, 0.9)
sc = X @ (np.array([1, 1]) / sqrt(2)); assert close(sc, np.array([3, -3, 3, -3]) / sqrt(2)) and close(sc @ sc / 3, 6) and close(3 / sqrt(2), 2.12, 0.01)
assert close(36 / 9, 4) and close(36 / 10, 3.6) and close(36 / 45, 0.8) and close(6 / 9, 0.667, 1e-3)                    # Q3, Q4
Xr = np.random.default_rng(8).normal(size=(50, 1000)); assert np.linalg.matrix_rank(Xr - Xr.mean(0)) == 49          # Q8

# ================= Chapter 9 =================
A = np.array([[1, 1], [1, 1.]]); Ap = np.linalg.pinv(A)
assert close(Ap, np.full((2, 2), .25)) and close(Ap @ [2, 0], [.5, .5]) and close(A @ Ap @ [2, 0], [1, 1])   # worked ex
assert close(np.linalg.norm([.5, .5]), 0.707, 1e-3) and close(np.array([.5, .5]) @ [1, -1], 0)
assert close(np.linalg.svd(A, compute_uv=False), [2, 0])
assert close(np.linalg.pinv(np.diag([2, 0.])), np.diag([.5, 0]))                                             # Q1
assert close(np.linalg.pinv([[1, 1.]]) @ [2], [1, 1]) and close(np.linalg.pinv([[1, 1.]]), [[.5], [.5]])      # Q3
assert np.linalg.pinv(np.ones((3, 5))).shape == (5, 3)                                                       # Q6
assert close(Ap @ [4, 2], [1.5, 1.5]) and close(A @ Ap @ [4, 2], [3, 3])                                     # Q7

# ================= Chapter 10 =================
x3 = np.array([3, -4.]); assert np.abs(x3).sum() == 7 and close(np.linalg.norm(x3), 5) and np.abs(x3).max() == 4   # Q1
assert np.abs([1, -6, 2]).max() == 6                                                                                # Q2
assert close(np.linalg.cond(np.diag([5, 0.1, 2])), 50)                                                              # Q3
assert close(np.linalg.norm([[1, 2], [2, 4]]), 5) and close(np.linalg.svd([[1, 2], [2, 4.]], compute_uv=False), [5, 0])  # Q4
assert 7 - round(np.log10(1e6)) == 1                                                                                # Q5
Ar = np.random.default_rng(9).normal(size=(5, 5)) @ np.diag([1, 1, 1, 1, 1e-3]); assert close(np.linalg.cond(Ar.T @ Ar), np.linalg.cond(Ar)**2, 1e-2 * np.linalg.cond(Ar)**2)  # Q6
assert close(np.linalg.cond(np.linalg.qr(np.random.default_rng(10).normal(size=(4, 4)))[0]), 1)                     # Q7
assert close((100 + 1) / (0.01 + 1), 100) and close(100 / 0.01, 1e4)                                                # Q8
A = np.array([[1, 1], [1, 1.001]]); x1 = np.linalg.solve(A, [2, 2.001]); x2 = np.linalg.solve(A, [2, 2.002])           # worked ex
assert close(x1, [1, 1], 1e-9) and close(x2, [0, 2], 1e-9)
amp = (np.linalg.norm(x2 - x1) / np.linalg.norm(x1)) / (0.001 / np.linalg.norm([2, 2.001]))
assert 2800 < amp < 2860 and close(0.001 / np.linalg.norm([2, 2.001]), 0.00035, 1e-5) and abs(np.linalg.cond(A) - 4002) < 1
assert close(np.linalg.svd(A, compute_uv=False), [2.0005, 0.0005], 1e-4)
assert close(np.linalg.cond(0.1 * np.eye(10)), 1) and close(np.linalg.det(0.1 * np.eye(10)), 1e-10)                   # miscon

# ================= Chapter 11 =================
sh = lambda *s: np.broadcast_shapes(*s)
assert sh((4, 3), (3,)) == (4, 3) and sh((5, 1), (1, 6)) == (5, 6) and sh((32, 10, 64), (64,)) == (32, 10, 64)       # Q1, Q2, text
try: sh((2, 3), (2,)); raise SystemExit('should fail')                                                              # Q3
except ValueError: pass
try: sh((3,), (3, 4)); raise SystemExit('should fail')
except ValueError: pass
try: sh((2, 5), (2, 5, 5)); raise SystemExit('should fail')                                                        # worked ex keepdims
except ValueError: pass
assert sh((2, 5, 1), (2, 5, 5)) == (2, 5, 5) and sh((100,), (100, 1)) == (100, 100)                                  # Q5
Am, xv = np.arange(12.).reshape(3, 4), np.arange(4.); assert close(np.einsum('ij,j->i', Am, xv), Am @ xv)            # Q4
Qa = np.zeros((2, 4, 10, 16)); assert np.einsum('bhqd,bhkd->bhqk', Qa, Qa).shape == (2, 4, 10, 10)                   # Q6
Sq = np.arange(16.).reshape(4, 4); assert close(np.einsum('ii->', Sq), np.trace(Sq))                                 # Q7
assert 8 * 32 * 64 * 16 == 262144 and 8 * 32 * 16 == 4096                                                            # Q8
Qw = np.zeros((2, 5, 8)); assert np.einsum('btd,bsd->bts', Qw, Qw).shape == (2, 5, 5) and (Qw @ np.zeros((8, 8))).shape == (2, 5, 8) and 2 * 5 * 5 * 8 == 400  # worked ex

# ================= Chapter 12 =================
assert close(np.array([2, 0.5]) @ [1.5, 0.2], 3.1) and close(np.array([2, 0.5]) @ [0.1, 2], 1.2)                  # worked ex
assert 4096 * 4096 == 16777216 and 8 * (4096 + 4096) == 65536 and 32 * 4 * 16777216 == 2147483648 and 32 * 4 * 65536 == 8388608
assert close(65536 / 16777216, 0.0039, 1e-4) and close(8388608 / 2147483648, 1 / 256)
assert np.array([1, 2]) @ [3, 1] == 5                                                                             # Q1
assert 4 * (1024 + 1024) == 8192 and close(8192 / 1024**2, 0.0078, 1e-4)                                         # Q2
Bm = np.random.default_rng(11).normal(size=(1000, 8)); Am = np.random.default_rng(12).normal(size=(8, 1000)); assert np.linalg.matrix_rank(Bm @ Am) == 8  # Q3
assert 2 * 4096 * 256 == 2097152 and close(2097152 / 16777216, 1 / 8)                                            # Q7
assert close(8 * 8192 / 4096**2 * 100, 0.390625) and close(8 * 4096 / 4096**2 * 100, 0.1953125)                   # Q8

# ================= Final test 1 =================
assert np.array([3, 0, -1]) @ [1, 2, 3] == 0 and [np.array(v) @ [1, 2, 3] for v in ([2, 1, 0], [0, 1, 1], [1, -1, 1])] == [4, 5, 2]
a, bb = np.array([1, 1.]), np.array([1, 3.]); p = a @ bb / (a @ a) * a; assert close(p, [2, 2]) and close((bb - p) @ a, 0)
assert close(np.array([1, 2.]) @ [2, 3] / (np.array([1, 2.]) @ [1, 2]), 1.6)
Q_, R_ = gs([[1, 0], [1, 2]]); assert close(np.array([0, 2]) - R_[0, 1] * Q_[:, 0], [-1, 1])
assert close(2 * 3 * 0.5, 3)
assert close(sorted(np.linalg.eigvalsh([[3, 4], [4, -3]])), [-5, 5])
assert min(np.linalg.eigvalsh([[2, 1], [1, 1]])) > 0 and all(min(np.linalg.eigvalsh(m)) < 0 for m in ([[1, 2], [2, 1]], [[0, 1], [1, 0]], [[-1, 0], [0, 2]]))
assert close(sorted(np.linalg.eigvalsh([[3, 1], [1, 3]])), [2, 4]) and close(qf(np.array([[3, 1], [1, 3.]]), np.array([1, -1]) / sqrt(2)), 2)
assert close(np.linalg.svd([[0, 3], [-2, 0]], compute_uv=False), [3, 2])
assert close(sqrt(2**2 + 1**2), sqrt(5)) and close(9 / 10, 0.9)
assert close(np.linalg.pinv([[0, 0], [0, 4.]]), [[0, 0], [0, .25]]) and close(np.linalg.cond(np.diag([4, .5])), 8)
assert sh((3, 1, 5), (4, 1)) == (3, 4, 5) and 20 * (1000 + 500) == 30000
assert close(np.linalg.solve([[2, 1], [0, 1.]], [4, 1]), [1.5, 1])                                   # M1
assert close(8 / 0.5, 16) and 3**2 + 1**2 == 10                                                      # M3, M4
Xb = np.zeros((32, 512)); assert ((Xb @ np.zeros((8, 512)).T) @ np.zeros((1024, 8)).T).shape == (32, 1024)   # M6
# ================= Final test 2 =================
q1_, q2_ = np.array([0, 1.]), np.array([-1, 0.]); assert close([q1_ @ [3, 5], q2_ @ [3, 5]], [5, -3]) and close(5 * q1_ - 3 * q2_, [3, 5])
assert close(sqrt(4 + 9 + 36), 7)
assert close(sorted(np.linalg.eigvalsh([[1, 2], [2, 4]])), [0, 5]) and close(sorted(1 / np.array([4, .5])), [.25, 2])
for cv in (1.01, 3): assert min(np.linalg.eigvalsh([[4, 2], [2, cv]])) > 0
assert min(np.linalg.eigvalsh([[4, 2], [2, 1.]])) <= 1e-12
assert close(np.linalg.cholesky([[4, 2], [2, 5.]]), [[2, 0], [1, 2]])
assert close(np.linalg.norm([[0, 6], [0, 0.]], 2), 6) and close(sqrt(9 + 16), 5) and close(16 / 25, .64) and close(400 / 100, 4)
assert close(np.linalg.pinv([[3], [4.]]), [[.12, .16]])
xv = np.array([3, -4.]); assert np.abs(xv).max() <= np.linalg.norm(xv) <= np.abs(xv).sum()
Ae, Be = np.arange(6.).reshape(2, 3), np.arange(6., 12).reshape(2, 3); assert close(np.einsum('ij,ij->', Ae, Be), (Ae * Be).sum())
assert close(np.linalg.norm([15, 8]), 17)                                                            # M1
assert close(np.linalg.svd([[2, 1], [1, 2.]], compute_uv=False), [3, 1])                             # M2
assert close(100 / 1, 100) and close(sqrt(100), 10) and close(3**2 + 4**2, 25)                       # M3, M4
s_ = np.array([10, 1, 1e-12]); assert close(max(1 / s_[s_ > 1e-8 * s_[0]]), 1)                       # M5
# ================= Final test 3 =================
assert close(np.array([1, -1]) @ [1, 1], 0) and close(np.mean([2, 4, 9]), 5)
assert np.linalg.matrix_rank(np.random.default_rng(13).normal(size=(3, 5))) == 3 and 5 - 3 == 2
assert close(np.outer([.6, .8], [.6, .8]), [[.36, .48], [.48, .64]])
Q_, R_ = gs([[2, 1, 1], [0, 1, 1], [0, 0, 1]]); assert close(Q_[:, 2], [0, 0, 1])
assert close(sorted(np.linalg.eigvalsh([[2, 3], [3, 2]])), [-1, 5]) and close(4 * 2 * 0.5, 4)
assert close(np.linalg.svd(np.diag([5, 2.]), compute_uv=False), [5, 2])
assert close(np.log10(np.linalg.cond(np.diag([1, 1e-4]))), 4)
assert sh((8, 1, 6, 1), (7, 1, 5)) == (8, 7, 6, 5) and 16 / 8 == 2 and 10 * 2001 == 20010
assert close(np.linalg.cond(np.diag([1, 1e-4]))**2, 1e8)                                             # M1
Ar = np.random.default_rng(14).normal(size=(6, 3)); assert close(np.linalg.svd(np.linalg.qr(Ar)[1], compute_uv=False), np.linalg.svd(Ar, compute_uv=False))  # M2
F = np.random.default_rng(15).normal(size=(50, 2)); F = np.column_stack([F, F[:, 0] + F[:, 1]]); assert abs(min(np.linalg.eigvalsh(np.cov(F.T)))) < 1e-10  # M3
sA = np.array([4, .5]); assert close(max(1 / sA), 2)                                                 # M4
assert close(2 * 2048 * 128 / 2048**2, 1 / 8)                                                        # M5
Qs_, _ = np.linalg.qr(np.random.default_rng(16).normal(size=(4, 4))); lam_ = np.array([1., 2, 3, 4])
assert close((Qs_ * lam_) @ Qs_.T, Qs_ @ np.diag(lam_) @ Qs_.T) and not close((lam_[:, None] * Qs_) @ Qs_.T, Qs_ @ np.diag(lam_) @ Qs_.T)  # M6

print('linear-algebra-2 checks: ok')
