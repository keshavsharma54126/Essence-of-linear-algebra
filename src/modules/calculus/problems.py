"""Chapter coding problems for Module 2 (Calculus & Backpropagation). Ids start with 'calculus-'."""
P = []
def prob(id, ch, title, prompt, starter, solution, tests):
    P.append(dict(id=id, ch=ch, title=title, prompt=prompt, starter=starter.strip('\n') + '\n', solution=solution.strip('\n') + '\n',
                  tests=[dict(name=n, code=c.strip('\n')) for n, c in tests]))

# ---------------- Chapter 1 ----------------
prob('calculus-ch1a', 'ch1', 'Finite differences: estimating a slope numerically',
 r'''<p>Computers can't take limits, but they can take a small step. Write two estimators of \(f'(x)\):</p>
<ul><li><code>forward_diff(f, x, h)</code>: \(\frac{f(x+h)-f(x)}{h}\)</li>
<li><code>central_diff(f, x, h)</code>: \(\frac{f(x+h)-f(x-h)}{2h}\)</li></ul>
<p>Then write <code>descent_step(dloss, w, lr)</code>, which returns the weight after one gradient-descent step \(w-\eta\,L'(w)\), where <code>dloss</code> is a function giving \(L'(w)\).</p>
<p>The tests also check the claim from the chapter: for the same \(h\), the central difference is far more accurate.</p>''',
'''
def forward_diff(f, x, h=1e-5):
    pass

def central_diff(f, x, h=1e-5):
    pass

def descent_step(dloss, w, lr):
    pass
''', '''
def forward_diff(f, x, h=1e-5):
    return (f(x + h) - f(x)) / h

def central_diff(f, x, h=1e-5):
    return (f(x + h) - f(x - h)) / (2 * h)

def descent_step(dloss, w, lr):
    return w - lr * dloss(w)
''', [('forward diff of x^2 at 1 (h=0.1)', 'r = forward_diff(lambda x: x*x, 1, 0.1)\nassert abs(r - 2.1) < 1e-9, f"expected 2.1, got {r}"'),
      ('central diff of x^3 at 1 (h=0.1)', 'r = central_diff(lambda x: x**3, 1, 0.1)\nassert abs(r - 3.01) < 1e-9, f"expected 3.01, got {r}"'),
      ('default h is accurate', 'import math\nr = central_diff(math.sin, 0.5)\nassert abs(r - math.cos(0.5)) < 1e-8, f"central_diff(sin, 0.5) = {r}, expected cos(0.5)"'),
      ('central beats forward', 'import math\ne1 = abs(forward_diff(math.exp, 1, 0.01) - math.e)\ne2 = abs(central_diff(math.exp, 1, 0.01) - math.e)\nassert e2 < e1 / 50, f"forward error {e1:.2e}, central error {e2:.2e}"'),
      ('one descent step', 'r = descent_step(lambda w: 2*(w - 3), 5, 0.1)\nassert abs(r - 4.6) < 1e-12, f"expected 4.6, got {r}"'),
      ('descent converges', 'w = 10.0\nfor _ in range(200):\n    w = descent_step(lambda w: 2*(w - 3), w, 0.1)\nassert abs(w - 3) < 1e-6, f"after 200 steps w = {w}, expected about 3"')])

# ---------------- Chapter 2 ----------------
prob('calculus-ch2a', 'ch2', 'Differentiate any polynomial',
 r'''<p>Represent a polynomial by its list of coefficients, lowest power first: <code>[c0, c1, c2, ...]</code> means \(c_0+c_1x+c_2x^2+\dots\). So \(3x^2+2x-7\) is <code>[-7, 2, 3]</code>.</p>
<ul><li><code>poly_eval(c, x)</code>: the value at <code>x</code>.</li>
<li><code>poly_deriv(c)</code>: the coefficient list of the derivative (power rule + sums + constants). The derivative of a constant is <code>[0]</code>; never return an empty list.</li></ul>
<p>Polynomial features are a classic way to let a linear model fit curves, and this is exactly how their slopes are computed.</p>''',
'''
def poly_eval(c, x):
    pass

def poly_deriv(c):
    pass
''', '''
def poly_eval(c, x):
    total = 0.0
    for k, ck in enumerate(c):
        total += ck * x ** k
    return total

def poly_deriv(c):
    d = [k * c[k] for k in range(1, len(c))]
    return d if d else [0]
''', [('evaluate 3x^2+2x-7 at 2', 'r = poly_eval([-7, 2, 3], 2)\nassert abs(r - 9) < 1e-12, f"expected 9, got {r}"'),
      ('derivative of 3x^2+2x-7', 'r = poly_deriv([-7, 2, 3])\nassert list(r) == [2, 6], f"expected [2, 6] (that is 2 + 6x), got {r}"'),
      ("f'(1) = 8", 'r = poly_eval(poly_deriv([-7, 2, 3]), 1)\nassert abs(r - 8) < 1e-12, f"expected 8, got {r}"'),
      ('x^5 -> 5x^4', 'r = poly_deriv([0, 0, 0, 0, 0, 1])\nassert list(r) == [0, 0, 0, 0, 5], f"got {r}"'),
      ('constant -> [0]', 'r = poly_deriv([7])\nassert list(r) == [0], f"the derivative of a constant is [0], got {r}"'),
      ('agrees with a finite difference', 'c = [1, -2, 0.5, 3, -1]\nx = 0.7\nnum = (poly_eval(c, x + 1e-6) - poly_eval(c, x - 1e-6)) / 2e-6\nr = poly_eval(poly_deriv(c), x)\nassert abs(r - num) < 1e-6, f"poly_deriv gives {r}, numeric slope is {num}"')])

