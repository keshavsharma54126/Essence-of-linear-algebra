"""Final tests for Module 4: Optimization. Each test: title, minutes, questions, code.
A question: ch (= chs[0]), chs, kind ('single' or 'multi'), stem, opts (4, CORRECT ONE FIRST; the page shuffles), exp."""
def Q(chs, kind, stem, opts, exp):
    return dict(ch=chs[0], chs=chs, kind=kind, stem=stem, opts=opts, exp=exp)

def C(id, kind, chs, title, prompt, starter, solution, tests):
    return dict(id=id, kind=kind, chs=chs, title=title, prompt=prompt, starter=starter.strip('\n') + '\n',
                solution=solution.strip('\n') + '\n', tests=[dict(name=n, code=c.strip('\n')) for n, c in tests])

S, M = 'single', 'multi'

# ======================================================================== TEST 1
T1 = [
  Q(['ch1'], S, r'A model predicts \(\hat y = (1, 2, 3)\) and the targets are \(y = (2, 2, 5)\). What is the mean squared error?',
    [r'\(5/3\)', '1', '3', '5'], r'Errors \(-1, 0, -2\); squares \(1, 0, 4\); mean \(5/3 \approx 1.67\). (5 is the sum, and 1 is the mean absolute error.)'),
  Q(['ch1'], S, r'You predict the same constant \(c\) for every example. Which \(c\) minimizes \(\sum_i (c - y_i)^2\) for targets \(2, 4, 9\)?',
    ['5', '4', '9', '15'], r'The derivative \(2\sum(c - y_i) = 0\) gives \(c = \) mean \(= 15/3 = 5\). The median, 4, would minimize the absolute error instead.'),
  Q(['ch2'], S, r'What is \(\nabla f(1, 2)\) for \(f(x, y) = x^2y + y\)?',
    [r'\((4, 2)\)', r'\((2, 4)\)', r'\((4, 1)\)', r'\((2, 2)\)'], r'\(\partial f/\partial x = 2xy = 4\), \(\partial f/\partial y = x^2 + 1 = 2\).'),
  Q(['ch2'], S, r'Gradient descent on \(f(x) = (x - 1)^2\) from \(x_0 = 3\) with \(\eta = 0.25\). What is \(x_1\)?',
    ['2', '1', '2.5', '4'], r'\(f^{\prime}(3) = 2(3 - 1) = 4\), so \(x_1 = 3 - 0.25\cdot4 = 2\). Adding the gradient would give 4.'),
  Q(['ch3'], S, r'What is the largest learning rate (the boundary) for which gradient descent converges on \(f(x) = 5x^2\)?',
    ['0.2', '0.4', '0.1', '2'], r'\(f^{\prime\prime} = 10\), so we need \(\eta \lt 2/10 = 0.2\).'),
  Q(['ch3'], S, r'Gradient descent on \(f = \tfrac12 x^\top Ax\) with \(A = \operatorname{diag}(4, 1)\), \(\eta = 0.25\), starting at \((1, 1)\). Where is it after 2 steps?',
    [r'\((0, 0.5625)\)', r'\((0, 0.75)\)', r'\((0.25, 0.5625)\)', r'\((0, 0)\)'], r'Factors \(1 - 0.25\cdot4 = 0\) and \(1 - 0.25 = 0.75\). The first coordinate is gone after one step; the second is \(0.75^2 = 0.5625\).'),
  Q(['ch4'], S, r'10,000 examples, batch size 64, keeping the smaller last batch. How many steps per epoch?',
    ['157', '156', '156.25', '64'], r'\(10000/64 = 156.25\): 156 full batches plus one batch of 16, so 157 steps.'),
  Q(['ch4'], S, r'Per-example gradients are \(2, 6, -1, 5\). What gradient does the mini-batch containing the 2nd and 3rd examples give?',
    ['2.5', '5', '3', '3.5'], r'Mean of \(6\) and \(-1\): \(2.5\). (The full-batch gradient is 3.)'),
  Q(['ch5'], S, r'Momentum \(v \leftarrow \beta v + g\) with \(v_0 = 0\), \(\beta = 0.8\) and constant \(g = 1\). What is \(v_2\)?',
    ['1.8', '2', '5', '1.64'], r'\(v_1 = 1\), \(v_2 = 0.8 + 1 = 1.8\). The long-run value is \(1/(1 - 0.8) = 5\).'),
  Q(['ch6'], S, r'RMSProp with \(s_0 = 0\), \(\rho = 0.99\) and first gradient \(g = 10\). What is \(s_1\)?',
    ['1', '99', '0.1', '100'], r'\(s_1 = 0.99\cdot0 + 0.01\cdot10^2 = 1\).'),
  Q(['ch7'], S, 'Which of these functions is convex?',
    [r'\(\max(0, x)\) (ReLU)', r'\(-|x|\)', r'\(\cos x\)', r'\(x^3\)'], r'ReLU is the max of two linear (convex) functions, so it is convex. \(-|x|\) is concave, \(\cos x\) curves both ways and \(x^3\) is concave for \(x \lt 0\).'),
  Q(['ch8'], S, r'At a critical point the Hessian is \(\begin{pmatrix}2 & 3\\ 3 & 2\end{pmatrix}\). What kind of point is it?',
    ['a saddle point', 'a local minimum', 'a local maximum', 'the test is inconclusive'], r'Eigenvalues \(2 \pm 3 = 5, -1\): mixed signs. Equivalently \(\det H = 4 - 9 \lt 0\).'),
  Q(['ch9'], S, r'What is the soft-thresholded value \(S(-1.2, 0.5) = \operatorname{sign}(z)\max(|z| - 0.5, 0)\)?',
    ['−0.7', '0', '−1.7', '0.7'], r'\(|{-1.2}| \gt 0.5\), so it moves 0.5 toward zero and keeps its sign: \(-0.7\).'),
  Q(['ch10'], S, r'Minimize \(x^2 + y^2\) subject to \(2x + y = 5\). Where is the minimizer?',
    [r'\((2, 1)\)', r'\((1, 3)\)', r'\((2.5, 0)\)', r'\((1, 2)\)'], r'\((2x, 2y) = \lambda(2, 1)\) gives \(x = \lambda\), \(y = \lambda/2\); then \(2\lambda + \lambda/2 = 5\), so \(\lambda = 2\) and the point is \((2, 1)\) with value 5.'),
  Q(['ch11'], S, r'Newton’s method on \(f(x) = x^2/2 + x^4/4\) from \(x_0 = 1\). What is \(x_1\)?',
    ['0.5', '0', '−1', '0.75'], r'\(f^{\prime}(1) = 1 + 1 = 2\), \(f^{\prime\prime}(1) = 1 + 3 = 4\), so \(x_1 = 1 - 2/4 = 0.5\).'),
  Q(['ch12'], S, r'Cosine decay from 1 to 0 over \(T\) steps. What fraction of the peak is left at \(t = 3T/4\)?',
    ['about 0.146', '0.25', 'about 0.293', '0.5'], r'\(\tfrac12(1 + \cos(3\pi/4)) = \tfrac12(1 - 0.7071) \approx 0.146\). Linear decay would leave 0.25.'),
  # multi-concept
  Q(['ch3', 'ch5'], M, r'On \(f(x) = \tfrac12\cdot4x^2\), plain GD needs \(\eta \lt 0.5\). Heavy-ball momentum is stable when \(0 \lt \eta\lambda \lt 2(1 + \beta)\). With \(\beta = 0.5\), what is the new boundary?',
    ['0.75', '1', '0.5', '0.25'], r'\(2(1 + 0.5)/4 = 0.75\). Momentum widens the stable range by the factor \(1 + \beta\).'),
  Q(['ch6', 'ch12'], M, r'Adam with linear warmup to a peak of \(10^{-3}\) over 1000 steps, where \(\eta_t = 10^{-3}\cdot t/1000\). Ignoring \(\epsilon\), how big is Adam’s step on each parameter at \(t = 1\)?',
    [r'\(10^{-6}\)', r'\(10^{-3}\)', r'\(3.16\times10^{-6}\)', '0'], r'Adam’s first bias-corrected step has size exactly \(\eta_1\), and warmup makes \(\eta_1 = 10^{-3}/1000 = 10^{-6}\). (3.16× would be the uncorrected size.)'),
  Q(['ch2', 'ch9'], M, r'One gradient step with L2 regularization: \(w = 2\), loss gradient \(\nabla L = 0.5\), \(\eta = 0.1\), \(\lambda = 0.5\), using \(w \leftarrow w - \eta(\nabla L + \lambda w)\). What is the new \(w\)?',
    ['1.85', '1.95', '1.9', '1.75'], r'\(\nabla L + \lambda w = 0.5 + 1 = 1.5\), so \(w = 2 - 0.15 = 1.85\). Equivalently: decay to \((1 - 0.05)\cdot2 = 1.9\), then subtract \(0.05\).'),
  Q(['ch7', 'ch8'], M, r'A twice-differentiable <em>convex</em> function has \(\nabla f(x^*) = 0\). Which of these is impossible?',
    [r'\(x^*\) is a saddle point with a negative Hessian eigenvalue', r'\(x^*\) is a global minimum', r'the Hessian at \(x^*\) has a zero eigenvalue', r'there are other minimizers besides \(x^*\)'], r'Convexity means the Hessian is positive semidefinite everywhere, so no negative eigenvalues and no saddles. Zero eigenvalues and multiple minimizers are allowed (a flat-bottomed valley), and a critical point of a convex function is always a global minimum.'),
  Q(['ch1', 'ch4'], M, r'Per-example losses are \(1, 3, 2, 6\). What are the full (mean) loss and the loss estimated from the mini-batch of the 2nd and 4th examples?',
    ['3 and 4.5', '12 and 9', '3 and 3', '4.5 and 3'], r'Full: \(12/4 = 3\). Mini-batch: \((3 + 6)/2 = 4.5\). A single batch estimate can be off, but on average over random batches it equals 3.'),
]

