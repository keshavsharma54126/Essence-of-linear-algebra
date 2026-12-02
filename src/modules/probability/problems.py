"""Chapter coding problems for Module 3 (probability). numpy only; any randomness is seeded so tests are deterministic."""
P = []
def prob(id, ch, title, prompt, starter, solution, tests):
    P.append(dict(id=id, ch=ch, title=title, prompt=prompt, starter=starter.strip('\n') + '\n', solution=solution.strip('\n') + '\n',
                  tests=[dict(name=n, code=c.strip('\n')) for n, c in tests]))

# ---------------- Chapter 1 ----------------
prob('probability-ch1a', 'ch1', 'The two-dice distribution, exactly and by simulation',
 r'''<p>Build the distribution of the sum of two fair dice in two ways.</p><ul>
<li><code>two_dice_pmf()</code>: return a numpy array <code>p</code> of length 13 where <code>p[s]</code> is \(P(\text{sum} = s)\). Count the 36 equally likely outcomes (entries 0 and 1 are 0).</li>
<li><code>prob_event(pmf, event)</code>: <code>event</code> is a function that takes a value <code>s</code> and returns <code>True</code>/<code>False</code>. Return the total probability of the values where it's true.</li>
<li><code>simulate(n, seed=0)</code>: roll two dice <code>n</code> times with <code>rng = np.random.default_rng(seed)</code> and return the length-13 array of <em>observed fractions</em>. With many rolls it should be close to the exact PMF.</li></ul>''',
'''
import numpy as np

def two_dice_pmf():
    pmf = np.zeros(13)
    # loop over both dice and add 1/36 for each outcome
    return pmf

def prob_event(pmf, event):
    pass

def simulate(n, seed=0):
    rng = np.random.default_rng(seed)
    pass
''', '''
import numpy as np

def two_dice_pmf():
    pmf = np.zeros(13)
    for a in range(1, 7):
        for b in range(1, 7):
            pmf[a + b] += 1 / 36
    return pmf

def prob_event(pmf, event):
    return float(sum(pmf[s] for s in range(len(pmf)) if event(s)))

def simulate(n, seed=0):
    rng = np.random.default_rng(seed)
    sums = rng.integers(1, 7, size=(n, 2)).sum(axis=1)
    return np.array([np.sum(sums == s) for s in range(13)]) / n
''',
[('P(sum = 7) = 1/6', 'p = two_dice_pmf()\nassert len(p) == 13, "length should be 13 (index = sum)"\nassert abs(p[7] - 1/6) < 1e-12, f"p[7] = {p[7]}, expected 1/6"'),
 ('a valid PMF', 'import numpy as np\np = two_dice_pmf()\nassert abs(p.sum() - 1) < 1e-12 and (p >= 0).all(), "probabilities must be >= 0 and add to 1"\nassert p[0] == 0 and p[1] == 0 and abs(p[2] - 1/36) < 1e-12, "sums 0 and 1 are impossible; p[2] = 1/36"'),
 ('P(sum >= 10) = 6/36', 'r = prob_event(two_dice_pmf(), lambda s: s >= 10)\nassert abs(r - 6/36) < 1e-12, f"got {r}"'),
 ('P(even sum) = 1/2', 'r = prob_event(two_dice_pmf(), lambda s: s % 2 == 0)\nassert abs(r - 0.5) < 1e-12, f"got {r}"'),
 ('simulation is close to the exact PMF', 'import numpy as np\nf = simulate(200000, seed=1)\nassert len(f) == 13, "return 13 fractions"\nerr = np.abs(f - two_dice_pmf()).max()\nassert err < 0.01, f"largest gap {err:.4f} is too big for 200000 rolls"'),
 ('same seed, same result', 'import numpy as np\nassert np.allclose(simulate(500, seed=3), simulate(500, seed=3)), "use np.random.default_rng(seed) so runs are reproducible"')])