# ---------------- Chapter 3 ----------------
prob('calculus-ch3a', 'ch3', 'The chain rule inside a one-weight neuron',
 r'''<p>A neuron with one weight predicts \(p=\sigma(wx)\), where \(\sigma(z)=\frac{1}{1+e^{-z}}\), and is scored with \(L=(p-y)^2\). Write:</p>
<ul><li><code>sigmoid(z)</code> and <code>dsigmoid(z)</code> \(=\sigma(z)(1-\sigma(z))\).</li>
<li><code>loss_grad(w, x, y)</code>: \(\frac{dL}{dw}\) by the chain rule, \(2(p-y)\cdot\sigma'(wx)\cdot x\).</li>
<li><code>train(x, y, w=0.0, lr=1.0, steps=100)</code>: run gradient descent on \(w\) and return the final \(w\).</li></ul>
<p>Use <code>math.exp</code>. The tests compare your gradient with a finite difference, so a missing chain-rule factor will show up.</p>''',
'''
import math

def sigmoid(z):
    pass

def dsigmoid(z):
    pass

def loss_grad(w, x, y):
    pass

def train(x, y, w=0.0, lr=1.0, steps=100):
    pass
''', '''
import math

def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def dsigmoid(z):
    s = sigmoid(z)
    return s * (1 - s)

def loss_grad(w, x, y):
    p = sigmoid(w * x)
    return 2 * (p - y) * dsigmoid(w * x) * x

def train(x, y, w=0.0, lr=1.0, steps=100):
    for _ in range(steps):
        w = w - lr * loss_grad(w, x, y)
    return w
''', [('sigmoid(0) = 0.5', 'assert abs(sigmoid(0) - 0.5) < 1e-12, f"got {sigmoid(0)}"'),
      ("sigma'(0) = 0.25", 'assert abs(dsigmoid(0) - 0.25) < 1e-12, f"got {dsigmoid(0)}"'),
      ('worked example: w=0, x=2, y=1', 'r = loss_grad(0, 2, 1)\nassert abs(r + 0.5) < 1e-12, f"expected -0.5, got {r}"'),
      ('matches a finite difference', 'L = lambda w: (sigmoid(w * -1.5) - 0.2)**2\nnum = (L(0.7 + 1e-6) - L(0.7 - 1e-6)) / 2e-6\nr = loss_grad(0.7, -1.5, 0.2)\nassert abs(r - num) < 1e-7, f"your gradient {r}, numeric {num}"'),
      ('training lowers the loss', 'w = train(2.0, 0.9)\np = sigmoid(w * 2.0)\nassert abs(p - 0.9) < 0.05, f"after training p = {p}, expected close to 0.9"')])

# ---------------- Chapter 4 ----------------
prob('calculus-ch4a', 'ch4', 'Numerically stable softmax and cross-entropy',
 r'''<p>Every classifier ends with these three functions. Use <code>numpy</code>; the input <code>z</code> is a 1-D array of logits.</p>
<ul><li><code>logsumexp(z)</code>: \(\ln\sum_je^{z_j}\), computed stably as \(m+\ln\sum_je^{z_j-m}\) with \(m=\max z\).</li>
<li><code>softmax(z)</code>: \(e^{z_i}/\sum_je^{z_j}\), also stable (it must work for logits like 1000).</li>
<li><code>cross_entropy(z, k)</code>: the loss \(-\ln p_k\) for true class <code>k</code>, computed as <code>logsumexp(z) - z[k]</code> so it never takes the log of a tiny number.</li></ul>''',
'''
import numpy as np

def logsumexp(z):
    z = np.asarray(z, dtype=float)
    return np.log(np.sum(np.exp(z)))   # overflows for big logits: fix it

def softmax(z):
    pass

def cross_entropy(z, k):
    pass
''', '''
import numpy as np

def logsumexp(z):
    z = np.asarray(z, dtype=float)
    m = np.max(z)
    return m + np.log(np.sum(np.exp(z - m)))

def softmax(z):
    z = np.asarray(z, dtype=float)
    e = np.exp(z - np.max(z))
    return e / e.sum()

def cross_entropy(z, k):
    z = np.asarray(z, dtype=float)
    return logsumexp(z) - z[k]
''', [('worked example softmax', 'import numpy as np\nr = softmax([2.0, 1.0, 0.0])\nassert np.allclose(r, [0.66524096, 0.24472847, 0.09003057]), f"got {r}"'),
      ('worked example loss', 'r = cross_entropy([2.0, 1.0, 0.0], 0)\nassert abs(r - 0.40760596) < 1e-6, f"expected about 0.4076, got {r}"'),
      ('huge logits do not overflow', 'import numpy as np\nr = softmax([1000.0, 1001.0])\nassert np.all(np.isfinite(r)) and abs(r[1] - 0.7310585786) < 1e-8, f"got {r}"'),
      ('stable logsumexp', 'r = logsumexp([1000.0, 1000.0])\nassert abs(r - (1000 + 0.6931471805599453)) < 1e-9, f"got {r}"'),
      ('shift invariance', 'import numpy as np\nassert np.allclose(softmax([1.0, 2.0, 3.0]), softmax([101.0, 102.0, 103.0])), "adding a constant must not change softmax"'),
      ('confidently wrong costs a lot', 'r = cross_entropy([0.0, 50.0], 0)\nassert abs(r - 50.0) < 1e-9, f"expected about 50, got {r}"')])

# ---------------- Chapter 5 ----------------
prob('calculus-ch5a', 'ch5', 'Limits on a computer: one-sided slopes and Richardson extrapolation',
 r'''<p>A computer can't let \(h\to0\), but it can be clever about it.</p>
<ul><li><code>one_sided(f, a, h=1e-6)</code>: return the pair <code>(left, right)</code> of one-sided slopes \(\frac{f(a)-f(a-h)}{h}\) and \(\frac{f(a+h)-f(a)}{h}\). If they disagree, \(f\) has a corner at \(a\) (think ReLU at 0).</li>
<li><code>central(f, x, h)</code>: the symmetric difference \(\frac{f(x+h)-f(x-h)}{2h}\), whose error shrinks like \(h^2\).</li>
<li><code>richardson(f, x, h)</code>: \(\frac{4\,D(h/2)-D(h)}{3}\) where \(D\) is <code>central</code>. Because the \(h^2\) error terms cancel, this is far more accurate than either estimate alone: you are extrapolating to the limit \(h\to0\).</li></ul>''',
'''
def one_sided(f, a, h=1e-6):
    pass

def central(f, x, h):
    pass

def richardson(f, x, h):
    pass
''', '''
def one_sided(f, a, h=1e-6):
    left = (f(a) - f(a - h)) / h
    right = (f(a + h) - f(a)) / h
    return (left, right)

def central(f, x, h):
    return (f(x + h) - f(x - h)) / (2 * h)

def richardson(f, x, h):
    return (4 * central(f, x, h / 2) - central(f, x, h)) / 3
''', [('corner of |x| at 0', 'l, r = one_sided(abs, 0)\nassert abs(l + 1) < 1e-9 and abs(r - 1) < 1e-9, f"expected (-1, 1), got {(l, r)}"'),
      ('ReLU corner', 'relu = lambda x: max(0.0, x)\nl, r = one_sided(relu, 0)\nassert abs(l) < 1e-9 and abs(r - 1) < 1e-9, f"expected (0, 1), got {(l, r)}"'),
      ('smooth: both sides agree', 'l, r = one_sided(lambda x: x*x, 1)\nassert abs(l - 2) < 1e-4 and abs(r - 2) < 1e-4, f"got {(l, r)}"'),
      ('central difference', 'r = central(lambda x: x**3, 1, 0.1)\nassert abs(r - 3.01) < 1e-12, f"expected 3.01, got {r}"'),
      ('Richardson is exact for cubics', 'r = richardson(lambda x: x**3, 1, 0.1)\nassert abs(r - 3) < 1e-12, f"expected 3, got {r}"'),
      ('Richardson beats central', 'import math\ne1 = abs(central(math.exp, 1, 0.1) - math.e)\ne2 = abs(richardson(math.exp, 1, 0.1) - math.e)\nassert e2 < 1e-5 and e2 < e1 / 100, f"central error {e1:.2e}, richardson error {e2:.2e}"')])

