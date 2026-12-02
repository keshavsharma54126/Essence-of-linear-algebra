# Coding problems: each has id, chapter, title, prompt (HTML), starter, solution, tests [(name, code)]
P = []
def prob(id, ch, title, prompt, starter, solution, tests):
    P.append(dict(id=id, ch=ch, title=title, prompt=prompt, starter=starter.strip('\n') + '\n', solution=solution.strip('\n') + '\n',
                  tests=[dict(name=n, code=c.strip('\n')) for n, c in tests]))

CLOSE = "import numpy as _np\ndef _close(a, b, tol=1e-6):\n    return _np.allclose(_np.array(a, dtype=complex), _np.array(b, dtype=complex), atol=tol)\n"

# ---------------- Chapter 1 ----------------
prob('ch1a', 'ch1', 'Vector arithmetic and word analogies',
 '<p>Word embeddings turn each word into a vector, and some relationships become arrows you can add: <i>woman − man + king ≈ queen</i>. Write these without numpy, using plain Python lists of any length:</p><ul><li><code>add(v, w)</code>: the element-wise sum.</li><li><code>scale(c, v)</code>: every entry multiplied by c.</li><li><code>analogy(a, b, c)</code>: "a is to b as c is to ?", which is <code>b − a + c</code>.</li></ul>',
'''
def add(v, w):
    # return a new list: [v[0]+w[0], v[1]+w[1], ...]
    pass

def scale(c, v):
    pass

def analogy(a, b, c):
    """a is to b as c is to ?  ->  b - a + c"""
    pass
''',
'''
def add(v, w):
    return [x + y for x, y in zip(v, w)]

def scale(c, v):
    return [c * x for x in v]

def analogy(a, b, c):
    return add(add(b, scale(-1, a)), c)
''',
[('add in 2D', CLOSE + 'r = add([1, 2], [3, -1])\nassert _close(r, [4, 1]), f"add([1,2],[3,-1]) gave {r}, expected [4, 1]"'),
 ('add in 5D', CLOSE + 'r = add([1,2,3,4,5], [5,4,3,2,1])\nassert _close(r, [6]*5), f"got {r}"'),
 ('scale', CLOSE + 'r = scale(-2, [1, 0.5, 3])\nassert _close(r, [-2, -1, -6]), f"scale(-2,[1,0.5,3]) gave {r}"'),
 ('man : woman :: king : ?', CLOSE + 'man, woman, king = [1,0,0], [1,1,0], [1,0,1]\nr = analogy(man, woman, king)\nassert _close(r, [1,1,1]), f"expected queen = [1,1,1], got {r}"'),
 ('returns lists', 'assert isinstance(add([1],[2]), list) and isinstance(scale(2,[1]), list), "return Python lists"')])

prob('ch1b', 'ch1', 'Length and normalisation',
 '<p>Before comparing embeddings, models often <b>normalise</b> them to length 1. Write <code>norm(v)</code> (the Euclidean length, √(v₁² + v₂² + …)) and <code>normalize(v)</code> (v divided by its length). If v is the zero vector, <code>normalize</code> should return it unchanged. No numpy needed; <code>math.sqrt</code> is fine.</p>',
'''
import math

def norm(v):
    pass

def normalize(v):
    pass
''',
'''
import math

def norm(v):
    return math.sqrt(sum(x * x for x in v))

def normalize(v):
    n = norm(v)
    if n == 0:
        return list(v)
    return [x / n for x in v]
''',
[('norm of (3, 4)', 'r = norm([3, 4])\nassert abs(r - 5) < 1e-9, f"norm([3,4]) gave {r}, expected 5"'),
 ('norm in 4D', 'r = norm([1, 1, 1, 1])\nassert abs(r - 2) < 1e-9, f"got {r}"'),
 ('normalize (3, 4)', CLOSE + 'r = normalize([3, 4])\nassert _close(r, [0.6, 0.8]), f"got {r}"'),
 ('result has length 1', 'r = normalize([2, -7, 1.5])\nassert abs(sum(x*x for x in r) - 1) < 1e-9, "length should be 1"'),
 ('zero vector', CLOSE + 'r = normalize([0, 0, 0])\nassert _close(r, [0, 0, 0]), f"zero vector should come back unchanged, got {r}"')])