C1 = [
  C('optimization-t1a', S, ['ch2'], 'Backtracking line search',
    r'''<p>Instead of a fixed learning rate, a <b>backtracking line search</b> picks one each step. Write <code>backtrack(f, g, x, eta0=1.0, shrink=0.5, c=1e-4)</code> where <code>g</code> is the gradient at <code>x</code>. Start with \(\eta = \) <code>eta0</code> and multiply it by <code>shrink</code> until the <b>sufficient-decrease</b> condition holds:</p>
\[f(x - \eta g) \le f(x) - c\,\eta\,\|g\|^2 .\]
<p>Return that \(\eta\). Then write <code>gd_backtracking(f, grad, x0, steps)</code> that runs gradient descent using <code>backtrack</code> at every step (default arguments) and returns the final point.</p>''',
'''
import numpy as np

def backtrack(f, g, x, eta0=1.0, shrink=0.5, c=1e-4):
    pass

def gd_backtracking(f, grad, x0, steps):
    pass
''',
'''
import numpy as np

def backtrack(f, g, x, eta0=1.0, shrink=0.5, c=1e-4):
    x = np.asarray(x, dtype=float); g = np.asarray(g, dtype=float)
    eta, fx, gg = eta0, f(x), float(g @ g)
    while f(x - eta * g) > fx - c * eta * gg:
        eta *= shrink
    return eta

def gd_backtracking(f, grad, x0, steps):
    x = np.array(x0, dtype=float)
    for _ in range(steps):
        g = grad(x)
        if not np.any(g):
            break
        x = x - backtrack(f, g, x) * g
    return x
''',
    [('step size on x^2', 'import numpy as np\nf = lambda x: float(x @ x)\nx = np.array([3.0]); r = backtrack(f, 2 * x, x)\nassert r == 0.5, f"eta = 1 overshoots to -3 (no decrease); 0.5 lands on 0. Got {r}"'),
     ('steep bowl needs small steps', 'import numpy as np\nf = lambda x: 50 * float(x @ x)\nx = np.array([1.0, -1.0]); r = backtrack(f, 100 * x, x)\nassert r == 0.015625, f"expected 1/64, got {r}"'),
     ('accepts eta0 when it works', 'import numpy as np\nf = lambda x: 0.1 * float(x @ x)\nx = np.array([1.0]); assert backtrack(f, 0.2 * x, x) == 1.0'),
     ('converges on a narrow valley', 'import numpy as np\nA = np.array([[1., 0], [0, 100]])\nf = lambda x: 0.5 * float(x @ A @ x)\nx = gd_backtracking(f, lambda x: A @ x, [1, 1], 2000)\nassert f(x) < 1e-8, f"loss should be tiny, got {f(x)}"')]),
  C('optimization-t1b', M, ['ch2', 'ch7', 'ch9'], 'L2-regularized logistic regression by gradient descent',
    r'''<p>Logistic regression predicts \(p_i = \sigma(x_i^\top w)\) with \(\sigma(z) = 1/(1 + e^{-z})\), and minimizes the (convex) loss</p>
\[L(w) = -\frac1n\sum_i\big[y_i\log p_i + (1 - y_i)\log(1 - p_i)\big] + \frac\lambda2\|w\|^2,\]
<p>whose gradient is \(\frac1n X^\top(p - y) + \lambda w\). Write <code>logreg_grad(X, y, w, lam)</code> and <code>train_logreg(X, y, lam, lr, steps)</code>, which runs gradient descent from \(w = 0\) and returns \(w\).</p>''',
'''
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def logreg_grad(X, y, w, lam):
    pass

def train_logreg(X, y, lam, lr, steps):
    pass
''',
'''
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def logreg_grad(X, y, w, lam):
    p = sigmoid(X @ w)
    return X.T @ (p - y) / len(y) + lam * w

def train_logreg(X, y, lam, lr, steps):
    w = np.zeros(X.shape[1])
    for _ in range(steps):
        w = w - lr * logreg_grad(X, y, w, lam)
    return w
''',
    [('gradient at w = 0', 'import numpy as np\nX = np.array([[1., 2], [1, -1], [1, 0]]); y = np.array([1., 0, 1])\ng = logreg_grad(X, y, np.zeros(2), 0.1)\nassert np.allclose(g, X.T @ (0.5 - y) / 3), f"got {g}"'),
     ('L2 term', 'import numpy as np\nX = np.zeros((2, 2)); y = np.array([0.5, 0.5])\nassert np.allclose(logreg_grad(X, y, np.array([1., -2]), 0.3), [0.3, -0.6])'),
     ('reaches the minimum (gradient ~ 0)', 'import numpy as np\nr = np.random.default_rng(0); X = np.c_[np.ones(80), r.normal(size=(80, 2))]\ny = (X @ np.array([0.5, 2, -1]) + 0.5 * r.normal(size=80) > 0).astype(float)\nw = train_logreg(X, y, 0.05, 1.0, 3000)\nassert np.linalg.norm(logreg_grad(X, y, w, 0.05)) < 1e-6, "gradient should vanish at the optimum"\nassert w[1] > 0 and w[2] < 0, f"signs should match the data, got {w}"'),
     ('more regularization, smaller weights', 'import numpy as np\nr = np.random.default_rng(1); X = r.normal(size=(60, 3)); y = (X[:, 0] > 0).astype(float)\nassert np.linalg.norm(train_logreg(X, y, 1.0, 0.5, 2000)) < np.linalg.norm(train_logreg(X, y, 0.01, 0.5, 2000))')]),
]