# ---------------- Chapter 6 ----------------
prob('calculus-ch6a', 'ch6', 'Integrals by adding slices, and expectations from a density',
 r'''<p>Write three numerical integrators (plain Python or numpy):</p>
<ul><li><code>midpoint(f, a, b, n)</code>: \(\sum_k f(m_k)\,\Delta x\) with \(n\) equal slices and \(m_k\) the middle of slice \(k\).</li>
<li><code>trapezoid(f, a, b, n)</code>: each slice contributes \(\frac{f(\text{left})+f(\text{right})}{2}\Delta x\).</li>
<li><code>expectation(g, p, a, b, n=2000)</code>: \(\mathbb{E}[g(X)]=\int_a^b g(x)\,p(x)\,dx\) for a density \(p\) on \([a,b]\), using <code>midpoint</code>.</li></ul>
<p>The tests use the triangular density \(p(x)=2x\) from the worked example.</p>''',
'''
def midpoint(f, a, b, n):
    pass

def trapezoid(f, a, b, n):
    pass

def expectation(g, p, a, b, n=2000):
    pass
''', '''
def midpoint(f, a, b, n):
    dx = (b - a) / n
    return sum(f(a + (k + 0.5) * dx) for k in range(n)) * dx

def trapezoid(f, a, b, n):
    dx = (b - a) / n
    xs = [a + k * dx for k in range(n + 1)]
    return sum((f(xs[k]) + f(xs[k + 1])) / 2 * dx for k in range(n))

def expectation(g, p, a, b, n=2000):
    return midpoint(lambda x: g(x) * p(x), a, b, n)
''', [('trapezoid, two strips of x^2', 'r = trapezoid(lambda x: x*x, 0, 2, 2)\nassert abs(r - 3) < 1e-12, f"expected 3, got {r}"'),
      ('midpoint of x^2 on [0,1]', 'r = midpoint(lambda x: x*x, 0, 1, 1000)\nassert abs(r - 1/3) < 1e-6, f"expected about 1/3, got {r}"'),
      ('sin over [0, pi]', 'import math\nr = midpoint(math.sin, 0, math.pi, 200)\nassert abs(r - 2) < 1e-4, f"expected about 2, got {r}"'),
      ('density integrates to 1', 'r = expectation(lambda x: 1.0, lambda x: 2*x, 0, 1)\nassert abs(r - 1) < 1e-6, f"got {r}"'),
      ('mean of p(x)=2x', 'r = expectation(lambda x: x, lambda x: 2*x, 0, 1)\nassert abs(r - 2/3) < 1e-6, f"expected 2/3, got {r}"'),
      ('variance of p(x)=2x', 'm = expectation(lambda x: x, lambda x: 2*x, 0, 1)\nv = expectation(lambda x: (x - m)**2, lambda x: 2*x, 0, 1)\nassert abs(v - 1/18) < 1e-6, f"expected 1/18, got {v}"')])

# ---------------- Chapter 7 ----------------
prob('calculus-ch7a', 'ch7', "Taylor series and Newton's method",
 r'''<p>Two uses of higher derivatives:</p>
<ul><li><code>taylor_exp(x, n)</code>: the degree-<code>n</code> Taylor polynomial of \(e^x\) around 0, \(\sum_{k=0}^{n}\frac{x^k}{k!}\). (Build each term from the previous one: term \(k\) is term \(k-1\) times \(\frac{x}{k}\).)</li>
<li><code>taylor_sin(x, n)</code>: the Taylor polynomial of \(\sin x\) around 0 using all terms up to degree <code>n</code>: \(x-\frac{x^3}{3!}+\frac{x^5}{5!}-\dots\)</li>
<li><code>newton_min(df, d2f, x, steps)</code>: run <code>steps</code> iterations of Newton's method \(x\leftarrow x-\frac{f'(x)}{f''(x)}\) and return the final <code>x</code>.</li></ul>''',
'''
import math

def taylor_exp(x, n):
    pass

def taylor_sin(x, n):
    pass

def newton_min(df, d2f, x, steps):
    pass
''', '''
import math

def taylor_exp(x, n):
    term, total = 1.0, 1.0
    for k in range(1, n + 1):
        term *= x / k
        total += term
    return total

def taylor_sin(x, n):
    total = 0.0
    for k in range(1, n + 1, 2):
        total += (-1) ** ((k - 1) // 2) * x ** k / math.factorial(k)
    return total

def newton_min(df, d2f, x, steps):
    for _ in range(steps):
        x = x - df(x) / d2f(x)
    return x
''', [('e^0.1 to degree 2', 'r = taylor_exp(0.1, 2)\nassert abs(r - 1.105) < 1e-12, f"expected 1.105, got {r}"'),
      ('e^1 to degree 15', 'import math\nr = taylor_exp(1.0, 15)\nassert abs(r - math.e) < 1e-12, f"got {r}"'),
      ('degree 0 is the constant 1', 'r = taylor_exp(3.0, 0)\nassert r == 1, f"got {r}"'),
      ('sin to degree 3', 'r = taylor_sin(0.5, 3)\nassert abs(r - (0.5 - 0.125/6)) < 1e-12, f"got {r}"'),
      ('sin(2) to degree 15', 'import math\nr = taylor_sin(2.0, 15)\nassert abs(r - math.sin(2.0)) < 1e-8, f"got {r}"'),
      ('Newton: one step on a quadratic', 'r = newton_min(lambda w: 2*w - 4, lambda w: 2.0, 0.0, 1)\nassert abs(r - 2) < 1e-12, f"expected 2, got {r}"'),
      ('Newton on a non-quadratic', 'import math\nr = newton_min(lambda w: math.exp(w) - 2, lambda w: math.exp(w), 0.0, 8)\nassert abs(r - math.log(2)) < 1e-10, f"min of e^w - 2w is at ln 2, got {r}"')])

