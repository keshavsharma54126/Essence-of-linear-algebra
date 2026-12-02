"""Final tests for Module 2 (Calculus & Backpropagation).
A question: ch (= chs[0]), chs, kind ('single' or 'multi'), stem, opts (exactly 4, CORRECT ONE FIRST; the page shuffles), exp.
A coding item has the fields of a chapter problem plus kind and chs. Every numeric answer is recomputed in checks.py."""
def Q(chs, kind, stem, opts, exp):
    return dict(ch=chs[0], chs=chs, kind=kind, stem=stem, opts=opts, exp=exp)

def C(id, kind, chs, title, prompt, starter, solution, tests):
    return dict(id=id, kind=kind, chs=chs, title=title, prompt=prompt, starter=starter.strip('\n') + '\n',
                solution=solution.strip('\n') + '\n', tests=[dict(name=n, code=c.strip('\n')) for n, c in tests])

S, M = 'single', 'multi'

# =============================== TEST 1 ===============================
T1 = [
  Q(['ch1'], S, r"For \(f(x)=x^2-3x\), what is \(f'(2)\)?", ['1', '−2', '4', '−1'], r"\(f'(x)=2x-3\), so \(f'(2)=1\). (−2 is the value \(f(2)\).)"),
  Q(['ch1'], S, r"What is the average rate of change of \(f(x)=x^3\) over \([0,2]\)?", ['4', '12', '8', '6'], r"\(\frac{f(2)-f(0)}{2-0}=\frac{8}{2}=4\). (12 is the instantaneous slope at \(x=2\).)"),
  Q(['ch2'], S, r"What is \(\frac{d}{dx}(4x^3-x)\) at \(x=1\)?", ['11', '12', '3', '10'], r"\(12x^2-1=11\)."),
  Q(['ch2'], S, r"What is the slope of \(\cos x\) at \(x=\pi/2\)?", ['−1', '0', '1', r'\(\pi/2\)'], r"\(\frac{d}{dx}\cos x=-\sin x\), and \(-\sin\frac{\pi}{2}=-1\)."),
  Q(['ch3'], S, r"What is \(\frac{d}{dx}(2x+1)^5\) at \(x=0\)?", ['10', '5', '2', '32'], r"Chain rule: \(5(2x+1)^4\cdot2\). At 0: \(5\cdot1\cdot2=10\)."),
  Q(['ch3'], S, r"What is \(\frac{d}{dx}\big[x^2(x+1)\big]\) at \(x=1\)?", ['5', '2', '4', '3'], r"Product rule: \(2x(x+1)+x^2\cdot1=4+1=5\). (Check: \(x^3+x^2\) has derivative \(3x^2+2x=5\).)"),
  Q(['ch4'], S, r"What is \(\frac{d}{dx}\ln(3x)\) at \(x=2\)?", ['0.5', r'\(\frac16\)', '1.5', r'\(\ln6\)'], r"\(\ln(3x)=\ln3+\ln x\), so the derivative is \(\frac1x=\frac12\). (Chain rule agrees: \(\frac{3}{3x}\).)"),
  Q(['ch4'], S, r"What is \(\frac{d}{dx}e^{-x^2}\) at \(x=1\)?", [r'\(-2/e\approx-0.736\)', r'\(1/e\approx0.368\)', r'\(-1/e\approx-0.368\)', r'\(2/e\approx0.736\)'], r"\(e^{-x^2}\cdot(-2x)\); at 1: \(-2e^{-1}\approx-0.736\)."),
  Q(['ch5'], S, r"What is \(\displaystyle\lim_{x\to0}\frac{\sin3x}{x}\)?", ['3', '1', '0', r'\(\frac13\)'], r"Near 0, \(\sin3x\approx3x\). Or L'Hôpital: \(\frac{3\cos0}{1}=3\)."),
  Q(['ch6'], S, r"What is \(\int_1^e\frac1x\,dx\)?", ['1', r'\(e-1\)', '0', r'\(e\)'], r"An antiderivative is \(\ln x\): \(\ln e-\ln1=1\)."),
  Q(['ch7'], S, r"In the Taylor series of \(e^x\) around 0, what is the coefficient of \(x^3\)?", [r'\(\frac16\)', r'\(\frac13\)', '1', '3'], r"Every derivative of \(e^x\) at 0 is 1, so the coefficient is \(\frac{1}{3!}=\frac16\)."),
  Q(['ch8'], S, r"For \(f(x,y)=3x+4y\), how steep is the steepest slope at any point?", ['5', '7', '12', '1'], r"\(\nabla f=(3,4)\) everywhere, and the steepest slope is its length, \(\sqrt{9+16}=5\)."),
  Q(['ch9'], S, r"\(z=xy\) with \(x=\cos t\), \(y=\sin t\). What is \(\frac{dz}{dt}\) at \(t=0\)?", ['1', '0', '−1', '2'], r"\(\frac{dz}{dt}=y\cdot(-\sin t)+x\cdot\cos t\). At \(t=0\): \(0+1\cdot1=1\)."),
  Q(['ch10'], S, r"What is the Hessian of \(f(x,y)=x^3+y^2\) at \((1,0)\)?", [r'\(\begin{bmatrix}6&0\\0&2\end{bmatrix}\)', r'\(\begin{bmatrix}3&0\\0&2\end{bmatrix}\)', r'\(\begin{bmatrix}6&0\\0&0\end{bmatrix}\)', r'\(\begin{bmatrix}3&0\\0&1\end{bmatrix}\)'], r"\(f_{xx}=6x=6\), \(f_{yy}=2\), \(f_{xy}=0\)."),
  Q(['ch11'], S, r"For \(A=\begin{bmatrix}1&2\\0&1\end{bmatrix}\) and \(w=(1,0)\), what is \(\nabla_w(w^\top Aw)\)?", [r'\((2,2)\)', r'\((2,0)\)', r'\((1,0)\)', r'\((2,4)\)'], r"\(A\) isn't symmetric, so use \((A+A^\top)w=\begin{bmatrix}2&2\\2&2\end{bmatrix}(1,0)=(2,2)\). The formula \(2Aw\) would give \((2,0)\)."),
  Q(['ch3', 'ch4'], M, r"What is the slope of \(\sigma(2x)\) at \(x=0\), where \(\sigma\) is the sigmoid?", ['0.5', '0.25', '1', '2'], r"Chain rule: \(\sigma'(0)\cdot2=\sigma(0)(1-\sigma(0))\cdot2=0.25\cdot2=0.5\)."),
  Q(['ch8', 'ch1'], M, r"One gradient-descent step on \(f(x,y)=(x-1)^2+(y+2)^2\) from \((0,0)\) with \(\eta=0.25\) lands at…", [r'\((0.5,-1)\)', r'\((-0.5,1)\)', r'\((1,-2)\)', r'\((0.25,-0.5)\)'], r"\(\nabla f=(2(x-1),2(y+2))=(-2,4)\). Step: \((0,0)-0.25(-2,4)=(0.5,-1)\), halfway to the minimum \((1,-2)\)."),
  Q(['ch6', 'ch4'], M, r"The exponential density \(p(x)=2e^{-2x}\) on \(x\ge0\) has mean…", ['0.5', '2', '1', '0.25'], r"\(\mathbb{E}[X]=\int_0^\infty x\,2e^{-2x}\,dx=\frac12\). In general the rate-\(\lambda\) exponential has mean \(\frac1\lambda\)."),
  Q(['ch11', 'ch12', 'ch4'], M, r"A layer computes logits \(z=Wx\) with \(x=(2,-1)\); softmax + cross-entropy, true class 0, and currently \(\hat y=(0.25,0.75)\). What is \(\nabla_WL\)?", [r'\(\begin{bmatrix}-1.5&0.75\\1.5&-0.75\end{bmatrix}\)', r'\(\begin{bmatrix}-0.75&0.75\end{bmatrix}\)', r'\(\begin{bmatrix}-1.5&1.5\\0.75&-0.75\end{bmatrix}\)', r'\(\begin{bmatrix}0.5&-0.25\\1.5&-0.75\end{bmatrix}\)'], r"\(\delta=\hat y-y=(-0.75,0.75)\), then \(\nabla_W=\delta x^\top\): row 1 is \(-0.75(2,-1)\), row 2 is \(0.75(2,-1)\). (The third option is \(x\delta^\top\), the transpose.)"),
  Q(['ch10', 'ch7'], M, r"One Newton step \(-H^{-1}\nabla f\) on \(f(x,y)=x^2+2y^2-2x-4y\) from \((0,0)\) lands at…", [r'\((1,1)\)', r'\((2,4)\)', r'\((0.5,0.5)\)', r'\((-1,-1)\)'], r"\(\nabla f=(2x-2,4y-4)=(-2,-4)\), \(H=\text{diag}(2,4)\). Step \(=(1,1)\), the exact minimum, as always for a quadratic."),
]
C1 = [
  C('calculus-t1a', S, ['ch6'], 'Integrate sampled data with the trapezoid rule',
    r'''<p>A sensor reports a rate at uneven times. Write <code>trapz(ys, xs)</code>: the trapezoid-rule integral of the samples, \(\sum_k\frac{y_k+y_{k+1}}{2}(x_{k+1}-x_k)\). The <code>xs</code> are increasing but not equally spaced. Then write <code>cumulative(ys, xs)</code>: the list of running integrals from <code>xs[0]</code> to each <code>xs[k]</code> (starting with 0), a numerical \(A(x)\).</p>''',
    '''
def trapz(ys, xs):
    pass

def cumulative(ys, xs):
    pass
''', '''
def trapz(ys, xs):
    return sum((ys[k] + ys[k + 1]) / 2 * (xs[k + 1] - xs[k]) for k in range(len(xs) - 1))

def cumulative(ys, xs):
    out = [0.0]
    for k in range(len(xs) - 1):
        out.append(out[-1] + (ys[k] + ys[k + 1]) / 2 * (xs[k + 1] - xs[k]))
    return out
''', [('two strips of x^2', 'r = trapz([0, 1, 4], [0, 1, 2])\nassert abs(r - 3) < 1e-12, f"expected 3, got {r}"'),
      ('uneven spacing, exact for lines', 'xs = [0, 0.3, 1.1, 2.0]\nys = [2*x + 1 for x in xs]\nr = trapz(ys, xs)\nassert abs(r - 6) < 1e-12, f"integral of 2x+1 on [0,2] is 6, got {r}"'),
      ('cumulative', 'r = cumulative([0, 1, 4], [0, 1, 2])\nassert len(r) == 3 and abs(r[0]) < 1e-12 and abs(r[1] - 0.5) < 1e-12 and abs(r[2] - 3) < 1e-12, f"got {r}"'),
      ('fine grid is accurate', 'import math\nxs = [k * math.pi / 1000 for k in range(1001)]\nr = trapz([math.sin(x) for x in xs], xs)\nassert abs(r - 2) < 1e-5, f"got {r}"')]),
  C('calculus-t1b', M, ['ch11', 'ch3', 'ch4'], 'Logistic regression: loss and gradient',
    r'''<p>Logistic regression predicts \(p_i=\sigma(x_i^\top w)\) and is trained with the mean binary cross-entropy \(L=-\frac1n\sum_i\big[y_i\ln p_i+(1-y_i)\ln(1-p_i)\big]\). The chain rule collapses its gradient to \(\nabla_wL=\frac1nX^\top(p-y)\), predicted minus actual again. Write <code>loss_grad(w, X, y)</code> returning <code>(L, grad)</code> with <code>numpy</code>, then <code>fit(X, y, lr=0.5, steps=2000)</code> running gradient descent from \(w=0\).</p>''',
    '''
import numpy as np

def loss_grad(w, X, y):
    pass

def fit(X, y, lr=0.5, steps=2000):
    pass
''', '''
import numpy as np

def loss_grad(w, X, y):
    p = 1 / (1 + np.exp(-(X @ w)))
    n = len(y)
    L = float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))
    return L, X.T @ (p - y) / n

def fit(X, y, lr=0.5, steps=2000):
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        w = w - lr * loss_grad(w, X, y)[1]
    return w
''', [('at w = 0 the loss is ln 2', 'import numpy as np\nX = np.array([[1., 2], [1, -1], [1, 0.5]]); y = np.array([1., 0, 1])\nL, g = loss_grad(np.zeros(2), X, y)\nassert abs(L - np.log(2)) < 1e-12, f"got {L}"\nassert np.allclose(g, X.T @ (0.5 - y) / 3), f"got {g}"'),
      ('gradient matches finite differences', 'import numpy as np\nrng = np.random.default_rng(0); X = rng.normal(size=(8, 3)); y = (rng.random(8) > 0.5).astype(float); w = rng.normal(size=3)\n_, g = loss_grad(w, X, y)\nnum = np.array([(loss_grad(w + e, X, y)[0] - loss_grad(w - e, X, y)[0]) / 2e-6 for e in np.eye(3) * 1e-6])\nassert np.allclose(g, num, atol=1e-6), f"{g} vs {num}"'),
      ('fit separates two clusters', 'import numpy as np\nrng = np.random.default_rng(4)\nX0 = rng.normal(loc=[-1.5, -1], size=(30, 2)); X1 = rng.normal(loc=[1.5, 1], size=(30, 2))\nX = np.c_[np.ones(60), np.r_[X0, X1]]; y = np.r_[np.zeros(30), np.ones(30)]\nw = fit(X, y)\nacc = np.mean(((X @ w) > 0) == (y == 1))\nassert acc > 0.9, f"accuracy {acc}"')]),
]