# ---------------- Chapter 2 ----------------
prob('ch2a', 'ch2', 'Coordinates in another basis (and spotting redundant features)',
 '<p>Write <code>coords(b1, b2, v)</code> for 2D vectors. Return the pair <code>(a, b)</code> with a·b1 + b·b2 = v, or <code>None</code> if b1 and b2 are dependent (they span only a line, so they aren\'t a basis). In ML, dependent feature columns are "redundant features": a model can\'t tell their effects apart.</p><p><i>Hint:</i> b1 and b2 are dependent exactly when b1[0]·b2[1] − b1[1]·b2[0] = 0. Then solve the two equations, for example with Cramer\'s rule (chapter 12).</p>',
'''
def coords(b1, b2, v):
    # return (a, b) or None
    pass
''',
'''
def coords(b1, b2, v):
    D = b1[0] * b2[1] - b1[1] * b2[0]
    if abs(D) < 1e-12:
        return None
    a = (v[0] * b2[1] - v[1] * b2[0]) / D
    b = (b1[0] * v[1] - b1[1] * v[0]) / D
    return (a, b)
''',
[('(5,1) in basis (1,1),(1,-1)', CLOSE + 'r = coords([1,1],[1,-1],[5,1])\nassert r is not None and _close(r, (3,2)), f"expected (3, 2), got {r}"'),
 ('(4,7) in basis (2,1),(1,3)', CLOSE + 'r = coords([2,1],[1,3],[4,7])\nassert r is not None and _close(r, (1,2)), f"expected (1, 2), got {r}"'),
 ('standard basis', CLOSE + 'r = coords([1,0],[0,1],[-2.5,4])\nassert r is not None and _close(r, (-2.5,4)), f"got {r}"'),
 ('dependent -> None', 'r = coords([2,-6],[-1,3],[1,1])\nassert r is None, f"(2,-6) and (-1,3) are dependent; expected None, got {r}"'),
 ('round trip', CLOSE + 'a,b = coords([2,1],[-1,1],[1,2])\nassert _close([2*a - b, a + b], [1, 2]), "a*b1 + b*b2 should rebuild v"')])

# ---------------- Chapter 3 ----------------
prob('ch3a', 'ch3', 'Matrix × vector = combination of columns',
 '<p>Write <code>matvec(M, v)</code> without numpy. M is a list of rows (it may be non-square, m×n), and v has n entries. Build the answer as v[0]·(column 0) + v[1]·(column 1) + …, exactly the chapter\'s picture.</p>',
'''
def matvec(M, v):
    m, n = len(M), len(M[0])
    result = [0] * m
    # add v[j] * (column j) for each j
    return result
''',
'''
def matvec(M, v):
    m, n = len(M), len(M[0])
    result = [0] * m
    for j in range(n):
        for i in range(m):
            result[i] += v[j] * M[i][j]
    return result
''',
[('2x2 example', CLOSE + 'r = matvec([[1,-1],[2,1]], [3,2])\nassert _close(r, [1,8]), f"expected [1, 8], got {r}"'),
 ('rotation 90°', CLOSE + 'r = matvec([[0,-1],[1,0]], [3,2])\nassert _close(r, [-2,3]), f"got {r}"'),
 ('3x2 (2D -> 3D)', CLOSE + 'r = matvec([[2,0],[-1,1],[3,2]], [1,2])\nassert _close(r, [2,1,7]), f"got {r}"'),
 ('matches numpy', CLOSE + 'import numpy as np\nrng = np.random.default_rng(0)\nM = rng.integers(-5,6,(4,3)); v = rng.integers(-5,6,3)\nr = matvec(M.tolist(), v.tolist())\nassert _close(r, M @ v), "does not match M @ v"')])

prob('ch3b', 'ch3', 'A dense layer, the building block of neural networks',
 '<p>A fully connected layer computes <code>activation(W @ x + b)</code>. Using numpy, write <code>dense(W, x, b, activation)</code> where activation is <code>"relu"</code> (max(0, ·) element-wise) or <code>"linear"</code> (no change). Return a numpy array.</p>',
'''
import numpy as np

def dense(W, x, b, activation="relu"):
    W, x, b = np.asarray(W, float), np.asarray(x, float), np.asarray(b, float)
    z = None   # the linear part
    # apply the activation
    return z
''',
'''
import numpy as np

def dense(W, x, b, activation="relu"):
    W, x, b = np.asarray(W, float), np.asarray(x, float), np.asarray(b, float)
    z = W @ x + b
    if activation == "relu":
        return np.maximum(z, 0)
    return z
''',
[('linear', CLOSE + 'r = dense([[1,2],[3,4]], [1,1], [0.5,-1], "linear")\nassert _close(r, [3.5, 6]), f"got {r}"'),
 ('relu clips negatives', CLOSE + 'r = dense([[1,-2],[0,1]], [1,1], [0,-3], "relu")\nassert _close(r, [0, 0]), f"W@x+b = [-1,-2]; relu should give [0,0], got {r}"'),
 ('shape 3 -> 2', 'import numpy as np\nr = dense(np.ones((2,3)), [1,2,3], [0,0])\nassert np.shape(r) == (2,), f"output shape should be (2,), got {np.shape(r)}"'),
 ('relu default', CLOSE + 'r = dense([[2,0],[0,-2]], [1,1], [0,0])\nassert _close(r, [2,0]), f"default activation is relu; got {r}"')])

# ---------------- Chapter 4 ----------------
prob('ch4a', 'ch4', 'Matrix multiplication from scratch',
 '<p>Write <code>matmul(A, B)</code> for lists of rows, without numpy. It must handle non-square shapes (m×n times n×p) and raise <code>ValueError</code> if the inner sizes don\'t match. <i>Hint:</i> column j of AB is A times column j of B.</p>',
'''
def matmul(A, B):
    pass
''',
'''
def matmul(A, B):
    m, n, n2, p = len(A), len(A[0]), len(B), len(B[0])
    if n != n2:
        raise ValueError("inner dimensions do not match")
    return [[sum(A[i][k] * B[k][j] for k in range(n)) for j in range(p)] for i in range(m)]
''',
[('2x2', CLOSE + 'r = matmul([[1,2],[3,4]], [[5,6],[7,8]])\nassert _close(r, [[19,22],[43,50]]), f"got {r}"'),
 ('order matters', CLOSE + 'R = [[0,-1],[1,0]]; S = [[1,1],[0,1]]\nassert _close(matmul(S,R), [[1,-1],[1,0]]) and _close(matmul(R,S), [[0,-1],[1,1]]), "SR or RS is wrong"'),
 ('2x3 times 3x2', CLOSE + 'r = matmul([[1,2,3],[0,1,-1]], [[1,0],[0,1],[1,1]])\nassert _close(r, [[4,5],[-1,0]]), f"got {r}"'),
 ('mismatch raises', 'try:\n    matmul([[1,2,3]], [[1,2,3]])\n    raise AssertionError("expected ValueError for 1x3 times 1x3")\nexcept ValueError:\n    pass')])

