"""Chapter coding problems for Module 5: Linear Algebra II. numpy only."""
P = []
def prob(id, ch, title, prompt, starter, solution, tests):
    P.append(dict(id=id, ch=ch, title=title, prompt=prompt, starter=starter.strip('\n') + '\n', solution=solution.strip('\n') + '\n',
                  tests=[dict(name=n, code=c.strip('\n')) for n, c in tests]))

# ---------------- Chapter 1 ----------------
prob('linear-algebra-2-ch1a', 'ch1', 'Orthonormal checks and free coordinates',
 r'''<p>Orthogonal weight initialisation needs a quick test for orthonormal columns, and coordinates in an orthonormal basis are just dot products. Write:</p>
<ul><li><code>is_orthonormal(Q, tol=1e-8)</code>: <code>True</code> if the columns of the (possibly tall) matrix <code>Q</code> are orthonormal, i.e. \(Q^\top Q = I\) up to <code>tol</code>.</li>
<li><code>coords(Q, x)</code>: the coordinates \(\mathbf c = Q^\top\mathbf x\) of <code>x</code> in the orthonormal basis given by the columns of square <code>Q</code>.</li>
<li><code>rebuild(Q, c)</code>: the vector \(Q\mathbf c\).</li></ul>
<p>Use numpy (<code>np.eye</code>, <code>np.allclose</code> or <code>np.abs(...).max()</code>). Don't call <code>np.linalg.solve</code>: the point is that you don't need to.</p>''',
'''
import numpy as np

def is_orthonormal(Q, tol=1e-8):
    pass

def coords(Q, x):
    pass

def rebuild(Q, c):
    pass
''', '''
import numpy as np

def is_orthonormal(Q, tol=1e-8):
    Q = np.asarray(Q, dtype=float)
    G = Q.T @ Q
    return bool(np.abs(G - np.eye(Q.shape[1])).max() <= tol)

def coords(Q, x):
    return np.asarray(Q, dtype=float).T @ np.asarray(x, dtype=float)

def rebuild(Q, c):
    return np.asarray(Q, dtype=float) @ np.asarray(c, dtype=float)
''', [('rotation is orthonormal', 'import numpy as np\nQ = np.array([[0.6, -0.8], [0.8, 0.6]])\nassert is_orthonormal(Q) is True, "a rotation matrix has orthonormal columns"'),
      ('perpendicular but not unit', 'import numpy as np\nassert is_orthonormal(np.array([[1., 1.], [-1., 1.]])) is False, "columns of length sqrt(2) are not orthonormal"'),
      ('tall Q', 'import numpy as np\nQ = np.array([[1, 0], [0, 1], [0, 0.]])\nassert is_orthonormal(Q) is True, "a 3x2 matrix can have orthonormal columns"'),
      ('worked example coords', 'import numpy as np\nQ = np.array([[0.6, -0.8], [0.8, 0.6]])\nc = coords(Q, [2, 1])\nassert np.allclose(c, [2, -1]), f"expected [2, -1], got {c}"'),
      ('random 5D round trip', 'import numpy as np\nrng = np.random.default_rng(0)\nQ, _ = np.linalg.qr(rng.normal(size=(5, 5)))\nx = rng.normal(size=5)\nc = coords(Q, x)\nassert np.allclose(rebuild(Q, c), x), "rebuild(coords(x)) should give x back"\nassert np.isclose(np.sum(c**2), np.sum(x**2)), "Pythagoras: sum of c^2 should equal |x|^2"')])

# ---------------- Chapter 2 ----------------
prob('linear-algebra-2-ch2a', 'ch2', 'Projection and the best-fit line',
 r'''<p>Write two functions using the normal equations \(A^\top A\hat{\mathbf x}=A^\top\mathbf b\). Solve the system with <code>np.linalg.solve</code> (don't invert, and don't call <code>np.linalg.lstsq</code>):</p>
<ul><li><code>project(A, b)</code>: returns <code>(x_hat, p)</code>, the least-squares coefficients and the projection \(\mathbf p=A\hat{\mathbf x}\) of <code>b</code> onto the column space of <code>A</code> (independent columns).</li>
<li><code>fit_line(t, y)</code>: returns <code>(c, m)</code> for the least-squares line \(y \approx c + m t\). Build \(A\) with a column of ones and a column of <code>t</code> (e.g. <code>np.column_stack</code>) and reuse <code>project</code>.</li></ul>''',
'''
import numpy as np

def project(A, b):
    pass

def fit_line(t, y):
    pass
''', '''
import numpy as np

def project(A, b):
    A = np.asarray(A, dtype=float); b = np.asarray(b, dtype=float)
    x_hat = np.linalg.solve(A.T @ A, A.T @ b)
    return x_hat, A @ x_hat

def fit_line(t, y):
    t = np.asarray(t, dtype=float)
    A = np.column_stack([np.ones_like(t), t])
    x_hat, _ = project(A, y)
    return float(x_hat[0]), float(x_hat[1])
''', [('onto a line', 'import numpy as np\nx, p = project(np.array([[1.], [2.]]), np.array([3., 1.]))\nassert np.allclose(x, [1]) and np.allclose(p, [1, 2]), f"expected x_hat=[1], p=[1,2], got {x}, {p}"'),
      ('residual is perpendicular', 'import numpy as np\nrng = np.random.default_rng(3)\nA = rng.normal(size=(8, 3)); b = rng.normal(size=8)\nx, p = project(A, b)\nassert np.allclose(A.T @ (b - p), 0, atol=1e-9), "A^T (b - p) should be zero"'),
      ('worked example line', 'c, m = fit_line([0, 1, 2], [6, 0, 0])\nassert abs(c - 5) < 1e-9 and abs(m + 3) < 1e-9, f"expected c=5, m=-3, got {c}, {m}"'),
      ('practice question line', 'c, m = fit_line([0, 1, 2], [1, 3, 4])\nassert abs(m - 1.5) < 1e-9 and abs(c - 7/6) < 1e-9, f"expected c=7/6, m=1.5, got {c}, {m}"'),
      ('noisy data', 'import numpy as np\nrng = np.random.default_rng(4)\nt = np.linspace(0, 10, 200); y = 2 - 0.5 * t + rng.normal(0, 0.1, 200)\nc, m = fit_line(t, y)\nassert abs(c - 2) < 0.1 and abs(m + 0.5) < 0.02, f"should recover c~2, m~-0.5, got {c}, {m}"')])

