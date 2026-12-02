# 30 coding problems for the final tests: 10 single-concept, 20 multi-concept.
TP = []
def prob(id, kind, chs, title, prompt, starter, solution, tests):
    TP.append(dict(id=id, kind=kind, chs=chs, title=title, prompt=prompt, starter=starter.strip('\n') + '\n', solution=solution.strip('\n') + '\n',
                   tests=[dict(name=n, code=c.strip('\n')) for n, c in tests]))
NP = 'import numpy as np\n'

# ====================== single concept ======================
prob('xs1', 'single', ['ch1'], 'Linear combination of many vectors',
 '<p>Write <code>lin_comb(coeffs, vectors)</code> with plain Python lists: return c₁v₁ + c₂v₂ + … for any number of vectors of any (equal) length.</p>',
'''
def lin_comb(coeffs, vectors):
    pass
''', '''
def lin_comb(coeffs, vectors):
    out = [0] * len(vectors[0])
    for c, v in zip(coeffs, vectors):
        for i in range(len(v)):
            out[i] += c * v[i]
    return out
''', [('2 vectors in 2D', 'r = lin_comb([2, -1], [[1, 2], [3, 4]])\nassert r == [-1, 0], f"got {r}"'),
      ('3 vectors in 3D', 'r = lin_comb([1, 2, 3], [[1,0,0],[0,1,0],[0,0,1]])\nassert r == [1, 2, 3], f"got {r}"'),
      ('one vector', 'r = lin_comb([0.5], [[4, -2, 6]])\nassert r == [2, -1, 3], f"got {r}"'),
      ('zero coefficients', 'r = lin_comb([0, 0], [[1, 2], [3, 4]])\nassert r == [0, 0], f"got {r}"')])

prob('xs2', 'single', ['ch6'], 'Orientation test with a determinant',
 '<p>Computational geometry (and many graphics and robotics algorithms) needs to know whether three points turn left or right. Write <code>orientation(p, q, r)</code> for 2D points: compute the 2×2 determinant of (q − p) and (r − p) and return <code>"ccw"</code> if it is positive, <code>"cw"</code> if negative, and <code>"collinear"</code> if it is zero.</p>',
'''
def orientation(p, q, r):
    pass
''', '''
def orientation(p, q, r):
    d = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    if d > 0:
        return "ccw"
    if d < 0:
        return "cw"
    return "collinear"
''', [('left turn', 'assert orientation((0,0),(1,0),(0,1)) == "ccw"'),
      ('right turn', 'assert orientation((0,0),(0,1),(1,0)) == "cw"'),
      ('on a line', 'assert orientation((1,1),(2,2),(5,5)) == "collinear"'),
      ('shifted points', 'assert orientation((3,-2),(5,-1),(4,1)) == "ccw", "translate to the origin first: use q - p and r - p"')])

prob('xs3', 'single', ['ch9'], 'Angle between two vectors',
 '<p>Write <code>angle_deg(a, b)</code> that returns the angle between two vectors in degrees, using cos θ = a·b / (|a||b|). Rounding can push the cosine slightly outside [−1, 1], so clip it before calling <code>acos</code>.</p>',
NP + '''
def angle_deg(a, b):
    pass
''', NP + '''
def angle_deg(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    c = a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
    return float(np.degrees(np.arccos(np.clip(c, -1, 1))))
''', [('perpendicular', 'assert abs(angle_deg([1,0],[0,1]) - 90) < 1e-9'),
      ('45 degrees', 'assert abs(angle_deg([1,0],[1,1]) - 45) < 1e-9'),
      ('opposite', 'assert abs(angle_deg([1,2,3],[-1,-2,-3]) - 180) < 1e-6'),
      ('parallel (needs clipping)', 'r = angle_deg([0.1,0.2,0.3],[0.3,0.6,0.9])\nassert r == r and abs(r) < 1e-5, f"got {r}; clip the cosine to [-1, 1]"')])

prob('xs4', 'single', ['ch3'], 'Rotation matrices',
 '<p>Write <code>rotation_matrix(theta)</code>, the 2×2 numpy matrix rotating by theta radians counter-clockwise, and <code>rotate(v, theta)</code>, which returns the rotated vector.</p>',
NP + '''
def rotation_matrix(theta):
    pass

def rotate(v, theta):
    pass
''', NP + '''
def rotation_matrix(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s], [s, c]])

def rotate(v, theta):
    return rotation_matrix(theta) @ np.asarray(v, float)
''', [('quarter turn', 'import numpy as np\nassert np.allclose(rotate([1,0], np.pi/2), [0,1])'),
      ('columns', 'import numpy as np\nR = rotation_matrix(np.pi/6)\nassert np.allclose(R[:,0], [np.cos(np.pi/6), np.sin(np.pi/6)]), "column 1 is where i-hat lands"'),
      ('composition adds angles', 'import numpy as np\nassert np.allclose(rotation_matrix(0.3) @ rotation_matrix(0.5), rotation_matrix(0.8))'),
      ('length preserved', 'import numpy as np\nassert abs(np.linalg.norm(rotate([3,4], 1.234)) - 5) < 1e-9')])

prob('xs5', 'single', ['ch8'], 'Shape of a chain of matrix products',
 '<p>Write <code>chain_shape(shapes)</code>. Given the shapes of A₁, A₂, …, Aₖ as (rows, cols) tuples, return the shape of the product A₁A₂…Aₖ, or <code>None</code> if any neighbouring pair doesn\'t fit.</p>',
'''
def chain_shape(shapes):
    pass
''', '''
def chain_shape(shapes):
    rows, cols = shapes[0]
    for r, c in shapes[1:]:
        if r != cols:
            return None
        cols = c
    return (rows, cols)
''', [('fits', 'assert chain_shape([(2,3),(3,4),(4,5)]) == (2,5)'),
      ('does not fit', 'assert chain_shape([(2,3),(4,5)]) is None'),
      ('single matrix', 'assert chain_shape([(7,1)]) == (7,1)'),
      ('neural net', 'assert chain_shape([(10,128),(128,784),(784,1)]) == (10,1)'),
      ('late mismatch', 'assert chain_shape([(2,3),(3,4),(5,6)]) is None')])