# ---------------- Chapter 2 ----------------
prob('probability-ch2a', 'ch2', "Bayes' rule for a test, and for many hypotheses",
 r'''<ul><li><code>posterior(prior, sens, spec)</code>: return \(P(\text{sick} \mid +)\) for a test with the given sensitivity \(P(+\mid\text{sick})\) and specificity \(P(-\mid\text{healthy})\).</li>
<li><code>bayes_update(prior, likelihood)</code>: <code>prior</code> is a list of probabilities for several hypotheses and <code>likelihood[i]</code> = \(P(\text{evidence} \mid H_i)\). Return the posterior as a numpy array: multiply element by element, then divide by the total so it adds to 1. This is how a naive Bayes classifier or a Bayesian filter updates its belief.</li></ul>''',
'''
import numpy as np

def posterior(prior, sens, spec):
    pass

def bayes_update(prior, likelihood):
    pass
''', '''
import numpy as np

def posterior(prior, sens, spec):
    tp = prior * sens
    fp = (1 - prior) * (1 - spec)
    return tp / (tp + fp)

def bayes_update(prior, likelihood):
    post = np.asarray(prior, float) * np.asarray(likelihood, float)
    return post / post.sum()
''',
[('the 1% / 90% / 95% test', 'r = posterior(0.01, 0.90, 0.95)\nassert abs(r - 0.153846) < 1e-5, f"got {r}, expected about 0.1538"'),
 ('a 99% accurate test for a 2% disease', 'r = posterior(0.02, 0.99, 0.99)\nassert abs(r - 0.668919) < 1e-5, f"got {r}"'),
 ('two positive tests in a row', 'r = posterior(posterior(0.01, 0.9, 0.95), 0.9, 0.95)\nassert abs(r - 0.765957) < 1e-5, f"the first posterior becomes the next prior; got {r}"'),
 ('three coins, one double-headed', 'import numpy as np\nr = bayes_update([1/3, 1/3, 1/3], [0.5, 0.5, 1.0])\nassert np.allclose(r, [0.25, 0.25, 0.5]), f"got {r}"'),
 ('posterior adds to 1', 'import numpy as np\nr = bayes_update([0.7, 0.2, 0.1], [0.1, 0.4, 0.9])\nassert abs(np.sum(r) - 1) < 1e-12 and np.allclose(r, np.array([0.07, 0.08, 0.09]) / 0.24), f"got {r}"')])

# ---------------- Chapter 3 ----------------
prob('probability-ch3a', 'ch3', 'Binomial probabilities and one-hot labels',
 r'''<ul><li><code>binom_pmf(k, n, p)</code>: \(\binom nk p^k (1-p)^{n-k}\). (<code>math.comb(n, k)</code> gives \(\binom nk\).)</li>
<li><code>binom_tail(k, n, p)</code>: \(P(X \ge k)\) for \(X \sim \text{Binomial}(n, p)\).</li>
<li><code>one_hot(labels, K)</code>: turn a list of class indices into a numpy array of shape <code>(len(labels), K)</code> with a single 1 in each row. This is how categorical labels are fed to a classifier.</li></ul>''',
'''
import math
import numpy as np

def binom_pmf(k, n, p):
    pass

def binom_tail(k, n, p):
    pass

def one_hot(labels, K):
    pass
''', '''
import math
import numpy as np

def binom_pmf(k, n, p):
    return math.comb(n, k) * p**k * (1 - p)**(n - k)

def binom_tail(k, n, p):
    return sum(binom_pmf(j, n, p) for j in range(k, n + 1))

def one_hot(labels, K):
    out = np.zeros((len(labels), K))
    out[np.arange(len(labels)), labels] = 1
    return out
''',
[('2 heads in 4 flips', 'r = binom_pmf(2, 4, 0.5)\nassert abs(r - 0.375) < 1e-12, f"got {r}"'),
 ('the PMF adds to 1', 'r = sum(binom_pmf(k, 12, 0.3) for k in range(13))\nassert abs(r - 1) < 1e-12, f"got {r}"'),
 ('at least 4 of 5 right at 80%', 'r = binom_tail(4, 5, 0.8)\nassert abs(r - 0.73728) < 1e-12, f"got {r}"'),
 ('tail from 0 is 1', 'assert abs(binom_tail(0, 7, 0.4) - 1) < 1e-12'),
 ('one-hot', 'import numpy as np\nr = one_hot([0, 2, 1, 2], 3)\nassert np.asarray(r).shape == (4, 3), "shape should be (4, 3)"\nassert np.allclose(r, [[1,0,0],[0,0,1],[0,1,0],[0,0,1]]), f"got {r}"')])