# ---------------- Chapter 8 ----------------
prob('calculus-ch8a', 'ch8', 'Numerical gradients and gradient descent',
 r'''<p>Use <code>numpy</code>. Points are 1-D float arrays of any length.</p>
<ul><li><code>num_grad(f, x, h=1e-6)</code>: the gradient of a scalar function <code>f</code> at <code>x</code>, one central difference per coordinate: nudge coordinate \(i\) by \(\pm h\), leave the others alone.</li>
<li><code>descend(grad, x0, lr, steps)</code>: run gradient descent \(x\leftarrow x-\eta\nabla f(x)\) and return the final point.</li></ul>
<p>The last test fits a line \(y\approx w_0+w_1x\) by descending on the mean squared error using <em>your</em> numerical gradient: no calculus by hand needed.</p>''',
'''
import numpy as np

def num_grad(f, x, h=1e-6):
    x = np.asarray(x, dtype=float)
    g = np.zeros_like(x)
    # fill g[i] with a central difference in coordinate i
    return g

def descend(grad, x0, lr, steps):
    pass
''', '''
import numpy as np

def num_grad(f, x, h=1e-6):
    x = np.asarray(x, dtype=float)
    g = np.zeros_like(x)
    for i in range(x.size):
        e = np.zeros_like(x)
        e[i] = h
        g[i] = (f(x + e) - f(x - e)) / (2 * h)
    return g

def descend(grad, x0, lr, steps):
    x = np.asarray(x0, dtype=float).copy()
    for _ in range(steps):
        x = x - lr * np.asarray(grad(x))
    return x
''', [('gradient of x^2 + y^2 at (1, 2)', 'import numpy as np\nr = num_grad(lambda v: v[0]**2 + v[1]**2, [1.0, 2.0])\nassert np.allclose(r, [2, 4], atol=1e-6), f"expected (2, 4), got {r}"'),
      ('gradient of x^2 y at (1, 3)', 'import numpy as np\nr = num_grad(lambda v: v[0]**2 * v[1], [1.0, 3.0])\nassert np.allclose(r, [6, 1], atol=1e-6), f"expected (6, 1), got {r}"'),
      ('works in 5 dimensions', 'import numpy as np\na = np.arange(1.0, 6.0)\nr = num_grad(lambda v: float(a @ v), np.zeros(5))\nassert np.allclose(r, a, atol=1e-6), f"the gradient of a.v is a; got {r}"'),
      ('one descent step', 'import numpy as np\nr = descend(lambda v: np.array([2*v[0], 6*v[1]]), [1.0, 1.0], 0.1, 1)\nassert np.allclose(r, [0.8, 0.4]), f"expected (0.8, 0.4), got {r}"'),
      ('descent finds the bottom', 'import numpy as np\nr = descend(lambda v: np.array([2*v[0], 6*v[1]]), [1.0, 1.0], 0.1, 200)\nassert np.allclose(r, [0, 0], atol=1e-6), f"got {r}"'),
      ('fit a line with numerical gradients', 'import numpy as np\nxs = np.array([0., 1, 2, 3]); ys = 1 + 2 * xs\nmse = lambda w: float(np.mean((w[0] + w[1] * xs - ys) ** 2))\nw = descend(lambda w: num_grad(mse, w), [0.0, 0.0], 0.1, 2000)\nassert np.allclose(w, [1, 2], atol=1e-3), f"expected w close to (1, 2), got {w}"')])

# ---------------- Chapter 9 ----------------
prob('calculus-ch9a', 'ch9', 'Jacobians, numerically and for a neural-network layer',
 r'''<p>Use <code>numpy</code>.</p>
<ul><li><code>num_jacobian(F, x, h=1e-6)</code>: <code>F</code> maps a 1-D array of length \(n\) to a 1-D array of length \(m\). Return the \(m\times n\) Jacobian, column \(j\) being the central difference \(\frac{F(x+he_j)-F(x-he_j)}{2h}\).</li>
<li><code>layer_jacobian(W, b, x)</code>: the exact Jacobian of the layer \(h=\tanh(Wx+b)\) with respect to \(x\), which is \(\text{diag}(1-\tanh^2(Wx+b))\,W\). (Multiplying a column of slopes into the rows of \(W\) does the same as the diagonal matrix: <code>s[:, None] * W</code>.)</li></ul>
<p>The tests check that your exact layer Jacobian matches your numerical one, and that the Jacobian of a composition is the product of Jacobians.</p>''',
'''
import numpy as np

def num_jacobian(F, x, h=1e-6):
    pass

def layer_jacobian(W, b, x):
    pass
''', '''
import numpy as np

def num_jacobian(F, x, h=1e-6):
    x = np.asarray(x, dtype=float)
    cols = []
    for j in range(x.size):
        e = np.zeros_like(x)
        e[j] = h
        cols.append((np.asarray(F(x + e)) - np.asarray(F(x - e))) / (2 * h))
    return np.stack(cols, axis=1)

def layer_jacobian(W, b, x):
    z = W @ x + b
    s = 1 - np.tanh(z) ** 2
    return s[:, None] * W
''', [('shape is m x n', 'import numpy as np\nJ = num_jacobian(lambda v: np.array([v[0] + v[1] + v[2], v[0] * v[1]]), np.array([1.0, 2.0, 3.0]))\nassert np.shape(J) == (2, 3), f"a map R^3 -> R^2 has a 2x3 Jacobian, got shape {np.shape(J)}"'),
      ('F(x, y) = (x^2, xy) at (1, 2)', 'import numpy as np\nJ = num_jacobian(lambda v: np.array([v[0]**2, v[0]*v[1]]), np.array([1.0, 2.0]))\nassert np.allclose(J, [[2, 0], [2, 1]], atol=1e-6), f"got {J}"'),
      ('linear map -> A', 'import numpy as np\nA = np.array([[1., 2, 3], [4, 5, 6]])\nJ = num_jacobian(lambda v: A @ v, np.array([0.3, -1.0, 2.0]))\nassert np.allclose(J, A, atol=1e-6), f"got {J}"'),
      ('polar: det J = r', 'import numpy as np\nJ = num_jacobian(lambda v: np.array([v[0]*np.cos(v[1]), v[0]*np.sin(v[1])]), np.array([2.0, 0.7]))\nassert abs(np.linalg.det(J) - 2) < 1e-6, f"det = {np.linalg.det(J)}, expected r = 2"'),
      ('layer Jacobian matches numeric', 'import numpy as np\nrng = np.random.default_rng(0)\nW = rng.normal(size=(4, 3)); b = rng.normal(size=4); x = rng.normal(size=3)\nJ = layer_jacobian(W, b, x)\nN = num_jacobian(lambda v: np.tanh(W @ v + b), x)\nassert np.allclose(J, N, atol=1e-6), "exact and numerical Jacobians disagree"'),
      ('chain rule = matrix product', 'import numpy as np\nrng = np.random.default_rng(1)\nW1 = rng.normal(size=(5, 3)); b1 = rng.normal(size=5); W2 = rng.normal(size=(2, 5)); b2 = rng.normal(size=2); x = rng.normal(size=3)\nh = np.tanh(W1 @ x + b1)\nJ = layer_jacobian(W2, b2, h) @ layer_jacobian(W1, b1, x)\nN = num_jacobian(lambda v: np.tanh(W2 @ np.tanh(W1 @ v + b1) + b2), x)\nassert np.allclose(J, N, atol=1e-6), "J2 @ J1 should equal the Jacobian of the two-layer net"')])