prob('ch4b', 'ch4', 'Why deep nets need activations: collapsing linear layers',
 '<p>Two linear layers in a row, <code>x → W1 x → W2 (W1 x)</code>, are secretly a single layer. Write <code>collapse(W1, W2)</code>, which returns the one matrix W that does the same job (numpy allowed). Think about the order!</p>',
'''
import numpy as np

def collapse(W1, W2):
    """W1 is applied first, then W2."""
    pass
''',
'''
import numpy as np

def collapse(W1, W2):
    return np.asarray(W2) @ np.asarray(W1)
''',
[('same output as two layers', 'import numpy as np\nrng = np.random.default_rng(1)\nW1 = rng.normal(size=(5,4)); W2 = rng.normal(size=(3,5)); x = rng.normal(size=4)\nW = collapse(W1, W2)\nassert np.allclose(W @ x, W2 @ (W1 @ x)), "W @ x should equal W2 @ (W1 @ x)"'),
 ('shape', 'import numpy as np\nW = collapse(np.ones((5,4)), np.ones((3,5)))\nassert np.shape(W) == (3,4), f"4 inputs -> 3 outputs means shape (3, 4); got {np.shape(W)}"'),
 ('rotate then shear', 'import numpy as np\nW = collapse([[0,-1],[1,0]], [[1,1],[0,1]])\nassert np.allclose(W, [[1,-1],[1,0]]), f"got {W}"')])

# ---------------- Chapter 5 ----------------
prob('ch5a', 'ch5', 'Rotating a 3D point cloud (data augmentation)',
 '<p>3D models (LiDAR, point clouds) are often trained on randomly rotated copies of the data. Write <code>rot_z(theta)</code>, the 3×3 numpy matrix rotating by theta radians about the z-axis (x towards y), and <code>rotate_cloud(P, theta)</code>, where <code>P</code> is an N×3 array with <b>one point per row</b>. Return the rotated N×3 array.</p><p><i>Hint:</i> with points as rows, you need <code>P @ R.T</code>.</p>',
'''
import numpy as np

def rot_z(theta):
    pass

def rotate_cloud(P, theta):
    pass
''',
'''
import numpy as np

def rot_z(theta):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])

def rotate_cloud(P, theta):
    return np.asarray(P, float) @ rot_z(theta).T
''',
[('quarter turn sends x to y', 'import numpy as np\nr = rot_z(np.pi/2) @ [1,0,0]\nassert np.allclose(r, [0,1,0]), f"got {r}"'),
 ('z stays fixed', 'import numpy as np\nassert np.allclose(rot_z(1.234) @ [0,0,1], [0,0,1]), "the z-axis should not move"'),
 ('det = 1', 'import numpy as np\nassert abs(np.linalg.det(rot_z(0.7)) - 1) < 1e-9, "a rotation preserves volume"'),
 ('cloud: rows rotate', 'import numpy as np\nP = np.array([[1,0,0],[0,2,5]])\nr = rotate_cloud(P, np.pi/2)\nassert np.allclose(r, [[0,1,0],[-2,0,5]]), f"got {r}"'),
 ('distances preserved', 'import numpy as np\nrng = np.random.default_rng(2); P = rng.normal(size=(20,3)); Q = rotate_cloud(P, 2.0)\nd = lambda X: np.linalg.norm(X[:,None]-X[None], axis=-1)\nassert np.allclose(d(P), d(Q)), "rotations keep all pairwise distances"')])