# ---------------- Chapter 4 ----------------
prob('probability-ch4a', 'ch4', 'Mean, variance and a covariance matrix',
 r'''<ul><li><code>expectation(values, probs)</code> and <code>variance(values, probs)</code> for a discrete distribution.</li>
<li><code>covariance_matrix(X)</code>: <code>X</code> is a data matrix with one example per <b>row</b> and one feature per column. Return the sample covariance matrix: subtract each column's mean, then compute \(\frac{1}{n-1} X_c^\top X_c\). (Don't call <code>np.cov</code>; the tests compare against it.)</li></ul>''',
'''
import numpy as np

def expectation(values, probs):
    pass

def variance(values, probs):
    pass

def covariance_matrix(X):
    pass
''', '''
import numpy as np

def expectation(values, probs):
    return float(np.dot(values, probs))

def variance(values, probs):
    v = np.asarray(values, float)
    m = expectation(v, probs)
    return float(np.dot((v - m) ** 2, probs))

def covariance_matrix(X):
    X = np.asarray(X, float)
    Xc = X - X.mean(axis=0)
    return Xc.T @ Xc / (len(X) - 1)
''',
[('a fair die', 'v = [1,2,3,4,5,6]; p = [1/6]*6\nassert abs(expectation(v, p) - 3.5) < 1e-12, "E = 3.5"\nassert abs(variance(v, p) - 35/12) < 1e-12, f"Var should be 35/12, got {variance(v, p)}"'),
 ('an uneven distribution', 'r = variance([1, 2, 3], [0.2, 0.5, 0.3])\nassert abs(r - 0.49) < 1e-12, f"got {r}"'),
 ('matches np.cov', 'import numpy as np\nX = np.random.default_rng(0).normal(size=(50, 3)) @ np.array([[1, 0.5, 0], [0, 1, 0.3], [0, 0, 2]])\nC = covariance_matrix(X)\nassert np.asarray(C).shape == (3, 3), "should be 3x3 (features x features)"\nassert np.allclose(C, np.cov(X, rowvar=False)), "use (n - 1) and centre each column"'),
 ('small example', 'import numpy as np\nC = covariance_matrix([[1, 2], [3, 6], [5, 10]])\nassert np.allclose(C, [[4, 8], [8, 16]]), f"got {C}"')])

# ---------------- Chapter 5 ----------------
prob('probability-ch5a', 'ch5', 'The Gaussian density and areas under it',
 r'''<ul><li><code>normal_pdf(x, mu=0, sigma=1)</code>: \(\frac{1}{\sigma\sqrt{2\pi}}e^{-(x-\mu)^2/(2\sigma^2)}\). It should work when <code>x</code> is a number <em>or</em> a numpy array (use <code>np.exp</code>).</li>
<li><code>normal_cdf(x, mu=0, sigma=1)</code>: \(P(X \le x) = \frac12\big(1 + \operatorname{erf}\big(\frac{x-\mu}{\sigma\sqrt{2}}\big)\big)\), using <code>math.erf</code>.</li>
<li><code>prob_between(a, b, mu=0, sigma=1)</code>: \(P(a \le X \le b)\).</li></ul>''',
'''
import math
import numpy as np

def normal_pdf(x, mu=0.0, sigma=1.0):
    pass

def normal_cdf(x, mu=0.0, sigma=1.0):
    pass

def prob_between(a, b, mu=0.0, sigma=1.0):
    pass
''', '''
import math
import numpy as np

def normal_pdf(x, mu=0.0, sigma=1.0):
    x = np.asarray(x, float)
    return np.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * math.sqrt(2 * math.pi))

def normal_cdf(x, mu=0.0, sigma=1.0):
    return 0.5 * (1 + math.erf((x - mu) / (sigma * math.sqrt(2))))

def prob_between(a, b, mu=0.0, sigma=1.0):
    return normal_cdf(b, mu, sigma) - normal_cdf(a, mu, sigma)
''',
[('peak of N(0, 1)', 'r = float(normal_pdf(0))\nassert abs(r - 0.3989422804) < 1e-9, f"got {r}"'),
 ('works on arrays', 'import numpy as np\nr = normal_pdf(np.array([-1.0, 0.0, 1.0]), 0, 2)\nassert np.asarray(r).shape == (3,), "return one value per x"\nassert np.allclose(r, [0.1760326634, 0.1994711402, 0.1760326634]), f"got {r}"'),
 ('area under the pdf is 1', 'import numpy as np\nx = np.linspace(-10, 14, 20001)\narea = float(np.sum(normal_pdf(x, 2, 1.5)) * (x[1] - x[0]))\nassert abs(area - 1) < 1e-4, f"area = {area}"'),
 ('68% within one sigma', 'r = prob_between(160, 180, 170, 10)\nassert abs(r - 0.682689) < 1e-5, f"got {r}"'),
 ('upper tail', 'r = 1 - normal_cdf(130, 100, 15)\nassert abs(r - 0.0227501) < 1e-6, f"P(X > 130) should be about 0.0228, got {r}"')])