# ======================================================================== TEST 2
T2 = [
  Q(['ch1'], S, r'A model is \(\hat y = Wx + b\) with \(W\) a \(3\times5\) matrix and \(b \in \mathbb R^3\). How many parameters (the dimension of its loss landscape’s map) does it have?',
    ['18', '15', '8', '23'], r'\(W\) has 15 entries and \(b\) has 3: 18 parameters.'),
  Q(['ch2'], S, r'What is \(\nabla f(0, 0)\) for \(f(x, y) = (x - 1)^2 + (y + 2)^2\)?',
    [r'\((-2, 4)\)', r'\((2, -4)\)', r'\((-1, 2)\)', r'\((1, 4)\)'], r'\(\nabla f = (2(x - 1), 2(y + 2)) = (-2, 4)\) at the origin. A GD step moves along \((2, -4)\), toward the minimum \((1, -2)\).'),
  Q(['ch2'], S, r'At a point with \(\nabla f = (1, 2)\), one gradient step with \(\eta = 0.1\) lowers \(f\) by about how much (linear approximation)?',
    ['0.5', '0.3', '0.224', '5'], r'Decrease \(\approx \eta\|\nabla f\|^2 = 0.1\cdot5 = 0.5\).'),
  Q(['ch3'], S, r'What is the condition number of \(A = \begin{pmatrix}5 & 2\\ 2 & 2\end{pmatrix}\)?',
    ['6', '2.5', '7', '5'], r'Trace 7, determinant 6, so the eigenvalues solve \(\lambda^2 - 7\lambda + 6 = 0\): 6 and 1. \(\kappa = 6\).'),
  Q(['ch3'], S, r'Gradient descent on \(f(x) = x^2\) with \(\eta = 0.75\) from \(x_0 = 4\). What is \(x_2\)?',
    ['1', '−2', '0.25', '4'], r'Each step multiplies by \(1 - 1.5 = -0.5\): \(4 \to -2 \to 1\). It zig-zags but converges.'),
  Q(['ch4'], S, r'The batch size grows from 16 to 256. By what factor does the standard deviation of the mini-batch gradient change?',
    [r'\(1/4\)', r'\(1/16\)', r'\(1/2\)', '16'], r'Variance scales by \(16/256 = 1/16\), standard deviation by \(\surd(1/16) = 1/4\).'),
  Q(['ch5'], S, r'Momentum \(v \leftarrow 0.5v + g\), \(v_0 = 0\), with gradients \(+2, -2, +2\). What is \(v_3\)?',
    ['1.5', '2', '0.5', '−1'], r'\(v_1 = 2\), \(v_2 = 1 - 2 = -1\), \(v_3 = -0.5 + 2 = 1.5\). The alternating gradients partly cancel.'),
  Q(['ch6'], S, r'In Adam with \(\beta_1 = 0.9\), by what factor does bias correction multiply \(m_2\) at step \(t = 2\)?',
    ['about 5.26', '10', '2', 'about 1.23'], r'\(1/(1 - 0.9^2) = 1/0.19 \approx 5.26\).'),
  Q(['ch6'], S, r'A parameter’s gradient has been exactly \(-0.02\) for thousands of steps. About how big is Adam’s step on it, and which way?',
    [r'about \(\eta\), increasing the parameter', r'about \(0.02\eta\), increasing the parameter', r'about \(\eta\), decreasing the parameter', r'about \(50\eta\), increasing the parameter'], r'\(\hat m \to -0.02\) and \(\surd{\hat v} \to 0.02\), so the step is \(-\eta\cdot(-1) = +\eta\): size \(\eta\), against the (negative) gradient.'),
  Q(['ch7'], S, 'Which of these training losses is convex in the parameters?',
    ['logistic regression with cross-entropy loss', 'a two-layer neural network with MSE loss', 'k-means clustering objective in the centres and assignments', 'a deep network with a convex loss on its output'], r'The logistic loss is a convex function of the linear score \(x^\top w\), hence convex in \(w\). Composing a convex loss with a nonlinear network breaks convexity.'),
  Q(['ch8'], S, r'At the origin, \(f(x, y) = x^2 + y^3\) has zero gradient and Hessian \(\operatorname{diag}(2, 0)\). What does the second-derivative test say?',
    ['nothing: a zero eigenvalue makes it inconclusive', 'a local minimum', 'a saddle point', 'a local maximum'], r'A zero eigenvalue means the quadratic term is flat along \(y\), so higher-order terms decide. (Here \(y^3\) makes it a degenerate saddle-like point, but the Hessian alone can’t tell.)'),
  Q(['ch9'], S, r'Ridge regression without intercept: \(x = (1, 1, 2)\), \(y = (2, 0, 4)\), minimize \(\sum(wx_i - y_i)^2 + \lambda w^2\) with \(\lambda = 4\). What is \(w^*\)?',
    ['1', r'\(5/3\)', '2', '0.5'], r'\(w = \sum x_iy_i/(\sum x_i^2 + \lambda) = 10/(6 + 4) = 1\). Without the penalty, \(10/6\).'),
  Q(['ch10'], S, r'Project \((2, -3)\) onto the box \([-1, 1]^2\).',
    [r'\((1, -1)\)', r'\((0.55, -0.83)\)', r'\((1, 0)\)', r'\((2/3, -1)\)'], r'Clip each coordinate separately: \(2 \to 1\), \(-3 \to -1\). (\((0.55, -0.83)\) is the projection onto the unit disk.)'),
  Q(['ch11'], S, r'Newton’s method on \(f(x) = x^4\) from \(x_0 = 1\). What is \(x_1\)?',
    [r'\(2/3\)', '0', r'\(1/3\)', r'\(3/4\)'], r'\(x - 4x^3/(12x^2) = x - x/3 = 2x/3\). Because \(f^{\prime\prime}(0) = 0\), convergence is only linear here (factor 2/3), not quadratic.'),
  Q(['ch12'], S, r'A learning rate starts at 0.05 and is halved every 10 epochs (at epochs 10, 20, 30, …). What is it at epoch 35?',
    ['0.00625', '0.0125', '0.003125', '0.025'], r'Three halvings have happened: \(0.05/8 = 0.00625\).'),
  # multi
  Q(['ch3', 'ch11'], M, r'For \(f = \tfrac12x^\top Ax\) with \(A = \operatorname{diag}(1, 100)\): how does Newton’s method compare with gradient descent at its best fixed learning rate?',
    [r'Newton reaches the minimum in 1 step; GD shrinks the error by about 0.980 per step', r'Both reach it in 1 step', r'Newton needs about 100 steps; GD needs 1', r'Newton shrinks the error by 0.5 per step; GD by 0.980'], r'Newton’s quadratic model is exact, so one step lands on the minimum. GD’s best rate gives \((\kappa - 1)/(\kappa + 1) = 99/101 \approx 0.980\) per step.'),
  Q(['ch5', 'ch6'], M, r'Adam’s first moment with \(\beta_1 = 0.9\): gradients \(g_1 = 1\), \(g_2 = 3\). What is the bias-corrected \(\hat m_2\)?',
    ['about 2.05', '0.39', '2', '3'], r'\(m_1 = 0.1\), \(m_2 = 0.09 + 0.3 = 0.39\), \(\hat m_2 = 0.39/0.19 \approx 2.05\): a weighted average of 1 and 3 that leans toward the recent 3 (weights \(0.09/0.19\) and \(0.1/0.19\)).'),
  Q(['ch9', 'ch10'], M, r'The constrained problem "minimize \(\tfrac12(w - 3)^2\) subject to \(w^2 \le 1\)" has answer \(w = 1\). Which penalty weight \(\lambda\) in "minimize \(\tfrac12(w - 3)^2 + \tfrac\lambda2 w^2\)" gives the same answer?',
    ['2', '1', '3', '0.5'], r'The penalty solution is \(3/(1 + \lambda)\); setting it to 1 gives \(\lambda = 2\). That \(\lambda\) is the Lagrange multiplier of the constraint (up to the factor ½ convention).'),
  Q(['ch4', 'ch12'], M, 'Late in training with mini-batch SGD at a fixed learning rate, the loss stops improving and jitters. Which change most directly shrinks the jitter?',
    ['decay the learning rate', 'raise the learning rate', 'turn off gradient clipping', 'add a longer warmup'], r'The noise cloud around the minimum has a size proportional to \(\eta\) (and shrinking with batch size). Decaying \(\eta\) is exactly what schedules do at the end of training.'),
  Q(['ch2', 'ch8'], M, r'Gradient descent with \(\eta = 0.1\) on \(f(x, y) = x^2 - y^2\), starting at \((1, 10^{-6})\). By what factor is \(y\) multiplied each step?',
    ['1.2', '0.8', '1', '0.9'], r'\(\partial f/\partial y = -2y\), so \(y \leftarrow y + 0.2y = 1.2y\): it grows, slowly escaping the saddle along the negative-curvature direction, while \(x\) shrinks by 0.8.'),
]