# ---------------- Chapter 3 ----------------
prob('linear-algebra-2-ch3a', 'ch3', 'QR by (modified) Gram–Schmidt',
 r'''<p>Implement <code>gram_schmidt(A)</code> for an \(m\times n\) matrix with independent columns (\(m\ge n\)). Return <code>(Q, R)</code> with <code>Q</code> \(m\times n\) with orthonormal columns, <code>R</code> \(n\times n\) upper triangular with a positive diagonal, and \(QR=A\).</p>
<p>Use the <b>modified</b> version for stability: for column \(j\), start with \(\mathbf v=\mathbf a_j\); for each earlier \(i\), set \(r_{ij}=\mathbf q_i\cdot\mathbf v\) and \(\mathbf v \leftarrow \mathbf v - r_{ij}\mathbf q_i\); then \(r_{jj}=|\mathbf v|\), \(\mathbf q_j=\mathbf v/r_{jj}\). Don't call <code>np.linalg.qr</code>: the point is to build it yourself.</p>
<p>Then write <code>lstsq_qr(A, b)</code> that solves least squares via \(R\hat{\mathbf x}=Q^\top\mathbf b\) (you may use <code>np.linalg.solve</code> for the triangular system, or write back-substitution).</p>''',
'''
import numpy as np

def gram_schmidt(A):
    A = np.asarray(A, dtype=float)
    m, n = A.shape
    Q = np.zeros((m, n)); R = np.zeros((n, n))
    for j in range(n):
        v = A[:, j].copy()
        # subtract the projections onto q_0 .. q_{j-1}, then normalise
        pass
    return Q, R

def lstsq_qr(A, b):
    pass
''', '''
import numpy as np

def gram_schmidt(A):
    A = np.asarray(A, dtype=float)
    m, n = A.shape
    Q = np.zeros((m, n)); R = np.zeros((n, n))
    for j in range(n):
        v = A[:, j].copy()
        for i in range(j):
            R[i, j] = Q[:, i] @ v
            v = v - R[i, j] * Q[:, i]
        R[j, j] = np.linalg.norm(v)
        Q[:, j] = v / R[j, j]
    return Q, R

def lstsq_qr(A, b):
    Q, R = gram_schmidt(A)
    return np.linalg.solve(R, Q.T @ np.asarray(b, dtype=float))
''', [('worked example R', 'import numpy as np\nQ, R = gram_schmidt(np.array([[1., 1.], [1., 0.], [0., 1.]]))\nassert np.allclose(R, [[2**0.5, 2**-0.5], [0, 1.5**0.5]]), f"R should be [[1.414, 0.707], [0, 1.225]], got {R}"'),
      ('Q has orthonormal columns', 'import numpy as np\nrng = np.random.default_rng(7)\nA = rng.normal(size=(6, 4))\nQ, R = gram_schmidt(A)\nassert Q.shape == (6, 4) and R.shape == (4, 4), "wrong shapes"\nassert np.allclose(Q.T @ Q, np.eye(4)), "Q^T Q should be the identity"'),
      ('R upper triangular, positive diagonal, QR = A', 'import numpy as np\nrng = np.random.default_rng(8)\nA = rng.normal(size=(5, 5))\nQ, R = gram_schmidt(A)\nassert np.allclose(np.tril(R, -1), 0), "R must be zero below the diagonal"\nassert (np.diag(R) > 0).all(), "the diagonal of R must be positive"\nassert np.allclose(Q @ R, A), "Q @ R should rebuild A"'),
      ('practice question A', 'import numpy as np\nQ, R = gram_schmidt(np.array([[3., 1.], [4., 0.]]))\nassert np.allclose(R, [[5, 0.6], [0, 0.8]]) and np.allclose(Q[:, 1], [0.8, -0.6]), f"got R={R}, q2={Q[:,1]}"'),
      ('least squares via QR', 'import numpy as np\nx = lstsq_qr(np.array([[1., 0.], [1., 1.], [1., 2.]]), [6, 0, 0])\nassert np.allclose(x, [5, -3]), f"expected [5, -3], got {x}"')])

