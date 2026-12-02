"""Chapter coding problems for Module 4: Optimization. numpy only; every test is deterministic."""
P = []
def prob(id, ch, title, prompt, starter, solution, tests):
    P.append(dict(id=id, ch=ch, title=title, prompt=prompt, starter=starter.strip('\n') + '\n', solution=solution.strip('\n') + '\n',
                  tests=[dict(name=n, code=c.strip('\n')) for n, c in tests]))

# ---------------- Chapter 1 ----------------
prob('optimization-ch1a', 'ch1', 'Mean squared error and a brute-force search of the landscape',
 r'''<p>Before we learn to walk downhill, map the landscape by brute force. Write:</p>
<ul><li><code>mse(w, b, x, y)</code>: the mean squared error \(\frac1n\sum_i (w x_i + b - y_i)^2\) of the line \(\hat y = wx + b\) on numpy arrays <code>x</code>, <code>y</code>.</li>
<li><code>grid_search(x, y, ws, bs)</code>: try every pair <code>(w, b)</code> with <code>w</code> in <code>ws</code> and <code>b</code> in <code>bs</code>, and return the pair <code>(w, b)</code> with the smallest MSE.</li></ul>
<p>Grid search needs \(|ws|\times|bs|\) loss evaluations: fine for 2 parameters, hopeless for a million. That's why we need gradients.</p>''',
'''
import numpy as np

def mse(w, b, x, y):
    pass

def grid_search(x, y, ws, bs):
    # return (best_w, best_b)
    pass
''',
'''
import numpy as np

def mse(w, b, x, y):
    x = np.asarray(x, dtype=float); y = np.asarray(y, dtype=float)
    return float(np.mean((w * x + b - y) ** 2))

def grid_search(x, y, ws, bs):
    best, best_loss = None, np.inf
    for w in ws:
        for b in bs:
            L = mse(w, b, x, y)
            if L < best_loss:
                best, best_loss = (w, b), L
    return best
''',
[('mse on the chapter data', 'import numpy as np\nx = np.array([-2, -1, 0, 1, 2.]); y = np.array([-1.9, -0.4, 0.6, 1.5, 2.9])\nr = mse(1.15, 0.54, x, y)\nassert abs(r - 0.0214) < 1e-9, f"mse(1.15, 0.54) should be 0.0214, got {r}"'),
 ('mse of a perfect fit is 0', 'import numpy as np\nx = np.array([0, 1, 2.]); r = mse(2, 1, x, 2 * x + 1)\nassert abs(r) < 1e-12, f"got {r}"'),
 ('mse divides by n', 'import numpy as np\nr = mse(1, 0, np.array([1., 2.]), np.array([1., 4.]))\nassert abs(r - 2) < 1e-12, f"errors 0 and -2 give MSE (0 + 4)/2 = 2, got {r}"'),
 ('grid search finds the best line', 'import numpy as np\nx = np.array([-2, -1, 0, 1, 2.]); y = np.array([-1.9, -0.4, 0.6, 1.5, 2.9])\nws = np.round(np.arange(-3, 3.001, 0.05), 2); bs = np.round(np.arange(-3, 3.001, 0.01), 2)\nw, b = grid_search(x, y, ws, bs)\nassert abs(w - 1.15) < 1e-9 and abs(b - 0.54) < 1e-9, f"expected (1.15, 0.54), got {(w, b)}"'),
 ('grid search on a tiny grid', 'import numpy as np\nr = grid_search(np.array([1., 2.]), np.array([1., 3.]), [0, 1, 2], [-1, 0, 1])\nassert tuple(r) == (2, -1), f"on this grid the best pair is (2, -1), got {r}"')])

# ---------------- Chapter 2 ----------------
prob('optimization-ch2a', 'ch2', 'Gradient descent, the one-line rule',
 r'''<p>Write <code>gradient_descent(grad, x0, lr, steps)</code>. <code>grad</code> is a function returning the gradient (a numpy array) at a point. Start at <code>x0</code>, apply \(x \leftarrow x - \eta\,\nabla f(x)\) exactly <code>steps</code> times, and return the <b>list of all points visited</b>, including <code>x0</code> (so it has <code>steps + 1</code> entries, each a numpy array).</p>
<p>Careful: don't modify <code>x0</code> in place, and store a copy of each point.</p>''',
'''
import numpy as np

def gradient_descent(grad, x0, lr, steps):
    x = np.array(x0, dtype=float)
    path = [x.copy()]
    # your loop here
    return path
''',
'''
import numpy as np

def gradient_descent(grad, x0, lr, steps):
    x = np.array(x0, dtype=float)
    path = [x.copy()]
    for _ in range(steps):
        x = x - lr * grad(x)
        path.append(x.copy())
    return path
''',
[('two steps by hand (chapter example)', 'import numpy as np\ng = lambda p: np.array([2 * p[0], 6 * p[1]])\npath = gradient_descent(g, [2, 1], 0.1, 2)\nassert len(path) == 3, f"expected 3 points, got {len(path)}"\nassert np.allclose(path[1], [1.6, 0.4]) and np.allclose(path[2], [1.28, 0.16]), f"got {path}"'),
 ('halving the distance', 'import numpy as np\npath = gradient_descent(lambda w: 2 * (w - 5), [1.0], 0.25, 3)\nassert np.allclose(path[-1], [4.5]), f"expected 4.5 after 3 steps, got {path[-1]}"'),
 ('converges on a bowl', 'import numpy as np\npath = gradient_descent(lambda p: np.array([2 * (p[0] - 1), 4 * (p[1] + 2)]), [0, 0], 0.1, 200)\nassert np.allclose(path[-1], [1, -2], atol=1e-6), f"expected (1, -2), got {path[-1]}"'),
 ('does not modify x0', 'import numpy as np\nx0 = np.array([3.0]); gradient_descent(lambda x: 2 * x, x0, 0.1, 5)\nassert x0[0] == 3.0, "x0 was changed in place"')])