C2 = [
  C('optimization-t2a', S, ['ch5'], 'Nesterov momentum',
    r'''<p>Nesterov momentum evaluates the gradient at the look-ahead point. With \(v_0 = 0\):</p>
\[v \leftarrow \beta v + \nabla f(x - \eta\beta v), \qquad x \leftarrow x - \eta v.\]
<p>Write <code>nesterov(grad, x0, lr, beta, steps)</code> returning the final point.</p>''',
'''
import numpy as np

def nesterov(grad, x0, lr, beta, steps):
    pass
''',
'''
import numpy as np

def nesterov(grad, x0, lr, beta, steps):
    x = np.array(x0, dtype=float); v = np.zeros_like(x)
    for _ in range(steps):
        v = beta * v + grad(x - lr * beta * v)
        x = x - lr * v
    return x
''',
    [('two steps by hand', 'import numpy as np\nr = nesterov(lambda x: 2 * x, [1.0], 0.1, 0.9, 2)\n# v1 = 2, x1 = 0.8; look-ahead 0.8 - 0.1*0.9*2 = 0.62, v2 = 1.8 + 1.24 = 3.04, x2 = 0.496\nassert np.allclose(r, [0.496]), f"got {r}"'),
     ('beta = 0 is GD', 'import numpy as np\nassert np.allclose(nesterov(lambda w: 2 * (w - 5), [1.0], 0.25, 0.0, 3), [4.5])'),
     ('converges on an ill-conditioned bowl', 'import numpy as np\nA = np.diag([1.0, 100.0])\nassert np.linalg.norm(nesterov(lambda x: A @ x, [1, 1], 0.01, 0.9, 300)) < 1e-4')]),
  C('optimization-t2b', M, ['ch6', 'ch12'], 'Adam with warmup, cosine decay and clipping',
    r'''<p>Put chapter 6 and 12 together. Write <code>train(grad, x0, steps, peak, warmup, clip)</code>. For \(t = 1, \dots,\) <code>steps</code>:</p>
<ol><li>\(g\) = <code>grad(x)</code>, clipped by norm to at most <code>clip</code>.</li>
<li>Learning rate: \(\eta_t = \text{peak}\cdot t/\text{warmup}\) if \(t \le \text{warmup}\), otherwise \(\text{peak}\cdot\tfrac12\big(1 + \cos(\pi\,\tfrac{t - \text{warmup}}{\text{steps} - \text{warmup}})\big)\).</li>
<li>An Adam update with \(\beta_1 = 0.9\), \(\beta_2 = 0.999\), \(\epsilon = 10^{-8}\), bias correction using this \(t\), and step size \(\eta_t\).</li></ol>
<p>Return the final <code>x</code>.</p>''',
'''
import numpy as np

def train(grad, x0, steps, peak, warmup, clip):
    x = np.array(x0, dtype=float)
    m = np.zeros_like(x); v = np.zeros_like(x)
    return x
''',
'''
import numpy as np

def train(grad, x0, steps, peak, warmup, clip):
    x = np.array(x0, dtype=float)
    m = np.zeros_like(x); v = np.zeros_like(x)
    for t in range(1, steps + 1):
        g = grad(x); n = np.linalg.norm(g)
        if n > clip:
            g = g * (clip / n)
        lr = peak * t / warmup if t <= warmup else peak * 0.5 * (1 + np.cos(np.pi * (t - warmup) / (steps - warmup)))
        m = 0.9 * m + 0.1 * g
        v = 0.999 * v + 0.001 * g * g
        x = x - lr * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
    return x
''',
    [('first step is peak/warmup', 'import numpy as np\nr = train(lambda x: np.array([5.0, -0.1]), [0, 0], 1, 0.01, 10, 1.0)\nassert np.allclose(r, [-0.001, 0.001]), f"step 1 has lr = 0.001 and Adam moves each coordinate by lr; got {r}"'),
     ('matches a reference run', 'import numpy as np\nA = np.array([[3., 1], [1, 2]]); G = lambda x: A @ x - np.array([4., 0])\nx = np.array([5., -5]); m = np.zeros(2); v = np.zeros(2)\nfor t in range(1, 201):\n    g = G(x); n = np.linalg.norm(g); g = g * (2 / n) if n > 2 else g\n    lr = 0.1 * t / 20 if t <= 20 else 0.1 * 0.5 * (1 + np.cos(np.pi * (t - 20) / 180))\n    m = .9*m + .1*g; v = .999*v + .001*g*g; x = x - lr * (m/(1-.9**t)) / (np.sqrt(v/(1-.999**t)) + 1e-8)\nassert np.allclose(train(G, [5, -5], 200, 0.1, 20, 2.0), x), "should match the reference loop"'),
     ('clipping is applied before Adam', 'import numpy as np\n# with a huge clip the result must differ from a tiny clip on this non-symmetric problem\nG = lambda x: np.array([100 * (x[0] - 1), 0.01 * (x[1] + 1)])\na = train(G, [0, 0], 50, 0.05, 5, 1e9); b = train(G, [0, 0], 50, 0.05, 5, 0.001)\nassert not np.allclose(a, b), "clipping by norm changes the gradient direction mix fed to Adam here"'),
     ('ends near the minimum', 'import numpy as np\nA = np.array([[3., 1], [1, 2]]); G = lambda x: A @ x - np.array([4., 0])\nassert np.allclose(train(G, [5, -5], 2000, 0.05, 100, 1.0), np.linalg.solve(A, [4., 0]), atol=1e-3)')]),
]