# ---------------- Chapter 4 ----------------
prob('linear-algebra-2-ch4a', 'ch4', 'Functions of a symmetric matrix',
 r'''<p>The spectral theorem says \(S=Q\Lambda Q^\top\), so any function of \(S\) is \(f(S)=Q\,f(\Lambda)\,Q^\top\): apply \(f\) to each eigenvalue. This is how covariance matrices are "whitened" (\(S^{-1/2}\)) and how matrix square roots are computed.</p>
<ul><li><code>spectral(S)</code>: return <code>(lams, Q)</code> with eigenvalues sorted in <b>descending</b> order and the matching orthonormal eigenvectors as the columns of <code>Q</code>. Use <code>np.linalg.eigh</code> (it returns ascending order, so flip both).</li>
<li><code>sym_fn(S, f)</code>: return \(Q\,\mathrm{diag}(f(\lambda))\,Q^\top\), where <code>f</code> acts on a numpy array of eigenvalues (e.g. <code>np.sqrt</code>, <code>lambda l: l**10</code>).</li></ul>''',
'''
import numpy as np

def spectral(S):
    pass

def sym_fn(S, f):
    pass
''', '''
import numpy as np

def spectral(S):
    lams, Q = np.linalg.eigh(np.asarray(S, dtype=float))
    return lams[::-1], Q[:, ::-1]

def sym_fn(S, f):
    lams, Q = spectral(S)
    return Q @ np.diag(f(lams)) @ Q.T
''', [('eigenvalues descending', 'import numpy as np\nl, Q = spectral([[5, 2], [2, 2]])\nassert np.allclose(l, [6, 1]), f"expected [6, 1], got {l}"'),
      ('eigenvectors orthonormal and correct', 'import numpy as np\nrng = np.random.default_rng(9)\nB = rng.normal(size=(4, 4)); S = B + B.T\nl, Q = spectral(S)\nassert np.allclose(Q.T @ Q, np.eye(4)), "Q should be orthogonal"\nassert np.allclose(S @ Q, Q * l), "each column of Q should satisfy S q = lambda q"\nassert np.all(np.diff(l) <= 1e-12), "eigenvalues must be in descending order"'),
      ('tenth power', 'import numpy as np\nP = sym_fn(np.array([[2., 1.], [1., 2.]]), lambda l: l**10)\nassert np.allclose(P, [[29525, 29524], [29524, 29525]]), f"got {P}"'),
      ('square root', 'import numpy as np\nrng = np.random.default_rng(10)\nB = rng.normal(size=(3, 3)); S = B @ B.T + np.eye(3)\nR = sym_fn(S, np.sqrt)\nassert np.allclose(R, R.T) and np.allclose(R @ R, S), "sqrt(S) should be symmetric and square to S"'),
      ('inverse', 'import numpy as np\nS = np.array([[4., 1.], [1., 3.]])\nassert np.allclose(sym_fn(S, lambda l: 1 / l) @ S, np.eye(2)), "f = 1/l should give the inverse"')])

# ---------------- Chapter 5 ----------------
prob('linear-algebra-2-ch5a', 'ch5', 'Classify a Hessian: bowl, trough or saddle?',
 r'''<p>At a critical point of a loss, the Hessian \(H\) (a symmetric matrix) tells you what kind of point it is. Write <code>classify(S, tol=1e-9)</code> returning one of the strings</p>
<p><code>'positive definite'</code>, <code>'positive semidefinite'</code>, <code>'negative definite'</code>, <code>'negative semidefinite'</code>, <code>'indefinite'</code>.</p>
<p>Use the eigenvalues (<code>np.linalg.eigvalsh</code>) and treat any eigenvalue with \(|\lambda|\le\) <code>tol</code> as zero. (The zero matrix counts as <code>'positive semidefinite'</code>.) Then write <code>sample_gaussian(mu, Sigma, z)</code> that turns standard-normal samples <code>z</code> (shape <code>(n, d)</code>) into samples with mean <code>mu</code> and covariance <code>Sigma</code> using the Cholesky factor: each row becomes \(\boldsymbol\mu + L\mathbf z\) with \(\Sigma=LL^\top\) (<code>np.linalg.cholesky</code>).</p>''',
'''
import numpy as np

def classify(S, tol=1e-9):
    lams = np.linalg.eigvalsh(np.asarray(S, dtype=float))
    pass

def sample_gaussian(mu, Sigma, z):
    pass
''', '''
import numpy as np

def classify(S, tol=1e-9):
    lams = np.linalg.eigvalsh(np.asarray(S, dtype=float))
    pos, neg = (lams > tol).sum(), (lams < -tol).sum()
    n = len(lams)
    if pos and neg: return 'indefinite'
    if pos == n: return 'positive definite'
    if neg == n: return 'negative definite'
    if neg == 0: return 'positive semidefinite'
    return 'negative semidefinite'

def sample_gaussian(mu, Sigma, z):
    L = np.linalg.cholesky(np.asarray(Sigma, dtype=float))
    return np.asarray(mu, dtype=float) + np.asarray(z, dtype=float) @ L.T
''', [('bowl', "assert classify([[2, -1], [-1, 2]]) == 'positive definite'"),
      ('positive entries, still a saddle', "assert classify([[1, 3], [3, 1]]) == 'indefinite', 'eigenvalues 4 and -2'"),
      ('trough', "assert classify([[1, 1], [1, 1]]) == 'positive semidefinite'"),
      ('dome and its flat cousin', "assert classify(-2 * __import__('numpy').eye(3)) == 'negative definite'\nassert classify([[-1, 0], [0, 0]]) == 'negative semidefinite'"),
      ('positive det is not enough', "assert classify([[-1, 0], [0, -4]]) == 'negative definite', 'det is +4 but both eigenvalues are negative'"),
      ('Gaussian samples', 'import numpy as np\nrng = np.random.default_rng(11)\nz = rng.normal(size=(200000, 2))\nS = np.array([[2., 0.8], [0.8, 1.]])\nx = sample_gaussian([1, -2], S, z)\nassert x.shape == (200000, 2), "keep shape (n, d)"\nassert np.allclose(x.mean(0), [1, -2], atol=0.02), f"mean {x.mean(0)}"\nassert np.allclose(np.cov(x.T), S, atol=0.03), f"covariance {np.cov(x.T)}"')])