prob('xs6', 'single', ['ch10'], 'Area of a triangle in 3D',
 '<p>Write <code>triangle_area_3d(p, q, r)</code>: half the length of (q − p) × (r − p). You may use <code>np.cross</code>.</p>',
NP + '''
def triangle_area_3d(p, q, r):
    pass
''', NP + '''
def triangle_area_3d(p, q, r):
    p, q, r = (np.asarray(x, float) for x in (p, q, r))
    return float(np.linalg.norm(np.cross(q - p, r - p)) / 2)
''', [('right triangle', 'assert abs(triangle_area_3d([0,0,0],[2,0,0],[0,3,0]) - 3) < 1e-9'),
      ('practice values', 'assert abs(triangle_area_3d([0,0,0],[1,2,3],[4,5,6]) - 3*6**0.5/2) < 1e-9'),
      ('translated', 'assert abs(triangle_area_3d([1,1,1],[3,1,1],[1,4,1]) - 3) < 1e-9, "subtract p first"'),
      ('degenerate', 'assert abs(triangle_area_3d([0,0,0],[1,1,1],[2,2,2])) < 1e-9')])

prob('xs7', 'single', ['ch7'], 'Rank by Gaussian elimination',
 '<p>Write <code>rank(M)</code> for a list of rows <b>without</b> <code>np.linalg</code>. Use row reduction: for each column, find a row (not yet used) with an entry of absolute value &gt; 1e-9, swap it up, eliminate that column from the rows below, and count the pivots.</p>',
'''
def rank(M):
    A = [list(map(float, row)) for row in M]
    pass
''', '''
def rank(M):
    A = [list(map(float, row)) for row in M]
    m, n = len(A), len(A[0])
    r = 0
    for c in range(n):
        piv = max(range(r, m), key=lambda i: abs(A[i][c]), default=None)
        if piv is None or abs(A[piv][c]) < 1e-9:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(r + 1, m):
            f = A[i][c] / A[r][c]
            for j in range(c, n):
                A[i][j] -= f * A[r][j]
        r += 1
        if r == m:
            break
    return r
''', [('1..9 matrix', 'assert rank([[1,2,3],[4,5,6],[7,8,9]]) == 2'),
      ('zero matrix', 'assert rank([[0,0],[0,0]]) == 0'),
      ('rank 1', 'assert rank([[1,2],[2,4],[3,6]]) == 1'),
      ('wide', 'assert rank([[1,0,2,0,1],[0,1,1,0,0],[1,1,3,0,1]]) == 2'),
      ('random vs numpy', 'import numpy as np\nrng = np.random.default_rng(11)\nfor _ in range(5):\n    M = rng.integers(-3,4,(4,4)); M[3] = M[0] + M[1]\n    assert rank(M.tolist()) == np.linalg.matrix_rank(M), M')])

prob('xs8', 'single', ['ch13'], 'Converting between two non-standard bases',
 '<p>B1 and B2 are matrices whose <b>columns</b> are two different bases. A vector has coordinates <code>c</code> in basis B1. Write <code>convert(B1, B2, c)</code>, which returns its coordinates in basis B2. (Go to our coordinates with B1, then solve with B2.)</p>',
NP + '''
def convert(B1, B2, c):
    pass
''', NP + '''
def convert(B1, B2, c):
    v = np.asarray(B1, float) @ np.asarray(c, float)
    return np.linalg.solve(np.asarray(B2, float), v)
''', [('B1 = identity', 'import numpy as np\nassert np.allclose(convert(np.eye(2), [[2,-1],[1,1]], [5,4]), [3,1])'),
      ('to standard', 'import numpy as np\nassert np.allclose(convert([[2,-1],[1,1]], np.eye(2), [3,1]), [5,4])'),
      ('round trip', 'import numpy as np\nB1=[[1,2],[3,5]]; B2=[[2,0],[1,1]]\nassert np.allclose(convert(B2, B1, convert(B1, B2, [1,-2])), [1,-2])'),
      ('3D', 'import numpy as np\nB1=np.array([[1,1,0],[0,1,1],[1,0,1.]]); B2=np.eye(3)*2\nassert np.allclose(convert(B1, B2, [1,1,1]), [1,1,1])')])

prob('xs9', 'single', ['ch14'], 'Is it an eigenvector?',
 '<p>Write <code>eigen_check(A, v)</code>. If v is a nonzero vector with Av = λv (to within 1e-9), return λ; otherwise return <code>None</code>. The zero vector is never an eigenvector.</p>',
NP + '''
def eigen_check(A, v):
    pass
''', NP + '''
def eigen_check(A, v):
    A, v = np.asarray(A, float), np.asarray(v, float)
    if np.linalg.norm(v) < 1e-12:
        return None
    w = A @ v
    lam = (v @ w) / (v @ v)
    return float(lam) if np.allclose(w, lam * v, atol=1e-9) else None
''', [('yes, 5', 'r = eigen_check([[4,1],[2,3]], [1,1])\nassert r is not None and abs(r-5) < 1e-9, f"got {r}"'),
      ('yes, 2', 'r = eigen_check([[4,1],[2,3]], [1,-2])\nassert r is not None and abs(r-2) < 1e-9, f"got {r}"'),
      ('no', 'assert eigen_check([[4,1],[2,3]], [1,0]) is None'),
      ('zero vector', 'assert eigen_check([[1,0],[0,1]], [0,0]) is None'),
      ('eigenvalue 0', 'r = eigen_check([[1,2],[2,4]], [2,-1])\nassert r is not None and abs(r) < 1e-9, "lambda = 0 is allowed"')])