# ======================================================================== TEST 3
T3 = [
  Q(['ch1'], S, r'For \(L(w) = 2(w + 1)^2 + 3\), what is the minimum <em>value</em> of the loss?',
    ['3', '−1', '0', '5'], r'The squared term is at least 0, and equals 0 at \(w = -1\) (the minimizer). The minimum value is 3.'),
  Q(['ch2'], S, r'At a point where \(\nabla f = (3, 4)\), which direction leaves \(f\) unchanged to first order (along the contour)?',
    [r'\((4, -3)\)', r'\((3, 4)\)', r'\((-3, -4)\)', r'\((1, 1)\)'], r'A direction \(d\) with \(\nabla f\cdot d = 0\): \(3\cdot4 + 4\cdot(-3) = 0\). \((-3, -4)\) is steepest descent.'),
  Q(['ch3'], S, r'What is the largest stable learning rate (the boundary) for \(f = \tfrac12x^\top Ax\), \(A = \operatorname{diag}(2, 8)\)?',
    ['0.25', '1', '0.2', '0.125'], r'\(2/\lambda_{\max} = 2/8 = 0.25\).'),
  Q(['ch3'], S, r'Hessian eigenvalues 1 and 9. With the best fixed learning rate, what is the per-step shrink factor?',
    ['0.8', '0.2', '0.9', r'\(8/9\)'], r'\(\eta^* = 2/10 = 0.2\), and \((\kappa - 1)/(\kappa + 1) = 8/10 = 0.8\). (0.2 is \(\eta^*\).)'),
  Q(['ch4'], S, r'Single-example gradients have variance 9. What is the standard deviation of the average over a mini-batch of 36 independent examples?',
    ['0.5', '0.25', '3', r'\(1/12\)'], r'Variance \(9/36 = 0.25\), standard deviation \(0.5\).'),
  Q(['ch5'], S, r'With momentum \(\beta = 0.95\), a constant gradient builds a velocity of about how many gradients?',
    ['20', '19', '95', '1.05'], r'\(1/(1 - 0.95) = 20\).'),
  Q(['ch6'], S, r'In Adam and RMSProp, what is the small \(\epsilon\) in \(\surd{\hat v} + \epsilon\) for?',
    ['to avoid dividing by (nearly) zero when a parameter’s gradients are tiny', 'to add noise that helps escape saddle points', 'to correct the bias of the running averages', 'to act as weight decay'], r'If a parameter’s gradients have been 0, \(\hat v = 0\) and the division would blow up. \(\epsilon\) (like \(10^{-8}\)) keeps it finite.'),
  Q(['ch6'], S, r'With \(\beta_2 = 0.98\), the bias-correction factor \(1/(1 - \beta_2^t)\) at \(t = 1\) is…',
    ['50', '2', '0.02', '1.02'], r'\(1/(1 - 0.98) = 1/0.02 = 50\).'),
  Q(['ch7'], S, r'\(f\) is convex and differentiable, with \(f(2) = 3\) and \(f^{\prime}(2) = 1\). What is the best lower bound the tangent test gives for \(f(5)\)?',
    [r'\(f(5) \ge 6\)', r'\(f(5) \le 6\)', r'\(f(5) \ge 3\)', r'\(f(5) = 6\)'], r'Convex functions lie above their tangents: \(f(5) \ge f(2) + f^{\prime}(2)(5 - 2) = 3 + 3 = 6\).'),
  Q(['ch8'], S, r'\(f(x, y) = x^2 - 2xy + 3y^2\) has a critical point at the origin. What is it?',
    ['a local (and global) minimum', 'a saddle point', 'a local maximum', 'inconclusive'], r'\(H = \begin{pmatrix}2 & -2\\ -2 & 6\end{pmatrix}\), \(\det = 12 - 4 = 8 \gt 0\), trace \(8 \gt 0\): both eigenvalues positive (\(4 \pm 2\surd{2}\)).'),
  Q(['ch9'], S, r'With weight decay \(\eta = 0.1\), \(\lambda = 0.1\) and no loss gradient, what fraction of a weight remains after 100 steps?',
    ['about 0.366', '0', '0.9', 'about 0.99'], r'Each step multiplies by \(1 - 0.01 = 0.99\), and \(0.99^{100} \approx 0.366\). Decay is geometric: it never reaches exactly 0.'),
  Q(['ch10'], S, r'Maximize \(x + y\) subject to \(x^2 + y^2 = 2\). What is the maximum value?',
    ['2', r'\(\surd{2}\)', '4', r'\(2\surd{2}\)'], r'\((1, 1) = \lambda(2x, 2y)\) gives \(x = y\); then \(x = y = 1\), value 2. (The tangency at \((-1, -1)\) is the minimum, \(-2\).)'),
  Q(['ch10'], S, r'In the KKT conditions, what is the multiplier of an inequality constraint that is <em>not</em> active at the solution?',
    ['0', 'positive', 'negative', 'equal to the objective value'], r'Complementary slackness: multiplier × constraint value = 0. If the constraint isn’t tight, its multiplier must be 0: it isn’t costing anything.'),
  Q(['ch11'], S, r'A model has \(10^4\) parameters. How many entries are in its Hessian?',
    [r'\(10^8\)', r'\(10^4\)', r'\(2\times10^4\)', r'\(10^{12}\)'], r'\(n^2 = (10^4)^2 = 10^8\). (\(10^{12}\) is roughly the \(n^3\) cost of solving with it.)'),
  Q(['ch12'], S, r'Linear warmup over 500 steps to a peak of \(10^{-3}\). What is the learning rate at step 100?',
    [r'\(2\times10^{-4}\)', r'\(10^{-4}\)', r'\(5\times10^{-4}\)', r'\(10^{-3}\)'], r'\(10^{-3}\cdot100/500 = 2\times10^{-4}\).'),
  # multi
  Q(['ch4', 'ch5'], M, r'Training with batch size 32 and momentum \(\beta = 0.9\). Roughly how many examples’ worth of gradients does the velocity average over?',
    ['about 320', '32', 'about 29', '3200'], r'Momentum averages about the last \(1/(1 - \beta) = 10\) mini-batch gradients, each of 32 examples: about 320. That’s one reason momentum smooths SGD noise.'),
  Q(['ch3', 'ch8'], M, r'Near a minimum the Hessian has eigenvalues 0.5 and 40. What happens with gradient descent at \(\eta = 0.06\)?',
    ['it diverges along the λ = 40 eigenvector', 'it converges, zig-zagging along the λ = 40 eigenvector', 'it diverges along the λ = 0.5 eigenvector', 'it converges smoothly in both directions'], r'Factors: \(1 - 0.03 = 0.97\) and \(1 - 2.4 = -1.4\). \(|-1.4| \gt 1\), so the steep direction blows up. The limit is \(2/40 = 0.05\).'),
  Q(['ch7', 'ch9'], M, r'The lasso objective \(\tfrac12\|Xw - y\|^2 + \lambda\|w\|_1\) is not differentiable at points where some \(w_i = 0\). What can you still say?',
    ['it is convex, so a method like ISTA finds a global minimum despite the kinks', 'it is non-convex because of the kinks, so only local minima can be found', 'it has no minimum because the gradient is undefined at 0', 'it is convex only when λ = 0'], r'A sum of convex functions (a convex quadratic and the convex \(|w_i|\)) is convex. Kinks don’t break convexity; they just mean we use subgradients or proximal steps.'),
  Q(['ch2', 'ch10'], M, r'Projected gradient descent: minimize \((x - 2)^2\) over \(0 \le x \le 1\) from \(x_0 = 0\) with \(\eta = 0.25\). Where is it after 3 steps?',
    ['1', '2', '0.875', '0'], r'Step 1: \(0 - 0.25\cdot2(0 - 2) = 1\), already on the boundary. Afterwards each step tries to go to \(1.5\) and is clipped back to 1. The constrained minimizer is \(x = 1\).'),
  Q(['ch6', 'ch11'], M, r'On \(f(x) = 50x^2\) from \(x = 1\): where are Newton’s method and Adam (\(\eta = 0.001\)) after one step each?',
    ['Newton at 0, Adam at 0.999', 'both at 0', 'Newton at 0, Adam at 0.9', 'Newton at 0.5, Adam at 0.999'], r'Newton: \(1 - 100/100 = 0\), exact on a quadratic. Adam’s first step has size \(\eta\) regardless of the gradient (100 here): \(1 - 0.001 = 0.999\).'),
]