prob('optimization-ch2b', 'ch2', 'Check your gradient numerically',
 r'''<p>A wrong gradient is the most common bug in hand-written training code. The fix is a <b>gradient check</b>: compare against finite differences. Write <code>numerical_grad(f, x, h=1e-5)</code> that returns a numpy array whose \(i\)-th entry is the central difference</p>
\[\frac{f(x + h e_i) - f(x - h e_i)}{2h},\]
<p>where \(e_i\) is the \(i\)-th unit vector. <code>f</code> takes a numpy array and returns a number.</p>''',
'''
import numpy as np

def numerical_grad(f, x, h=1e-5):
    x = np.array(x, dtype=float)
    g = np.zeros_like(x)
    # fill in g[i] for each coordinate
    return g
''',
'''
import numpy as np

def numerical_grad(f, x, h=1e-5):
    x = np.array(x, dtype=float)
    g = np.zeros_like(x)
    for i in range(x.size):
        e = np.zeros_like(x); e[i] = h
        g[i] = (f(x + e) - f(x - e)) / (2 * h)
    return g
''',
[('x^2 + 3y^2 at (1, 2)', 'import numpy as np\ng = numerical_grad(lambda p: p[0]**2 + 3 * p[1]**2, [1, 2])\nassert np.allclose(g, [2, 12], atol=1e-6), f"expected (2, 12), got {g}"'),
 ('a 4D function', 'import numpy as np\nf = lambda p: np.sum(np.sin(p)) + p[0] * p[3]\nx = np.array([0.1, 0.2, 0.3, 0.4]); g = numerical_grad(f, x)\nassert np.allclose(g, np.cos(x) + np.array([0.4, 0, 0, 0.1]), atol=1e-7), f"got {g}"'),
 ('matches the MSE gradient of a line fit', 'import numpy as np\nX = np.array([-2, -1, 0, 1, 2.]); Y = np.array([-1.9, -0.4, 0.6, 1.5, 2.9])\nL = lambda p: np.mean((p[0] * X + p[1] - Y) ** 2)\np = np.array([-1.0, 2.0]); r = p[0] * X + p[1] - Y\nexact = np.array([np.mean(2 * r * X), np.mean(2 * r)])\nassert np.allclose(numerical_grad(L, p), exact, atol=1e-6), "should match the exact gradient"')])