# ---------------- Chapter 6 ----------------
prob('linear-algebra-2-ch6a', 'ch6', 'An SVD from the eigenvectors of AᵀA',
 r'''<p>Build the thin SVD of a tall matrix \(A\) (\(m\times n\), \(m\ge n\), independent columns) without <code>np.linalg.svd</code>, using the fact that \(A^\top A = V\Sigma^2V^\top\):</p>
<ol><li>Get the eigenvalues and eigenvectors of \(A^\top A\) with <code>np.linalg.eigh</code>, and sort them in <b>descending</b> order.</li>
<li>\(\sigma_i=\sqrt{\lambda_i}\) (clip tiny negatives from rounding to 0 first).</li>
<li>\(\mathbf u_i = A\mathbf v_i/\sigma_i\), i.e. <code>U = A @ V / s</code>.</li></ol>
<p>Write <code>svd_eig(A)</code> returning <code>(U, s, Vt)</code> in numpy's convention: <code>U</code> is \(m\times n\), <code>s</code> a 1-D array, <code>Vt</code> \(=V^\top\) is \(n\times n\). Also write <code>spectral_norm(A)</code>, the largest singular value.</p>''',
'''
import numpy as np

def svd_eig(A):
    pass

def spectral_norm(A):
    pass
''', '''
import numpy as np

def svd_eig(A):
    A = np.asarray(A, dtype=float)
    lams, V = np.linalg.eigh(A.T @ A)
    order = np.argsort(lams)[::-1]
    lams, V = lams[order], V[:, order]
    s = np.sqrt(np.clip(lams, 0, None))
    U = A @ V / s
    return U, s, V.T

def spectral_norm(A):
    return svd_eig(A)[1][0]
''', [('worked example singular values', 'import numpy as np\nU, s, Vt = svd_eig([[3, 0], [4, 5]])\nassert np.allclose(s, [45**0.5, 5**0.5]), f"expected [6.708, 2.236], got {s}"'),
      ('descending order', 'import numpy as np\nU, s, Vt = svd_eig(np.diag([1., 5., 3.]))\nassert np.allclose(s, [5, 3, 1]), f"sort descending: got {s}"'),
      ('rebuilds A, orthonormal factors', 'import numpy as np\nrng = np.random.default_rng(12)\nA = rng.normal(size=(7, 3))\nU, s, Vt = svd_eig(A)\nassert U.shape == (7, 3) and Vt.shape == (3, 3), "thin SVD shapes: U (m, n), Vt (n, n)"\nassert np.allclose(U @ np.diag(s) @ Vt, A), "U diag(s) Vt should equal A"\nassert np.allclose(U.T @ U, np.eye(3)) and np.allclose(Vt @ Vt.T, np.eye(3)), "U and V need orthonormal columns"'),
      ('matches numpy singular values', 'import numpy as np\nrng = np.random.default_rng(13)\nA = rng.normal(size=(6, 4))\nassert np.allclose(svd_eig(A)[1], np.linalg.svd(A, compute_uv=False)), "singular values should match np.linalg.svd"'),
      ('spectral norm', 'import numpy as np\nassert abs(spectral_norm([[3, 0], [4, 5]]) - 45**0.5) < 1e-9\nrng = np.random.default_rng(14)\nA = rng.normal(size=(5, 5))\nassert abs(spectral_norm(A) - np.linalg.norm(A, 2)) < 1e-9, "should equal the 2-norm"')])

# ---------------- Chapter 7 ----------------
prob('linear-algebra-2-ch7a', 'ch7', 'Rank-k compression and the Eckart–Young error',
 r'''<p>Use <code>np.linalg.svd(A, full_matrices=False)</code> to write:</p>
<ul><li><code>rank_k(A, k)</code>: the best rank-\(k\) approximation \(A_k=U_k\Sigma_kV_k^\top\) (keep the first \(k\) singular triplets).</li>
<li><code>energy(A, k)</code>: the fraction of \(\sum\sigma_i^2\) kept by the first \(k\) singular values.</li>
<li><code>smallest_k(A, frac)</code>: the smallest \(k\) whose energy is at least <code>frac</code> (e.g. 0.95), the usual way to choose \(k\).</li></ul>''',
'''
import numpy as np

def rank_k(A, k):
    U, s, Vt = np.linalg.svd(np.asarray(A, dtype=float), full_matrices=False)
    pass

def energy(A, k):
    pass

def smallest_k(A, frac):
    pass
''', '''
import numpy as np

def rank_k(A, k):
    U, s, Vt = np.linalg.svd(np.asarray(A, dtype=float), full_matrices=False)
    return U[:, :k] @ np.diag(s[:k]) @ Vt[:k]

def energy(A, k):
    s = np.linalg.svd(np.asarray(A, dtype=float), compute_uv=False)
    return float(np.sum(s[:k]**2) / np.sum(s**2))

def smallest_k(A, frac):
    s = np.linalg.svd(np.asarray(A, dtype=float), compute_uv=False)
    c = np.cumsum(s**2) / np.sum(s**2)
    return int(np.searchsorted(c, frac - 1e-12) + 1)
''', [('rank is k', 'import numpy as np\nrng = np.random.default_rng(15)\nA = rng.normal(size=(20, 12))\nfor k in (1, 3, 7):\n    assert np.linalg.matrix_rank(rank_k(A, k)) == k, f"rank_k(A, {k}) should have rank {k}"'),
      ('Eckart-Young errors', 'import numpy as np\nrng = np.random.default_rng(16)\nA = rng.normal(size=(15, 10)); s = np.linalg.svd(A, compute_uv=False)\nE = A - rank_k(A, 4)\nassert np.isclose(np.linalg.norm(E, 2), s[4]), "spectral error should be sigma_{k+1}"\nassert np.isclose(np.linalg.norm(E), np.sqrt(np.sum(s[4:]**2))), "Frobenius error should be sqrt(sum of dropped sigma^2)"'),
      ('beats a random rank-k guess', 'import numpy as np\nrng = np.random.default_rng(17)\nA = rng.normal(size=(10, 10))\nB = rng.normal(size=(10, 2)) @ rng.normal(size=(2, 10))\nassert np.linalg.norm(A - rank_k(A, 2)) < np.linalg.norm(A - B), "A_k must be the closest rank-k matrix"'),
      ('energy', 'import numpy as np\nA = np.diag([6., 3., 2.])\nassert abs(energy(A, 1) - 36/49) < 1e-12 and abs(energy(A, 2) - 45/49) < 1e-12, "energy(diag(6,3,2), k) should be 36/49, 45/49"'),
      ('choose k', 'import numpy as np\nA = np.diag([6., 3., 2.])\nassert smallest_k(A, 0.9) == 2 and smallest_k(A, 0.7) == 1 and smallest_k(A, 1.0) == 3, "check the cumulative energy"')])

