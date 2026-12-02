"""Final tests for Module 5: Linear Algebra II. Correct option first; the page shuffles.
A question: ch (= chs[0]), chs, kind ('single' or 'multi'), stem, opts (exactly 4), exp."""
def Q(chs, kind, stem, opts, exp):
    return dict(ch=chs[0], chs=chs, kind=kind, stem=stem, opts=opts, exp=exp)

def C(id, kind, chs, title, prompt, starter, solution, tests):
    return dict(id=id, kind=kind, chs=chs, title=title, prompt=prompt, starter=starter.strip('\n') + '\n',
                solution=solution.strip('\n') + '\n', tests=[dict(name=n, code=c.strip('\n')) for n, c in tests])

S, M = 'single', 'multi'

# =====================================================================================================
T1 = [
  Q(['ch1'], S, r'Which vector is orthogonal to \((1, 2, 3)\)?', [r'\((3, 0, -1)\)', r'\((2, 1, 0)\)', r'\((0, 1, 1)\)', r'\((1, -1, 1)\)'],
    r'\(3+0-3=0\). The others give dot products 4, 5 and 2.'),
  Q(['ch1'], S, r'\(Q\) is a square orthogonal matrix. What is \(Q^{-1}\)?', [r'\(Q^\top\)', r'\(Q\)', r'\(-Q\)', r'It depends on \(\det Q\)'],
    r'\(Q^\top Q=I\) says exactly that \(Q^\top\) undoes \(Q\). (\(Q^{-1}=Q\) only for symmetric orthogonal matrices such as reflections.)'),
  Q(['ch2'], S, r'Project \(\mathbf b=(1,3)\) onto the line through \(\mathbf a=(1,1)\).', [r'\((2,2)\)', r'\((4,4)\)', r'\((1,1)\)', r'\((0.5,1.5)\)'],
    r'\(\mathbf a\cdot\mathbf b/\mathbf a\cdot\mathbf a = 4/2=2\), so \(\mathbf p=2(1,1)\). The error \((-1,1)\) is perpendicular to \((1,1)\) ✓. (4, 4) forgets to divide by \(\mathbf a\cdot\mathbf a\).'),
  Q(['ch2'], S, r'Fit \(y=mt\) (a line through the origin) by least squares to the points \((1,2)\) and \((2,3)\). What is \(m\)?', ['1.6', '1.5', '2', '5/3'],
    r'\(A\) is the column \((1,2)\), so \(m=\frac{A^\top\mathbf y}{A^\top A}=\frac{1\cdot2+2\cdot3}{1+4}=8/5\).'),
  Q(['ch3'], S, r'Gram–Schmidt on \(\mathbf a_1=(1,1)\), \(\mathbf a_2=(0,2)\). What is \(\mathbf v_2\) (before normalising)?', [r'\((-1, 1)\)', r'\((0, 2)\)', r'\((1, -1)\)', r'\((-\tfrac12, \tfrac32)\)'],
    r'\(\mathbf q_1=\tfrac1{\sqrt2}(1,1)\), \(\mathbf q_1\cdot\mathbf a_2=\sqrt2\), so \(\mathbf v_2=(0,2)-\sqrt2\cdot\tfrac1{\sqrt2}(1,1)=(-1,1)\). Check: \(\mathbf v_2\cdot\mathbf a_1=0\) ✓.'),
  Q(['ch3'], S, r'\(A=QR\) is 3×3 and \(R\) has diagonal \(2,\ 3,\ 0.5\). What is \(|\det A|\)?', ['3', '5.5', '6', '1'],
    r'\(|\det Q|=1\) and \(\det R\) is the product of its diagonal: \(2\cdot3\cdot0.5=3\).'),
  Q(['ch4'], S, r'What are the eigenvalues of the symmetric matrix \(\begin{bmatrix}3&4\\4&-3\end{bmatrix}\)?', ['5 and −5', '3 and −3', '7 and −1', '4 and −4'],
    r'Trace 0 and determinant \(-9-16=-25\): \(\lambda^2=25\). (It is 5 times a reflection.)'),
  Q(['ch4'], S, r'A symmetric 3×3 matrix has eigenvalues 2, 2 and 5. How many mutually orthogonal eigenvectors can you choose?', ['3', '2', '1', 'It depends on the matrix'],
    r'The spectral theorem always gives a full orthonormal eigenbasis. The repeated eigenvalue 2 has a whole plane of eigenvectors, and you can pick two perpendicular ones inside it.'),
  Q(['ch5'], S, 'Which matrix is positive definite?', [r'\(\begin{bmatrix}2&1\\1&1\end{bmatrix}\)', r'\(\begin{bmatrix}1&2\\2&1\end{bmatrix}\)', r'\(\begin{bmatrix}0&1\\1&0\end{bmatrix}\)', r'\(\begin{bmatrix}-1&0\\0&2\end{bmatrix}\)'],
    r'First: \(a=2&gt;0\), \(\det=1&gt;0\). Second: \(\det=-3\). Third: eigenvalues \(\pm1\). Fourth: a negative diagonal entry means \(q(\mathbf e_1)&lt;0\).'),
  Q(['ch5'], S, r'What is the smallest value of \(q=3x^2+2xy+3y^2\) on the unit circle \(x^2+y^2=1\)?', ['2', '3', '4', '1'],
    r'\(S=\begin{bmatrix}3&1\\1&3\end{bmatrix}\) has eigenvalues 4 and 2. On unit vectors \(q\) ranges between them, with the minimum 2 at \(\tfrac1{\sqrt2}(1,-1)\).'),
  Q(['ch6'], S, r'What are the singular values of \(\begin{bmatrix}0&3\\-2&0\end{bmatrix}\)?', ['3 and 2', '3 and −2', '0 and 0', '9 and 4'],
    r'\(A^\top A=\begin{bmatrix}4&0\\0&9\end{bmatrix}\), so \(\sigma=3,2\). The matrix sends \(\mathbf e_2\) to length 3 and \(\mathbf e_1\) to length 2.'),
  Q(['ch6'], S, r'A 3×3 matrix has singular values \(5, 0, 0\). What is its rank?', ['1', '3', '0', '5'],
    'Rank = number of nonzero singular values.'),
  Q(['ch7'], S, r'\(A\) has singular values 10, 5, 2, 1. What is the Frobenius error of its best rank-2 approximation?', [r'\(\sqrt5\)', '2', '3', '5'],
    r'Eckart–Young: \(\sqrt{2^2+1^2}=\sqrt5\approx2.24\). (2 is the spectral-norm error.)'),
  Q(['ch8'], S, 'A covariance matrix has eigenvalues 9 and 1. What fraction of the variance does PC1 explain?', ['90%', '75%', '81%', '9%'],
    r'\(9/(9+1)\). The eigenvalues of the covariance matrix are already variances, so they are not squared again.'),
  Q(['ch9'], S, r'What is the pseudoinverse of \(\begin{bmatrix}0&0\\0&4\end{bmatrix}\)?', [r'\(\begin{bmatrix}0&0\\0&0.25\end{bmatrix}\)', r'\(\begin{bmatrix}0&0\\0&4\end{bmatrix}\)', r'\(\begin{bmatrix}1&0\\0&0.25\end{bmatrix}\)', 'It has none'],
    'Invert the nonzero stretch, keep the zero at zero.'),
  Q(['ch10'], S, r'What is the condition number of \(\begin{bmatrix}4&0\\0&0.5\end{bmatrix}\)?', ['8', '2', '3.5', '0.125'],
    r'\(\sigma_{\max}/\sigma_{\min}=4/0.5=8\).'),
  Q(['ch11'], S, 'What is the shape of an array of shape (3, 1, 5) plus one of shape (4, 1)?', ['(3, 4, 5)', 'error', '(3, 4, 1)', '(4, 3, 5)'],
    'Right-align: (3, 1, 5) and (·, 4, 1). Axis by axis: 3 vs missing → 3; 1 vs 4 → 4; 5 vs 1 → 5.'),
  Q(['ch12'], S, r'A rank-20 factorization of a 1000×500 ratings matrix stores how many numbers in \(U\) and \(V\)?', ['30,000', '500,000', '20,000', '10,000'],
    r'\(20\cdot(1000+500)=30{,}000\), versus 500,000 entries.'),
  # ---- multi ----
  Q(['ch2', 'ch3'], M, r'For least squares with \(A=QR\), you have \(R=\begin{bmatrix}2&1\\0&1\end{bmatrix}\) and \(Q^\top\mathbf b=(4,1)\). What is \(\hat{\mathbf x}\)?', [r'\((1.5,\ 1)\)', r'\((2,\ 1)\)', r'\((4,\ 1)\)', r'\((1,\ 1.5)\)'],
    r'Solve \(R\hat{\mathbf x}=Q^\top\mathbf b\) by back-substitution: \(x_2=1\), then \(2x_1+1=4\), \(x_1=1.5\).'),
  Q(['ch4', 'ch5'], M, r'\(S=Q\,\mathrm{diag}(3,-1)\,Q^\top\) with \(Q\) orthogonal. What is the graph of \(q(\mathbf x)=\mathbf x^\top S\mathbf x\)?', [r'A saddle: up along \(\mathbf q_1\), down along \(\mathbf q_2\)', 'A bowl, since the trace is positive', 'A dome', r'A trough, flat along \(\mathbf q_2\)'],
    r"In eigen-coordinates \(q=3c_1^2-c_2^2\): indefinite. A positive trace doesn't make a matrix positive definite."),
  Q(['ch6', 'ch10'], M, r'A square matrix has singular values 8, 2 and 0.5. What are \(\|A\|_2\) and \(\kappa(A)\)?', [r'\(\|A\|_2=8\), \(\kappa=16\)', r'\(\|A\|_2=8\), \(\kappa=4\)', r'\(\|A\|_2=10.5\), \(\kappa=16\)', r'\(\|A\|_2=8\), \(\kappa=8\)'],
    r'The spectral norm is \(\sigma_1=8\) and \(\kappa=\sigma_1/\sigma_n=8/0.5=16\).'),
  Q(['ch7', 'ch8'], M, r'Centred data has singular values 6, 3, 1. You keep 1 principal component. What is the total squared reconstruction error?', ['10', '1', '45', '4'],
    r'PCA reconstruction is the best rank-1 approximation of \(X_c\), so the squared Frobenius error is \(3^2+1^2=10\).'),
  Q(['ch9', 'ch2'], M, r'\(A\) is tall with independent columns. How does \(A^+\mathbf b\) compare with the normal-equations solution of \(A^\top A\mathbf x=A^\top\mathbf b\)?', ['They are equal', r'\(A^+\mathbf b\) is shorter', r'\(A^+\mathbf b\) has a smaller residual', 'Only one of them exists'],
    r'With independent columns \(A^+=(A^\top A)^{-1}A^\top\) and the least-squares solution is unique, so both give it.'),
  Q(['ch11', 'ch12'], M, r'A batch <code>X</code> has shape (32, 512). LoRA factors: <code>A</code> is (8, 512) and <code>B</code> is (1024, 8). What is the shape of <code>(X @ A.T) @ B.T</code>?', ['(32, 1024)', '(32, 8)', '(1024, 512)', 'error'],
    '(32, 512) @ (512, 8) → (32, 8); then (32, 8) @ (8, 1024) → (32, 1024). The 8-wide bottleneck is never expanded into a 1024×512 matrix.'),
]