# ---------------- Chapter 6 ----------------
prob('probability-ch6a', 'ch6', 'Convolution: the distribution of a sum',
 r'''<ul><li><code>convolve_pmf(p, q)</code>: <code>p[i]</code> = \(P(X = i)\) and <code>q[j]</code> = \(P(Y = j)\) for independent \(X, Y\) on 0, 1, 2, …. Return the PMF of \(X + Y\), of length <code>len(p) + len(q) - 1</code>, using the rule \(P(X+Y=s) = \sum_i P(X=i)P(Y=s-i)\). Write the double loop yourself (the tests compare with <code>np.convolve</code>).</li>
<li><code>dice_sum_pmf(n)</code>: the PMF of the sum of <code>n</code> fair dice, as an array of length <code>6n + 1</code> indexed by the sum. Start from the PMF of "sum of zero dice" (<code>[1.0]</code>) and convolve with one die <code>n</code> times.</li></ul>''',
'''
import numpy as np

def convolve_pmf(p, q):
    pass

def dice_sum_pmf(n):
    die = np.array([0, 1, 1, 1, 1, 1, 1]) / 6
    pass
''', '''
import numpy as np

def convolve_pmf(p, q):
    out = np.zeros(len(p) + len(q) - 1)
    for i in range(len(p)):
        for j in range(len(q)):
            out[i + j] += p[i] * q[j]
    return out

def dice_sum_pmf(n):
    die = np.array([0, 1, 1, 1, 1, 1, 1]) / 6
    out = np.array([1.0])
    for _ in range(n):
        out = convolve_pmf(out, die)
    return out
''',
[('coin + three-sided die', 'import numpy as np\nr = convolve_pmf([0.5, 0.5], [1/3, 1/3, 1/3])\nassert np.allclose(r, [1/6, 1/3, 1/3, 1/6]), f"got {r}"'),
 ('matches np.convolve', 'import numpy as np\np = np.array([0.1, 0.6, 0.3]); q = np.array([0.25, 0.25, 0.4, 0.1])\nassert np.allclose(convolve_pmf(p, q), np.convolve(p, q))'),
 ('two dice', 'r = dice_sum_pmf(2)\nassert len(r) == 13 and abs(r[7] - 1/6) < 1e-12, f"P(sum of 2 dice = 7) should be 1/6"'),
 ('three dice', 'r = dice_sum_pmf(3)\nassert len(r) == 19 and abs(r[10] - 27/216) < 1e-12, f"P(sum of 3 dice = 10) should be 27/216, got {r[10]}"'),
 ('means and variances add', 'import numpy as np\nr = dice_sum_pmf(10); s = np.arange(len(r))\nm = (s * r).sum(); v = ((s - m) ** 2 * r).sum()\nassert abs(m - 35) < 1e-9 and abs(v - 10 * 35 / 12) < 1e-9, f"mean {m}, variance {v}"')])