# ---------------- Chapter 6 ----------------
prob('ch6a', 'ch6', 'Determinants and triangle areas',
 '<p>Write <code>det3(M)</code> for a 3×3 list of rows using cofactor expansion along the top row (no <code>np.linalg</code>). Then write <code>triangle_area(p, q, r)</code> for three 2D points, using a 2×2 determinant (area = half the parallelogram).</p>',
'''
def det2(a, b, c, d):
    return a * d - b * c

def det3(M):
    pass

def triangle_area(p, q, r):
    pass
''',
'''
def det2(a, b, c, d):
    return a * d - b * c

def det3(M):
    (a, b, c), (d, e, f), (g, h, i) = M
    return a * det2(e, f, h, i) - b * det2(d, f, g, i) + c * det2(d, e, g, h)

def triangle_area(p, q, r):
    u = (q[0] - p[0], q[1] - p[1])
    v = (r[0] - p[0], r[1] - p[1])
    return abs(det2(u[0], v[0], u[1], v[1])) / 2
''',
[('worked example', 'r = det3([[1,2,0],[0,1,3],[2,0,1]])\nassert abs(r - 13) < 1e-9, f"expected 13, got {r}"'),
 ('practice Q7', 'r = det3([[2,1,0],[1,3,1],[0,1,2]])\nassert abs(r - 8) < 1e-9, f"expected 8, got {r}"'),
 ('singular', 'r = det3([[1,2,3],[4,5,6],[7,8,9]])\nassert abs(r) < 1e-9, f"expected 0, got {r}"'),
 ('matches numpy', 'import numpy as np\nrng = np.random.default_rng(3); M = rng.normal(size=(3,3))\nassert abs(det3(M.tolist()) - np.linalg.det(M)) < 1e-9, "does not match np.linalg.det"'),
 ('triangle', 'r = triangle_area((1,1),(4,2),(2,5))\nassert abs(r - 5.5) < 1e-9, f"expected 5.5, got {r}"'),
 ('triangle, clockwise order', 'r = triangle_area((1,1),(2,5),(4,2))\nassert abs(r - 5.5) < 1e-9, f"area must be positive; got {r}"')])

# ---------------- Chapter 7 ----------------
prob('ch7a', 'ch7', 'Inverting a 2×2 matrix (or refusing to)',
 '<p>Write <code>inverse2(A)</code> for a 2×2 list of rows. Return the inverse as a list of rows using the formula from the chapter, or <code>None</code> if the determinant is 0 (the plane was squashed, so it can\'t be undone).</p>',
'''
def inverse2(A):
    (a, b), (c, d) = A
    pass
''',
'''
def inverse2(A):
    (a, b), (c, d) = A
    D = a * d - b * c
    if abs(D) < 1e-12:
        return None
    return [[d / D, -b / D], [-c / D, a / D]]
''',
[('Q1', CLOSE + 'r = inverse2([[2,1],[5,3]])\nassert r is not None and _close(r, [[3,-1],[-5,2]]), f"got {r}"'),
 ('worked example', CLOSE + 'r = inverse2([[1,2],[3,4]])\nassert r is not None and _close(r, [[-2,1],[1.5,-0.5]]), f"got {r}"'),
 ('singular -> None', 'r = inverse2([[1,2],[2,4]])\nassert r is None, f"det is 0, expected None, got {r}"'),
 ('A times inverse is I', CLOSE + 'import numpy as np\nA = [[3,-2],[5,4]]\nassert _close(np.array(A) @ np.array(inverse2(A)), np.eye(2)), "A @ inverse2(A) should be the identity"')])

prob('ch7b', 'ch7', 'Linear regression with the normal equations',
 '<p>Linear regression finds weights w minimising ‖Xw − y‖². The answer solves the square system <b>(XᵀX) w = Xᵀy</b>. Write <code>fit(X, y, lam=0.0)</code>:</p><ol><li>Add a column of ones at the <b>front</b> of X (so w[0] is the bias).</li><li>Solve <code>(XᵀX + lam·I) w = Xᵀy</code> with <code>np.linalg.solve</code>. The lam·I term is <i>ridge regression</i>: it makes the matrix invertible even when features are redundant (chapter 2!).</li><li>Return w.</li></ol>',
'''
import numpy as np

def fit(X, y, lam=0.0):
    X = np.asarray(X, float); y = np.asarray(y, float)
    pass
''',
'''
import numpy as np

def fit(X, y, lam=0.0):
    X = np.asarray(X, float); y = np.asarray(y, float)
    Xb = np.column_stack([np.ones(len(X)), X])
    A = Xb.T @ Xb + lam * np.eye(Xb.shape[1])
    return np.linalg.solve(A, Xb.T @ y)
''',
[('recover y = 3 + 2a - b', 'import numpy as np\nrng = np.random.default_rng(4); X = rng.normal(size=(50,2)); y = 3 + 2*X[:,0] - X[:,1]\nw = fit(X, y)\nassert np.allclose(w, [3,2,-1]), f"expected [3, 2, -1], got {np.round(w,4)}"'),
 ('one feature, noisy', 'import numpy as np\nX = np.array([[0],[1],[2],[3]]); y = np.array([1,3,5,8])\nw = fit(X, y)\nassert np.allclose(w, [0.8, 2.3]), f"least-squares line is 0.8 + 2.3x; got {np.round(w,4)}"'),
 ('ridge handles a duplicated feature', 'import numpy as np\nx = np.arange(6.0); X = np.column_stack([x, x]); y = 1 + 4*x\nw = fit(X, y, lam=1e-6)\nassert np.all(np.isfinite(w)) and np.allclose(w[1]+w[2], 4, atol=1e-3), f"with duplicate columns the two weights should share 4; got {np.round(w,4)}"'),
 ('returns bias first', 'import numpy as np\nw = fit([[1],[2],[3]], [10,10,10])\nassert np.allclose(w, [10, 0]), f"constant data: expected [10, 0], got {np.round(w,4)}"')])