prob('xs10', 'single', ['ch16'], 'Integration as a matrix',
 '<p>Integration (with constant 0) is linear too. Write <code>integral_matrix(n)</code>, the (n+1)×n numpy matrix taking coefficients of a polynomial of degree &lt; n to the coefficients of its antiderivative: xᵏ ↦ xᵏ⁺¹/(k+1).</p>',
NP + '''
def integral_matrix(n):
    pass
''', NP + '''
def integral_matrix(n):
    I = np.zeros((n + 1, n))
    for k in range(n):
        I[k + 1, k] = 1 / (k + 1)
    return I
''', [('shape', 'import numpy as np\nassert np.shape(integral_matrix(3)) == (4,3)'),
      ('integrate 1 + 2x + 3x^2', 'import numpy as np\nassert np.allclose(integral_matrix(3) @ [1,2,3], [0,1,1,1])'),
      ('derivative undoes it', 'import numpy as np\nn = 4\nD = np.zeros((n+1,n+1))\nfor k in range(1,n+1): D[k-1,k] = k\nassert np.allclose(D @ integral_matrix(n), np.vstack([np.eye(n), np.zeros((1,n))])), "d/dx of the antiderivative should give back f"')])

# ====================== multi concept ======================
SHOE = 'def _area(P):\n    return abs(sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))))/2\n'
prob('xm1', 'multi', ['ch3', 'ch6'], 'Area of a transformed polygon',
 '<p>Write <code>transformed_area(M, poly)</code>: apply the 2×2 matrix M to every vertex of the polygon (a list of (x, y) points in order), then return the area of the result using the shoelace formula: ½|Σ (xᵢyᵢ₊₁ − xᵢ₊₁yᵢ)|. The tests check that you get |det M| × the original area.</p>',
NP + '''
def transformed_area(M, poly):
    pass
''', NP + '''
def transformed_area(M, poly):
    P = np.asarray(poly, float) @ np.asarray(M, float).T
    x, y = P[:, 0], P[:, 1]
    return float(abs(np.dot(x, np.roll(y, -1)) - np.dot(np.roll(x, -1), y)) / 2)
''', [('stretch a square', 'assert abs(transformed_area([[2,0],[0,3]], [(0,0),(1,0),(1,1),(0,1)]) - 6) < 1e-9'),
      ('rotation keeps area', 'import numpy as np\nc,s=np.cos(1),np.sin(1)\nassert abs(transformed_area([[c,-s],[s,c]], [(0,0),(4,0),(0,3)]) - 6) < 1e-9'),
      ('equals |det| x area', SHOE + 'import numpy as np\nP=[(0,0),(3,0),(4,2),(2,4),(-1,2)]; M=[[1,-2],[3,1]]\nassert abs(transformed_area(M,P) - abs(np.linalg.det(M))*_area(P)) < 1e-9'),
      ('reflection (negative det)', 'assert abs(transformed_area([[0,1],[1,0]], [(0,0),(2,0),(0,2)]) - 2) < 1e-9, "area is never negative"')])

prob('xm2', 'multi', ['ch4', 'ch14'], 'Matrix powers through eigenvalues',
 '<p>Computing Aⁿ by repeated multiplication is slow. With an eigenbasis it\'s easy: A = PDP⁻¹, so Aⁿ = PDⁿP⁻¹. Write <code>mat_pow(A, n)</code> using <code>np.linalg.eig</code> (return the real part). The tests compare against <code>np.linalg.matrix_power</code>.</p>',
NP + '''
def mat_pow(A, n):
    pass
''', NP + '''
def mat_pow(A, n):
    w, P = np.linalg.eig(np.asarray(A, float))
    return (P @ np.diag(w ** n) @ np.linalg.inv(P)).real
''', [('[[4,1],[2,3]]^6', 'import numpy as np\nA=[[4,1],[2,3]]\nassert np.allclose(mat_pow(A,6), np.linalg.matrix_power(A,6))'),
      ('n = 0 is the identity', 'import numpy as np\nassert np.allclose(mat_pow([[2,1],[1,2]],0), np.eye(2))'),
      ('symmetric 3x3', 'import numpy as np\nA=np.array([[2,1,0],[1,3,1],[0,1,2.]])\nassert np.allclose(mat_pow(A,5), np.linalg.matrix_power(A,5))'),
      ('Fibonacci', 'import numpy as np\nF = mat_pow([[1,1],[1,0]], 20)\nassert round(F[0,1]) == 6765, "F(20) = 6765"')])

prob('xm3', 'multi', ['ch7', 'ch9'], 'Projection onto a column space (least squares)',
 '<p>The closest point to b in the column space of A is <b>p = A(AᵀA)⁻¹Aᵀb</b>, and the leftover b − p is perpendicular to every column. This is the geometry behind least squares. Write <code>project(b, A)</code> (use <code>np.linalg.solve</code>, not <code>inv</code>).</p>',
NP + '''
def project(b, A):
    pass
''', NP + '''
def project(b, A):
    A, b = np.asarray(A, float), np.asarray(b, float)
    return A @ np.linalg.solve(A.T @ A, A.T @ b)
''', [('onto a line', 'import numpy as np\nassert np.allclose(project([2,3], [[1],[1]]), [2.5,2.5])'),
      ('residual is perpendicular', 'import numpy as np\nA=np.array([[1,0],[1,1],[1,2.]]); b=np.array([6,0,0.])\np=project(b,A)\nassert np.allclose(A.T @ (b-p), 0), "b - p must be orthogonal to the columns"'),
      ('already in the space', 'import numpy as np\nA=np.array([[1,0],[0,1],[1,1.]])\nassert np.allclose(project(A @ [2,-1], A), A @ [2,-1])'),
      ('known answer', 'import numpy as np\nassert np.allclose(project([6,0,0], [[1,0],[1,1],[1,2]]), [5,2,-1])')])