# ---------------- Chapter 8 ----------------
prob('linear-algebra-2-ch8a', 'ch8', 'PCA with the SVD',
 r'''<p>Write <code>pca(X, k)</code> for a data matrix <code>X</code> (rows = samples, columns = features) using <code>np.linalg.svd(Xc, full_matrices=False)</code> on the centred data. Return a dict with:</p>
<ul><li><code>'mean'</code>: the column means (length \(d\));</li>
<li><code>'components'</code>: the top \(k\) principal directions as the rows of a \(k\times d\) array;</li>
<li><code>'variance'</code>: their variances \(\sigma_i^2/(n-1)\) (length \(k\));</li>
<li><code>'ratio'</code>: their explained variance ratios \(\sigma_i^2/\sum_j\sigma_j^2\);</li>
<li><code>'scores'</code>: the \(n\times k\) coordinates \(X_cV_k\).</li></ul>
<p>Also write <code>reconstruct(model, scores)</code> returning <code>mean + scores @ components</code>.</p>''',
'''
import numpy as np

def pca(X, k):
    X = np.asarray(X, dtype=float)
    pass

def reconstruct(model, scores):
    pass
''', '''
import numpy as np

def pca(X, k):
    X = np.asarray(X, dtype=float)
    mu = X.mean(axis=0)
    Xc = X - mu
    U, s, Vt = np.linalg.svd(Xc, full_matrices=False)
    n = X.shape[0]
    return {'mean': mu, 'components': Vt[:k], 'variance': s[:k]**2 / (n - 1),
            'ratio': s[:k]**2 / np.sum(s**2), 'scores': Xc @ Vt[:k].T}

def reconstruct(model, scores):
    return model['mean'] + scores @ model['components']
''', [('worked example', 'import numpy as np\nm = pca([[2, 1], [-2, -1], [1, 2], [-1, -2]], 1)\nassert np.allclose(m["variance"], [6]) and np.allclose(m["ratio"], [0.9]), f"variance {m[\'variance\']}, ratio {m[\'ratio\']}"\nassert np.allclose(np.abs(m["components"]), [[2**-0.5, 2**-0.5]]), "PC1 should be (1,1)/sqrt(2) up to sign"\nassert np.allclose(np.abs(m["scores"][:, 0]), 3 / 2**0.5), "scores should be +-2.12"'),
      ('matches covariance eigenvalues', 'import numpy as np\nrng = np.random.default_rng(18)\nX = rng.normal(size=(100, 4)) @ rng.normal(size=(4, 4)) + 5\nm = pca(X, 4)\nassert np.allclose(m["variance"], np.sort(np.linalg.eigvalsh(np.cov(X.T)))[::-1]), "variances should be the eigenvalues of np.cov(X.T), descending"\nassert np.allclose(m["mean"], X.mean(0)), "mean"'),
      ('orthonormal components, shapes', 'import numpy as np\nrng = np.random.default_rng(19)\nX = rng.normal(size=(60, 5))\nm = pca(X, 2)\nassert m["components"].shape == (2, 5) and m["scores"].shape == (60, 2), "components (k, d), scores (n, k)"\nassert np.allclose(m["components"] @ m["components"].T, np.eye(2)), "components must be orthonormal rows"'),
      ('reconstruction is the best rank-k fit', 'import numpy as np\nrng = np.random.default_rng(20)\nX = rng.normal(size=(40, 6))\nm = pca(X, 3)\nR = reconstruct(m, m["scores"])\ns = np.linalg.svd(X - X.mean(0), compute_uv=False)\nassert np.isclose(np.sum((X - R)**2), np.sum(s[3:]**2)), "squared reconstruction error should equal the dropped sigma^2"\nassert np.allclose(reconstruct(pca(X, 6), pca(X, 6)["scores"]), X), "k = d should rebuild X exactly"')])