# ---------------- Chapter 10 ----------------
prob('calculus-ch10a', 'ch10', 'Hessians: classify critical points and take a Newton step',
 r'''<p>Use <code>numpy</code>.</p>
<ul><li><code>num_hessian(f, x, h=1e-4)</code>: the \(n\times n\) Hessian of a scalar function, entry \((i,j)\) from the finite difference \[H_{ij}\approx\frac{f(x+he_i+he_j)-f(x+he_i-he_j)-f(x-he_i+he_j)+f(x-he_i-he_j)}{4h^2}.\]</li>
<li><code>classify(H, tol=1e-6)</code>: return <code>'min'</code>, <code>'max'</code>, <code>'saddle'</code> or <code>'flat'</code> (some eigenvalue within <code>tol</code> of zero, checked first). Use <code>np.linalg.eigvalsh</code>, made for symmetric matrices.</li>
<li><code>newton_step(grad, hess, x)</code>: return \(x-H^{-1}\nabla f(x)\). Use <code>np.linalg.solve(H, g)</code> rather than inverting \(H\).</li></ul>''',
'''
import numpy as np

def num_hessian(f, x, h=1e-4):
    pass

def classify(H, tol=1e-6):
    pass

def newton_step(grad, hess, x):
    pass
''', '''
import numpy as np

def num_hessian(f, x, h=1e-4):
    x = np.asarray(x, dtype=float)
    n = x.size
    H = np.zeros((n, n))
    E = np.eye(n) * h
    for i in range(n):
        for j in range(n):
            H[i, j] = (f(x + E[i] + E[j]) - f(x + E[i] - E[j]) - f(x - E[i] + E[j]) + f(x - E[i] - E[j])) / (4 * h * h)
    return H

def classify(H, tol=1e-6):
    lam = np.linalg.eigvalsh(np.asarray(H, dtype=float))
    if np.any(np.abs(lam) < tol):
        return 'flat'
    if np.all(lam > 0):
        return 'min'
    if np.all(lam < 0):
        return 'max'
    return 'saddle'

def newton_step(grad, hess, x):
    x = np.asarray(x, dtype=float)
    return x - np.linalg.solve(np.asarray(hess(x), dtype=float), np.asarray(grad(x), dtype=float))
''', [('Hessian of x^2 + 3y^2', 'import numpy as np\nH = num_hessian(lambda v: v[0]**2 + 3*v[1]**2, [0.5, -1.0])\nassert np.allclose(H, [[2, 0], [0, 6]], atol=1e-4), f"got {H}"'),
      ('Hessian of x^2 + xy + y^2', 'import numpy as np\nH = num_hessian(lambda v: v[0]**2 + v[0]*v[1] + v[1]**2, [1.0, 2.0])\nassert np.allclose(H, [[2, 1], [1, 2]], atol=1e-4), f"got {H}"'),
      ('mixed partials of a non-quadratic', 'import numpy as np\nH = num_hessian(lambda v: np.sin(v[0]) * v[1]**2, [0.3, 1.5])\nexp = [[-np.sin(0.3) * 2.25, 2 * 1.5 * np.cos(0.3)], [2 * 1.5 * np.cos(0.3), 2 * np.sin(0.3)]]\nassert np.allclose(H, exp, atol=1e-4), f"got {H}"'),
      ('classify', "assert classify([[2, 1], [1, 2]]) == 'min'\nassert classify([[0, 1], [1, 0]]) == 'saddle'\nassert classify([[-3, 1], [1, -2]]) == 'max'\nassert classify([[2, 3], [3, 2]]) == 'saddle', 'a positive diagonal is not enough'\nassert classify([[1, 1], [1, 1]]) == 'flat'"),
      ('Newton solves a quadratic in one step', 'import numpy as np\nr = newton_step(lambda v: np.array([2*v[0] + v[1], v[0] + 2*v[1]]), lambda v: np.array([[2., 1], [1, 2]]), [1.0, 1.0])\nassert np.allclose(r, [0, 0]), f"expected (0, 0), got {r}"')])