prob('xm4', 'multi', ['ch9', 'ch14'], 'PCA: explained variance ratio',
 '<p>How much of the data\'s spread does each principal component capture? Write <code>explained_variance(X)</code> (rows = samples). Centre the columns, form the covariance C = XᵀX/(n−1), and take its eigenvalues with <code>np.linalg.eigvalsh</code>. Return them sorted from largest to smallest and divided by their sum.</p>',
NP + '''
def explained_variance(X):
    pass
''', NP + '''
def explained_variance(X):
    X = np.asarray(X, float)
    Xc = X - X.mean(axis=0)
    vals = np.linalg.eigvalsh(Xc.T @ Xc / (len(X) - 1))[::-1]
    return vals / vals.sum()
''', [('exact 0.9 / 0.1', 'import numpy as np\nX=[[3,0],[-3,0],[0,1],[0,-1]]\nassert np.allclose(explained_variance(X), [0.9,0.1])'),
      ('sums to 1, descending', 'import numpy as np\nr = explained_variance(np.random.default_rng(1).normal(size=(50,4)))\nassert abs(r.sum()-1) < 1e-9 and np.all(np.diff(r) <= 1e-12)'),
      ('points on a line', 'import numpy as np\nt=np.arange(10.); X=np.column_stack([t,2*t,-t])\nassert abs(explained_variance(X)[0]-1) < 1e-9, "all variance is along one direction"'),
      ('centering matters', 'import numpy as np\nX=np.array([[3,0],[-3,0],[0,1],[0,-1]])+[100,50]\nassert np.allclose(explained_variance(X), [0.9,0.1]), "subtract the column means"')])

prob('xm5', 'multi', ['ch13', 'ch14'], 'Diagonalize a matrix',
 '<p>Write <code>diagonalize(A)</code> returning <code>(P, D)</code>: P has the eigenvectors as columns, D is the diagonal matrix of eigenvalues, and A = PDP⁻¹. In chapter 13\'s words, D is "A, written in the eigenbasis".</p>',
NP + '''
def diagonalize(A):
    pass
''', NP + '''
def diagonalize(A):
    w, P = np.linalg.eig(np.asarray(A, float))
    return P, np.diag(w)
''', [('reconstructs A', 'import numpy as np\nA=np.array([[4,1],[2,3.]]); P,D=diagonalize(A)\nassert np.allclose(P @ D @ np.linalg.inv(P), A)'),
      ('D is diagonal', 'import numpy as np\nP,D=diagonalize([[4,1],[2,3]])\nD=np.asarray(D)\nassert D.shape==(2,2) and np.allclose(D, np.diag(np.diag(D)))'),
      ('eigenvalues', 'import numpy as np\nP,D=diagonalize([[4,1],[2,3]])\nassert np.allclose(sorted(np.diag(D)), [2,5])'),
      ('P^-1 A P = D', 'import numpy as np\nA=np.array([[2,0,0],[1,3,0],[0,1,5.]]); P,D=diagonalize(A)\nassert np.allclose(np.linalg.inv(P) @ A @ P, D)')])

prob('xm6', 'multi', ['ch6', 'ch7'], 'Inverse from determinants (adjugate formula)',
 '<p>Write <code>inverse3(M)</code> for a 3×3 matrix <b>without</b> <code>np.linalg.inv</code>: A⁻¹ = adj(A)/det A, where adj(A)[j][i] = (−1)^(i+j) × (the determinant of A with row i and column j deleted). Raise <code>ValueError</code> if |det| &lt; 1e-12.</p>',
NP + '''
def inverse3(M):
    A = np.asarray(M, float)
    pass
''', NP + '''
def inverse3(M):
    A = np.asarray(M, float)
    C = np.zeros((3, 3))
    for i in range(3):
        for j in range(3):
            m = np.delete(np.delete(A, i, 0), j, 1)
            C[i, j] = (-1) ** (i + j) * (m[0, 0] * m[1, 1] - m[0, 1] * m[1, 0])
    det = A[0] @ C[0]
    if abs(det) < 1e-12:
        raise ValueError("singular")
    return C.T / det
''', [('chapter 7 example', 'import numpy as np\nassert np.allclose(inverse3([[1,0,1],[0,2,0],[1,0,2]]), [[2,0,-1],[0,0.5,0],[-1,0,1]])'),
      ('A @ inv = I', 'import numpy as np\nA=np.array([[2,1,0],[1,3,1],[0,1,2.]])\nassert np.allclose(A @ inverse3(A), np.eye(3))'),
      ('random vs numpy', 'import numpy as np\nA=np.random.default_rng(5).normal(size=(3,3))\nassert np.allclose(inverse3(A), np.linalg.inv(A))'),
      ('singular raises', 'try:\n    inverse3([[1,2,3],[4,5,6],[7,8,9]])\n    raise AssertionError("expected ValueError")\nexcept ValueError:\n    pass')])