# ---------------- Chapter 7 ----------------
prob('probability-ch7a', 'ch7', 'Sampling a multivariate Gaussian',
 r'''<ul><li><code>sample_mvn(mu, Sigma, n, seed=0)</code>: return an <code>(n, d)</code> array of samples from \(\mathcal N(\boldsymbol\mu, \Sigma)\). Use <code>rng = np.random.default_rng(seed)</code>, draw standard normals \(\mathbf z\) with <code>rng.standard_normal((n, d))</code>, and set \(\mathbf x = \boldsymbol\mu + L\mathbf z\) where \(\Sigma = LL^\top\) (<code>np.linalg.cholesky</code>). With rows as samples that's <code>mu + Z @ L.T</code>.</li>
<li><code>mvn_pdf(x, mu, Sigma)</code>: the density \(\frac{1}{\sqrt{(2\pi)^d \det\Sigma}}\exp\!\big(-\tfrac12(\mathbf x-\boldsymbol\mu)^\top\Sigma^{-1}(\mathbf x-\boldsymbol\mu)\big)\) at one point.</li></ul>''',
'''
import numpy as np

def sample_mvn(mu, Sigma, n, seed=0):
    rng = np.random.default_rng(seed)
    pass

def mvn_pdf(x, mu, Sigma):
    pass
''', '''
import numpy as np

def sample_mvn(mu, Sigma, n, seed=0):
    rng = np.random.default_rng(seed)
    mu = np.asarray(mu, float)
    L = np.linalg.cholesky(np.asarray(Sigma, float))
    Z = rng.standard_normal((n, len(mu)))
    return mu + Z @ L.T

def mvn_pdf(x, mu, Sigma):
    x = np.asarray(x, float); mu = np.asarray(mu, float); S = np.asarray(Sigma, float)
    d = x - mu
    q = d @ np.linalg.solve(S, d)
    return float(np.exp(-0.5 * q) / np.sqrt((2 * np.pi) ** len(mu) * np.linalg.det(S)))
''',
[('shape', 'import numpy as np\nX = sample_mvn([0, 0], [[1, 0], [0, 1]], 10)\nassert np.asarray(X).shape == (10, 2), "one sample per row"'),
 ('mean and covariance come out right', 'import numpy as np\nS = np.array([[3.0, 1.0], [1.0, 3.0]])\nX = sample_mvn([1, -2], S, 200000, seed=4)\nassert np.allclose(X.mean(axis=0), [1, -2], atol=0.03), f"sample mean {X.mean(axis=0)}"\nassert np.allclose(np.cov(X, rowvar=False), S, atol=0.06), f"sample covariance {np.cov(X, rowvar=False)}"'),
 ('reproducible', 'import numpy as np\nassert np.allclose(sample_mvn([0, 0], [[2, 1], [1, 2]], 5, seed=9), sample_mvn([0, 0], [[2, 1], [1, 2]], 5, seed=9))'),
 ('density at the mean', 'import numpy as np\nr = mvn_pdf([1, 1], [1, 1], [[3, 1], [1, 3]])\nassert abs(r - 1 / (2 * np.pi * np.sqrt(8))) < 1e-12, f"got {r}"'),
 ('diagonal Sigma = product of 1D densities', 'import numpy as np\nr = mvn_pdf([2, 1], [0, 0], [[4, 0], [0, 1]])\ng = lambda x, s: np.exp(-x*x/(2*s*s)) / (s*np.sqrt(2*np.pi))\nassert abs(r - g(2, 2) * g(1, 1)) < 1e-12, f"got {r}"')])