# ---------------- Chapter 8 ----------------
prob('ch8a', 'ch8', 'Shapes of a neural network\'s weight matrices',
 '<p>A layer taking n inputs to m outputs has an <b>m×n</b> weight matrix (non-square!) and m biases. Given layer sizes such as <code>[784, 128, 10]</code> (an MNIST classifier), write:</p><ul><li><code>weight_shapes(sizes)</code>: the list of (rows, cols) tuples, e.g. <code>[(128, 784), (10, 128)]</code>;</li><li><code>count_params(sizes)</code>: the total number of weights plus biases.</li></ul>',
'''
def weight_shapes(sizes):
    pass

def count_params(sizes):
    pass
''',
'''
def weight_shapes(sizes):
    return [(sizes[i + 1], sizes[i]) for i in range(len(sizes) - 1)]

def count_params(sizes):
    return sum(m * n + m for m, n in weight_shapes(sizes))
''',
[('MNIST shapes', 'r = weight_shapes([784,128,10])\nassert list(r) == [(128,784),(10,128)], f"got {r}"'),
 ('MNIST params', 'r = count_params([784,128,10])\nassert r == 101770, f"expected 101770, got {r}"'),
 ('2D -> 3D layer', 'assert list(weight_shapes([2,3])) == [(3,2)], "a 2D->3D layer is 3x2"'),
 ('deeper net', 'r = count_params([4,8,8,1])\nassert r == 4*8+8 + 8*8+8 + 8*1+1, f"got {r}"')])

# ---------------- Chapter 9 ----------------
prob('ch9a', 'ch9', 'Cosine similarity and semantic search',
 '<p>Search engines and RAG systems find documents whose embeddings point in nearly the same direction as the query. Write <code>cosine(a, b)</code> = a·b / (|a||b|) and <code>top_k(query, E, k)</code>, which returns the indices of the k rows of matrix E most similar to the query, best first. numpy allowed.</p>',
'''
import numpy as np

def cosine(a, b):
    pass

def top_k(query, E, k):
    pass
''',
'''
import numpy as np

def cosine(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))

def top_k(query, E, k):
    E = np.asarray(E, float); q = np.asarray(query, float)
    sims = E @ q / (np.linalg.norm(E, axis=1) * np.linalg.norm(q))
    return list(np.argsort(-sims)[:k])
''',
[('45 degrees', 'r = cosine([1,0],[1,1])\nassert abs(r - 2**-0.5) < 1e-9, f"got {r}"'),
 ('perpendicular', 'assert abs(cosine([3,4],[4,-3])) < 1e-9, "perpendicular vectors have cosine 0"'),
 ('length does not matter', 'assert abs(cosine([1,2,3],[10,20,30]) - 1) < 1e-9, "parallel vectors have cosine 1"'),
 ('search', 'E = [[1,0,0],[0.9,0.1,0],[0,1,0],[-1,0,0],[5,5,0]]\nr = [int(i) for i in top_k([1,0,0], E, 3)]\nassert r == [0,1,4], f"expected [0, 1, 4], got {r}"')])

prob('ch9b', 'ch9', 'Scaled dot-product attention (the heart of transformers)',
 '<p>In a transformer, a query vector q scores every key with a dot product, the scores go through softmax, and the output is the weighted average of the value rows. For one query:</p><p style="text-align:center"><code>weights = softmax(K @ q / √d)</code>, &nbsp; <code>output = weights @ V</code></p><p>where K is n×d (one key per row), V is n×d<sub>v</sub>, and softmax(z) = exp(z − max z) / Σ exp(z − max z). Write <code>softmax(z)</code> and <code>attention(q, K, V)</code> returning <code>(output, weights)</code>.</p>',
'''
import numpy as np

def softmax(z):
    pass

def attention(q, K, V):
    q, K, V = np.asarray(q, float), np.asarray(K, float), np.asarray(V, float)
    pass
''',
'''
import numpy as np

def softmax(z):
    z = np.asarray(z, float)
    e = np.exp(z - z.max())
    return e / e.sum()

def attention(q, K, V):
    q, K, V = np.asarray(q, float), np.asarray(K, float), np.asarray(V, float)
    w = softmax(K @ q / np.sqrt(K.shape[1]))
    return w @ V, w
''',
[('softmax sums to 1', 'import numpy as np\nr = softmax([1,2,3])\nassert abs(np.sum(r) - 1) < 1e-9 and np.all(np.diff(r) > 0), f"got {r}"'),
 ('softmax is stable', 'import numpy as np\nr = softmax([1000, 1000])\nassert np.allclose(r, [0.5, 0.5]), "subtract the max before exp to avoid overflow"'),
 ('equal scores -> plain average', 'import numpy as np\nout, w = attention([0,0], [[1,0],[0,1]], [[2,4],[6,8]])\nassert np.allclose(w, [0.5,0.5]) and np.allclose(out, [4,6]), f"got out={out}, w={w}"'),
 ('matches reference', 'import numpy as np\nrng = np.random.default_rng(5); q = rng.normal(size=4); K = rng.normal(size=(6,4)); V = rng.normal(size=(6,3))\nout, w = attention(q, K, V)\ns = K @ q / 2.0; e = np.exp(s - s.max()); ww = e/e.sum()\nassert np.allclose(w, ww) and np.allclose(out, ww @ V), "weights or output do not match"')])