prob('xm7', 'multi', ['ch10', 'ch11'], 'Tetrahedron volume and coplanarity',
 '<p>Write <code>tetra_volume(p0, p1, p2, p3)</code> = |(p1−p0) · ((p2−p0) × (p3−p0))| / 6 (a tetrahedron is 1/6 of the box), and <code>coplanar(p0, p1, p2, p3)</code>, which returns True when that triple product is 0 (within 1e-9).</p>',
NP + '''
def tetra_volume(p0, p1, p2, p3):
    pass

def coplanar(p0, p1, p2, p3):
    pass
''', NP + '''
def _triple(p0, p1, p2, p3):
    p0, p1, p2, p3 = (np.asarray(p, float) for p in (p0, p1, p2, p3))
    return float((p1 - p0) @ np.cross(p2 - p0, p3 - p0))

def tetra_volume(p0, p1, p2, p3):
    return abs(_triple(p0, p1, p2, p3)) / 6

def coplanar(p0, p1, p2, p3):
    return abs(_triple(p0, p1, p2, p3)) < 1e-9
''', [('unit corner', 'assert abs(tetra_volume([0,0,0],[1,0,0],[0,1,0],[0,0,1]) - 1/6) < 1e-12'),
      ('translated & scaled', 'assert abs(tetra_volume([1,1,1],[3,1,1],[1,3,1],[1,1,3]) - 8/6) < 1e-12'),
      ('coplanar', 'assert coplanar([0,0,0],[1,0,0],[0,1,0],[3,4,0]) is True'),
      ('not coplanar', 'assert coplanar([0,0,0],[1,0,0],[0,1,0],[0,0,1]) is False')])

prob('xm8', 'multi', ['ch2', 'ch9'], 'Gram–Schmidt: an orthonormal basis for a span',
 '<p>Write <code>gram_schmidt(vectors)</code>. Go through the vectors in order, subtract from each its projections onto the unit vectors found so far, and keep it (normalised) only if what remains has length &gt; 1e-10. Return a list of numpy arrays. Dependent vectors get dropped, so the number you keep is the dimension of the span.</p>',
NP + '''
def gram_schmidt(vectors):
    basis = []
    pass
''', NP + '''
def gram_schmidt(vectors):
    basis = []
    for v in vectors:
        w = np.asarray(v, float).copy()
        for q in basis:
            w -= (q @ w) * q
        n = np.linalg.norm(w)
        if n > 1e-10:
            basis.append(w / n)
    return basis
''', [('orthonormal', 'import numpy as np\nQ=np.array(gram_schmidt([[1,1,0],[1,0,1],[0,1,1]]))\nassert np.allclose(Q @ Q.T, np.eye(3))'),
      ('first vector direction kept', 'import numpy as np\nQ=gram_schmidt([[3,4],[1,0]])\nassert np.allclose(Q[0], [0.6,0.8])'),
      ('drops dependent vectors', 'import numpy as np\nQ=gram_schmidt([[1,0,1],[0,1,1],[1,1,2],[2,0,2]])\nassert len(Q)==2, f"the span is a plane; got {len(Q)} vectors"'),
      ('same span', 'import numpy as np\nV=np.array([[1,2,0],[0,1,3.]]); Q=np.array(gram_schmidt(V))\nassert np.allclose(Q.T @ (Q @ V.T), V.T), "projecting the inputs onto the new basis must give them back"')])

prob('xm9', 'multi', ['ch4', 'ch8'], 'Forward pass of a multi-layer perceptron',
 '<p>Write <code>mlp_forward(x, Ws, bs)</code>. For every layer except the last, h ← relu(W h + b); the last layer is linear (no relu). The weight matrices are non-square (chapter 8) and the network is a composition of maps (chapter 4).</p>',
NP + '''
def mlp_forward(x, Ws, bs):
    h = np.asarray(x, float)
    pass
''', NP + '''
def mlp_forward(x, Ws, bs):
    h = np.asarray(x, float)
    for i, (W, b) in enumerate(zip(Ws, bs)):
        h = np.asarray(W, float) @ h + np.asarray(b, float)
        if i < len(Ws) - 1:
            h = np.maximum(h, 0)
    return h
''', [('one linear layer', 'import numpy as np\nassert np.allclose(mlp_forward([1,2], [[[1,1],[2,-1]]], [[0,1]]), [3,1])'),
      ('relu in the middle', 'import numpy as np\nW1=[[1,-1],[-1,1]]; W2=[[1,1]]\nassert np.allclose(mlp_forward([3,1], [W1,W2], [[0,0],[0]]), [2]), "hidden = relu([2,-2]) = [2,0]"'),
      ('no relu on output', 'import numpy as np\nassert np.allclose(mlp_forward([1], [[[1]],[[-5]]], [[0],[0]]), [-5])'),
      ('shapes 4 -> 8 -> 3', 'import numpy as np\nrng=np.random.default_rng(0)\nWs=[rng.normal(size=(8,4)), rng.normal(size=(3,8))]; bs=[np.zeros(8), np.zeros(3)]\nassert np.shape(mlp_forward(np.ones(4), Ws, bs)) == (3,)')])

prob('xm10', 'multi', ['ch2', 'ch7'], 'Is it a basis? Then find coordinates',
 '<p>Write <code>is_basis(vectors)</code>: True when you have exactly n vectors in ℝⁿ and they have rank n (use <code>np.linalg.matrix_rank</code>). Then write <code>coords(vectors, v)</code>, which returns the coordinates of v in that basis (solve a linear system), or <code>None</code> if the vectors aren\'t a basis.</p>',
NP + '''
def is_basis(vectors):
    pass

def coords(vectors, v):
    pass
''', NP + '''
def is_basis(vectors):
    V = np.asarray(vectors, float)
    return V.shape[0] == V.shape[1] and np.linalg.matrix_rank(V) == V.shape[0]

def coords(vectors, v):
    if not is_basis(vectors):
        return None
    return np.linalg.solve(np.asarray(vectors, float).T, np.asarray(v, float))
''', [('basis', 'assert is_basis([[1,1],[1,-1]])'),
      ('dependent', 'assert not is_basis([[1,2,3],[4,5,6],[7,8,9]])'),
      ('wrong count', 'assert not is_basis([[1,0,0],[0,1,0]]), "2 vectors cannot be a basis of 3D"'),
      ('coordinates', 'import numpy as np\nassert np.allclose(coords([[1,1],[1,-1]],[5,1]), [3,2])'),
      ('not a basis -> None', 'assert coords([[1,2],[2,4]], [1,1]) is None')])