# ---------------- Chapter 8 ----------------
prob('probability-ch8a', 'ch8', 'Negative log-likelihood and maximum likelihood',
 r'''<ul><li><code>bernoulli_nll(theta, flips)</code>: <code>flips</code> is an array of 0s and 1s (1 = heads). Return the negative log-likelihood \(-\sum_i \big[x_i\log\theta + (1-x_i)\log(1-\theta)\big]\).</li>
<li><code>mle_by_search(flips)</code>: try every \(\theta\) in <code>np.linspace(0.001, 0.999, 999)</code> and return the one with the smallest NLL. (It should land on the fraction of heads.)</li>
<li><code>gaussian_mle(x)</code>: return the pair <code>(mu, var)</code> of maximum-likelihood estimates for a Gaussian. Careful: the MLE variance divides by \(n\), not \(n-1\).</li></ul>''',
'''
import numpy as np

def bernoulli_nll(theta, flips):
    pass

def mle_by_search(flips):
    grid = np.linspace(0.001, 0.999, 999)
    pass

def gaussian_mle(x):
    pass
''', '''
import numpy as np

def bernoulli_nll(theta, flips):
    x = np.asarray(flips, float)
    return float(-np.sum(x * np.log(theta) + (1 - x) * np.log(1 - theta)))

def mle_by_search(flips):
    grid = np.linspace(0.001, 0.999, 999)
    nll = [bernoulli_nll(t, flips) for t in grid]
    return float(grid[int(np.argmin(nll))])

def gaussian_mle(x):
    x = np.asarray(x, float)
    mu = x.mean()
    return float(mu), float(((x - mu) ** 2).mean())
''',
[('NLL of a fair coin', 'import math\nr = bernoulli_nll(0.5, [1, 0, 1])\nassert abs(r - 3 * math.log(2)) < 1e-12, f"got {r}"'),
 ('NLL at theta = 0.7 for 7 of 10', 'import math\nr = bernoulli_nll(0.7, [1]*7 + [0]*3)\nassert abs(r - (-7*math.log(0.7) - 3*math.log(0.3))) < 1e-12'),
 ('search finds h / n', 'r = mle_by_search([1]*7 + [0]*3)\nassert abs(r - 0.7) < 1e-9, f"got {r}"'),
 ('search on seeded data', 'import numpy as np\nx = (np.random.default_rng(2).random(400) < 0.23).astype(int)\nr = mle_by_search(x)\nassert abs(r - x.mean()) < 0.0011, f"search gave {r}, fraction of heads is {x.mean()}"'),
 ('Gaussian MLE', 'm, v = gaussian_mle([2, 4, 9])\nassert abs(m - 5) < 1e-12 and abs(v - 26/3) < 1e-12, f"got {(m, v)}; the MLE variance divides by n"')])

# ---------------- Chapter 9 ----------------
prob('probability-ch9a', 'ch9', 'MAP estimates: a coin with a prior, and ridge regression',
 r'''<ul><li><code>beta_map(h, t, a, b)</code>: the MAP estimate of a coin's \(\theta\) after <code>h</code> heads and <code>t</code> tails with a Beta(a, b) prior: \(\frac{h+a-1}{h+t+a+b-2}\).</li>
<li><code>ridge(X, y, lam)</code>: linear regression with a Gaussian prior on the weights, which is the same as minimising \(\|X\mathbf w-\mathbf y\|^2 + \lambda\|\mathbf w\|^2\). The minimiser solves \((X^\top X + \lambda I)\mathbf w = X^\top\mathbf y\); use <code>np.linalg.solve</code>.</li></ul>''',
'''
import numpy as np

def beta_map(h, t, a, b):
    pass

def ridge(X, y, lam):
    pass
''', '''
import numpy as np

def beta_map(h, t, a, b):
    return (h + a - 1) / (h + t + a + b - 2)

def ridge(X, y, lam):
    X = np.asarray(X, float); y = np.asarray(y, float)
    return np.linalg.solve(X.T @ X + lam * np.eye(X.shape[1]), X.T @ y)
''',
[('3 heads of 3 with a Beta(2, 2) prior', 'r = beta_map(3, 0, 2, 2)\nassert abs(r - 0.8) < 1e-12, f"got {r} (the MLE would be 1.0)"'),
 ('flat prior gives the MLE', 'r = beta_map(7, 3, 1, 1)\nassert abs(r - 0.7) < 1e-12, f"got {r}"'),
 ('1D ridge by hand', 'import numpy as np\nw = ridge([[1], [2]], [1, 2], 1.0)\nassert np.allclose(w, [5/6]), f"(1 + 4 + 1) w = 1 + 4, so w = 5/6; got {w}"'),
 ('lam = 0 is least squares', 'import numpy as np\nrng = np.random.default_rng(0); X = rng.normal(size=(30, 3)); y = X @ [1., -2., 0.5] + 0.1 * rng.normal(size=30)\nassert np.allclose(ridge(X, y, 0.0), np.linalg.lstsq(X, y, rcond=None)[0])'),
 ('a stronger prior shrinks the weights', 'import numpy as np\nrng = np.random.default_rng(1); X = rng.normal(size=(30, 3)); y = X @ [1., -2., 0.5]\nn = [np.linalg.norm(ridge(X, y, l)) for l in (0.0, 1.0, 10.0, 100.0)]\nassert n[0] > n[1] > n[2] > n[3], f"norms should shrink: {n}"')])