# ---------------- Chapter 3 ----------------
prob('optimization-ch3a', 'ch3', 'Gradient descent on a quadratic bowl, and its speed limit',
 r'''<p>For \(f(x) = \tfrac12 x^\top A x\) (with \(A\) symmetric positive definite) the gradient is \(Ax\). Write:</p>
<ul><li><code>gd_quadratic(A, x0, lr, steps)</code>: run gradient descent and return the final point.</li>
<li><code>max_stable_lr(A)</code>: the boundary \(2/\lambda_{\max}\) (use <code>np.linalg.eigvalsh</code>).</li>
<li><code>best_lr(A)</code>: \(2/(\lambda_{\min} + \lambda_{\max})\).</li>
<li><code>rate(A, lr)</code>: the worst-case shrink factor per step, \(\max_i |1 - \eta\lambda_i|\).</li></ul>''',
'''
import numpy as np

def gd_quadratic(A, x0, lr, steps):
    pass

def max_stable_lr(A):
    pass

def best_lr(A):
    pass

def rate(A, lr):
    pass
''',
'''
import numpy as np

def gd_quadratic(A, x0, lr, steps):
    A = np.asarray(A, dtype=float); x = np.array(x0, dtype=float)
    for _ in range(steps):
        x = x - lr * (A @ x)
    return x

def max_stable_lr(A):
    return 2.0 / np.max(np.linalg.eigvalsh(np.asarray(A, dtype=float)))

def best_lr(A):
    lam = np.linalg.eigvalsh(np.asarray(A, dtype=float))
    return 2.0 / (lam.min() + lam.max())

def rate(A, lr):
    lam = np.linalg.eigvalsh(np.asarray(A, dtype=float))
    return float(np.max(np.abs(1 - lr * lam)))
''',
[('one step', 'import numpy as np\nr = gd_quadratic([[1, 0], [0, 10]], [1, 1], 0.1, 1)\nassert np.allclose(r, [0.9, 0.0]), f"factors 0.9 and 0 give (0.9, 0), got {r}"'),
 ('max stable lr', 'import numpy as np\nr = max_stable_lr([[3, 1], [1, 3]])\nassert abs(r - 0.5) < 1e-12, f"eigenvalues 4 and 2 give 2/4 = 0.5, got {r}"'),
 ('best lr and its rate', 'import numpy as np\nA = [[2, 0], [0, 50]]\nassert abs(best_lr(A) - 2 / 52) < 1e-12, f"got {best_lr(A)}"\nassert abs(rate(A, best_lr(A)) - 24 / 26) < 1e-12, f"got {rate(A, best_lr(A))}"'),
 ('diverges above the limit', 'import numpy as np\nA = np.array([[1., 0], [0, 10]])\nr = gd_quadratic(A, [1, 1], 1.05 * max_stable_lr(A), 200)\nassert np.linalg.norm(r) > 1e3, "just above 2/lambda_max the iterates should blow up"'),
 ('converges below the limit', 'import numpy as np\nA = np.array([[4., 1], [1, 2]])\nr = gd_quadratic(A, [3, -2], 0.9 * max_stable_lr(A), 500)\nassert np.linalg.norm(r) < 1e-8, f"should converge to 0, got {r}"')])

# ---------------- Chapter 4 ----------------
prob('optimization-ch4a', 'ch4', 'Mini-batch SGD for linear regression',
 r'''<p>Linear regression: predictions \(Xw\), loss \(L(w) = \frac1n\|Xw - y\|^2\) over the rows you use. Write:</p>
<ul><li><code>mse_grad(X, y, w)</code>: the gradient \(\frac2n X^\top(Xw - y)\) for the rows given.</li>
<li><code>sgd(X, y, w0, lr, batch_size, epochs, seed=0)</code>: mini-batch SGD. Create <code>rng = np.random.default_rng(seed)</code> once. Each epoch, take <code>perm = rng.permutation(N)</code> and walk through it in consecutive chunks of <code>batch_size</code> (the last chunk may be smaller), taking one step per chunk with <code>mse_grad</code> on those rows. Return the final <code>w</code>.</li></ul>
<p>With <code>batch_size = N</code> this is exactly full-batch gradient descent, one step per epoch.</p>''',
'''
import numpy as np

def mse_grad(X, y, w):
    pass

def sgd(X, y, w0, lr, batch_size, epochs, seed=0):
    rng = np.random.default_rng(seed)
    w = np.array(w0, dtype=float)
    N = len(y)
    # for each epoch: shuffle, then step through the chunks
    return w
''',
'''
import numpy as np

def mse_grad(X, y, w):
    X = np.asarray(X, dtype=float); y = np.asarray(y, dtype=float)
    return 2.0 / len(y) * X.T @ (X @ w - y)

def sgd(X, y, w0, lr, batch_size, epochs, seed=0):
    rng = np.random.default_rng(seed)
    X = np.asarray(X, dtype=float); y = np.asarray(y, dtype=float)
    w = np.array(w0, dtype=float)
    N = len(y)
    for _ in range(epochs):
        perm = rng.permutation(N)
        for s in range(0, N, batch_size):
            idx = perm[s:s + batch_size]
            w = w - lr * mse_grad(X[idx], y[idx], w)
    return w
''',
[('gradient', 'import numpy as np\nX = np.array([[1., 2], [3, 4], [5, 6]]); y = np.array([1., 0, 2]); w = np.array([0.5, -1])\ng = mse_grad(X, y, w)\nassert np.allclose(g, 2 / 3 * X.T @ (X @ w - y)), f"got {g}"'),
 ('full batch = gradient descent', 'import numpy as np\nr = np.random.default_rng(1); X = r.normal(size=(20, 3)); y = r.normal(size=20)\nw = np.zeros(3)\nfor _ in range(7): w = w - 0.05 * 2 / 20 * X.T @ (X @ w - y)\nassert np.allclose(sgd(X, y, np.zeros(3), 0.05, 20, 7), w), "batch_size = N should match 7 full gradient steps"'),
 ('uses the specified shuffling', 'import numpy as np\nr = np.random.default_rng(2); X = r.normal(size=(10, 2)); y = r.normal(size=10)\nrng = np.random.default_rng(5); w = np.zeros(2)\nfor _ in range(2):\n    p = rng.permutation(10)\n    for s in range(0, 10, 4):\n        i = p[s:s+4]; w = w - 0.1 * 2 / len(i) * X[i].T @ (X[i] @ w - y[i])\nassert np.allclose(sgd(X, y, [0, 0], 0.1, 4, 2, seed=5), w), "follow the shuffle-then-chunk recipe exactly (last chunk has 2 rows)"'),
 ('gets close to least squares', 'import numpy as np\nr = np.random.default_rng(3); X = np.c_[r.normal(size=200), np.ones(200)]; y = X @ np.array([1.5, -0.5]) + 0.3 * r.normal(size=200)\nw = sgd(X, y, [0, 0], 0.02, 10, 30, seed=0)\nbest = np.linalg.lstsq(X, y, rcond=None)[0]\nassert np.linalg.norm(w - best) < 0.05, f"SGD ended at {w}, least squares is {best}"')])