# ---------------- Chapter 9 ----------------
prob('linear-algebra-2-ch9a', 'ch9', 'The pseudoinverse from the SVD',
 r'''<p>Write <code>pinv(A, rcond=1e-10)</code> using <code>np.linalg.svd(A, full_matrices=False)</code>: invert every singular value bigger than <code>rcond * s[0]</code>, set the others to 0, and return \(V\Sigma^+U^\top\). (Don't call <code>np.linalg.pinv</code>; the tests compare against it.)</p>
<p>Then write <code>min_norm_solve(A, b)</code> returning \(A^+\mathbf b\), the minimum-norm least-squares solution.</p>''',
'''
import numpy as np

def pinv(A, rcond=1e-10):
    U, s, Vt = np.linalg.svd(np.asarray(A, dtype=float), full_matrices=False)
    pass

def min_norm_solve(A, b):
    pass
''', '''
import numpy as np

def pinv(A, rcond=1e-10):
    U, s, Vt = np.linalg.svd(np.asarray(A, dtype=float), full_matrices=False)
    keep = s > rcond * s[0] if s.size and s[0] > 0 else np.zeros_like(s, dtype=bool)
    s_inv = np.zeros_like(s)
    s_inv[keep] = 1 / s[keep]
    return Vt.T @ np.diag(s_inv) @ U.T

def min_norm_solve(A, b):
    return pinv(A) @ np.asarray(b, dtype=float)
''', [('worked example', 'import numpy as np\nP = pinv([[1, 1], [1, 1]])\nassert np.allclose(P, 0.25), f"expected all 0.25, got {P}"\nassert np.allclose(min_norm_solve([[1, 1], [1, 1]], [2, 0]), [0.5, 0.5])'),
      ('wide system', 'import numpy as np\nx = min_norm_solve([[1, 1]], [2])\nassert np.allclose(x, [1, 1]), f"expected [1, 1], got {x}"'),
      ('matches numpy on random shapes', 'import numpy as np\nrng = np.random.default_rng(21)\nfor shape in [(5, 3), (3, 5), (4, 4)]:\n    A = rng.normal(size=shape)\n    assert np.allclose(pinv(A), np.linalg.pinv(A)), f"mismatch for shape {shape}"'),
      ('rank-deficient: Penrose conditions', 'import numpy as np\nrng = np.random.default_rng(22)\nA = rng.normal(size=(6, 2)) @ rng.normal(size=(2, 5))\nX = pinv(A)\nassert X.shape == (5, 6), "A+ has the transposed shape"\nassert np.allclose(A @ X @ A, A) and np.allclose(X @ A @ X, X), "AXA = A and XAX = X"\nassert np.allclose((A @ X).T, A @ X) and np.allclose((X @ A).T, X @ A), "AX and XA are symmetric projections"'),
      ('zero matrix', 'import numpy as np\nassert np.allclose(pinv(np.zeros((2, 3))), np.zeros((3, 2))), "the pseudoinverse of 0 is 0"')])

# ---------------- Chapter 10 ----------------
prob('linear-algebra-2-ch10a', 'ch10', 'Measure ill-conditioning, then fix it with ridge',
 r'''<p>Write three functions:</p>
<ul><li><code>cond(A)</code>: the 2-norm condition number \(\sigma_{\max}/\sigma_{\min}\), from <code>np.linalg.svd(A, compute_uv=False)</code> (return <code>np.inf</code> if \(\sigma_{\min}=0\)).</li>
<li><code>amplification(A, b, db)</code>: solve \(A\mathbf x=\mathbf b\) and \(A(\mathbf x+\delta\mathbf x)=\mathbf b+\delta\mathbf b\) with <code>np.linalg.solve</code> and return \(\dfrac{\|\delta\mathbf x\|/\|\mathbf x\|}{\|\delta\mathbf b\|/\|\mathbf b\|}\) (2-norms).</li>
<li><code>ridge(A, b, lam)</code>: the ridge-regression solution of \((A^\top A+\lambda I)\mathbf w=A^\top\mathbf b\).</li></ul>''',
'''
import numpy as np

def cond(A):
    pass

def amplification(A, b, db):
    pass

def ridge(A, b, lam):
    pass
''', '''
import numpy as np

def cond(A):
    s = np.linalg.svd(np.asarray(A, dtype=float), compute_uv=False)
    return np.inf if s[-1] == 0 else s[0] / s[-1]

def amplification(A, b, db):
    A = np.asarray(A, dtype=float); b = np.asarray(b, dtype=float); db = np.asarray(db, dtype=float)
    x = np.linalg.solve(A, b)
    dx = np.linalg.solve(A, b + db) - x
    return (np.linalg.norm(dx) / np.linalg.norm(x)) / (np.linalg.norm(db) / np.linalg.norm(b))

def ridge(A, b, lam):
    A = np.asarray(A, dtype=float)
    return np.linalg.solve(A.T @ A + lam * np.eye(A.shape[1]), A.T @ np.asarray(b, dtype=float))
''', [('condition numbers', 'import numpy as np\nassert abs(cond(np.diag([5, 0.1, 2])) - 50) < 1e-9\nQ, _ = np.linalg.qr(np.random.default_rng(23).normal(size=(4, 4)))\nassert abs(cond(Q) - 1) < 1e-9, "orthogonal matrices have cond 1"\nassert cond(np.array([[1., 2.], [2., 4.]])) > 1e15, "a singular matrix has (numerically) infinite cond"'),
      ('worked example', 'import numpy as np\nA = np.array([[1, 1], [1, 1.001]])\na = amplification(A, [2, 2.001], [0, 0.001])\nassert 2700 < a < 2900, f"expected about 2829, got {a}"\nassert a <= cond(A) + 1e-6, "amplification can never exceed cond(A)"'),
      ('bound holds for random perturbations', 'import numpy as np\nrng = np.random.default_rng(24)\nA = rng.normal(size=(5, 5)); b = rng.normal(size=5)\nfor _ in range(20):\n    assert amplification(A, b, 1e-6 * rng.normal(size=5)) <= cond(A) * (1 + 1e-6)'),
      ('ridge improves conditioning', 'import numpy as np\nA = np.diag([10., 0.1])\nw = ridge(A, [10, 0.1], 1.0)\nassert np.allclose(w, [100/101, 0.01/1.01]), f"got {w}"\nassert abs(cond(A.T @ A + np.eye(2)) - 100) < 1e-9 and abs(cond(A.T @ A) - 1e4) < 1e-6'),
      ('ridge with lam = 0 is least squares', 'import numpy as np\nrng = np.random.default_rng(25)\nA = rng.normal(size=(9, 3)); b = rng.normal(size=9)\nassert np.allclose(ridge(A, b, 0.0), np.linalg.lstsq(A, b, rcond=None)[0])')])