# ---------------- Chapter 10 ----------------
prob('probability-ch10a', 'ch10', 'Entropy and the information gain of a split',
 r'''<ul><li><code>entropy(p, base=2)</code>: \(-\sum_i p_i \log p_i\), skipping entries with \(p_i = 0\) (they contribute 0, and <code>0 * log(0)</code> would give <code>nan</code>).</li>
<li><code>information_gain(parent, left, right)</code>: each argument is a list of integer class labels. Decision trees choose splits by how much they reduce label entropy: \(H(\text{parent}) - \frac{n_L}{n}H(\text{left}) - \frac{n_R}{n}H(\text{right})\), in bits. Get each label distribution with <code>np.bincount(labels) / len(labels)</code>.</li></ul>''',
'''
import numpy as np

def entropy(p, base=2):
    pass

def information_gain(parent, left, right):
    pass
''', '''
import numpy as np

def entropy(p, base=2):
    p = np.asarray(p, float)
    nz = p[p > 0]
    return float(-np.sum(nz * np.log(nz)) / np.log(base))

def information_gain(parent, left, right):
    H = lambda labels: entropy(np.bincount(labels) / len(labels))
    n = len(parent)
    return H(parent) - len(left) / n * H(left) - len(right) / n * H(right)
''',
[('fair coin = 1 bit', 'assert abs(entropy([0.5, 0.5]) - 1) < 1e-12'),
 ('zeros are fine', 'import math\nr = entropy([1.0, 0.0])\nassert not math.isnan(r) and abs(r) < 1e-12, f"a certain outcome has entropy 0, got {r}"'),
 ('1.75 bits', 'r = entropy([0.5, 0.25, 0.125, 0.125])\nassert abs(r - 1.75) < 1e-12, f"got {r}"'),
 ('nats', 'import math\nr = entropy([0.25] * 4, base=math.e)\nassert abs(r - math.log(4)) < 1e-12, f"got {r}"'),
 ('a good split', 'r = information_gain([0]*10 + [1]*10, [0]*9 + [1], [1]*9 + [0])\nassert abs(r - 0.5310044064) < 1e-9, f"got {r}"'),
 ('a perfect split gains 1 bit', 'r = information_gain([0, 0, 1, 1], [0, 0], [1, 1])\nassert abs(r - 1) < 1e-12, f"got {r}"')])

# ---------------- Chapter 11 ----------------
prob('probability-ch11a', 'ch11', 'Cross-entropy and KL divergence',
 r'''<p>Work in nats (natural log). Both functions take two probability vectors of the same length.</p><ul>
<li><code>cross_entropy(p, q)</code>: \(H(p, q) = -\sum_i p_i \log q_i\), skipping terms where \(p_i = 0\).</li>
<li><code>kl(p, q)</code>: \(D_{\mathrm{KL}}(p\,\|\,q) = \sum_i p_i \log\frac{p_i}{q_i}\), skipping \(p_i = 0\). If some \(q_i = 0\) where \(p_i > 0\), return <code>float('inf')</code>.</li></ul>''',
'''
import numpy as np

def cross_entropy(p, q):
    pass

def kl(p, q):
    pass
''', '''
import numpy as np

def cross_entropy(p, q):
    p = np.asarray(p, float); q = np.asarray(q, float)
    m = p > 0
    if np.any(q[m] == 0):
        return float('inf')
    return float(-np.sum(p[m] * np.log(q[m])))

def kl(p, q):
    p = np.asarray(p, float); q = np.asarray(q, float)
    m = p > 0
    if np.any(q[m] == 0):
        return float('inf')
    return float(np.sum(p[m] * np.log(p[m] / q[m])))
''',
[('KL(p || p) = 0', 'assert abs(kl([0.2, 0.3, 0.5], [0.2, 0.3, 0.5])) < 1e-12'),
 ('a known value', 'r = kl([0.5, 0.5], [0.9, 0.1])\nassert abs(r - 0.5108256238) < 1e-9, f"got {r}"'),
 ('not symmetric', 'a = kl([0.5, 0.5], [0.9, 0.1]); b = kl([0.9, 0.1], [0.5, 0.5])\nassert abs(b - 0.3680642071) < 1e-9 and abs(a - b) > 0.1, f"KL(q||p) = {b}"'),
 ('H(p, q) = H(p) + KL', 'import numpy as np\np = np.array([0.6, 0.3, 0.1]); q = np.array([0.3, 0.3, 0.4])\nH = -np.sum(p * np.log(p))\nassert abs(cross_entropy(p, q) - (H + kl(p, q))) < 1e-12'),
 ('one-hot p, no nan', 'import math\nr = cross_entropy([1, 0], [0.5, 0.5])\nassert abs(r - math.log(2)) < 1e-12, f"got {r}"'),
 ('q misses an outcome', 'r = kl([0.5, 0.5], [1.0, 0.0])\nassert r == float("inf"), f"got {r}"')])