# ---------------- Chapter 5 ----------------
prob('optimization-ch5a', 'ch5', 'Gradient descent with momentum',
 r'''<p>Write <code>momentum(grad, x0, lr, beta, steps)</code> using the heavy-ball update with \(v_0 = 0\):</p>
\[v \leftarrow \beta v + \nabla f(x), \qquad x \leftarrow x - \eta v.\]
<p>Return the list of all points visited, including <code>x0</code> (<code>steps + 1</code> numpy arrays). With <code>beta = 0</code> it must reproduce plain gradient descent.</p>''',
'''
import numpy as np

def momentum(grad, x0, lr, beta, steps):
    x = np.array(x0, dtype=float)
    v = np.zeros_like(x)
    path = [x.copy()]
    return path
''',
'''
import numpy as np

def momentum(grad, x0, lr, beta, steps):
    x = np.array(x0, dtype=float)
    v = np.zeros_like(x)
    path = [x.copy()]
    for _ in range(steps):
        v = beta * v + grad(x)
        x = x - lr * v
        path.append(x.copy())
    return path
''',
[('constant slope builds speed', 'import numpy as np\npath = momentum(lambda x: np.array([2.0]), [0.0], 0.1, 0.9, 3)\nsteps = [path[i][0] - path[i+1][0] for i in range(3)]\nassert np.allclose(steps, [0.2, 0.38, 0.542]), f"step sizes should be 0.2, 0.38, 0.542, got {steps}"'),
 ('beta = 0 is plain GD', 'import numpy as np\npath = momentum(lambda w: 2 * (w - 5), [1.0], 0.25, 0.0, 3)\nassert np.allclose(path[-1], [4.5]), f"got {path[-1]}"'),
 ('beats GD on a narrow valley', 'import numpy as np\nA = np.diag([1.0, 100.0]); g = lambda x: A @ x\nm = momentum(g, [1, 1], 0.01, 0.9, 150)[-1]\nx = np.array([1., 1]);\nfor _ in range(150): x = x - 0.01 * g(x)\nassert np.linalg.norm(m) < 0.01 * np.linalg.norm(x), f"momentum should be far closer to 0: {np.linalg.norm(m)} vs GD {np.linalg.norm(x)}"'),
 ('path length', 'import numpy as np\nassert len(momentum(lambda x: x, [1.0, 2.0], 0.1, 0.5, 4)) == 5, "steps + 1 points"')])

# ---------------- Chapter 6 ----------------
prob('optimization-ch6a', 'ch6', 'Bias-corrected running averages',
 r'''<p>Write <code>ewa(values, beta, correct=True)</code> that returns a numpy array of the running averages \(v_t = \beta v_{t-1} + (1-\beta)g_t\) (with \(v_0 = 0\)) for \(t = 1, \dots, T\). If <code>correct</code> is true, return the bias-corrected \(\hat v_t = v_t/(1-\beta^t)\) instead.</p>''',
'''
import numpy as np

def ewa(values, beta, correct=True):
    pass
''',
'''
import numpy as np

def ewa(values, beta, correct=True):
    v, out = 0.0, []
    for t, g in enumerate(values, start=1):
        v = beta * v + (1 - beta) * g
        out.append(v / (1 - beta ** t) if correct else v)
    return np.array(out)
''',
[('raw average starts small', 'import numpy as np\nr = ewa([5, 5, 5], 0.9, correct=False)\nassert np.allclose(r, [0.5, 0.95, 1.355]), f"got {r}"'),
 ('corrected average of a constant is the constant', 'import numpy as np\nr = ewa([5] * 20, 0.9)\nassert np.allclose(r, 5), f"got {r}"'),
 ('corrected first value', 'import numpy as np\nr = ewa([3.0, 1.0], 0.5)\nassert np.allclose(r, [3.0, 5/3]), f"t=2: v=1.25, corrected 1.25/0.75 = 5/3; got {r}"')])