prob('xm11', 'multi', ['ch7', 'ch12'], 'How many solutions? (rank test)',
 '<p>Write <code>classify(A, b)</code> for any m×n system A<b>x</b> = <b>b</b>. Return <code>"none"</code> if rank(A) &lt; rank([A | b]), <code>"unique"</code> if the ranks are equal and rank = n (number of unknowns), and <code>"infinite"</code> otherwise. When Cramer\'s rule applies, the answer is always "unique".</p>',
NP + '''
def classify(A, b):
    pass
''', NP + '''
def classify(A, b):
    A = np.asarray(A, float); b = np.asarray(b, float).reshape(-1, 1)
    r = np.linalg.matrix_rank(A); rb = np.linalg.matrix_rank(np.hstack([A, b]))
    if r < rb:
        return "none"
    return "unique" if r == A.shape[1] else "infinite"
''', [('unique', 'assert classify([[2,1],[1,3]], [5,10]) == "unique"'),
      ('infinite', 'assert classify([[1,2],[2,4]], [3,6]) == "infinite"'),
      ('none', 'assert classify([[1,2],[2,4]], [5,1]) == "none"'),
      ('more equations than unknowns', 'assert classify([[1,0],[0,1],[1,1]], [1,2,3]) == "unique"'),
      ('inconsistent tall system', 'assert classify([[1,0],[0,1],[1,1]], [1,2,4]) == "none"')])

prob('xm12', 'multi', ['ch9', 'ch10'], 'Angle between two planes',
 '<p>Each plane is given by three points. Write <code>plane_angle(t1, t2)</code>: get each normal with a cross product, then use the dot product to find the angle between the normals. Return it in degrees in [0, 90] (use |n₁·n₂|, since a plane has no preferred side).</p>',
NP + '''
def plane_angle(t1, t2):
    pass
''', NP + '''
def _normal(t):
    p, q, r = (np.asarray(x, float) for x in t)
    return np.cross(q - p, r - p)

def plane_angle(t1, t2):
    n1, n2 = _normal(t1), _normal(t2)
    c = abs(n1 @ n2) / (np.linalg.norm(n1) * np.linalg.norm(n2))
    return float(np.degrees(np.arccos(np.clip(c, -1, 1))))
''', [('floor vs wall', 'assert abs(plane_angle([[0,0,0],[1,0,0],[0,1,0]], [[0,0,0],[1,0,0],[0,0,1]]) - 90) < 1e-9'),
      ('parallel planes', 'assert abs(plane_angle([[0,0,0],[1,0,0],[0,1,0]], [[0,0,5],[2,0,5],[0,3,5]])) < 1e-6'),
      ('45-degree ramp', 'assert abs(plane_angle([[0,0,0],[1,0,0],[0,1,0]], [[0,0,0],[1,0,0],[0,1,1]]) - 45) < 1e-9'),
      ('order of points does not matter', 'assert abs(plane_angle([[0,0,0],[0,1,0],[1,0,0]], [[0,0,0],[1,0,0],[0,1,1]]) - 45) < 1e-9, "use the absolute value of the dot product"')])

prob('xm13', 'multi', ['ch14', 'ch15'], 'Will repeated updates explode or vanish?',
 '<p>Repeating h ← A h (as in an RNN or a linear dynamical system) blows up or dies out depending on the <b>spectral radius</b> ρ = max |λ|. Write <code>spectral_radius(A)</code> (eigenvalues may be complex, so use <code>np.abs</code>) and <code>behaviour(A)</code>, which returns <code>"vanishes"</code> if ρ &lt; 1 − 1e-9, <code>"explodes"</code> if ρ &gt; 1 + 1e-9, and <code>"stable"</code> otherwise.</p>',
NP + '''
def spectral_radius(A):
    pass

def behaviour(A):
    pass
''', NP + '''
def spectral_radius(A):
    return float(np.max(np.abs(np.linalg.eigvals(np.asarray(A, float)))))

def behaviour(A):
    r = spectral_radius(A)
    if r < 1 - 1e-9:
        return "vanishes"
    if r > 1 + 1e-9:
        return "explodes"
    return "stable"
''', [('vanishes', 'assert behaviour([[0.5,0],[0,0.9]]) == "vanishes"'),
      ('explodes', 'assert behaviour([[1.1,0],[0,0.2]]) == "explodes"'),
      ('rotation is stable', 'assert behaviour([[0,-1],[1,0]]) == "stable"'),
      ('complex eigenvalues', 'assert abs(spectral_radius([[0,-2],[0.5,0]]) - 1) < 1e-9, "eigenvalues are +-i, |i| = 1"'),
      ('matches simulation', 'import numpy as np\nA=np.array([[0.6,0.5],[-0.3,0.9]]); h=np.ones(2)\nfor _ in range(300): h=A@h\nassert (np.linalg.norm(h) < 1e-3) == (behaviour(A) == "vanishes")')])