# ---------------- Chapter 10 ----------------
prob('ch10a', 'ch10', 'Cross products and surface normals',
 '<p>3D vision and graphics need the <b>normal</b> of each triangle in a mesh, for lighting, collision and surface reconstruction. Write <code>cross(a, b)</code> without numpy, then <code>unit_normal(p0, p1, p2)</code>: the unit vector along (p1 − p0) × (p2 − p0).</p>',
'''
import math

def cross(a, b):
    pass

def unit_normal(p0, p1, p2):
    pass
''',
'''
import math

def cross(a, b):
    return [a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0]]

def unit_normal(p0, p1, p2):
    u = [p1[i] - p0[i] for i in range(3)]
    v = [p2[i] - p0[i] for i in range(3)]
    n = cross(u, v)
    L = math.sqrt(sum(x * x for x in n))
    return [x / L for x in n]
''',
[('i x j = k', CLOSE + 'assert _close(cross([1,0,0],[0,1,0]), [0,0,1]), "i x j should be k"'),
 ('practice Q4', CLOSE + 'r = cross([1,2,3],[4,5,6])\nassert _close(r, [-3,6,-3]), f"got {r}"'),
 ('anti-commutative', CLOSE + 'a, b = [2,0,1], [1,3,0]\nassert _close(cross(a,b), [-x for x in cross(b,a)]), "a x b should be -(b x a)"'),
 ('triangle normal', CLOSE + 'r = unit_normal([1,0,0],[0,1,0],[0,0,1])\ns = 3**-0.5\nassert _close(r, [s,s,s]), f"got {r}"')])

# ---------------- Chapter 11 ----------------
prob('ch11a', 'ch11', 'Volume of a box = x · (v × w)',
 '<p>Write <code>triple(x, v, w)</code> = x·(v × w) using numpy\'s <code>np.cross</code> and <code>np.dot</code>. The tests check that it equals det[x v w] and that sliding x parallel to the base doesn\'t change the volume.</p>',
'''
import numpy as np

def triple(x, v, w):
    pass
''',
'''
import numpy as np

def triple(x, v, w):
    return float(np.dot(x, np.cross(v, w)))
''',
[('unit cube', 'assert abs(triple([0,0,1],[1,0,0],[0,1,0]) - 1) < 1e-9, "the unit cube has volume 1"'),
 ('equals the determinant', 'import numpy as np\nrng = np.random.default_rng(6); x,v,w = rng.normal(size=(3,3))\nassert abs(triple(x,v,w) - np.linalg.det(np.column_stack([x,v,w]))) < 1e-9, "should equal det[x v w]"'),
 ('only height matters', 'v, w = [1.5,0,0],[0.5,1.5,0]\nassert abs(triple([0.3,0.7,2],v,w) - triple([-1,4,2],v,w)) < 1e-9, "same height -> same volume"'),
 ('flat box', 'assert abs(triple([1,1,1],[1,2,3],[4,5,6])) < 1e-9, "(1,1,1) lies in the plane of v and w"')])

# ---------------- Chapter 12 ----------------
prob('ch12a', 'ch12', 'Cramer\'s rule for any size',
 '<p>Write <code>cramer(A, b)</code> for an n×n system: xᵢ = det(Aᵢ)/det(A), where Aᵢ is A with column i replaced by b. Use <code>np.linalg.det</code>. Raise <code>ValueError</code> if |det A| &lt; 1e-12.</p>',
'''
import numpy as np

def cramer(A, b):
    A = np.asarray(A, float); b = np.asarray(b, float)
    pass
''',
'''
import numpy as np

def cramer(A, b):
    A = np.asarray(A, float); b = np.asarray(b, float)
    D = np.linalg.det(A)
    if abs(D) < 1e-12:
        raise ValueError("singular matrix")
    x = np.empty(len(b))
    for i in range(len(b)):
        Ai = A.copy()
        Ai[:, i] = b
        x[i] = np.linalg.det(Ai) / D
    return x
''',
[('2x2', 'import numpy as np\nassert np.allclose(cramer([[2,1],[1,3]],[5,10]), [1,3]), "expected [1, 3]"'),
 ('3x3', 'import numpy as np\nassert np.allclose(cramer([[2,1,-1],[1,-1,1],[1,2,1]],[3,0,6]), [1,2,1]), "expected [1, 2, 1]"'),
 ('matches np.linalg.solve', 'import numpy as np\nrng = np.random.default_rng(7); A = rng.normal(size=(4,4)); b = rng.normal(size=4)\nassert np.allclose(cramer(A,b), np.linalg.solve(A,b)), "does not match solve"'),
 ('singular raises', 'try:\n    cramer([[1,2],[2,4]],[1,2])\n    raise AssertionError("expected ValueError")\nexcept ValueError:\n    pass')])