prob('optimization-ch6b', 'ch6', 'Adam from scratch',
 r'''<p>Write <code>adam(grad, x0, lr=0.001, beta1=0.9, beta2=0.999, eps=1e-8, steps=100)</code> returning the final point. Use the update from the chapter, element-wise, with \(t\) counting from 1:</p>
\[m \leftarrow \beta_1 m + (1-\beta_1)g,\quad v \leftarrow \beta_2 v + (1-\beta_2)g^2,\quad x \leftarrow x - \eta\,\frac{m/(1-\beta_1^t)}{\sqrt{v/(1-\beta_2^t)} + \epsilon}.\]''',
'''
import numpy as np

def adam(grad, x0, lr=0.001, beta1=0.9, beta2=0.999, eps=1e-8, steps=100):
    x = np.array(x0, dtype=float)
    m = np.zeros_like(x); v = np.zeros_like(x)
    return x
''',
'''
import numpy as np

def adam(grad, x0, lr=0.001, beta1=0.9, beta2=0.999, eps=1e-8, steps=100):
    x = np.array(x0, dtype=float)
    m = np.zeros_like(x); v = np.zeros_like(x)
    for t in range(1, steps + 1):
        g = grad(x)
        m = beta1 * m + (1 - beta1) * g
        v = beta2 * v + (1 - beta2) * g * g
        mh = m / (1 - beta1 ** t); vh = v / (1 - beta2 ** t)
        x = x - lr * mh / (np.sqrt(vh) + eps)
    return x
''',
[('first step has size lr, whatever the gradient scale', 'import numpy as np\nr = adam(lambda x: np.array([0.5, -300.0, 1e-3]), [0, 0, 0], lr=0.01, steps=1)\nassert np.allclose(r, [-0.01, 0.01, -0.01], atol=1e-6), f"each coordinate should move by exactly lr against its gradient sign, got {r}"'),
 ('matches a reference run', 'import numpy as np\nA = np.array([[3., 1], [1, 2]]); g = lambda x: A @ x - np.array([1., -1])\nx = np.array([2., 2]); m = np.zeros(2); v = np.zeros(2)\nfor t in range(1, 51):\n    gg = g(x); m = .9*m + .1*gg; v = .999*v + .001*gg*gg\n    x = x - 0.05 * (m/(1-.9**t)) / (np.sqrt(v/(1-.999**t)) + 1e-8)\nassert np.allclose(adam(g, [2, 2], lr=0.05, steps=50), x), "should match the reference Adam loop"'),
 ('minimizes a badly scaled bowl', 'import numpy as np\ng = lambda x: np.array([0.01 * (x[0] - 3), 100 * (x[1] + 1)])\nr = adam(g, [0, 0], lr=0.05, steps=3000)\nassert np.allclose(r, [3, -1], atol=0.02), f"expected about (3, -1), got {r}"')])

# ---------------- Chapter 7 ----------------
prob('optimization-ch7a', 'ch7', 'Testing convexity: Hessians and chords',
 r'''<p>Write two convexity checks:</p>
<ul><li><code>is_convex_quadratic(A, tol=1e-9)</code>: the quadratic \(f(x) = \tfrac12x^\top Ax\) (with \(A\) symmetric) is convex exactly when every eigenvalue of \(A\) is \(\ge 0\). Return <code>True</code> or <code>False</code>, allowing eigenvalues down to <code>-tol</code>.</li>
<li><code>chord_gap(f, a, b, n=201)</code>: for 1D <code>f</code>, return the largest value of \(f(ta + (1-t)b) - \big(tf(a) + (1-t)f(b)\big)\) over <code>n</code> evenly spaced \(t\) in \([0, 1]\) (use <code>np.linspace(0, 1, n)</code>). A positive result means the curve pokes above the chord: proof of non-convexity.</li></ul>''',
'''
import numpy as np

def is_convex_quadratic(A, tol=1e-9):
    pass

def chord_gap(f, a, b, n=201):
    pass
''',
'''
import numpy as np

def is_convex_quadratic(A, tol=1e-9):
    return bool(np.all(np.linalg.eigvalsh(np.asarray(A, dtype=float)) >= -tol))

def chord_gap(f, a, b, n=201):
    t = np.linspace(0, 1, n)
    curve = np.array([f(ti * a + (1 - ti) * b) for ti in t])
    chord = t * f(a) + (1 - t) * f(b)
    return float(np.max(curve - chord))
''',
[('positive definite', 'assert is_convex_quadratic([[2, 1], [1, 2]]) is True, "eigenvalues 3 and 1: convex"'),
 ('positive diagonal but a saddle', 'assert is_convex_quadratic([[1, 2], [2, 1]]) is False, "eigenvalues 3 and -1: not convex"'),
 ('semidefinite counts as convex', 'assert is_convex_quadratic([[1, 1], [1, 1]]) is True, "eigenvalues 2 and 0: convex (flat in one direction)"'),
 ('chord of x^2 never fails', 'g = chord_gap(lambda x: x * x, -3, 2)\nassert abs(g) < 1e-12, f"for x^2 the max gap is 0 (at the ends), got {g}"'),
 ('chord of x^4/4 - x^2 fails', 'g = chord_gap(lambda x: x**4 / 4 - x * x, -1, 1)\nassert abs(g - 0.75) < 1e-9, f"midpoint 0 vs chord -0.75: gap 0.75, got {g}"')])