# ---------------- Chapter 11 ----------------
prob('linear-algebra-2-ch11a', 'ch11', 'No loops allowed: distances and attention with broadcasting and einsum',
 r'''<p>Write these <b>without Python loops</b>:</p>
<ul><li><code>pairwise_sq_dists(X, Y)</code>: for <code>X</code> of shape (n, d) and <code>Y</code> of shape (m, d), return the (n, m) array of squared distances \(|\mathbf x_i-\mathbf y_j|^2\). Hint: <code>X[:, None, :] - Y[None, :, :]</code> has shape (n, m, d).</li>
<li><code>softmax(S)</code>: softmax over the <b>last</b> axis of an array of any shape. Subtract the max over the last axis first for stability (use <code>keepdims=True</code>).</li>
<li><code>attention(Q, K, V)</code>: for shapes (B, T, D), (B, S, D), (B, S, E), return <code>softmax(scores) @ V</code> with scores \(=QK^\top/\sqrt D\) computed by <code>np.einsum('btd,bsd-&gt;bts', Q, K)</code>. Output shape (B, T, E).</li></ul>''',
'''
import numpy as np

def pairwise_sq_dists(X, Y):
    pass

def softmax(S):
    pass

def attention(Q, K, V):
    pass
''', '''
import numpy as np

def pairwise_sq_dists(X, Y):
    D = np.asarray(X, dtype=float)[:, None, :] - np.asarray(Y, dtype=float)[None, :, :]
    return np.sum(D**2, axis=-1)

def softmax(S):
    S = np.asarray(S, dtype=float)
    E = np.exp(S - S.max(axis=-1, keepdims=True))
    return E / E.sum(axis=-1, keepdims=True)

def attention(Q, K, V):
    d = Q.shape[-1]
    scores = np.einsum('btd,bsd->bts', Q, K) / np.sqrt(d)
    return softmax(scores) @ V
''', [('distances', 'import numpy as np\nD = pairwise_sq_dists(np.array([[0., 0.], [1., 1.]]), np.array([[3., 4.], [1., 0.], [0., 0.]]))\nassert D.shape == (2, 3), f"shape should be (2, 3), got {D.shape}"\nassert np.allclose(D, [[25, 1, 0], [13, 1, 2]]), f"got {D}"'),
      ('distances vs loops', 'import numpy as np\nrng = np.random.default_rng(26)\nX = rng.normal(size=(7, 4)); Y = rng.normal(size=(5, 4))\nref = np.array([[np.sum((x - y)**2) for y in Y] for x in X])\nassert np.allclose(pairwise_sq_dists(X, Y), ref)'),
      ('softmax rows sum to 1, any shape, stable', 'import numpy as np\nS = np.random.default_rng(27).normal(size=(2, 3, 5)) * 50 + 1000\nP = softmax(S)\nassert P.shape == S.shape and np.all(np.isfinite(P)), "keep the shape; no overflow for big inputs"\nassert np.allclose(P.sum(axis=-1), 1), "each slice along the last axis must sum to 1"\nassert np.allclose(softmax(np.array([0., np.log(3)])), [0.25, 0.75])'),
      ('attention shape and values', 'import numpy as np\nrng = np.random.default_rng(28)\nQ = rng.normal(size=(2, 5, 8)); K = rng.normal(size=(2, 6, 8)); V = rng.normal(size=(2, 6, 3))\nO = attention(Q, K, V)\nassert O.shape == (2, 5, 3), f"expected (2, 5, 3), got {O.shape}"\nS = Q[1] @ K[1].T / np.sqrt(8); W = np.exp(S - S.max(1, keepdims=True)); W /= W.sum(1, keepdims=True)\nassert np.allclose(O[1], W @ V[1]), "batch item 1 does not match a direct computation"')])

# ---------------- Chapter 12 ----------------
prob('linear-algebra-2-ch12a', 'ch12', 'A LoRA layer',
 r'''<p>Implement a LoRA-adapted linear layer. Inputs come as a batch <code>X</code> of shape (n, k) (one row per example); the frozen weight <code>W0</code> has shape (d, k), <code>B</code> is (d, r) and <code>A</code> is (r, k).</p>
<ul><li><code>lora_forward(X, W0, A, B, alpha)</code>: return \(XW_0^\top + \frac{\alpha}{r}(XA^\top)B^\top\), shape (n, d). Compute the low-rank path as <code>(X @ A.T) @ B.T</code>, never forming \(BA\).</li>
<li><code>merge(W0, A, B, alpha)</code>: the merged weight \(W_0+\frac{\alpha}{r}BA\).</li>
<li><code>lora_params(d, k, r)</code>: the number of trainable parameters, \(r(d+k)\).</li></ul>''',
'''
import numpy as np

def lora_forward(X, W0, A, B, alpha):
    pass

def merge(W0, A, B, alpha):
    pass

def lora_params(d, k, r):
    pass
''', '''
import numpy as np

def lora_forward(X, W0, A, B, alpha):
    r = A.shape[0]
    return X @ W0.T + (alpha / r) * ((X @ A.T) @ B.T)

def merge(W0, A, B, alpha):
    return W0 + (alpha / A.shape[0]) * (B @ A)

def lora_params(d, k, r):
    return r * (d + k)
''', [('parameter count', 'assert lora_params(4096, 4096, 8) == 65536 and lora_params(1024, 1024, 4) == 8192'),
      ('B = 0 gives the pretrained layer', 'import numpy as np\nrng = np.random.default_rng(29)\nX = rng.normal(size=(5, 6)); W0 = rng.normal(size=(4, 6)); A = rng.normal(size=(2, 6)); B = np.zeros((4, 2))\nassert np.allclose(lora_forward(X, W0, A, B, 16), X @ W0.T), "with B = 0 the output must equal X W0^T"'),
      ('matches the merged weight', 'import numpy as np\nrng = np.random.default_rng(30)\nX = rng.normal(size=(5, 6)); W0 = rng.normal(size=(4, 6)); A = rng.normal(size=(3, 6)); B = rng.normal(size=(4, 3))\nY = lora_forward(X, W0, A, B, 6)\nassert Y.shape == (5, 4), f"output shape should be (5, 4), got {Y.shape}"\nassert np.allclose(Y, X @ merge(W0, A, B, 6).T), "forward pass and merged weight disagree"'),
      ('scaling alpha / r', 'import numpy as np\nW0 = np.zeros((2, 2)); A = np.array([[1., 0.], [0., 1.]]); B = np.eye(2)\nassert np.allclose(merge(W0, A, B, 4), 2 * np.eye(2)), "alpha / r = 4 / 2 = 2"'),
      ('update has rank at most r', 'import numpy as np\nrng = np.random.default_rng(31)\nW0 = rng.normal(size=(30, 20)); A = rng.normal(size=(3, 20)); B = rng.normal(size=(30, 3))\nassert np.linalg.matrix_rank(merge(W0, A, B, 3) - W0) == 3')])