T1_CODE = [
  C('linear-algebra-2-t1a', S, ['ch3'], 'An orthonormal basis that skips redundant vectors',
    r'''<p>Write <code>orthonormal_basis(A, tol=1e-10)</code>: run (modified) Gram–Schmidt on the columns of <code>A</code> in order, but <b>skip</b> any column whose leftover \(|\mathbf v_j|\) is \(\le\) <code>tol</code> (it was in the span of earlier columns). Return a matrix whose columns are the orthonormal vectors kept. Its number of columns is the rank of <code>A</code>. Don't use <code>np.linalg.qr</code> or <code>svd</code>.</p>''',
    '''
import numpy as np

def orthonormal_basis(A, tol=1e-10):
    pass
''', '''
import numpy as np

def orthonormal_basis(A, tol=1e-10):
    A = np.asarray(A, dtype=float)
    qs = []
    for j in range(A.shape[1]):
        v = A[:, j].copy()
        for q in qs:
            v = v - (q @ v) * q
        n = np.linalg.norm(v)
        if n > tol:
            qs.append(v / n)
    return np.column_stack(qs) if qs else np.zeros((A.shape[0], 0))
''', [('independent columns', 'import numpy as np\nQ = orthonormal_basis(np.array([[1., 0.], [1., 2.]]))\nassert Q.shape == (2, 2) and np.allclose(Q.T @ Q, np.eye(2))\nassert np.allclose(Q[:, 1], np.array([-1, 1]) / 2**0.5), f"q2 should be (-1,1)/sqrt2, got {Q[:,1]}"'),
      ('skips a dependent column', 'import numpy as np\nA = np.array([[1., 2., 0.], [0., 0., 1.], [1., 2., 1.]])\nQ = orthonormal_basis(A)\nassert Q.shape == (3, 2), f"column 2 = 2 * column 1, so keep 2 vectors; got {Q.shape[1]}"\nassert np.allclose(Q.T @ Q, np.eye(2))'),
      ('spans the same space', 'import numpy as np\nrng = np.random.default_rng(40)\nA = rng.normal(size=(6, 3)) @ rng.normal(size=(3, 5))\nQ = orthonormal_basis(A, tol=1e-8)\nassert Q.shape[1] == 3, "rank is 3"\nassert np.allclose(Q @ (Q.T @ A), A), "every column of A must lie in the span of Q"')]),
  C('linear-algebra-2-t1b', M, ['ch2', 'ch3'], 'Polynomial regression with QR',
    r'''<p>Fit a polynomial \(y\approx c_0+c_1t+\dots+c_dt^d\) by least squares. Write <code>polyfit_qr(t, y, deg)</code>:</p>
<ol><li>build the \(n\times(d+1)\) matrix \(A\) with columns \(1, t, t^2, \dots, t^d\) (<code>np.vander(t, deg + 1, increasing=True)</code> does it);</li>
<li>take <code>Q, R = np.linalg.qr(A)</code> (thin QR);</li>
<li>solve \(R\mathbf c=Q^\top\mathbf y\) (<code>np.linalg.solve</code> is fine).</li></ol>
<p>Return the coefficients \(c_0,\dots,c_d\), lowest power first. Don't form \(A^\top A\).</p>''',
    '''
import numpy as np

def polyfit_qr(t, y, deg):
    pass
''', '''
import numpy as np

def polyfit_qr(t, y, deg):
    A = np.vander(np.asarray(t, dtype=float), deg + 1, increasing=True)
    Q, R = np.linalg.qr(A)
    return np.linalg.solve(R, Q.T @ np.asarray(y, dtype=float))
''', [('line through Strang\'s points', 'import numpy as np\nc = polyfit_qr([0, 1, 2], [6, 0, 0], 1)\nassert np.allclose(c, [5, -3]), f"expected [5, -3], got {c}"'),
      ('exact quadratic', 'import numpy as np\nt = np.linspace(-2, 2, 9)\nc = polyfit_qr(t, 1 - 2*t + 0.5*t**2, 2)\nassert np.allclose(c, [1, -2, 0.5]), f"got {c}"'),
      ('matches lstsq on noisy data', 'import numpy as np\nrng = np.random.default_rng(41)\nt = np.linspace(0, 1, 50); y = np.sin(3*t) + rng.normal(0, 0.05, 50)\nA = np.vander(t, 4, increasing=True)\nassert np.allclose(polyfit_qr(t, y, 3), np.linalg.lstsq(A, y, rcond=None)[0])')]),
]