prob('xm14', 'multi', ['ch4', 'ch5'], 'Composing 3D rotations',
 '<p>Write <code>rot(axis, theta)</code> for axis "x", "y" or "z" (right-hand rule), and <code>compose(steps)</code>, where steps is a list of (axis, theta) applied <b>in order</b>. Return the single 3×3 matrix. Remember that the first step must be rightmost in the product.</p>',
NP + '''
def rot(axis, theta):
    pass

def compose(steps):
    pass
''', NP + '''
def rot(axis, theta):
    c, s = np.cos(theta), np.sin(theta)
    if axis == "x":
        return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])
    if axis == "y":
        return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])

def compose(steps):
    M = np.eye(3)
    for axis, theta in steps:
        M = rot(axis, theta) @ M
    return M
''', [('z then x', 'import numpy as np\nM=compose([("z",np.pi/2),("x",np.pi/2)])\nassert np.allclose(M @ [1,0,0], [0,0,1]), "x -> y (about z), then y -> z (about x)"'),
      ('y rotation', 'import numpy as np\nassert np.allclose(rot("y",np.pi/2) @ [0,0,1], [1,0,0]), "about y, z turns toward x"'),
      ('order matters', 'import numpy as np\nassert not np.allclose(compose([("z",1),("x",1)]), compose([("x",1),("z",1)]))'),
      ('still a rotation', 'import numpy as np\nM=compose([("x",0.3),("y",-1.1),("z",2.0)])\nassert np.allclose(M.T @ M, np.eye(3)) and abs(np.linalg.det(M)-1) < 1e-9')])

prob('xm15', 'multi', ['ch7', 'ch16'], 'Polynomial regression (functions as vectors)',
 '<p>Fit a polynomial of degree <code>deg</code> to points by least squares. Build the matrix V whose columns are 1, x, x², … (evaluated at xs), then solve the normal equations (VᵀV)c = Vᵀy. Return the coefficients from the lowest power up. Write <code>poly_fit(xs, ys, deg)</code>.</p>',
NP + '''
def poly_fit(xs, ys, deg):
    pass
''', NP + '''
def poly_fit(xs, ys, deg):
    x = np.asarray(xs, float)
    V = np.column_stack([x ** k for k in range(deg + 1)])
    return np.linalg.solve(V.T @ V, V.T @ np.asarray(ys, float))
''', [('exact cubic', 'import numpy as np\nx=np.linspace(-2,2,9); y=1-2*x+0.5*x**3\nassert np.allclose(poly_fit(x,y,3), [1,-2,0,0.5])'),
      ('line through noisy points', 'import numpy as np\nassert np.allclose(poly_fit([0,1,2,3],[1,3,5,8],1), [0.8,2.3])'),
      ('matches np.polyfit', 'import numpy as np\nrng=np.random.default_rng(3); x=rng.uniform(-1,1,30); y=np.sin(3*x)\nassert np.allclose(poly_fit(x,y,4), np.polyfit(x,y,4)[::-1])')])

prob('xm16', 'multi', ['ch4', 'ch9'], 'Batched attention for a whole sequence',
 '<p>Real transformers handle all queries at once with matrix products: <code>weights = softmax(Q Kᵀ / √d)</code> (softmax along each <b>row</b>) and <code>out = weights @ V</code>. Write <code>attention(Q, K, V)</code> returning <code>(out, weights)</code>. Subtract each row\'s max before <code>exp</code> to keep it numerically stable.</p>',
NP + '''
def attention(Q, K, V):
    Q, K, V = (np.asarray(a, float) for a in (Q, K, V))
    pass
''', NP + '''
def attention(Q, K, V):
    Q, K, V = (np.asarray(a, float) for a in (Q, K, V))
    S = Q @ K.T / np.sqrt(K.shape[1])
    S = S - S.max(axis=1, keepdims=True)
    W = np.exp(S)
    W = W / W.sum(axis=1, keepdims=True)
    return W @ V, W
''', [('rows sum to 1', 'import numpy as np\nrng=np.random.default_rng(0); out,W=attention(rng.normal(size=(3,4)),rng.normal(size=(5,4)),rng.normal(size=(5,2)))\nassert np.allclose(W.sum(axis=1),1) and W.shape==(3,5)'),
      ('output shape', 'import numpy as np\nrng=np.random.default_rng(1); out,W=attention(rng.normal(size=(3,4)),rng.normal(size=(5,4)),rng.normal(size=(5,2)))\nassert out.shape==(3,2)'),
      ('matches one-query version', 'import numpy as np\nrng=np.random.default_rng(2); Q=rng.normal(size=(2,4)); K=rng.normal(size=(6,4)); V=rng.normal(size=(6,3))\nout,W=attention(Q,K,V)\nfor i in range(2):\n    s=K@Q[i]/2; e=np.exp(s-s.max()); w=e/e.sum()\n    assert np.allclose(out[i], w@V)'),
      ('stable for big scores', 'import numpy as np\nout,W=attention([[1000,0]],[[1,0],[1,0]],[[1],[3]])\nassert np.allclose(out,[[2]])')])

prob('xm17', 'multi', ['ch9', 'ch14'], 'PageRank by power iteration',
 '<p><code>links[i]</code> lists the pages that page i links to. Build the column-stochastic matrix M: M[j][i] = 1/(number of links on i) for each link i → j. A page with no links spreads evenly to all n pages. Iterate <code>r ← (1−d)/n + d·M r</code> from the uniform vector, 100 times with d = 0.85, and return r. The fixed point is an eigenvector of the "Google matrix" with eigenvalue 1. Write <code>pagerank(links, d=0.85, iters=100)</code>.</p>',
NP + '''
def pagerank(links, d=0.85, iters=100):
    n = len(links)
    pass
''', NP + '''
def pagerank(links, d=0.85, iters=100):
    n = len(links)
    M = np.zeros((n, n))
    for i, outs in enumerate(links):
        if outs:
            for j in outs:
                M[j, i] = 1 / len(outs)
        else:
            M[:, i] = 1 / n
    r = np.ones(n) / n
    for _ in range(iters):
        r = (1 - d) / n + d * M @ r
    return r
''', [('sums to 1', 'import numpy as np\nr=pagerank([[1,2],[2],[0],[0,2]])\nassert abs(r.sum()-1) < 1e-9'),
      ('cycle is uniform', 'import numpy as np\nassert np.allclose(pagerank([[1],[2],[0]]), [1/3]*3)'),
      ('popular page wins', 'import numpy as np\nr=pagerank([[2],[2],[0],[2]])\nassert np.argmax(r)==2'),
      ('eigenvector of the Google matrix', 'import numpy as np\nlinks=[[1,2],[2],[0],[0,2]]; n=4; r=pagerank(links, iters=300)\nM=np.zeros((n,n))\nfor i,o in enumerate(links):\n    for j in o: M[j,i]=1/len(o)\nG=0.85*M+0.15/n\nassert np.allclose(G@r, r, atol=1e-8)'),
      ('dangling page', 'import numpy as np\nr=pagerank([[1],[]])\nassert abs(r.sum()-1) < 1e-9 and r[1] > r[0]')])