# ---------------- Chapter 8 ----------------
prob('optimization-ch8a', 'ch8', 'Classify critical points with a numerical Hessian',
 r'''<p>Write:</p>
<ul><li><code>hessian(f, x, h=1e-4)</code>: a numerical Hessian using central differences,
\[H_{ij} \approx \frac{f(x + he_i + he_j) - f(x + he_i - he_j) - f(x - he_i + he_j) + f(x - he_i - he_j)}{4h^2}.\]</li>
<li><code>classify(H, tol=1e-6)</code>: return <code>'min'</code> if all eigenvalues are \(\gt\) <code>tol</code>, <code>'max'</code> if all are \(\lt\) <code>-tol</code>, <code>'saddle'</code> if there are eigenvalues of both signs beyond <code>tol</code>, and <code>'degenerate'</code> otherwise.</li></ul>''',
'''
import numpy as np

def hessian(f, x, h=1e-4):
    pass

def classify(H, tol=1e-6):
    pass
''',
'''
import numpy as np

def hessian(f, x, h=1e-4):
    x = np.array(x, dtype=float); n = x.size; H = np.zeros((n, n))
    E = np.eye(n) * h
    for i in range(n):
        for j in range(n):
            H[i, j] = (f(x + E[i] + E[j]) - f(x + E[i] - E[j]) - f(x - E[i] + E[j]) + f(x - E[i] - E[j])) / (4 * h * h)
    return H

def classify(H, tol=1e-6):
    lam = np.linalg.eigvalsh((np.asarray(H, dtype=float) + np.asarray(H, dtype=float).T) / 2)
    if np.all(lam > tol): return 'min'
    if np.all(lam < -tol): return 'max'
    if np.any(lam > tol) and np.any(lam < -tol): return 'saddle'
    return 'degenerate'
''',
[('hessian of x^3 - 3x + y^2', 'import numpy as np\nf = lambda p: p[0]**3 - 3 * p[0] + p[1]**2\nH = hessian(f, [-1, 0])\nassert np.allclose(H, [[-6, 0], [0, 2]], atol=1e-4), f"expected diag(-6, 2), got {H}"'),
 ('mixed partials', 'import numpy as np\nH = hessian(lambda p: p[0]**2 + 4 * p[0] * p[1] + p[1]**2, [0.3, -0.7])\nassert np.allclose(H, [[2, 4], [4, 2]], atol=1e-4), f"got {H}"'),
 ('classify', 'assert classify([[6, 0], [0, 2]]) == "min"\nassert classify([[-6, 0], [0, 2]]) == "saddle"\nassert classify([[-1, 0], [0, -0.6]]) == "max"\nassert classify([[1, 2], [2, 1]]) == "saddle", "positive diagonal, eigenvalues 3 and -1"\nassert classify([[1, 0], [0, 0]]) == "degenerate"'),
 ('end to end', 'import numpy as np\nf = lambda p: p[0]**3 - 3 * p[0] + p[1]**2\nassert classify(hessian(f, [1, 0])) == "min" and classify(hessian(f, [-1, 0])) == "saddle"')])