# =====================================================================================================
T2 = [
  Q(['ch1'], S, r'With the orthonormal basis \(\mathbf q_1=(0,1)\), \(\mathbf q_2=(-1,0)\), what are the coordinates of \(\mathbf x=(3,5)\)?', ['(5, −3)', '(3, 5)', '(−3, 5)', '(5, 3)'],
    r'\(c_1=\mathbf q_1\cdot\mathbf x=5\), \(c_2=\mathbf q_2\cdot\mathbf x=-3\). Check: \(5(0,1)-3(-1,0)=(3,5)\) ✓.'),
  Q(['ch1'], S, r'\(\mathbf q_1,\mathbf q_2,\mathbf q_3\) are orthonormal. How long is \(2\mathbf q_1-3\mathbf q_2+6\mathbf q_3\)?', ['7', '5', '11', '49'],
    r'Pythagoras: \(\sqrt{4+9+36}=\sqrt{49}=7\). (49 is the squared length.)'),
  Q(['ch2'], S, 'What eigenvalues can a projection matrix have?', ['Only 0 and 1', 'Only 1', 'Any value between 0 and 1', 'Only −1 and 1'],
    r'\(P^2=P\) means \(\lambda^2=\lambda\), so \(\lambda\in\{0,1\}\): vectors in the subspace are kept, perpendicular ones are killed. (±1 is a reflection.)'),
  Q(['ch2'], S, r'Project \((1,2,3)\) onto the \(xy\)-plane (the span of \(\mathbf e_1,\mathbf e_2\)).', ['(1, 2, 0)', '(0, 0, 3)', '(1, 2, 3)', '(0.5, 1, 0)'],
    r'With orthonormal columns \(\mathbf e_1,\mathbf e_2\), \(\mathbf p=(\mathbf e_1\cdot\mathbf b)\mathbf e_1+(\mathbf e_2\cdot\mathbf b)\mathbf e_2\). The error (0, 0, 3) is perpendicular to the plane.'),
  Q(['ch3'], S, 'Why do numerical libraries prefer modified Gram–Schmidt (or Householder) to the textbook version?', ['Rounding errors make the textbook version lose orthogonality', 'The textbook version gives a different span', 'The modified version needs fewer columns', 'The textbook version only works in 2D'],
    r"In exact arithmetic they agree. In floating point, classical Gram–Schmidt lets rounding errors accumulate so the computed \(\mathbf q\)'s drift away from perpendicular."),
  Q(['ch3'], S, r'\(A\) already has orthonormal columns. What does Gram–Schmidt give for \(R\) in \(A=QR\)?', [r'\(I\)', r'\(A\)', r'\(A^\top\)', r'\(0\)'],
    r'Each column is already a unit vector perpendicular to the previous ones, so nothing is subtracted (\(r_{ij}=0\)) and \(r_{jj}=1\).'),
  Q(['ch4'], S, r'What are the eigenvalues of \(\begin{bmatrix}1&2\\2&4\end{bmatrix}\)?', ['5 and 0', '1 and 4', '3 and 2', '5 and 1'],
    r'Trace 5, determinant 0. It is the rank-one matrix \((1,2)(1,2)^\top\).'),
  Q(['ch4'], S, r'A symmetric matrix has eigenvalues 4 and 0.5. What are the eigenvalues of \(S^{-1}\)?', ['0.25 and 2', '4 and 0.5', '−4 and −0.5', '16 and 0.25'],
    r'\(S^{-1}=Q\Lambda^{-1}Q^\top\): same eigenvectors, reciprocal eigenvalues.'),
  Q(['ch5'], S, r'For which \(c\) is \(\begin{bmatrix}4&2\\2&c\end{bmatrix}\) positive definite?', [r'\(c&gt;1\)', r'\(c&gt;0\)', r'\(c&gt;2\)', r'\(c&gt;4\)'],
    r'\(a=4&gt;0\) and \(\det=4c-4&gt;0\iff c&gt;1\).'),
  Q(['ch5'], S, r'What is the Cholesky factor \(L\) of \(\begin{bmatrix}4&2\\2&5\end{bmatrix}\)?', [r'\(\begin{bmatrix}2&0\\1&2\end{bmatrix}\)', r'\(\begin{bmatrix}2&0\\2&1\end{bmatrix}\)', r'\(\begin{bmatrix}4&0\\2&5\end{bmatrix}\)', r'\(\begin{bmatrix}2&1\\0&2\end{bmatrix}\)'],
    r'\(LL^\top=\begin{bmatrix}4&2\\2&1+4\end{bmatrix}\) ✓. The last option is \(L^\top\), which is upper triangular.'),
  Q(['ch6'], S, r'What is \(\|A\|_2\) for \(A=\begin{bmatrix}0&6\\0&0\end{bmatrix}\)?', ['6', '0', '36', '3'],
    r'It sends \(\mathbf e_2\) to \((6,0)\): a stretch by 6, and nothing stretches more. Eigenvalues (both 0) miss this.'),
  Q(['ch6'], S, r'A matrix has singular values 3 and 4. What is its Frobenius norm?', ['5', '7', '4', '25'],
    r'\(\|A\|_F=\sqrt{\sum\sigma_i^2}=\sqrt{9+16}\).'),
  Q(['ch7'], S, 'Singular values 4 and 3. What fraction of the energy does the best rank-1 approximation keep?', ['64%', '57%', '75%', '80%'],
    r'\(16/(16+9)=0.64\). (4/7 ≈ 57% uses unsquared values.)'),
  Q(['ch8'], S, r'101 centred data points have \(\sigma_1=20\). What is the variance along PC1?', ['4', '3.96', '20', '400'],
    r'\(\sigma_1^2/(n-1)=400/100=4\).'),
  Q(['ch9'], S, r'What is the pseudoinverse of the 2×1 matrix \(A=\begin{bmatrix}3\\4\end{bmatrix}\)?', [r'\(\begin{bmatrix}0.12&0.16\end{bmatrix}\)', r'\(\begin{bmatrix}3&4\end{bmatrix}\)', r'\(\begin{bmatrix}1/3&1/4\end{bmatrix}\)', r'\(\begin{bmatrix}0.6&0.8\end{bmatrix}\)'],
    r'\(A^+=(A^\top A)^{-1}A^\top=\tfrac1{25}(3,4)\). Check \(A^+A=(9+16)/25=1\) ✓. (1/3, 1/4) gives \(A^+A=2\).'),
  Q(['ch10'], S, r'For every vector \(\mathbf x\), which ordering always holds?', [r'\(\|\mathbf x\|_\infty\le\|\mathbf x\|_2\le\|\mathbf x\|_1\)', r'\(\|\mathbf x\|_1\le\|\mathbf x\|_2\le\|\mathbf x\|_\infty\)', r'\(\|\mathbf x\|_2\le\|\mathbf x\|_\infty\le\|\mathbf x\|_1\)', 'They are always equal'],
    r"For (3, −4): 4 ≤ 5 ≤ 7. The largest entry can't exceed the Euclidean length, which can't exceed the sum of absolute values."),
  Q(['ch11'], S, r"What does <code>np.einsum('ij,ij-&gt;', A, B)</code> compute for two arrays of the same shape?", ['The sum of all entries of the element-wise product', r'The matrix product \(AB\)', r'The matrix product \(AB^\top\)', 'An error, because no letter is in the output'],
    r'Matching letters multiply entry by entry, and every letter is missing from the output, so everything is summed: \(\sum_{ij}A_{ij}B_{ij}\) (the Frobenius inner product).'),
  Q(['ch12'], S, 'In alternating least squares for matrix factorization, each half-step solves…', ['many small independent (ridge) least-squares problems', 'one eigenvalue problem', 'an SVD of the full ratings matrix', 'a nonlinear problem with no closed form'],
    'With one factor frozen, each row of the other appears linearly in the loss, so every user (or item) is a separate small ridge regression.'),
  # ---- multi ----
  Q(['ch1', 'ch6'], M, r'\(A=U\Sigma V^\top\) with \(\sigma_1=5\), \(\sigma_2=2\). How long is \(A\mathbf x\) for \(\mathbf x=3\mathbf v_1+4\mathbf v_2\)?', ['17', '23', '25', '5'],
    r"\(A\mathbf x=15\mathbf u_1+8\mathbf u_2\) and the \(\mathbf u\)'s are orthonormal, so \(|A\mathbf x|=\sqrt{225+64}=17\)."),
  Q(['ch4', 'ch6'], M, r'What are the singular values of the symmetric PD matrix \(\begin{bmatrix}2&1\\1&2\end{bmatrix}\)?', ['3 and 1', '2 and 2', '9 and 1', r'\(\sqrt3\) and 1'],
    r'For symmetric matrices \(\sigma_i=|\lambda_i|\), and here \(\lambda=3,1\); the SVD is the spectral decomposition.'),
  Q(['ch5', 'ch10'], M, r'A loss near its minimum has Hessian eigenvalues 100 and 1. What are its condition number and the ratio of the long to the short axis of its elliptical contours?', [r'\(\kappa=100\), axis ratio 10', r'\(\kappa=10\), axis ratio 100', r'\(\kappa=100\), axis ratio 100', r'\(\kappa=10\), axis ratio 10'],
    r'\(\kappa=\lambda_{\max}/\lambda_{\min}=100\). Contour semi-axes go like \(1/\sqrt\lambda\), so their ratio is \(\sqrt{100}=10\). Gradient descent zig-zags across the narrow direction.'),
  Q(['ch8', 'ch1'], M, r'You keep all principal components of 2-D data. A centred point is \((3,4)\). What is the sum of its squared scores?', ['25', '7', '5', 'It depends on the components'],
    r'With all components the scores are coordinates in an orthonormal basis, and orthonormal coordinates preserve length: \(3^2+4^2=25\).'),
  Q(['ch9', 'ch7'], M, r'\(A\) has singular values 10, 1 and \(10^{-12}\). With a cutoff of \(10^{-8}\sigma_1\), what is \(\|A^+\|_2\)?', ['1', r'\(10^{12}\)', '0.1', '10'],
    r'The tiny \(\sigma\) is treated as 0. The rest invert to 0.1 and 1, so the largest stretch of \(A^+\) is 1. Without the cutoff it would be \(10^{12}\).'),
  Q(['ch11', 'ch8'], M, r'<code>X</code> has shape (500, 3) (rows = samples). Which line correctly centres each feature?', ['<code>X - X.mean(axis=0)</code>', '<code>X - X.mean(axis=1)</code>', '<code>X - X.mean()</code>', '<code>X.T - X.mean(axis=0)</code>'],
    '<code>X.mean(axis=0)</code> has shape (3,), one mean per feature, and broadcasts across the 500 rows. <code>axis=1</code> gives (500,), which fails against (500, 3). <code>X.mean()</code> is one number for everything.'),
]