prob('linear-algebra-2-ch12b', 'ch12', 'Fill in missing ratings with alternating least squares',
 r'''<p><code>R</code> is a (users × items) ratings array and <code>mask</code> a boolean array of the same shape, <code>True</code> where a rating was observed. Write <code>als(R, mask, k, lam=0.1, iters=30, seed=0)</code> returning <code>(U, V)</code> of shapes (users, k) and (items, k), so that <code>U @ V.T</code> approximates the observed ratings.</p>
<p>Start from small random values (<code>np.random.default_rng(seed).normal(scale=0.1, size=...)</code>). Then repeat <code>iters</code> times:</p>
<ul><li>for each user \(i\): with \(V_i\) = rows of <code>V</code> for the items user \(i\) rated and \(\mathbf r_i\) their ratings, set \(\mathbf u_i\) to the solution of \((V_i^\top V_i+\lambda I)\mathbf u=V_i^\top\mathbf r_i\);</li>
<li>for each item \(j\): the same with the roles swapped.</li></ul>
<p>Use only the observed entries: never treat a missing rating as 0.</p>''',
'''
import numpy as np

def als(R, mask, k, lam=0.1, iters=30, seed=0):
    R = np.asarray(R, dtype=float); mask = np.asarray(mask, dtype=bool)
    m, n = R.shape
    rng = np.random.default_rng(seed)
    U = rng.normal(scale=0.1, size=(m, k)); V = rng.normal(scale=0.1, size=(n, k))
    # alternate: solve for each row of U, then each row of V
    return U, V
''', '''
import numpy as np

def als(R, mask, k, lam=0.1, iters=30, seed=0):
    R = np.asarray(R, dtype=float); mask = np.asarray(mask, dtype=bool)
    m, n = R.shape
    rng = np.random.default_rng(seed)
    U = rng.normal(scale=0.1, size=(m, k)); V = rng.normal(scale=0.1, size=(n, k))
    I = lam * np.eye(k)
    for _ in range(iters):
        for i in range(m):
            Vi = V[mask[i]]
            U[i] = np.linalg.solve(Vi.T @ Vi + I, Vi.T @ R[i, mask[i]])
        for j in range(n):
            Uj = U[mask[:, j]]
            V[j] = np.linalg.solve(Uj.T @ Uj + I, Uj.T @ R[mask[:, j], j])
    return U, V
''', [('fits the observed ratings', 'import numpy as np\nrng = np.random.default_rng(32)\nTU = rng.uniform(0, 1.5, (25, 2)); TV = rng.uniform(0, 1.5, (18, 2)); R = TU @ TV.T\nmask = rng.random(R.shape) < 0.6\nU, V = als(R * mask, mask, 2, lam=0.01, iters=40)\nassert U.shape == (25, 2) and V.shape == (18, 2), "U is (users, k), V is (items, k)"\nrmse = np.sqrt(np.mean((U @ V.T - R)[mask]**2))\nassert rmse < 0.05, f"RMSE on observed ratings is {rmse:.3f}; it should be tiny for exact rank-2 data"'),
      ('predicts the missing ratings', 'import numpy as np\nrng = np.random.default_rng(33)\nTU = rng.uniform(0, 1.5, (25, 2)); TV = rng.uniform(0, 1.5, (18, 2)); R = TU @ TV.T\nmask = rng.random(R.shape) < 0.6\nU, V = als(np.where(mask, R, 0), mask, 2, lam=0.01, iters=40)\nrmse = np.sqrt(np.mean((U @ V.T - R)[~mask]**2))\nassert rmse < 0.15, f"RMSE on held-out ratings is {rmse:.3f}: did you use only observed entries?"'),
      ('missing entries are not zeros', 'import numpy as np\nR = np.array([[5., 0.], [5., 5.], [5., 5.]]); mask = np.array([[True, False], [True, True], [True, True]])\nU, V = als(R, mask, 1, lam=0.01, iters=50)\nassert (U @ V.T)[0, 1] > 4, "user 0 should be predicted to like item 1 (everyone else gives it 5); the 0 is just a missing entry"')])