C3 = [
  C('optimization-t3a', S, ['ch10'], 'Minimum-norm solution via Lagrange multipliers',
    r'''<p>When \(Ax = b\) has many solutions (more unknowns than equations), the one with the smallest \(\|x\|^2\) solves "minimize \(\|x\|^2\) subject to \(Ax = b\)". The Lagrange condition \(2x = A^\top\mu\) plus the constraint give</p>
\[x^* = A^\top(AA^\top)^{-1}b .\]
<p>Write <code>min_norm(A, b)</code> using <code>np.linalg.solve</code> (assume the rows of \(A\) are independent), and <code>multiplier(A, b)</code> returning \(\mu = 2(AA^\top)^{-1}b\).</p>''',
'''
import numpy as np

def min_norm(A, b):
    pass

def multiplier(A, b):
    pass
''',
'''
import numpy as np

def min_norm(A, b):
    A = np.asarray(A, dtype=float); b = np.asarray(b, dtype=float)
    return A.T @ np.linalg.solve(A @ A.T, b)

def multiplier(A, b):
    A = np.asarray(A, dtype=float); b = np.asarray(b, dtype=float)
    return 2 * np.linalg.solve(A @ A.T, b)
''',
    [('closest point on a line', 'import numpy as np\nassert np.allclose(min_norm([[1, 2]], [5]), [1, 2]), "x + 2y = 5 is closest to the origin at (1, 2)"'),
     ('multiplier of the chapter example', 'import numpy as np\nassert np.allclose(multiplier([[1, 2]], [5]), [2]), "lambda = 2"'),
     ('matches the pseudo-inverse', 'import numpy as np\nr = np.random.default_rng(0); A = r.normal(size=(3, 7)); b = r.normal(size=3)\nx = min_norm(A, b)\nassert np.allclose(A @ x, b) and np.allclose(x, np.linalg.pinv(A) @ b)'),
     ('gradient condition holds', 'import numpy as np\nr = np.random.default_rng(1); A = r.normal(size=(2, 5)); b = r.normal(size=2)\nassert np.allclose(2 * min_norm(A, b), A.T @ multiplier(A, b)), "grad f = A^T mu at the optimum"')]),
  C('optimization-t3b', M, ['ch11', 'ch7', 'ch9'], "Newton's method for regularized logistic regression",
    r'''<p>The L2-regularized logistic loss \(L(w) = -\frac1n\sum[y_i\log p_i + (1-y_i)\log(1-p_i)] + \frac\lambda2\|w\|^2\) (with \(p = \sigma(Xw)\)) is strictly convex for \(\lambda \gt 0\), so Newton's method works beautifully. Its gradient is \(\frac1nX^\top(p - y) + \lambda w\) and its Hessian is</p>
\[H = \frac1n X^\top D X + \lambda I, \qquad D = \operatorname{diag}\big(p_i(1 - p_i)\big).\]
<p>Write <code>logreg_newton(X, y, lam, steps)</code>: start from \(w = 0\), take <code>steps</code> Newton steps (solve with <code>np.linalg.solve</code>), and return \(w\).</p>''',
'''
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def logreg_newton(X, y, lam, steps):
    pass
''',
'''
import numpy as np

def sigmoid(z):
    return 1 / (1 + np.exp(-z))

def logreg_newton(X, y, lam, steps):
    n, d = X.shape
    w = np.zeros(d)
    for _ in range(steps):
        p = sigmoid(X @ w)
        g = X.T @ (p - y) / n + lam * w
        H = X.T @ (X * (p * (1 - p))[:, None]) / n + lam * np.eye(d)
        w = w - np.linalg.solve(H, g)
    return w
''',
    [('one step from zero', 'import numpy as np\nX = np.array([[1., 0], [1, 1], [1, 2]]); y = np.array([0., 0, 1])\nw = logreg_newton(X, y, 0.1, 1)\nH = X.T @ X * 0.25 / 3 + 0.1 * np.eye(2); g = X.T @ (0.5 - y) / 3\nassert np.allclose(w, -np.linalg.solve(H, g)), f"got {w}"'),
     ('converges in a handful of steps', 'import numpy as np\nr = np.random.default_rng(2); X = np.c_[np.ones(100), r.normal(size=(100, 3))]\ny = (X @ np.array([0.3, 1.5, -2, 0.5]) + r.normal(size=100) > 0).astype(float)\nw = logreg_newton(X, y, 0.01, 8)\np = 1 / (1 + np.exp(-X @ w)); g = X.T @ (p - y) / 100 + 0.01 * w\nassert np.linalg.norm(g) < 1e-10, f"gradient norm after 8 Newton steps: {np.linalg.norm(g)}"'),
     ('agrees with gradient descent run to convergence', 'import numpy as np\nr = np.random.default_rng(3); X = r.normal(size=(50, 2)); y = (X[:, 0] - X[:, 1] > 0).astype(float)\nw = np.zeros(2)\nfor _ in range(2000): w = w - 1.0 * (X.T @ (1 / (1 + np.exp(-X @ w)) - y) / 50 + 0.5 * w)\nassert np.allclose(logreg_newton(X, y, 0.5, 10), w, atol=1e-8)')]),
]

TESTS = [
  dict(title='Final test 1', minutes=50, questions=T1, code=C1),
  dict(title='Final test 2', minutes=50, questions=T2, code=C2),
  dict(title='Final test 3', minutes=50, questions=T3, code=C3),
]