T2_CODE = [
  C('linear-algebra-2-t2a', S, ['ch5'], 'Positive definite or not? Ask Cholesky',
    r'''<p>Write <code>is_pd(S)</code> returning <code>True</code> if the symmetric matrix <code>S</code> is positive definite. Use the standard trick: try <code>np.linalg.cholesky(S)</code> and catch <code>np.linalg.LinAlgError</code>. Some numpy builds (including the one in your browser) return NaNs instead of raising, so also return <code>False</code> unless the factor is all finite with a positive diagonal (<code>np.isfinite</code>). Also return <code>False</code> if <code>S</code> is not symmetric (check with <code>np.allclose(S, S.T)</code>).</p>''',
    '''
import numpy as np

def is_pd(S):
    pass
''', '''
import numpy as np

def is_pd(S):
    S = np.asarray(S, dtype=float)
    if not np.allclose(S, S.T):
        return False
    try:
        L = np.linalg.cholesky(S)
    except np.linalg.LinAlgError:
        return False
    return bool(np.all(np.isfinite(L)) and np.all(np.diag(L) > 0))
''', [('PD examples', 'assert is_pd([[2, -1], [-1, 2]]) is True and is_pd([[4, 2], [2, 5]]) is True'),
      ('not PD', 'assert is_pd([[1, 3], [3, 1]]) is False and is_pd([[-1, 0], [0, -4]]) is False'),
      ('not symmetric', 'assert is_pd([[2, 1], [0, 2]]) is False, "non-symmetric input should return False"'),
      ('Gram matrices', 'import numpy as np\nrng = np.random.default_rng(42)\nA = rng.normal(size=(6, 3))\nassert is_pd(A.T @ A) is True, "A^T A with independent columns is PD"\nassert is_pd(-(A.T @ A)) is False, "minus a PD matrix is negative definite"')]),
  C('linear-algebra-2-t2b', M, ['ch8', 'ch4', 'ch11'], 'Whitening with the spectral theorem',
    r'''<p>"Whitening" turns data into uncorrelated features with unit variance. Write <code>whiten(X, eps=1e-12)</code> for <code>X</code> of shape (n, d):</p>
<ol><li>centre the columns (broadcasting!);</li>
<li>compute the covariance \(C=X_c^\top X_c/(n-1)\);</li>
<li>with <code>lam, Q = np.linalg.eigh(C)</code>, return \(Z = X_c\,Q\,\mathrm{diag}(1/\sqrt{\lambda+\varepsilon})\). Do the scaling by broadcasting: <code>(Xc @ Q) / np.sqrt(lam + eps)</code>.</li></ol>
<p>The result should have mean 0 and covariance \(I\).</p>''',
    '''
import numpy as np

def whiten(X, eps=1e-12):
    pass
''', '''
import numpy as np

def whiten(X, eps=1e-12):
    X = np.asarray(X, dtype=float)
    Xc = X - X.mean(axis=0)
    C = Xc.T @ Xc / (X.shape[0] - 1)
    lam, Q = np.linalg.eigh(C)
    return (Xc @ Q) / np.sqrt(lam + eps)
''', [('identity covariance', 'import numpy as np\nrng = np.random.default_rng(43)\nX = rng.normal(size=(400, 3)) @ np.array([[3., 0, 0], [1, 1, 0], [0.5, 2, 0.2]]) + 7\nZ = whiten(X)\nassert Z.shape == X.shape, "keep the shape (n, d)"\nassert np.allclose(Z.mean(0), 0, atol=1e-9), "whitened data should have mean 0"\nassert np.allclose(np.cov(Z.T), np.eye(3), atol=1e-8), "whitened data should have identity covariance"'),
      ('2-D example', 'import numpy as np\nX = np.array([[2., 1.], [-2., -1.], [1., 2.], [-1., -2.]])\nZ = whiten(X)\nassert np.allclose(np.cov(Z.T), np.eye(2)), "covariance should be I"')]),
]