# =============================== TEST 2 ===============================
T2 = [
  Q(['ch1'], S, r"What is the tangent line to \(f(x)=x^2\) at \(x=3\)?", [r'\(y=6x-9\)', r'\(y=6x\)', r'\(y=3x\)', r'\(y=6x+9\)'], r"Slope \(f'(3)=6\) through \((3,9)\): \(y=9+6(x-3)=6x-9\)."),
  Q(['ch2'], S, r"What is \(\frac{d}{dx}\frac{5}{x^2}\) at \(x=1\)?", ['−10', '10', '−5', r'\(\frac52\)'], r"\(5x^{-2}\to-10x^{-3}\), which is \(-10\) at \(x=1\)."),
  Q(['ch2'], S, r"What is \(\frac{d}{dx}(\sin x+x^3)\) at \(x=0\)?", ['1', '0', '3', '2'], r"\(\cos x+3x^2=1+0\) at 0."),
  Q(['ch3'], S, r"What is \(\frac{d}{dx}\sin(\cos x)\) at \(x=0\)?", ['0', r'\(\cos1\)', r'\(-\sin1\)', '1'], r"\(\cos(\cos x)\cdot(-\sin x)\); at 0 the inner factor \(-\sin0=0\) kills it."),
  Q(['ch3'], S, r"What is \(\frac{d}{dx}\frac{x}{x+1}\) at \(x=1\)?", [r'\(\frac14\)', r'\(\frac12\)', '1', r'\(-\frac14\)'], r"Quotient rule: \(\frac{1\cdot(x+1)-x\cdot1}{(x+1)^2}=\frac{1}{(x+1)^2}=\frac14\)."),
  Q(['ch4'], S, r"What is \(\frac{d}{dx}\ln(x^2+1)\) at \(x=1\)?", ['1', '0.5', '2', r'\(\ln2\)'], r"\(\frac{2x}{x^2+1}=\frac22=1\)."),
  Q(['ch4'], S, r"Softmax of the logits \((2,2,2,2)\) is…", [r'\((0.25,0.25,0.25,0.25)\)', r'\((0.5,0.5,0.5,0.5)\)', r'\((2,2,2,2)\)', r'\((e^2,e^2,e^2,e^2)\)'], r"Equal logits give equal probabilities, which must sum to 1."),
  Q(['ch5'], S, r"What is \(\displaystyle\lim_{x\to0}\frac{e^{2x}-1}{x}\)?", ['2', '1', '0', r'\(e^2\)'], r"It's the derivative of \(e^{2x}\) at 0, which is \(2e^0=2\)."),
  Q(['ch5'], S, r"What is \(\displaystyle\lim_{x\to\infty}x\,e^{-x}\)?", ['0', '1', r'\(\infty\)', r'\(e\)'], r"Exponentials beat powers: \(\frac{x}{e^x}\to0\). (L'Hôpital: \(\frac{1}{e^x}\to0\).)"),
  Q(['ch6'], S, r"What is \(\int_0^1e^x\,dx\)?", [r'\(e-1\approx1.718\)', r'\(e\)', '1', r'\(e+1\)'], r"\(e^x\) is its own antiderivative: \(e^1-e^0\)."),
  Q(['ch6'], S, r"\(X\) has density \(e^{-x}\) on \(x\ge0\). What is \(P(X\le1)\)?", [r'\(1-e^{-1}\approx0.632\)', r'\(e^{-1}\approx0.368\)', '1', '0.5'], r"\(\int_0^1e^{-x}\,dx=[-e^{-x}]_0^1=1-e^{-1}\)."),
  Q(['ch7'], S, r"Using two terms of the Taylor series of \(\sin x\), estimate \(\sin(0.2)\).", ['0.19867', '0.2', '0.19', '0.20133'], r"\(0.2-\frac{0.2^3}{6}=0.2-0.001333=0.198667\). The true value is 0.198669."),
  Q(['ch8'], S, r"For \(f(x,y)=x^2+y^2\), what is the slope at \((1,1)\) in the direction \((1,0)\)?", ['2', '2.83', '4', '0'], r"\(\nabla f=(2,2)\), and \((2,2)\cdot(1,0)=2\). (2.83 is the steepest slope \(|\nabla f|\).)"),
  Q(['ch9'], S, r"\(F(x,y)=(x+y,\;x-y)\). By what factor does \(F\) scale areas?", ['2, and it flips orientation', '2, keeping orientation', '0', '1'], r"\(J=\begin{bmatrix}1&1\\1&-1\end{bmatrix}\), \(\det J=-2\): area doubles, and the negative sign means a flip."),
  Q(['ch12'], S, r"A subtraction node \(v=a-b\) receives \(\texttt{v.grad}=g\). What do \(a\) and \(b\) receive?", [r'\(g\) and \(-g\)', r'\(g\) and \(g\)', r'\(-g\) and \(g\)', r'\(b\,g\) and \(-a\,g\)'], r"Local derivatives are \(+1\) and \(-1\)."),
  Q(['ch12', 'ch9'], M, r"\(f=a\cdot b+a\) with \(a=2\), \(b=5\). What is \(\frac{\partial f}{\partial a}\), adding over paths?", ['6', '5', '1', '7'], r"Two paths from \(a\): through the product (\(b=5\)) and directly (1). They add: 6."),
  Q(['ch8', 'ch10'], M, r"\(f(x,y)=x^2+2xy-y^2\) has \(\nabla f=\mathbf0\) at the origin. What kind of point is it?", ['a saddle', 'a minimum', 'a maximum', 'not a critical point'], r"\(H=\begin{bmatrix}2&2\\2&-2\end{bmatrix}\), \(\det H=-4-4=-8\lt0\): eigenvalues of opposite signs."),
  Q(['ch4', 'ch7'], M, r"Using \(e^u\approx1+u\), approximately what probability does softmax give the second class for logits \((0,\,0.1)\)?", ['about 0.524', 'about 0.1', 'exactly 0.5', 'about 0.9'], r"\(\frac{e^{0.1}}{1+e^{0.1}}\approx\frac{1.1}{2.1}\approx0.524\). (The exact value is 0.525.) Small logit gaps give nearly uniform probabilities."),
  Q(['ch6', 'ch1'], M, r"\(X\) is uniform on \([0,2]\). Which constant \(c\) minimises \(\mathbb{E}[(X-c)^2]=\int_0^2\frac12(x-c)^2\,dx\)?", ['1', '0', '2', r'\(\frac43\)'], r"Differentiate under the integral: \(\int_0^2\frac12\cdot(-2)(x-c)\,dx=-(2-2c)=0\Rightarrow c=1\), the mean. (Squared error is minimised by the mean.)"),
  Q(['ch11', 'ch10'], M, r"The Hessian of \(\|Xw-y\|^2\) with \(X=\begin{bmatrix}1&0\\1&1\\1&2\end{bmatrix}\) is…", [r'\(\begin{bmatrix}6&6\\6&10\end{bmatrix}\)', r'\(\begin{bmatrix}3&3\\3&5\end{bmatrix}\)', r'\(\begin{bmatrix}2&2\\2&2\end{bmatrix}\)', r'\(\begin{bmatrix}6&0\\0&10\end{bmatrix}\)'], r"The gradient \(2X^\top(Xw-y)\) is linear in \(w\) with matrix \(2X^\top X=2\begin{bmatrix}3&3\\3&5\end{bmatrix}\). It doesn't depend on \(w\) or \(y\)."),
]
C2 = [
  C('calculus-t2a', S, ['ch8'], 'A gradient checker',
    r'''<p>Before trusting a hand-written gradient, practitioners compare it with finite differences. Write <code>grad_check(f, grad, x, h=1e-6)</code> with <code>numpy</code>: compute the numerical gradient by central differences in every coordinate, then return the relative error \(\frac{\|g_{\text{analytic}}-g_{\text{numeric}}\|}{\max(10^{-12},\;\|g_{\text{analytic}}\|+\|g_{\text{numeric}}\|)}\). A correct gradient gives something tiny (below \(10^{-6}\)); a buggy one gives something large.</p>''',
    '''
import numpy as np

def grad_check(f, grad, x, h=1e-6):
    pass
''', '''
import numpy as np

def grad_check(f, grad, x, h=1e-6):
    x = np.asarray(x, dtype=float)
    num = np.zeros_like(x)
    for i in range(x.size):
        e = np.zeros_like(x)
        e[i] = h
        num[i] = (f(x + e) - f(x - e)) / (2 * h)
    ana = np.asarray(grad(x), dtype=float)
    return float(np.linalg.norm(ana - num) / max(1e-12, np.linalg.norm(ana) + np.linalg.norm(num)))
''', [('correct gradient passes', 'import numpy as np\nf = lambda v: v[0]**2 * v[1] + np.sin(v[2])\ng = lambda v: np.array([2*v[0]*v[1], v[0]**2, np.cos(v[2])])\nr = grad_check(f, g, [1.0, 2.0, 0.5])\nassert r < 1e-7, f"relative error {r}"'),
      ('buggy gradient is caught', 'import numpy as np\nf = lambda v: v[0]**2 * v[1] + np.sin(v[2])\nbad = lambda v: np.array([2*v[0], v[0]**2, np.cos(v[2])])\nr = grad_check(f, bad, [1.0, 2.0, 0.5])\nassert r > 1e-2, f"relative error only {r}"'),
      ('quadratic form', 'import numpy as np\nA = np.array([[2., 1], [0, 3]])\nr = grad_check(lambda v: v @ A @ v, lambda v: (A + A.T) @ v, [0.3, -1.2])\nassert r < 1e-7, f"relative error {r}"\nr2 = grad_check(lambda v: v @ A @ v, lambda v: 2 * A @ v, [0.3, -1.2])\nassert r2 > 1e-2, "2Ax is wrong for a non-symmetric A; the check should notice"')]),
  C('calculus-t2b', M, ['ch10', 'ch8', 'ch11'], 'Gradient descent versus Newton on a quadratic',
    r'''<p>For \(f(x)=\frac12x^\top Ax-b^\top x\) with symmetric positive-definite \(A\), the gradient is \(Ax-b\) and the Hessian is \(A\). Write with <code>numpy</code>:</p>
<ul><li><code>gd(A, b, x0, steps)</code>: gradient descent with the learning rate \(\eta=1/\lambda_{\max}(A)\) (use <code>np.linalg.eigvalsh</code>). Return the final point.</li>
<li><code>newton(A, b, x0)</code>: one Newton step \(x_0-A^{-1}(Ax_0-b)\), using <code>np.linalg.solve</code>.</li>
<li><code>condition(A)</code>: \(\lambda_{\max}/\lambda_{\min}\).</li></ul>
<p>The tests confirm that Newton lands on the minimiser at once, while descent needs more steps the worse the conditioning.</p>''',
    '''
import numpy as np

def gd(A, b, x0, steps):
    pass

def newton(A, b, x0):
    pass

def condition(A):
    pass
''', '''
import numpy as np

def gd(A, b, x0, steps):
    A = np.asarray(A, dtype=float); b = np.asarray(b, dtype=float)
    lr = 1.0 / np.max(np.linalg.eigvalsh(A))
    x = np.asarray(x0, dtype=float).copy()
    for _ in range(steps):
        x = x - lr * (A @ x - b)
    return x

def newton(A, b, x0):
    A = np.asarray(A, dtype=float); x0 = np.asarray(x0, dtype=float)
    return x0 - np.linalg.solve(A, A @ x0 - np.asarray(b, dtype=float))

def condition(A):
    lam = np.linalg.eigvalsh(np.asarray(A, dtype=float))
    return float(lam.max() / lam.min())
''', [('Newton hits the minimiser', 'import numpy as np\nA = np.array([[4., 1], [1, 2]]); b = np.array([1., -1])\nr = newton(A, b, [10.0, -7.0])\nassert np.allclose(r, np.linalg.solve(A, b)), f"got {r}"'),
      ('condition number', 'import numpy as np\nr = condition(np.diag([10., 2.]))\nassert abs(r - 5) < 1e-12, f"got {r}"'),
      ('descent converges on a well-conditioned bowl', 'import numpy as np\nA = np.array([[2., 0.5], [0.5, 1.5]]); b = np.array([1., 2])\nr = gd(A, b, [0.0, 0.0], 100)\nassert np.allclose(r, np.linalg.solve(A, b), atol=1e-8), f"got {r}"'),
      ('ill-conditioning slows descent', 'import numpy as np\nb = np.array([1., 1])\ne_good = np.linalg.norm(gd(np.diag([1., 0.5]), b, [0., 0.], 30) - [1, 2])\ne_bad = np.linalg.norm(gd(np.diag([1., 0.01]), b, [0., 0.], 30) - [1, 100])\nassert e_good < 1e-6 and e_bad > 10, f"errors {e_good:.2e} (kappa 2) and {e_bad:.2f} (kappa 100)"')]),
]