# ---------------- Chapter 9 ----------------
prob('optimization-ch9a', 'ch9', 'Ridge, soft thresholding and lasso by proximal gradient',
 r'''<p>Write three functions:</p>
<ul><li><code>ridge(X, y, lam)</code>: the minimizer of \(\|Xw - y\|^2 + \lambda\|w\|^2\), which is \(w = (X^\top X + \lambda I)^{-1}X^\top y\) (use <code>np.linalg.solve</code>).</li>
<li><code>soft_threshold(z, t)</code>: element-wise \(\operatorname{sign}(z)\max(|z| - t, 0)\) for numpy arrays.</li>
<li><code>lasso_ista(X, y, lam, lr, steps)</code>: minimize \(\tfrac12\|Xw - y\|^2 + \lambda\|w\|_1\) from \(w = 0\) by repeating: gradient step on the smooth part, \(z = w - \eta X^\top(Xw - y)\), then \(w = \) <code>soft_threshold(z, lr * lam)</code>. Return <code>w</code>.</li></ul>''',
'''
import numpy as np

def ridge(X, y, lam):
    pass

def soft_threshold(z, t):
    pass

def lasso_ista(X, y, lam, lr, steps):
    pass
''',
'''
import numpy as np

def ridge(X, y, lam):
    X = np.asarray(X, dtype=float); y = np.asarray(y, dtype=float)
    return np.linalg.solve(X.T @ X + lam * np.eye(X.shape[1]), X.T @ y)

def soft_threshold(z, t):
    z = np.asarray(z, dtype=float)
    return np.sign(z) * np.maximum(np.abs(z) - t, 0.0)

def lasso_ista(X, y, lam, lr, steps):
    X = np.asarray(X, dtype=float); y = np.asarray(y, dtype=float)
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        z = w - lr * X.T @ (X @ w - y)
        w = soft_threshold(z, lr * lam)
    return w
''',
[('ridge in 1D', 'import numpy as np\nw = ridge(np.array([[1.], [2.]]), np.array([1., 3.]), 2.0)\nassert np.allclose(w, [1.0]), f"7 / (5 + 2) = 1, got {w}"'),
 ('ridge with lam = 0 is least squares', 'import numpy as np\nr = np.random.default_rng(0); X = r.normal(size=(30, 3)); y = r.normal(size=30)\nassert np.allclose(ridge(X, y, 0.0), np.linalg.lstsq(X, y, rcond=None)[0])'),
 ('soft threshold', 'import numpy as np\nr = soft_threshold(np.array([0.7, -0.3, -2.0, 0.5]), 0.5)\nassert np.allclose(r, [0.2, 0, -1.5, 0]), f"got {r}"'),
 ('lasso finds the sparse truth', 'import numpy as np\nr = np.random.default_rng(4); X = r.normal(size=(100, 6)); w_true = np.array([3., 0, 0, -2, 0, 0])\ny = X @ w_true + 0.1 * r.normal(size=100)\nw = lasso_ista(X, y, 5.0, 0.004, 3000)\nassert np.all(w[[1, 2, 4, 5]] == 0), f"irrelevant weights should be exactly 0, got {w}"\nassert abs(w[0] - 3) < 0.15 and abs(w[3] + 2) < 0.15, f"got {w}"'),
 ('ridge does not give zeros', 'import numpy as np\nr = np.random.default_rng(4); X = r.normal(size=(100, 6)); y = X @ np.array([3., 0, 0, -2, 0, 0]) + 0.1 * r.normal(size=100)\nassert np.all(ridge(X, y, 5.0) != 0), "ridge shrinks but should not produce exact zeros"')])

# ---------------- Chapter 10 ----------------
prob('optimization-ch10a', 'ch10', 'Projected gradient descent',
 r'''<p>Write:</p>
<ul><li><code>project_ball(w, r)</code>: the nearest point to <code>w</code> in the ball \(\|w\| \le r\) (rescale if too long, otherwise return it unchanged).</li>
<li><code>project_box(w, lo, hi)</code>: the nearest point in the box \(lo \le w_i \le hi\).</li>
<li><code>projected_gd(grad, x0, lr, steps, project)</code>: repeat \(x \leftarrow\) <code>project(x - lr * grad(x))</code> and return the final <code>x</code>. Here <code>project</code> is a function of one argument.</li></ul>''',
'''
import numpy as np

def project_ball(w, r):
    pass

def project_box(w, lo, hi):
    pass

def projected_gd(grad, x0, lr, steps, project):
    pass
''',
'''
import numpy as np

def project_ball(w, r):
    w = np.asarray(w, dtype=float); n = np.linalg.norm(w)
    return w * (r / n) if n > r else w.copy()

def project_box(w, lo, hi):
    return np.clip(np.asarray(w, dtype=float), lo, hi)

def projected_gd(grad, x0, lr, steps, project):
    x = project(np.array(x0, dtype=float))
    for _ in range(steps):
        x = project(x - lr * grad(x))
    return x
''',
[('ball projection', 'import numpy as np\nassert np.allclose(project_ball([3, 4], 1), [0.6, 0.8])\nassert np.allclose(project_ball([0.3, 0.4], 1), [0.3, 0.4]), "points inside stay put"'),
 ('box projection', 'import numpy as np\nassert np.allclose(project_box([1.5, -0.2, 0.5], 0, 1), [1, 0, 0.5])'),
 ('closest point of the unit ball to c', 'import numpy as np\nc = np.array([2., -1, 2])\nx = projected_gd(lambda x: 2 * (x - c), [0, 0, 0], 0.1, 300, lambda w: project_ball(w, 1))\nassert np.allclose(x, c / 3, atol=1e-6), f"expected c/|c| = {c/3}, got {x}"'),
 ('box-constrained bowl', 'import numpy as np\ng = lambda x: np.array([2 * (x[0] - 3), 2 * (x[1] + 0.5)])\nx = projected_gd(g, [0.5, 0.5], 0.2, 200, lambda w: project_box(w, 0, 1))\nassert np.allclose(x, [1, 0], atol=1e-8), f"expected the corner (1, 0), got {x}"')])