# =====================================================================================================
T3 = [
  Q(['ch1'], S, r'In \(\mathbb R^2\), what is the orthogonal complement of the line spanned by \((1,1)\)?', [r'the line spanned by \((1,-1)\)', r'the line spanned by \((1,1)\)', r'only the zero vector', r'the whole plane'],
    r'Every vector perpendicular to (1, 1) is a multiple of (1, −1). Dimensions add up: 1 + 1 = 2.'),
  Q(['ch1'], S, 'A 3×5 matrix has rank 3. What is the dimension of its null space?', ['2', '3', '0', '5'],
    r'The row space (dimension 3) and the null space are orthogonal complements in \(\mathbb R^5\): \(3+2=5\).'),
  Q(['ch2'], S, r'Fit a constant \(y=c\) by least squares to the values 2, 4 and 9. What is \(c\)?', ['5', '4', '9', '15'],
    r'\(A\) is a column of ones: \(c=\frac{\mathbf 1\cdot\mathbf y}{\mathbf 1\cdot\mathbf 1}=15/3\), the mean. (4 is the median, which minimises absolute errors instead.)'),
  Q(['ch2'], S, r'What is the projection matrix \(P=\mathbf q\mathbf q^\top\) for the unit vector \(\mathbf q=(0.6, 0.8)\)?', [r'\(\begin{bmatrix}0.36&0.48\\0.48&0.64\end{bmatrix}\)', r'\(\begin{bmatrix}0.6&0\\0&0.8\end{bmatrix}\)', r'\(\begin{bmatrix}0.36&0\\0&0.64\end{bmatrix}\)', '1'],
    r'Outer product: \(\begin{bmatrix}0.6\\0.8\end{bmatrix}\begin{bmatrix}0.6&0.8\end{bmatrix}\). (1 is \(\mathbf q^\top\mathbf q\), the inner product.)'),
  Q(['ch3'], S, r'Gram–Schmidt on \((2,0,0)\), \((1,1,0)\), \((1,1,1)\). What is \(\mathbf q_3\)?', ['(0, 0, 1)', '(1, 1, 1)/√3', '(0, 1, 0)', '(1, 0, 0)'],
    r'\(\mathbf q_1=(1,0,0)\), \(\mathbf q_2=(0,1,0)\) (after removing the \(x\)-part of (1, 1, 0)), and removing both from (1, 1, 1) leaves (0, 0, 1).'),
  Q(['ch4'], S, r'What are the eigenvalues of \(\begin{bmatrix}2&3\\3&2\end{bmatrix}\)?', ['5 and −1', '2 and 3', '5 and 1', '6 and −1'],
    r'Trace 4, determinant \(4-9=-5\): \(\lambda=5,-1\), with eigenvectors (1, 1) and (1, −1).'),
  Q(['ch5'], S, r'Classify \(q(x,y)=x^2-y^2\).', ['indefinite (a saddle)', 'positive definite', 'positive semidefinite', 'negative definite'],
    r'\(q(1,0)=1&gt;0\) but \(q(0,1)=-1&lt;0\).'),
  Q(['ch5'], S, 'A covariance matrix is always…', ['positive semidefinite', 'positive definite', 'diagonal', 'invertible'],
    r"\(\mathbf w^\top C\mathbf w\) is the variance along \(\mathbf w\), never negative. It can be 0 (a feature that's a combination of others), so not always definite or invertible."),
  Q(['ch6'], S, 'At most how many nonzero singular values can a 4×2 matrix have?', ['2', '4', '8', '6'],
    r'Rank ≤ min(4, 2) = 2.'),
  Q(['ch6'], S, r'A 3×3 matrix has singular values 4, 2, 0.5. What is \(|\det A|\)?', ['4', '6.5', '8', '2'],
    r'\(|\det A|=\sigma_1\sigma_2\sigma_3=4\cdot2\cdot0.5\).'),
  Q(['ch7'], S, r'What is the best rank-1 approximation of \(\mathrm{diag}(5,2)\)?', [r'\(\mathrm{diag}(5,0)\)', r'\(\mathrm{diag}(2.5,2.5)\)', r'\(\mathrm{diag}(0,2)\)', r'\(\begin{bmatrix}5&2\\0&0\end{bmatrix}\)'],
    r'Its SVD is itself: \(\sigma_1=5\) with \(\mathbf u_1=\mathbf v_1=\mathbf e_1\). Keep that layer; the error is \(\sigma_2=2\).'),
  Q(['ch8'], S, 'PCA via the SVD takes the SVD of which matrix?', ['the centred data matrix', 'the raw data matrix', 'the inverse covariance matrix', 'the matrix of pairwise distances'],
    r'\(X_c=U\Sigma V^\top\) gives the principal directions (\(V\)) and variances (\(\sigma^2/(n-1)\)) without forming the covariance.'),
  Q(['ch9'], S, r'\(A\) is 2×3 with independent rows. What is \(A^+A\)?', [r'a 3×3 projection onto the row space (rank 2)', r'\(I_3\)', r'\(I_2\)', 'the zero matrix'],
    r'\(AA^+=I_2\) (right inverse), but \(A^+A\) is 3×3 with rank 2: the projection onto the row space. It kills the null space direction.'),
  Q(['ch10'], S, r'\(A=\mathrm{diag}(1,\ 10^{-4})\). Roughly how many significant digits can you lose solving \(A\mathbf x=\mathbf b\)?', ['4', '1', '8', '0'],
    r'\(\kappa=10^4\), and you lose about \(\log_{10}\kappa\) digits.'),
  Q(['ch11'], S, 'What is the shape of (8, 1, 6, 1) + (7, 1, 5)?', ['(8, 7, 6, 5)', 'error', '(8, 1, 6, 5)', '(8, 7, 1, 5)'],
    'Right-align: (8, 1, 6, 1) and (·, 7, 1, 5). Per axis: 8, max(1, 7)=7, max(6, 1)=6, max(1, 5)=5. (This is the example in the numpy docs.)'),
  Q(['ch12'], S, r'LoRA merges \(W=W_0+\frac{\alpha}{r}BA\). With \(\alpha=16\) and \(r=8\), what multiplies \(BA\)?', ['2', '16', '0.5', '128'],
    r'\(\alpha/r=16/8=2\).'),
  Q(['ch7'], S, 'How many numbers does a rank-10 SVD approximation of a 1000×1000 matrix need (including the singular values)?', ['20,010', '20,000', '1,000,000', '10,010'],
    r'\(k(m+n+1)=10\cdot2001\).'),
  # ---- multi ----
  Q(['ch2', 'ch10'], M, r'\(\kappa(A)=10^4\). Solving least squares through the normal equations \(A^\top A\hat{\mathbf x}=A^\top\mathbf b\) can lose about how many digits?', ['8', '4', '2', '16'],
    r'\(\kappa(A^\top A)=\kappa(A)^2=10^8\). QR or the SVD work with \(A\) itself and lose only about 4.'),
  Q(['ch3', 'ch6'], M, r'\(A=QR\) with \(Q\) having orthonormal columns. How do the singular values of \(R\) compare with those of \(A\)?', ['They are the same', 'They are the squares', 'They are the reciprocals', 'R has only ones'],
    r'\(A^\top A=R^\top Q^\top QR=R^\top R\), so \(A\) and \(R\) have the same singular values. Multiplying by a matrix with orthonormal columns never changes lengths.'),
  Q(['ch5', 'ch8'], M, 'Feature 3 of a dataset is always feature 1 + feature 2. What can you say?', ['The covariance is only semidefinite and the smallest PCA variance is 0', 'The covariance is positive definite', 'PCA cannot be run', 'All principal variances are equal'],
    r'The direction \(\mathbf w=(1,1,-1)\) has zero variance: \(\mathbf w^\top C\mathbf w=0\). So \(C\) has eigenvalue 0 (PSD, not PD), and PCA finds that direction with variance 0.'),
  Q(['ch6', 'ch9'], M, r'\(A\) has singular values 4, 0.5 and 0. What is \(\|A^+\|_2\)?', ['2', '0.25', '4', r'\(\infty\)'],
    r'\(A^+\) has singular values \(1/0.5=2\), \(1/4=0.25\) and 0. Its largest is 2: the weakest nonzero direction of \(A\) becomes the strongest of \(A^+\).'),
  Q(['ch7', 'ch12'], M, 'You replace a trained 2048×2048 layer with its rank-128 SVD, stored as two thin layers. What fraction of the parameters remains?', ['1/8', '1/16', '1/4', '1/128'],
    r'\(2\cdot2048\cdot128/2048^2=256/2048=1/8\). By Eckart–Young this is the most accurate rank-128 replacement in Frobenius norm.'),
  Q(['ch11', 'ch4'], M, r'<code>Q</code> is (n, n) with orthonormal eigenvectors as columns and <code>lam</code> is (n,). Which expression computes \(Q\,\mathrm{diag}(\boldsymbol\lambda)\,Q^\top\)?', ['<code>(Q * lam) @ Q.T</code>', '<code>(Q @ lam) @ Q.T</code>', '<code>Q.T * lam @ Q</code>', '<code>(lam[:, None] * Q) @ Q.T</code>'],
    r'<code>Q * lam</code> broadcasts (n, n) with (n,) along the last axis, scaling column \(j\) by \(\lambda_j\), which is \(Q\,\mathrm{diag}(\boldsymbol\lambda)\). <code>lam[:, None] * Q</code> scales rows instead (\(\mathrm{diag}(\boldsymbol\lambda)Q\)).'),
]