# ---------------- Chapter 12 ----------------
prob('probability-ch12a', 'ch12', 'Softmax, cross-entropy loss and its gradient',
 r'''<ul><li><code>softmax(z, T=1.0)</code>: \(\frac{e^{z_i/T}}{\sum_j e^{z_j/T}}\) along the <b>last</b> axis, so it works on one vector or a batch (one row per example). Subtract the maximum first so huge logits don't overflow.</li>
<li><code>cross_entropy_loss(logits, labels)</code>: <code>logits</code> has shape <code>(N, K)</code> and <code>labels</code> holds the correct class of each row. Return the mean of \(-\log \text{softmax}(\mathbf z)_{y}\) over the batch. Use \(\log\text{softmax}(\mathbf z)_y = z_y - m - \log\sum_j e^{z_j - m}\) with \(m = \max_j z_j\) so it stays finite.</li>
<li><code>ce_grad(logits, labels)</code>: the gradient of that mean loss with respect to the logits, which is \((\text{softmax}(\mathbf z) - \text{onehot}(y))/N\).</li></ul>''',
'''
import numpy as np

def softmax(z, T=1.0):
    pass

def cross_entropy_loss(logits, labels):
    pass

def ce_grad(logits, labels):
    pass
''', '''
import numpy as np

def softmax(z, T=1.0):
    z = np.asarray(z, float) / T
    z = z - z.max(axis=-1, keepdims=True)
    e = np.exp(z)
    return e / e.sum(axis=-1, keepdims=True)

def cross_entropy_loss(logits, labels):
    Z = np.asarray(logits, float)
    m = Z.max(axis=1, keepdims=True)
    logp = Z - m - np.log(np.exp(Z - m).sum(axis=1, keepdims=True))
    return float(-logp[np.arange(len(Z)), labels].mean())

def ce_grad(logits, labels):
    Z = np.asarray(logits, float)
    G = softmax(Z)
    G[np.arange(len(Z)), labels] -= 1
    return G / len(Z)
''',
[('uniform logits', 'import numpy as np\nassert np.allclose(softmax([0, 0, 0, 0]), [0.25] * 4)'),
 ('no overflow', 'import numpy as np\nr = softmax([1000.0, 0.0])\nassert np.all(np.isfinite(r)) and np.allclose(r, [1, 0]), f"got {r}"'),
 ('temperature', 'r = softmax([2.0, 1.0, 0.0], T=0.5)\nassert abs(r[0] - 0.8668133322) < 1e-9, f"got {r}"'),
 ('batches: rows add to 1', 'import numpy as np\nr = softmax(np.array([[1., 2., 3.], [0., 0., 5.]]))\nassert np.asarray(r).shape == (2, 3) and np.allclose(np.sum(r, axis=1), 1), "apply softmax to each row"'),
 ('loss value', 'r = cross_entropy_loss([[2.0, 1.0, 0.0]], [0])\nassert abs(r - 0.4076059644) < 1e-9, f"got {r}"'),
 ('loss stays finite', 'r = cross_entropy_loss([[1000.0, 0.0], [0.0, 0.0]], [1, 0])\nimport math\nassert abs(r - (1000 + math.log(2)) / 2) < 1e-6, f"got {r}"'),
 ('gradient matches finite differences', 'import numpy as np\nZ = np.random.default_rng(3).normal(size=(4, 5)); y = [0, 3, 2, 4]\nG = ce_grad(Z, y); h = 1e-6; N = np.zeros_like(Z)\nfor i in range(4):\n    for j in range(5):\n        E = np.zeros_like(Z); E[i, j] = h\n        N[i, j] = (cross_entropy_loss(Z + E, y) - cross_entropy_loss(Z - E, y)) / (2 * h)\nassert np.allclose(G, N, atol=1e-6), "gradient should be (softmax - onehot) / N"')])