# ---------------- Chapter 11 ----------------
prob('optimization-ch11a', 'ch11', "Newton's method in 1D and in n dimensions",
 r'''<p>Write:</p>
<ul><li><code>newton_1d(df, d2f, x0, steps)</code>: apply \(x \leftarrow x - f'(x)/f''(x)\) <code>steps</code> times and return the list of all iterates including <code>x0</code>.</li>
<li><code>newton(grad, hess, x0, steps)</code>: the multivariate version \(x \leftarrow x - H^{-1}\nabla f\), implemented with <code>np.linalg.solve(H, g)</code> (never invert \(H\)). Return the final point.</li></ul>''',
'''
import numpy as np

def newton_1d(df, d2f, x0, steps):
    pass

def newton(grad, hess, x0, steps):
    pass
''',
'''
import numpy as np

def newton_1d(df, d2f, x0, steps):
    xs = [x0]
    for _ in range(steps):
        x = xs[-1]
        xs.append(x - df(x) / d2f(x))
    return xs

def newton(grad, hess, x0, steps):
    x = np.array(x0, dtype=float)
    for _ in range(steps):
        x = x - np.linalg.solve(hess(x), grad(x))
    return x
''',
[('x - ln x (chapter example)', 'import numpy as np\nxs = newton_1d(lambda x: 1 - 1 / x, lambda x: 1 / x**2, 0.5, 3)\nassert np.allclose(xs, [0.5, 0.75, 0.9375, 0.99609375]), f"got {xs}"'),
 ('e^x - 2x', 'import numpy as np\nxs = newton_1d(lambda x: np.exp(x) - 2, lambda x: np.exp(x), 0.0, 6)\nassert abs(xs[1] - 1) < 1e-12 and abs(xs[-1] - np.log(2)) < 1e-12, f"got {xs}"'),
 ('one step on a quadratic', 'import numpy as np\nA = np.array([[3., 1], [1, 2]]); b = np.array([1., -1])\nx = newton(lambda x: A @ x - b, lambda x: A, [10, -7], 1)\nassert np.allclose(x, np.linalg.solve(A, b)), f"Newton should solve a quadratic in one step, got {x}"'),
 ('Rosenbrock', 'import numpy as np\ng = lambda p: np.array([-2 * (1 - p[0]) - 400 * p[0] * (p[1] - p[0]**2), 200 * (p[1] - p[0]**2)])\nh = lambda p: np.array([[2 - 400 * p[1] + 1200 * p[0]**2, -400 * p[0]], [-400 * p[0], 200.]])\nx = newton(g, h, [-1.2, 1], 7)\nassert np.allclose(x, [1, 1], atol=1e-10), f"got {x}"')])

# ---------------- Chapter 12 ----------------
prob('optimization-ch12a', 'ch12', 'Warmup + cosine schedule, and gradient clipping',
 r'''<p>Write:</p>
<ul><li><code>lr_at(t, total, warmup, peak, floor=0.0)</code>: for \(t \lt\) <code>warmup</code> return <code>peak * t / warmup</code>; otherwise cosine-decay from <code>peak</code> to <code>floor</code> over the remaining steps:
\[\eta = \text{floor} + \tfrac12(\text{peak} - \text{floor})\Big(1 + \cos\big(\pi\,\tfrac{t - \text{warmup}}{\text{total} - \text{warmup}}\big)\Big).\]</li>
<li><code>clip_by_norm(g, c)</code>: return \(g\cdot\min(1, c/\|g\|)\) as a numpy array (and return a zero vector unchanged).</li></ul>''',
'''
import numpy as np

def lr_at(t, total, warmup, peak, floor=0.0):
    pass

def clip_by_norm(g, c):
    pass
''',
'''
import numpy as np

def lr_at(t, total, warmup, peak, floor=0.0):
    if t < warmup:
        return peak * t / warmup
    u = (t - warmup) / (total - warmup)
    return floor + 0.5 * (peak - floor) * (1 + np.cos(np.pi * u))

def clip_by_norm(g, c):
    g = np.asarray(g, dtype=float); n = np.linalg.norm(g)
    if n == 0:
        return g.copy()
    return g * min(1.0, c / n)
''',
[('warmup', 'r = lr_at(50, 1000, 100, 3e-4)\nassert abs(r - 1.5e-4) < 1e-15, f"got {r}"'),
 ('peak and middle of decay', 'assert abs(lr_at(100, 1000, 100, 3e-4) - 3e-4) < 1e-15\nassert abs(lr_at(550, 1000, 100, 3e-4) - 1.5e-4) < 1e-15'),
 ('end and floor', 'assert abs(lr_at(1000, 1000, 100, 3e-4)) < 1e-15\nassert abs(lr_at(1000, 1000, 100, 1.0, floor=0.1) - 0.1) < 1e-12'),
 ('no warmup, quarter way', 'import numpy as np\nr = lr_at(250, 1000, 0, 1.0)\nassert abs(r - 0.5 * (1 + np.cos(np.pi / 4))) < 1e-12, f"got {r}"'),
 ('clipping', 'import numpy as np\nassert np.allclose(clip_by_norm([6, 8], 5), [3, 4])\nassert np.allclose(clip_by_norm([0.3, 0.4], 1), [0.3, 0.4])\nassert np.allclose(clip_by_norm([0, 0], 1), [0, 0])')])