# ---------------- Chapter 13 ----------------
prob('ch13a', 'ch13', 'Translating between coordinate systems',
 '<p>B is a matrix whose <b>columns</b> are a new basis. Write <code>to_basis(B, v)</code> (our coordinates → theirs, by solving B c = v) and <code>in_their_language(B, M)</code>, which returns B⁻¹MB. Use numpy.</p>',
'''
import numpy as np

def to_basis(B, v):
    pass

def in_their_language(B, M):
    pass
''',
'''
import numpy as np

def to_basis(B, v):
    return np.linalg.solve(np.asarray(B, float), np.asarray(v, float))

def in_their_language(B, M):
    B = np.asarray(B, float)
    return np.linalg.inv(B) @ np.asarray(M, float) @ B
''',
[("Jennifer's (5,4)", 'import numpy as np\nB = [[2,-1],[1,1]]\nassert np.allclose(to_basis(B,[5,4]), [3,1]), "expected [3, 1]"'),
 ("Jennifer's (3,0)", 'import numpy as np\nassert np.allclose(to_basis([[2,-1],[1,1]],[3,0]), [1,-1]), "expected [1, -1]"'),
 ('rotation in her language', 'import numpy as np\nr = in_their_language([[2,-1],[1,1]], [[0,-1],[1,0]])\nassert np.allclose(r, np.array([[1,-2],[5,-1]])/3), f"got {np.round(r,4)}"'),
 ('eigenbasis diagonalises', 'import numpy as np\nr = in_their_language([[1,1],[0,-1]], [[3,1],[0,2]])\nassert np.allclose(r, [[3,0],[0,2]]), f"got {np.round(r,4)}"')])

# ---------------- Chapter 14 ----------------
prob('ch14a', 'ch14', 'Power iteration: the dominant eigenvector (PageRank, spectral norm)',
 '<p>Multiply a vector by A over and over, normalising each time, and it lines up with the eigenvector of the largest |λ|. That is how PageRank works, and how GANs estimate a layer\'s spectral norm. Write <code>power_iteration(A, iters=500)</code>: start from a vector of ones, repeat v ← Av/|Av|, and return <code>(lam, v)</code> where lam = v·Av (v has length 1).</p>',
'''
import numpy as np

def power_iteration(A, iters=500):
    A = np.asarray(A, float)
    v = np.ones(A.shape[0])
    pass
''',
'''
import numpy as np

def power_iteration(A, iters=500):
    A = np.asarray(A, float)
    v = np.ones(A.shape[0])
    v = v / np.linalg.norm(v)
    for _ in range(iters):
        w = A @ v
        v = w / np.linalg.norm(w)
    return float(v @ A @ v), v
''',
[('[[4,1],[2,3]] -> 5', 'import numpy as np\nlam, v = power_iteration([[4,1],[2,3]])\nassert abs(lam - 5) < 1e-6, f"expected 5, got {lam}"'),
 ('eigenvector direction', 'import numpy as np\nlam, v = power_iteration([[4,1],[2,3]])\nassert abs(abs(v @ np.array([1,1])/np.sqrt(2)) - 1) < 1e-6, f"should line up with (1,1); got {v}"'),
 ('unit length', 'import numpy as np\nlam, v = power_iteration([[2,1],[1,2]])\nassert abs(np.linalg.norm(v) - 1) < 1e-9, "v should have length 1"'),
 ('matches numpy (symmetric 5x5)', 'import numpy as np\nrng = np.random.default_rng(8); X = rng.normal(size=(5,5)); A = X @ X.T\nlam, v = power_iteration(A, 2000)\nassert abs(lam - np.linalg.eigvalsh(A).max()) < 1e-6, "largest eigenvalue does not match"')])

prob('ch14b', 'ch14', 'PCA from scratch',
 '<p>Principal component analysis finds the directions in which data varies most: the eigenvectors of the covariance matrix with the largest eigenvalues. Write <code>pca(X, k)</code> for data X (one sample per row). Centre the columns, form C = XᵀX/(n−1), use <code>np.linalg.eigh</code>, and return a k×d array whose <b>rows</b> are the top-k unit eigenvectors, largest eigenvalue first.</p>',
'''
import numpy as np

def pca(X, k):
    X = np.asarray(X, float)
    pass
''',
'''
import numpy as np

def pca(X, k):
    X = np.asarray(X, float)
    Xc = X - X.mean(axis=0)
    C = Xc.T @ Xc / (len(X) - 1)
    vals, vecs = np.linalg.eigh(C)
    order = np.argsort(vals)[::-1][:k]
    return vecs[:, order].T
''',
[('finds the long axis', 'import numpy as np\nrng = np.random.default_rng(9); t = rng.normal(size=500); s = 0.1*rng.normal(size=500)\nX = np.column_stack([t + s, t - s]) + [5, -2]\nc = pca(X, 1)[0]\nassert abs(abs(c @ np.array([1,1])/np.sqrt(2)) - 1) < 1e-3, f"first component should be +-(1,1)/sqrt2; got {c}"'),
 ('shape', 'import numpy as np\nassert np.shape(pca(np.random.default_rng(1).normal(size=(30,4)), 2)) == (2,4), "expected shape (k, d)"'),
 ('orthonormal rows', 'import numpy as np\nP = pca(np.random.default_rng(2).normal(size=(40,5)), 3)\nassert np.allclose(P @ P.T, np.eye(3)), "components should be orthonormal"'),
 ('ordered by variance', 'import numpy as np\nrng = np.random.default_rng(3); X = rng.normal(size=(2000,3)) * [1, 5, 2]\nP = pca(X, 3)\nassert np.argmax(np.abs(P[0])) == 1 and np.argmax(np.abs(P[1])) == 2, "largest variance first"')])