# =============================== TEST 3 ===============================
T3 = [
  Q(['ch1'], S, r"At \(x=a\), \(f'(a)=-2\). Which is true?", [r'Near \(a\), \(f\) is decreasing, and a small step \(\Delta x\) changes \(f\) by about \(-2\Delta x\)', r'\(f(a)=-2\)', r'\(f\) has a minimum at \(a\)', r'\(f\) is negative near \(a\)'], r"The derivative is a slope (and a sensitivity), not a height."),
  Q(['ch2'], S, r"What is \(\frac{d}{dx}x^{3/2}\) at \(x=4\)?", ['3', '6', '1.5', '12'], r"\(\frac32x^{1/2}=\frac32\cdot2=3\)."),
  Q(['ch3'], S, r"What is \(\frac{d}{dx}\frac{1}{x^2+1}\) at \(x=1\)?", ['−0.5', '0.5', '−0.25', '−1'], r"\(-(x^2+1)^{-2}\cdot2x=-\frac{2}{4}=-0.5\)."),
  Q(['ch4'], S, r"What is the slope of \(10^x\) at \(x=0\)?", [r'\(\ln10\approx2.303\)', '1', '10', '0'], r"\(\frac{d}{dx}a^x=\ln a\cdot a^x\), and \(10^0=1\)."),
  Q(['ch4'], S, r"A model gives the true labels of two independent examples probabilities 0.5 and 0.25. What is the total negative log-likelihood?", [r'\(\ln8\approx2.079\)', '0.75', r'\(\ln0.125\approx-2.079\)', '0.125'], r"\(-\ln(0.5\cdot0.25)=-\ln0.5-\ln0.25=\ln2+\ln4=\ln8\). Logs turn the product into a sum."),
  Q(['ch5'], S, r"What is \(\displaystyle\lim_{h\to0}\frac{(2+h)^3-8}{h}\)?", ['12', '8', '6', '0'], r"It's the definition of the derivative of \(x^3\) at 2: \(3\cdot2^2=12\)."),
  Q(['ch6'], S, r"What is \(\int_{-1}^{1}x^3\,dx\)?", ['0', r'\(\frac12\)', r'\(\frac14\)', '2'], r"\(x^3\) is odd: the area left of 0 is negative and cancels the area on the right exactly."),
  Q(['ch6'], S, r"\(X\) is uniform on \([2,6]\). What is \(P(X\le3)\)?", ['0.25', '0.5', r'\(\frac13\)', '0.75'], r"Density \(\frac14\) on an interval of length 4; area from 2 to 3 is \(\frac14\)."),
  Q(['ch7'], S, r"For \(f(x)=e^{2x}\), what is \(f'''(0)\)?", ['8', '2', '6', '1'], r"Each derivative brings down a factor 2: \(f'''=8e^{2x}\)."),
  Q(['ch8'], S, r"What is \(\nabla f\) for \(f(x,y)=x\,e^y\) at \((1,0)\)?", [r'\((1,1)\)', r'\((0,1)\)', r'\((1,0)\)', r'\((e,1)\)'], r"\(\partial_x=e^y=1\), \(\partial_y=xe^y=1\)."),
  Q(['ch9'], S, r"What is the Jacobian of the elementwise sigmoid \(\sigma(z)\) at \(z=(0,0)\)?", [r'\(\begin{bmatrix}0.25&0\\0&0.25\end{bmatrix}\)', r'\(\begin{bmatrix}0.5&0\\0&0.5\end{bmatrix}\)', r'\(\begin{bmatrix}0.25&0.25\\0.25&0.25\end{bmatrix}\)', r'\(\begin{bmatrix}1&0\\0&1\end{bmatrix}\)'], r"Elementwise maps have diagonal Jacobians, with entries \(\sigma'(0)=0.25\)."),
  Q(['ch10'], S, r"A bowl's Hessian is \(\begin{bmatrix}4&0\\0&1\end{bmatrix}\). What is its condition number?", ['4', '5', '1', '0.25'], r"\(\lambda_{\max}/\lambda_{\min}=4/1\)."),
  Q(['ch11'], S, r"What is \(\nabla_w\|w\|^2\) at \(w=(1,-2)\)?", [r'\((2,-4)\)', r'\((1,-2)\)', '5', r'\((2,4)\)'], r"\(\|w\|^2=w^\top Iw\), gradient \(2w\)."),
  Q(['ch12'], S, r"\(f=(a+b)\cdot c\) with \(a=1\), \(b=2\), \(c=-3\). After backprop, what is \(\texttt{a.grad}\)?", ['−3', '3', '1', '−9'], r"The multiply node sends \(c=-3\) to \((a+b)\), and the add node copies it to \(a\)."),
  Q(['ch12'], S, r"Why must gradients be reset to zero before each backward pass in a library like PyTorch?", ['Backward accumulates into .grad with +=, so old gradients would be added to the new ones', 'Otherwise the forward pass gives wrong values', 'Zero gradients make the next step faster', 'The optimiser divides by the gradient'], r"Accumulation is required for values used several times within one pass, but across passes it would mix up gradients from different batches."),
  Q(['ch12', 'ch3'], M, r"\(L=(wx-y)^2\) with \(w=2\), \(x=3\), \(y=4\). What is \(\frac{\partial L}{\partial w}\)?", ['12', '4', '6', '24'], r"\(2(wx-y)\cdot x=2(6-4)\cdot3=12\)."),
  Q(['ch10', 'ch8'], M, r"Gradient descent on \(f(x,y)=2x^2+\frac12y^2\). Which learning rates converge?", [r'\(\eta\lt0.5\)', r'\(\eta\lt2\)', r'\(\eta\lt1\)', r'\(\eta\lt0.25\)'], r"\(H=\text{diag}(4,1)\), and stability needs \(\eta\lt2/\lambda_{\max}=2/4\)."),
  Q(['ch9', 'ch11'], M, r"A layer \(z=Wx\) with \(W=\begin{bmatrix}1&2\\3&4\end{bmatrix}\) receives \(\delta=\nabla_zL=(1,-1)\). What is \(\nabla_xL\)?", [r'\((-2,-2)\)', r'\((-1,-1)\)', r'\((1,-1)\)', r'\((3,7)\)'], r"\(\nabla_xL=W^\top\delta=(1-3,\;2-4)=(-2,-2)\): the transposed Jacobian carries the gradient back. (\(W\delta=(-1,-1)\) is the wrong way round.)"),
  Q(['ch4', 'ch11'], M, r"For binary cross-entropy on a sigmoid output, \(L=-[y\ln\sigma(z)+(1-y)\ln(1-\sigma(z))]\), what is \(\frac{\partial L}{\partial z}\) at \(z=0\) with \(y=1\)?", ['−0.5', '0.5', '−1', '−0.25'], r"The chain rule collapses to \(\sigma(z)-y=0.5-1\): predicted minus actual."),
  Q(['ch5', 'ch7'], M, r"What is \(\displaystyle\lim_{x\to0}\frac{e^x-1-x}{x^2}\)?", [r'\(\frac12\)', '0', '1', r'\(\infty\)'], r"Taylor: \(e^x-1-x=\frac{x^2}{2}+\frac{x^3}{6}+\dots\), so the ratio tends to \(\frac12\). L'Hôpital twice agrees."),
]
C3 = [
  C('calculus-t3a', S, ['ch9'], 'The softmax Jacobian',
    r'''<p>Softmax maps \(\mathbb{R}^k\to\mathbb{R}^k\). Its Jacobian is \(J=\text{diag}(p)-pp^\top\) where \(p=\text{softmax}(z)\): \(\frac{\partial p_i}{\partial z_j}=p_i(\delta_{ij}-p_j)\). Write <code>softmax_jacobian(z)</code> with <code>numpy</code> (compute softmax stably). The tests compare it with finite differences and check two facts: every column sums to 0 (probabilities always sum to 1), and \(J\) is symmetric.</p>''',
    '''
import numpy as np

def softmax_jacobian(z):
    pass
''', '''
import numpy as np

def softmax_jacobian(z):
    z = np.asarray(z, dtype=float)
    e = np.exp(z - z.max())
    p = e / e.sum()
    return np.diag(p) - np.outer(p, p)
''', [('uniform logits', 'import numpy as np\nJ = softmax_jacobian([0., 0.])\nassert np.allclose(J, [[0.25, -0.25], [-0.25, 0.25]]), f"got {J}"'),
      ('matches finite differences', 'import numpy as np\nz = np.array([0.5, -1.0, 2.0, 0.1])\nsm = lambda v: np.exp(v - v.max()) / np.exp(v - v.max()).sum()\nN = np.stack([(sm(z + e) - sm(z - e)) / 2e-6 for e in np.eye(4) * 1e-6], axis=1)\nassert np.allclose(softmax_jacobian(z), N, atol=1e-7), "does not match the numerical Jacobian"'),
      ('columns sum to zero, symmetric', 'import numpy as np\nJ = softmax_jacobian([3.0, 1.0, -2.0])\nassert np.allclose(J.sum(axis=0), 0) and np.allclose(J, J.T), "columns should sum to 0 and J should be symmetric"'),
      ('large logits', 'import numpy as np\nJ = softmax_jacobian([1000., 1000.])\nassert np.all(np.isfinite(J)) and np.allclose(J, [[0.25, -0.25], [-0.25, 0.25]]), f"got {J}"')]),
  C('calculus-t3b', M, ['ch12', 'ch11', 'ch4'], 'Backprop through a classifier with a ReLU hidden layer',
    r'''<p>A two-layer classifier: \(H=\text{ReLU}(XW_1+b_1)\), logits \(Z=HW_2+b_2\), loss = mean softmax cross-entropy over the \(n\) rows. Write <code>forward_backward(X, labels, W1, b1, W2, b2)</code> with <code>numpy</code>, returning <code>(L, dW1, db1, dW2, db2)</code>. Backward: \(dZ=\frac1n(\text{softmax}(Z)-Y)\); \(dW_2=H^\top dZ\); \(db_2\) = column sums; \(dH=dZ\,W_2^\top\); ReLU passes the gradient only where its input was positive; then \(dW_1=X^\top dA\), \(db_1\) = column sums of \(dA\).</p>''',
    '''
import numpy as np

def forward_backward(X, labels, W1, b1, W2, b2):
    pass
''', '''
import numpy as np

def forward_backward(X, labels, W1, b1, W2, b2):
    n = X.shape[0]
    A = X @ W1 + b1
    H = np.maximum(A, 0)
    Z = H @ W2 + b2
    E = np.exp(Z - Z.max(axis=1, keepdims=True))
    P = E / E.sum(axis=1, keepdims=True)
    idx = np.arange(n)
    L = float(-np.mean(np.log(P[idx, labels])))
    dZ = P.copy()
    dZ[idx, labels] -= 1
    dZ /= n
    dW2 = H.T @ dZ
    db2 = dZ.sum(axis=0)
    dH = dZ @ W2.T
    dA = dH * (A > 0)
    dW1 = X.T @ dA
    db1 = dA.sum(axis=0)
    return L, dW1, db1, dW2, db2
''', [('loss at zero weights is ln k', 'import numpy as np\nX = np.ones((4, 2)); lab = np.array([0, 1, 2, 0])\nL = forward_backward(X, lab, np.zeros((2, 3)), np.zeros(3), np.zeros((3, 3)), np.zeros(3))[0]\nassert abs(L - np.log(3)) < 1e-12, f"got {L}"'),
      ('gradient check', '''import numpy as np
rng = np.random.default_rng(5)
X = rng.normal(size=(5, 3)); lab = np.array([0, 2, 1, 1, 0])
params = [rng.normal(size=(3, 4)), 0.1 + rng.normal(size=4), rng.normal(size=(4, 3)), rng.normal(size=3)]
grads = forward_backward(X, lab, *params)[1:]
for k, (p, g) in enumerate(zip(params, grads)):
    num = np.zeros_like(p)
    for idx in np.ndindex(p.shape):
        old = p[idx]
        p[idx] = old + 1e-6; Lp = forward_backward(X, lab, *params)[0]
        p[idx] = old - 1e-6; Lm = forward_backward(X, lab, *params)[0]
        p[idx] = old
        num[idx] = (Lp - Lm) / 2e-6
    assert np.allclose(g, num, atol=1e-5), f"parameter {k} (order W1, b1, W2, b2) has a wrong gradient"'''),
      ('training learns XOR', '''import numpy as np
rng = np.random.default_rng(0)
X = np.array([[0., 0], [0, 1], [1, 0], [1, 1]]); lab = np.array([0, 1, 1, 0])
W1 = rng.normal(size=(2, 8)); b1 = np.zeros(8); W2 = rng.normal(size=(8, 2)); b2 = np.zeros(2)
for _ in range(3000):
    L, dW1, db1, dW2, db2 = forward_backward(X, lab, W1, b1, W2, b2)
    W1 -= 0.5 * dW1; b1 -= 0.5 * db1; W2 -= 0.5 * dW2; b2 -= 0.5 * db2
assert L < 0.05, f"final loss {L:.4f}"''')]),
]

TESTS = [
  dict(title='Final test 1', minutes=50, questions=T1, code=C1),
  dict(title='Final test 2', minutes=50, questions=T2, code=C2),
  dict(title='Final test 3', minutes=50, questions=T3, code=C3),
]