# ---------------- Chapter 11 ----------------
prob('calculus-ch11a', 'ch11', 'Linear regression: the least-squares gradient',
 r'''<p>Use <code>numpy</code>. <code>X</code> is an \(n\times d\) data matrix, <code>y</code> a length-\(n\) vector, <code>w</code> a length-\(d\) vector.</p>
<ul><li><code>lsq_loss(X, w, y)</code>: \(\|Xw-y\|^2\).</li>
<li><code>lsq_grad(X, w, y)</code>: \(2X^\top(Xw-y)\).</li>
<li><code>fit_gd(X, y, lr, steps)</code>: start from \(w=0\) and run gradient descent on the <em>mean</em> squared error \(\frac1n\|Xw-y\|^2\) (so divide the gradient by \(n\)); return \(w\).</li>
<li><code>fit_normal(X, y)</code>: solve the normal equations \(X^\top Xw=X^\top y\) with <code>np.linalg.solve</code>.</li></ul>''',
'''
import numpy as np

def lsq_loss(X, w, y):
    pass

def lsq_grad(X, w, y):
    pass

def fit_gd(X, y, lr, steps):
    pass

def fit_normal(X, y):
    pass
''', '''
import numpy as np

def lsq_loss(X, w, y):
    r = X @ w - y
    return float(r @ r)

def lsq_grad(X, w, y):
    return 2 * X.T @ (X @ w - y)

def fit_gd(X, y, lr, steps):
    w = np.zeros(X.shape[1])
    n = X.shape[0]
    for _ in range(steps):
        w = w - lr * lsq_grad(X, w, y) / n
    return w

def fit_normal(X, y):
    return np.linalg.solve(X.T @ X, X.T @ y)
''', [('worked example gradient at 0', 'import numpy as np\nX = np.array([[1., 0], [1, 1], [1, 2]]); y = np.array([1., 2, 2])\nr = lsq_grad(X, np.zeros(2), y)\nassert np.allclose(r, [-10, -12]), f"expected (-10, -12), got {r}"'),
      ('loss value', 'import numpy as np\nX = np.array([[1., 0], [1, 1], [1, 2]]); y = np.array([1., 2, 2])\nr = lsq_loss(X, np.array([1., 1]), y)\nassert abs(r - 1) < 1e-12, f"expected 1 (residual (0, 0, 1)), got {r}"'),
      ('normal equations', 'import numpy as np\nX = np.array([[1., 0], [1, 1], [1, 2]]); y = np.array([1., 2, 2])\nr = fit_normal(X, y)\nassert np.allclose(r, [7/6, 1/2]), f"expected (7/6, 1/2), got {r}"'),
      ('gradient matches numeric', 'import numpy as np\nrng = np.random.default_rng(0); X = rng.normal(size=(6, 3)); y = rng.normal(size=6); w = rng.normal(size=3)\nnum = np.array([(lsq_loss(X, w + e, y) - lsq_loss(X, w - e, y)) / 2e-6 for e in np.eye(3) * 1e-6])\nassert np.allclose(lsq_grad(X, w, y), num, atol=1e-5), "gradient does not match finite differences"'),
      ('descent reaches the normal-equation answer', 'import numpy as np\nrng = np.random.default_rng(1); X = np.c_[np.ones(20), rng.normal(size=(20, 2))]; y = X @ np.array([0.5, -1, 2]) + 0.1 * rng.normal(size=20)\nw1 = fit_gd(X, y, 0.1, 3000); w2 = fit_normal(X, y)\nassert np.allclose(w1, w2, atol=1e-6), f"gd {w1} vs normal {w2}"')])

prob('calculus-ch11b', 'ch11', 'Softmax regression: the gradient is predicted minus actual',
 r'''<p>A linear classifier computes logits \(Z=XW\) (\(n\) examples, \(d\) features, \(k\) classes) and is trained with the mean cross-entropy. Write, with <code>numpy</code>:</p>
<ul><li><code>softmax_rows(Z)</code>: softmax of each row (subtract each row's max first).</li>
<li><code>ce_loss_grad(Z, labels)</code>: return <code>(loss, dZ)</code> where loss is the mean over rows of \(-\ln\hat y_{i,\text{label}_i}\) and <code>dZ</code> \(=\frac1n(\hat Y-Y)\), with \(Y\) the one-hot labels.</li>
<li><code>train(X, labels, k, lr=0.5, steps=500)</code>: start from \(W=0\) (\(d\times k\)) and run gradient descent with \(\nabla_WL=X^\top\,dZ\). Return \(W\).</li></ul>''',
'''
import numpy as np

def softmax_rows(Z):
    pass

def ce_loss_grad(Z, labels):
    pass

def train(X, labels, k, lr=0.5, steps=500):
    pass
''', '''
import numpy as np

def softmax_rows(Z):
    Z = np.asarray(Z, dtype=float)
    E = np.exp(Z - Z.max(axis=1, keepdims=True))
    return E / E.sum(axis=1, keepdims=True)

def ce_loss_grad(Z, labels):
    Z = np.asarray(Z, dtype=float)
    n = Z.shape[0]
    P = softmax_rows(Z)
    idx = np.arange(n)
    loss = float(-np.mean(np.log(P[idx, labels])))
    Y = np.zeros_like(P)
    Y[idx, labels] = 1
    return loss, (P - Y) / n

def train(X, labels, k, lr=0.5, steps=500):
    W = np.zeros((X.shape[1], k))
    for _ in range(steps):
        _, dZ = ce_loss_grad(X @ W, labels)
        W = W - lr * X.T @ dZ
    return W
''', [('uniform logits', 'import numpy as np\nloss, dZ = ce_loss_grad(np.zeros((1, 3)), np.array([0]))\nassert abs(loss - np.log(3)) < 1e-12, f"loss {loss}"\nassert np.allclose(dZ, [[-2/3, 1/3, 1/3]]), f"got {dZ}"'),
      ('rows sum to one, stable', 'import numpy as np\nP = softmax_rows(np.array([[1000., 1001, 1002], [0, 0, 0]]))\nassert np.all(np.isfinite(P)) and np.allclose(P.sum(axis=1), 1), f"got {P}"'),
      ('gradient matches numeric', 'import numpy as np\nrng = np.random.default_rng(0); Z = rng.normal(size=(4, 3)); lab = np.array([0, 2, 1, 2])\n_, dZ = ce_loss_grad(Z, lab)\nnum = np.zeros_like(Z)\nfor i in range(4):\n    for j in range(3):\n        E = np.zeros_like(Z); E[i, j] = 1e-6\n        num[i, j] = (ce_loss_grad(Z + E, lab)[0] - ce_loss_grad(Z - E, lab)[0]) / 2e-6\nassert np.allclose(dZ, num, atol=1e-6), "dZ does not match finite differences"'),
      ('training separates three blobs', 'import numpy as np\nrng = np.random.default_rng(2)\nC = np.array([[2., 0], [-2, 1], [0, -2]])\nlab = np.repeat([0, 1, 2], 20)\nX = np.c_[C[lab] + 0.5 * rng.normal(size=(60, 2)), np.ones(60)]\nW = train(X, lab, 3)\nacc = np.mean(np.argmax(X @ W, axis=1) == lab)\nassert acc > 0.95, f"accuracy only {acc}"')])