# ---------------- Chapter 15 ----------------
prob('ch15a', 'ch15', 'The mean–product trick in code',
 '<p>Write <code>eig2(M)</code> for a 2×2 list of rows using m = (a+d)/2, p = ad − bc, λ = m ± √(m² − p). Return <code>(m + d, m − d)</code>. When m² − p &lt; 0, return complex numbers: use <code>cmath.sqrt</code>, which handles both cases.</p>',
'''
import cmath

def eig2(M):
    (a, b), (c, d) = M
    pass
''',
'''
import cmath

def eig2(M):
    (a, b), (c, d) = M
    m = (a + d) / 2
    p = a * d - b * c
    r = cmath.sqrt(m * m - p)
    l1, l2 = m + r, m - r
    if abs(r.imag) < 1e-12:
        return (l1.real, l2.real)
    return (l1, l2)
''',
[('[[8,4],[2,6]]', CLOSE + 'assert _close(eig2([[8,4],[2,6]]), (10,4)), f"got {eig2([[8,4],[2,6]])}"'),
 ('[[3,1],[4,1]]', CLOSE + 'assert _close(eig2([[3,1],[4,1]]), (2+5**0.5, 2-5**0.5)), "expected 2 +- sqrt5"'),
 ('repeated', CLOSE + 'assert _close(eig2([[5,-2],[2,1]]), (3,3)), "expected (3, 3)"'),
 ('rotation -> complex', CLOSE + 'assert _close(eig2([[0,-1],[1,0]]), (1j,-1j)), f"expected (1j, -1j), got {eig2([[0,-1],[1,0]])}"'),
 ('matches numpy', CLOSE + 'import numpy as np\nrng = np.random.default_rng(10); M = rng.normal(size=(2,2))\nassert _close(sorted(eig2(M.tolist()), key=lambda z:(z.real, z.imag)), sorted(np.linalg.eigvals(M), key=lambda z:(z.real, z.imag))), "does not match numpy"')])

prob('ch15b', 'ch15', 'Minimum, maximum or saddle? Reading a loss surface',
 '<p>At a point where the gradient is zero, the 2×2 Hessian H (second derivatives) decides what you\'re looking at: both eigenvalues &gt; 0 → <b>"minimum"</b>, both &lt; 0 → <b>"maximum"</b>, opposite signs → <b>"saddle"</b>. If either is 0 (within 1e-9), return <b>"degenerate"</b>. Saddle points, not local minima, are what usually slow down training of big networks. Write <code>classify(H)</code> for a symmetric H, using the trace/determinant idea from this chapter.</p>',
'''
def classify(H):
    (a, b), (c, d) = H
    pass
''',
'''
def classify(H):
    (a, b), (c, d) = H
    det = a * d - b * c
    tr = a + d
    if abs(det) < 1e-9:
        return "degenerate"
    if det < 0:
        return "saddle"
    return "minimum" if tr > 0 else "maximum"
''',
[('bowl x^2 + y^2', 'assert classify([[2,0],[0,2]]) == "minimum"'),
 ('dome', 'assert classify([[-1,0.5],[0.5,-3]]) == "maximum"'),
 ('saddle x^2 - y^2', 'assert classify([[2,0],[0,-2]]) == "saddle"'),
 ('tilted saddle', 'assert classify([[1,3],[3,1]]) == "saddle", "eigenvalues are 4 and -2"'),
 ('flat direction', 'assert classify([[1,1],[1,1]]) == "degenerate", "eigenvalues are 2 and 0"')])

# ---------------- Chapter 16 ----------------
prob('ch16a', 'ch16', 'The derivative as a matrix',
 '<p>Represent a polynomial c₀ + c₁x + … + c<sub>n−1</sub>x<sup>n−1</sup> by its coefficient list. Write <code>derivative_matrix(n)</code>, the n×n numpy matrix D with D @ coeffs = coefficients of the derivative, and <code>differentiate(coeffs)</code> using it. (Automatic differentiation in PyTorch and JAX relies on the same fact: derivatives are linear maps.)</p>',
'''
import numpy as np

def derivative_matrix(n):
    pass

def differentiate(coeffs):
    pass
''',
'''
import numpy as np

def derivative_matrix(n):
    D = np.zeros((n, n))
    for k in range(1, n):
        D[k - 1, k] = k
    return D

def differentiate(coeffs):
    c = np.asarray(coeffs, float)
    return derivative_matrix(len(c)) @ c
''',
[('4x4 matrix', 'import numpy as np\nassert np.allclose(derivative_matrix(4), [[0,1,0,0],[0,0,2,0],[0,0,0,3],[0,0,0,0]]), "see the matrix in the chapter"'),
 ('worked example', 'import numpy as np\nassert np.allclose(differentiate([5,3,2,-1]), [3,4,-3,0]), "d/dx(5+3x+2x^2-x^3) = 3+4x-3x^2"'),
 ('practice Q3', 'import numpy as np\nassert np.allclose(differentiate([1,2,3,4]), [2,6,12,0])'),
 ('constants die', 'import numpy as np\nassert np.allclose(differentiate([7]), [0]), "the derivative of a constant is 0"'),
 ('linear', 'import numpy as np\nf, g = np.array([1,2,0,5.]), np.array([0,-1,4,2.])\nassert np.allclose(differentiate(2*f + 3*g), 2*differentiate(f) + 3*differentiate(g)), "D should be linear"')])