T3_CODE = [
  C('linear-algebra-2-t3a', S, ['ch7'], 'Denoise a low-rank signal',
    r'''<p>A clean signal matrix is low-rank, and noise spreads over all singular values. Write <code>denoise(M, k)</code> that returns the best rank-\(k\) approximation of <code>M</code> (truncated SVD), and <code>choose_k(M, frac)</code> returning the smallest \(k\) whose singular values keep at least the fraction <code>frac</code> of \(\sum\sigma_i^2\).</p>''',
    '''
import numpy as np

def denoise(M, k):
    pass

def choose_k(M, frac):
    pass
''', '''
import numpy as np

def denoise(M, k):
    U, s, Vt = np.linalg.svd(np.asarray(M, dtype=float), full_matrices=False)
    return (U[:, :k] * s[:k]) @ Vt[:k]

def choose_k(M, frac):
    s = np.linalg.svd(np.asarray(M, dtype=float), compute_uv=False)
    c = np.cumsum(s**2) / np.sum(s**2)
    return int(np.searchsorted(c, frac - 1e-12) + 1)
''', [('removes noise', 'import numpy as np\nrng = np.random.default_rng(44)\nclean = rng.normal(size=(60, 3)) @ rng.normal(size=(3, 40))\nnoisy = clean + 0.1 * rng.normal(size=clean.shape)\nD = denoise(noisy, 3)\nassert np.linalg.matrix_rank(D) == 3\nassert np.linalg.norm(D - clean) < 0.5 * np.linalg.norm(noisy - clean), "the rank-3 version should be much closer to the clean matrix"'),
      ('Eckart-Young error', 'import numpy as np\nrng = np.random.default_rng(45)\nM = rng.normal(size=(8, 6)); s = np.linalg.svd(M, compute_uv=False)\nassert np.isclose(np.linalg.norm(M - denoise(M, 2)), np.sqrt(np.sum(s[2:]**2)))'),
      ('choose k', 'import numpy as np\nassert choose_k(np.diag([4., 3.]), 0.6) == 1 and choose_k(np.diag([4., 3.]), 0.7) == 2 and choose_k(np.diag([10., 5, 2, 1]), 0.95) == 2')]),
  C('linear-algebra-2-t3b', M, ['ch9', 'ch10'], 'Truncated-SVD regression for ill-conditioned data',
    r'''<p>When \(A\) is ill-conditioned, the plain least-squares solution amplifies noise through the tiny singular values. Write <code>tsvd_solve(A, b, k)</code> that uses only the top \(k\) singular triplets: \(\mathbf x_k=\sum_{i\le k}\frac{\mathbf u_i\cdot\mathbf b}{\sigma_i}\mathbf v_i\). Also write <code>cond(A)</code>, the ratio of the largest to the smallest singular value.</p>''',
    '''
import numpy as np

def tsvd_solve(A, b, k):
    pass

def cond(A):
    pass
''', '''
import numpy as np

def tsvd_solve(A, b, k):
    U, s, Vt = np.linalg.svd(np.asarray(A, dtype=float), full_matrices=False)
    coef = (U[:, :k].T @ np.asarray(b, dtype=float)) / s[:k]
    return Vt[:k].T @ coef

def cond(A):
    s = np.linalg.svd(np.asarray(A, dtype=float), compute_uv=False)
    return s[0] / s[-1]
''', [('full k is least squares', 'import numpy as np\nrng = np.random.default_rng(46)\nA = rng.normal(size=(10, 4)); b = rng.normal(size=10)\nassert np.allclose(tsvd_solve(A, b, 4), np.linalg.lstsq(A, b, rcond=None)[0])'),
      ('truncation tames noise', 'import numpy as np\nrng = np.random.default_rng(47)\nU, _ = np.linalg.qr(rng.normal(size=(20, 3))); V, _ = np.linalg.qr(rng.normal(size=(3, 3)))\nA = U @ np.diag([10, 5, 1e-4]) @ V.T\nx_true = V[:, 0] + V[:, 1]\nb = A @ x_true + 1e-3 * rng.normal(size=20)\nassert cond(A) > 1e4, "A should be badly conditioned"\nx_full = tsvd_solve(A, b, 3); x_2 = tsvd_solve(A, b, 2)\nassert np.linalg.norm(x_2 - x_true) < 0.01 < np.linalg.norm(x_full - x_true), "dropping the tiny sigma should give a far better answer"'),
      ('cond', 'import numpy as np\nassert abs(cond(np.diag([4, 0.5])) - 8) < 1e-12')]),
  C('linear-algebra-2-t3c', M, ['ch11', 'ch12'], 'Score many (user, item) pairs at once',
    r'''<p>A trained factorization has user vectors <code>U</code> (n_users, k) and item vectors <code>V</code> (n_items, k). Write, without loops:</p>
<ul><li><code>predict_pairs(U, V, users, items)</code>: for integer arrays <code>users</code> and <code>items</code> of equal length \(p\), return the \(p\) predictions \(\mathbf u_{\text{users}[t]}\cdot\mathbf v_{\text{items}[t]}\). Use fancy indexing and <code>np.einsum('pk,pk-&gt;p', ...)</code>.</li>
<li><code>top_item(U, V, user, seen)</code>: the index of the highest-scoring item for one user, ignoring the items in the list <code>seen</code> (set their scores to <code>-np.inf</code> first).</li></ul>''',
    '''
import numpy as np

def predict_pairs(U, V, users, items):
    pass

def top_item(U, V, user, seen):
    pass
''', '''
import numpy as np

def predict_pairs(U, V, users, items):
    return np.einsum('pk,pk->p', U[np.asarray(users)], V[np.asarray(items)])

def top_item(U, V, user, seen):
    scores = V @ U[user]
    scores = scores.astype(float).copy()
    scores[list(seen)] = -np.inf
    return int(np.argmax(scores))
''', [('pairs', 'import numpy as np\nU = np.array([[2, 0.5], [0.2, 1.9]]); V = np.array([[1.5, 0.2], [0.1, 2.0], [1, 1]])\np = predict_pairs(U, V, [0, 0, 1], [0, 1, 2])\nassert np.allclose(p, [3.1, 1.2, 2.1]), f"got {p}"'),
      ('matches the full matrix', 'import numpy as np\nrng = np.random.default_rng(48)\nU = rng.normal(size=(30, 4)); V = rng.normal(size=(50, 4)); us = rng.integers(0, 30, 200); it = rng.integers(0, 50, 200)\nassert np.allclose(predict_pairs(U, V, us, it), (U @ V.T)[us, it])'),
      ('top unseen item', 'import numpy as np\nU = np.array([[2, 0.5]]); V = np.array([[1.5, 0.2], [0.1, 2.0], [2.4, 0.4]])\nassert top_item(U, V, 0, []) == 2 and top_item(U, V, 0, [2]) == 0')]),
]

TESTS = [
  dict(title='Final test 1', minutes=50, questions=T1, code=T1_CODE),
  dict(title='Final test 2', minutes=50, questions=T2, code=T2_CODE),
  dict(title='Final test 3', minutes=50, questions=T3, code=T3_CODE),
]