# ---------------- Chapter 12 ----------------
VALUE_SOLUTION = '''
import math

class Value:
    def __init__(self, data, _children=(), _op=''):
        self.data = float(data)
        self.grad = 0.0
        self._backward = lambda: None
        self._prev = set(_children)
        self._op = _op

    def __repr__(self):
        return f"Value(data={self.data:.4f}, grad={self.grad:.4f})"

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other), '+')
        def _backward():
            self.grad += out.grad
            other.grad += out.grad
        out._backward = _backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other), '*')
        def _backward():
            self.grad += other.data * out.grad
            other.grad += self.data * out.grad
        out._backward = _backward
        return out

    def __pow__(self, k):
        out = Value(self.data ** k, (self,), f'**{k}')
        def _backward():
            self.grad += k * self.data ** (k - 1) * out.grad
        out._backward = _backward
        return out

    def tanh(self):
        t = math.tanh(self.data)
        out = Value(t, (self,), 'tanh')
        def _backward():
            self.grad += (1 - t * t) * out.grad
        out._backward = _backward
        return out

    def exp(self):
        e = math.exp(self.data)
        out = Value(e, (self,), 'exp')
        def _backward():
            self.grad += e * out.grad
        out._backward = _backward
        return out

    def backward(self):
        order, seen = [], set()
        def build(v):
            if v not in seen:
                seen.add(v)
                for child in v._prev:
                    build(child)
                order.append(v)
        build(self)
        self.grad = 1.0
        for v in reversed(order):
            v._backward()

    # conveniences built from the operations above
    def __neg__(self): return self * -1
    def __sub__(self, other): return self + (-other)
    def __rsub__(self, other): return other + (-self)
    def __radd__(self, other): return self + other
    def __rmul__(self, other): return self * other
    def __truediv__(self, other): return self * other ** -1
'''

VALUE_STARTER = '''
import math

class Value:
    """A scalar that remembers how it was computed, so it can backpropagate."""
    def __init__(self, data, _children=(), _op=''):
        self.data = float(data)
        self.grad = 0.0
        self._backward = lambda: None   # pushes out.grad into the inputs' .grad
        self._prev = set(_children)
        self._op = _op

    def __repr__(self):
        return f"Value(data={self.data:.4f}, grad={self.grad:.4f})"

    def __add__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data + other.data, (self, other), '+')
        def _backward():
            self.grad += out.grad
            other.grad += out.grad
        out._backward = _backward
        return out

    def __mul__(self, other):
        other = other if isinstance(other, Value) else Value(other)
        out = Value(self.data * other.data, (self, other), '*')
        def _backward():
            pass   # TODO: the swap rule (remember +=, not =)
        out._backward = _backward
        return out

    def __pow__(self, k):          # k is a plain int or float
        out = Value(self.data ** k, (self,), f'**{k}')
        def _backward():
            pass   # TODO: power rule
        out._backward = _backward
        return out

    def tanh(self):
        pass       # TODO: forward value and backward rule 1 - tanh^2

    def exp(self):
        pass       # TODO

    def backward(self):
        # TODO: 1) build a topological order of every node reachable from self
        #       2) set self.grad = 1
        #       3) call each node's _backward() in reverse order
        pass

    def __neg__(self): return self * -1
    def __sub__(self, other): return self + (-other)
    def __rsub__(self, other): return other + (-self)
    def __radd__(self, other): return self + other
    def __rmul__(self, other): return self * other
    def __truediv__(self, other): return self * other ** -1
'''

prob('calculus-ch12a', 'ch12', 'Capstone: build micrograd, a tiny autodiff engine, and train with it',
 r'''<p>Finish the <code>Value</code> class: a number that records the operation that produced it, so that calling <code>backward()</code> on a final result fills in <code>.grad</code> \(=\frac{\partial\,\text{result}}{\partial\,\text{this value}}\) for every value that fed into it. Addition is done for you. You need:</p>
<ul><li>the backward rules for <code>*</code> (swap), <code>**k</code> (power rule, <code>k</code> a plain number), <code>tanh()</code> and <code>exp()</code> (each creates a new <code>Value</code> whose children are the inputs);</li>
<li><code>backward()</code>: topologically sort the graph (a depth-first search that appends a node after its children), set the output's grad to 1, then call every node's <code>_backward</code> in reverse order.</li></ul>
<p>Always <em>accumulate</em> with <code>+=</code>: a value used twice must collect both contributions. Subtraction, division and negation are already built from your operations. The last test trains a small neural network built entirely from your <code>Value</code>s.</p>''',
VALUE_STARTER, VALUE_SOLUTION,
[('multiply: swap rule', 'a = Value(3.0); b = Value(-2.0)\nc = a * b\nc.backward()\nassert abs(a.grad + 2) < 1e-12 and abs(b.grad - 3) < 1e-12, f"a.grad={a.grad}, b.grad={b.grad}"'),
 ('accumulate: a*a', 'a = Value(3.0)\nf = a * a\nf.backward()\nassert abs(a.grad - 6) < 1e-12, f"d(a*a)/da should be 6, got {a.grad} (did you use += ?)"'),
 ('power and exp', 'import math\nx = Value(2.0)\nf = x ** 3 + x.exp()\nf.backward()\nassert abs(f.data - (8 + math.exp(2))) < 1e-9 and abs(x.grad - (12 + math.exp(2))) < 1e-9, f"got data {f.data}, grad {x.grad}"'),
 ('the chapter neuron', 'x1, w1, x2, w2, b = Value(2.0), Value(-0.5), Value(1.0), Value(1.5), Value(0.25)\no = (x1*w1 + x2*w2 + b).tanh()\nL = (o - 1) ** 2\nL.backward()\nassert abs(L.data - 0.13312) < 1e-4, f"loss {L.data}"\nassert abs(w1.grad + 0.87066) < 1e-4 and abs(w2.grad + 0.43533) < 1e-4 and abs(b.grad + 0.43533) < 1e-4, f"grads {w1.grad}, {w2.grad}, {b.grad}"\nassert abs(x1.grad - 0.21766) < 1e-4, f"x1.grad {x1.grad}"'),
 ('matches finite differences', 'import math\ndef f(a, c):\n    return ((a * c).tanh() + (a / c) - a.exp() * 0.1) ** 2\na, c = Value(0.7), Value(-1.3)\nout = f(a, c); out.backward()\nh = 1e-6\nnum = (f(Value(0.7 + h), Value(-1.3)).data - f(Value(0.7 - h), Value(-1.3)).data) / (2 * h)\nassert abs(a.grad - num) < 1e-6, f"autodiff {a.grad} vs numeric {num}"'),
 ('train a tiny network', '''import random
random.seed(0)
class Neuron:
    def __init__(self, nin):
        self.w = [Value(random.uniform(-1, 1)) for _ in range(nin)]
        self.b = Value(0.0)
    def __call__(self, x):
        s = self.b
        for wi, xi in zip(self.w, x):
            s = s + wi * xi
        return s.tanh()
hidden = [Neuron(3) for _ in range(4)]
out = Neuron(4)
params = [p for n in hidden + [out] for p in n.w + [n.b]]
xs = [[2.0, 3.0, -1.0], [3.0, -1.0, 0.5], [0.5, 1.0, 1.0], [1.0, 1.0, -1.0]]
ys = [1.0, -1.0, -1.0, 1.0]
for step in range(60):
    preds = [out([h(x) for h in hidden]) for x in xs]
    loss = sum(((p - y) ** 2 for p, y in zip(preds, ys)), Value(0.0))
    for p in params:
        p.grad = 0.0
    loss.backward()
    for p in params:
        p.data -= 0.05 * p.grad
assert loss.data < 0.05, f"after 60 steps the loss is still {loss.data:.4f}"''')])