prob('xm18', 'multi', ['ch13', 'ch14'], 'Whitening data (decorrelate and rescale)',
 '<p>Whitening rewrites data in the eigenbasis of its covariance (chapter 13) and rescales each direction by 1/√λ (chapter 14), so the new covariance is the identity. Write <code>whiten(X)</code>: centre the columns, compute C = XᵀX/(n−1), get <code>vals, E = np.linalg.eigh(C)</code>, form W = E·diag(1/√vals)·Eᵀ, and return Xc @ W.</p>',
NP + '''
def whiten(X):
    X = np.asarray(X, float)
    pass
''', NP + '''
def whiten(X):
    X = np.asarray(X, float)
    Xc = X - X.mean(axis=0)
    vals, E = np.linalg.eigh(Xc.T @ Xc / (len(X) - 1))
    W = E @ np.diag(1 / np.sqrt(vals)) @ E.T
    return Xc @ W
''', [('identity covariance', 'import numpy as np\nrng=np.random.default_rng(4); X=rng.normal(size=(500,3)) @ [[2,1,0],[0,1,0],[1,0,3]]\nZ=whiten(X)\nassert np.allclose(np.cov(Z.T), np.eye(3), atol=1e-8)'),
      ('zero mean', 'import numpy as np\nZ=whiten(np.random.default_rng(5).normal(size=(50,2))+7)\nassert np.allclose(Z.mean(axis=0), 0)'),
      ('shape', 'import numpy as np\nassert whiten(np.random.default_rng(6).normal(size=(40,4))).shape == (40,4)')])

prob('xm19', 'multi', ['ch3', 'ch13'], 'Reflection across any line via change of basis',
 '<p>Reflecting across the x-axis is easy: diag(1, −1). To reflect across the line at angle θ, change to a basis that lines up with that line, reflect there, and change back: <b>R(θ) · diag(1, −1) · R(θ)⁻¹</b>, where R is a rotation (so R⁻¹ = Rᵀ). Write <code>reflection(theta)</code>.</p>',
NP + '''
def reflection(theta):
    pass
''', NP + '''
def reflection(theta):
    c, s = np.cos(theta), np.sin(theta)
    R = np.array([[c, -s], [s, c]])
    return R @ np.diag([1.0, -1.0]) @ R.T
''', [('line y = x', 'import numpy as np\nassert np.allclose(reflection(np.pi/4), [[0,1],[1,0]])'),
      ('twice = identity', 'import numpy as np\nM=reflection(0.7)\nassert np.allclose(M@M, np.eye(2))'),
      ('det = -1', 'import numpy as np\nassert abs(np.linalg.det(reflection(1.3)) + 1) < 1e-9'),
      ('line is fixed, normal flips', 'import numpy as np\nt=0.4; d=[np.cos(t),np.sin(t)]; n=[-np.sin(t),np.cos(t)]\nM=reflection(t)\nassert np.allclose(M@d, d) and np.allclose(M@n, np.negative(n))')])

prob('xm20', 'multi', ['ch7', 'ch8'], 'Null space basis via SVD (rank–nullity)',
 '<p>Write <code>null_space(A)</code> for any m×n matrix, returning an n×k matrix whose columns are an orthonormal basis of the null space. Use <code>U, s, Vt = np.linalg.svd(A)</code>: the rank r is the number of singular values &gt; 1e-10, and the last n − r rows of Vt span the null space. By rank–nullity, k = n − r.</p>',
NP + '''
def null_space(A):
    A = np.asarray(A, float)
    pass
''', NP + '''
def null_space(A):
    A = np.asarray(A, float)
    U, s, Vt = np.linalg.svd(A)
    r = int(np.sum(s > 1e-10))
    return Vt[r:].T
''', [('2x3 has a line', 'import numpy as np\nN=null_space([[1,2,3],[0,1,-1]])\nassert N.shape==(3,1) and np.allclose(np.array([[1,2,3],[0,1,-1]]) @ N, 0)'),
      ('direction', 'import numpy as np\nn=null_space([[1,2,3],[0,1,-1]])[:,0]\nassert abs(abs(n @ np.array([-5,1,1]))/np.sqrt(27) - 1) < 1e-9, "should be along (-5, 1, 1)"'),
      ('rank 2 3x3', 'import numpy as np\nA=[[1,2,3],[4,5,6],[7,8,9]]; N=null_space(A)\nassert N.shape==(3,1) and np.allclose(np.array(A)@N,0)'),
      ('full rank -> empty', 'import numpy as np\nassert null_space([[2,1],[1,3]]).shape == (2,0)'),
      ('orthonormal, rank-nullity', 'import numpy as np\nA=np.ones((2,5)); N=null_space(A)\nassert N.shape==(5,4) and np.allclose(N.T@N, np.eye(4))')])

ASSIGN = [('xs%d' % (t + 1), 'xm%d' % (2 * t + 1), 'xm%d' % (2 * t + 2)) for t in range(10)]