prob('calculus-ch12b', 'ch12', 'Backprop with matrices: a two-layer network',
 r'''<p>The same algorithm, a layer at a time, with <code>numpy</code> on a whole batch. The network is
\(H=\tanh(XW_1+b_1)\), \(\hat Y=HW_2+b_2\), with loss \(L=\frac1n\sum(\hat Y-Y)^2\) (mean over all entries of the \(n\times1\) output).
Write <code>forward_backward(X, Y, W1, b1, W2, b2)</code> returning <code>(L, dW1, db1, dW2, db2)</code>. Work backwards with chapter 11's rules:</p>
<ul><li>\(d\hat Y=\frac2n(\hat Y-Y)\)</li>
<li>\(dW_2=H^\top d\hat Y\), \(db_2=\) column sums of \(d\hat Y\), \(dH=d\hat Y\,W_2^\top\)</li>
<li>\(dZ=dH\odot(1-H^2)\) (elementwise, the \(\tanh\) rule), then \(dW_1=X^\top dZ\), \(db_1=\) column sums of \(dZ\).</li></ul>
<p>Shapes: <code>X</code> \(n\times d\), <code>W1</code> \(d\times h\), <code>b1</code> length \(h\), <code>W2</code> \(h\times1\), <code>b2</code> length 1. Every gradient has the shape of its parameter.</p>''',
'''
import numpy as np

def forward_backward(X, Y, W1, b1, W2, b2):
    n = X.shape[0]
    H = np.tanh(X @ W1 + b1)
    Yhat = H @ W2 + b2
    L = float(np.mean((Yhat - Y) ** 2))
    # TODO: backward pass
    dW1 = np.zeros_like(W1); db1 = np.zeros_like(b1)
    dW2 = np.zeros_like(W2); db2 = np.zeros_like(b2)
    return L, dW1, db1, dW2, db2
''', '''
import numpy as np

def forward_backward(X, Y, W1, b1, W2, b2):
    n = X.shape[0]
    H = np.tanh(X @ W1 + b1)
    Yhat = H @ W2 + b2
    L = float(np.mean((Yhat - Y) ** 2))
    dY = 2 * (Yhat - Y) / n
    dW2 = H.T @ dY
    db2 = dY.sum(axis=0)
    dH = dY @ W2.T
    dZ = dH * (1 - H ** 2)
    dW1 = X.T @ dZ
    db1 = dZ.sum(axis=0)
    return L, dW1, db1, dW2, db2
''', [('shapes', 'import numpy as np\nrng = np.random.default_rng(0)\nX = rng.normal(size=(5, 3)); Y = rng.normal(size=(5, 1)); W1 = rng.normal(size=(3, 4)); b1 = np.zeros(4); W2 = rng.normal(size=(4, 1)); b2 = np.zeros(1)\nL, dW1, db1, dW2, db2 = forward_backward(X, Y, W1, b1, W2, b2)\nassert dW1.shape == (3, 4) and db1.shape == (4,) and dW2.shape == (4, 1) and db2.shape == (1,), "each gradient must have its parameter\'s shape"'),
      ('gradient check, every parameter', '''import numpy as np
rng = np.random.default_rng(3)
X = rng.normal(size=(6, 3)); Y = rng.normal(size=(6, 1))
params = [rng.normal(size=(3, 4)), rng.normal(size=4), rng.normal(size=(4, 1)), rng.normal(size=1)]
grads = forward_backward(X, Y, *params)[1:]
for k, (p, g) in enumerate(zip(params, grads)):
    num = np.zeros_like(p)
    for idx in np.ndindex(p.shape):
        old = p[idx]
        p[idx] = old + 1e-6; Lp = forward_backward(X, Y, *params)[0]
        p[idx] = old - 1e-6; Lm = forward_backward(X, Y, *params)[0]
        p[idx] = old
        num[idx] = (Lp - Lm) / 2e-6
    assert np.allclose(g, num, atol=1e-6), f"parameter {k} (order W1, b1, W2, b2): analytic and numerical gradients differ"'''),
      ('training fits a curve', '''import numpy as np
rng = np.random.default_rng(1)
X = np.linspace(-2, 2, 40).reshape(-1, 1); Y = np.sin(1.5 * X)
W1 = rng.normal(size=(1, 16)); b1 = np.zeros(16); W2 = 0.1 * rng.normal(size=(16, 1)); b2 = np.zeros(1)
for _ in range(2000):
    L, dW1, db1, dW2, db2 = forward_backward(X, Y, W1, b1, W2, b2)
    W1 -= 0.1 * dW1; b1 -= 0.1 * db1; W2 -= 0.1 * dW2; b2 -= 0.1 * db2
assert L < 0.01, f"final loss {L:.4f}"''')])
