"""Final tests for Module 3 (probability). Correct option first; the page shuffles. Every numeric answer is
recomputed in checks.py."""
def Q(chs, kind, stem, opts, exp):
    return dict(ch=chs[0], chs=chs, kind=kind, stem=stem, opts=opts, exp=exp)

def C(id, kind, chs, title, prompt, starter, solution, tests):
    return dict(id=id, kind=kind, chs=chs, title=title, prompt=prompt, starter=starter.strip('\n') + '\n', solution=solution.strip('\n') + '\n',
                tests=[dict(name=n, code=c.strip('\n')) for n, c in tests])

# ============================== TEST 1 ==============================
T1 = [
  Q(['ch1'], 'single', r'You draw one card from a standard 52-card deck. What is \(P(\text{heart or king})\)?',
    [r'\(16/52 = 4/13\)', r'\(17/52\)', r'\(1/52\)', r'\(1/4\)'],
    r'13 hearts + 4 kings, minus the king of hearts counted twice: \((13 + 4 - 1)/52 = 16/52 = 4/13 \approx 0.308\).'),
  Q(['ch1'], 'single', r'You flip a fair coin 3 times. What is the probability of at least one head?',
    ['7/8', '1/2', '3/8', '3/4'],
    r'Complement: the only way to get no heads is TTT, with probability \(1/8\). So \(1 - 1/8 = 7/8\).'),
  Q(['ch2'], 'single', r'It rains on 30% of days. On rainy days it's cloudy in the morning 90% of the time; on dry days, 40% of the time. This morning is cloudy. What is the probability of rain?',
    [r'About 0.49', r'0.9', r'0.3', r'About 0.55'],
    r'\(P(\text{cloudy}) = 0.9 \times 0.3 + 0.4 \times 0.7 = 0.27 + 0.28 = 0.55\). Then \(P(\text{rain} \mid \text{cloudy}) = 0.27/0.55 \approx 0.491\). (0.55 is \(P(\text{cloudy})\) itself.)'),
  Q(['ch2'], 'single', r'In Bayes\' rule for a hypothesis \(H\) and evidence \(E\), which term is the <b>likelihood</b>?',
    [r'\(P(E \mid H)\)', r'\(P(H \mid E)\)', r'\(P(H)\)', r'\(P(E)\)'],
    r'The likelihood is how probable the evidence is if the hypothesis is true, \(P(E \mid H)\). \(P(H)\) is the prior, \(P(H \mid E)\) the posterior, and \(P(E)\) the normaliser.'),
  Q(['ch3'], 'single', r'\(X \sim \text{Binomial}(6, 0.5)\). What is \(P(X = 3)\)?',
    ['0.3125', '0.5', '0.125', '0.0156'],
    r'\(\binom63 / 2^6 = 20/64 = 0.3125\). (0.0156 = 1/64 is a single sequence.)'),
  Q(['ch3'], 'single', r'What is the variance of a Binomial(100, 0.1) count?',
    ['9', '10', '0.09', '3'],
    r'\(np(1-p) = 100 \times 0.1 \times 0.9 = 9\). (10 is the mean; 3 is the standard deviation.)'),
  Q(['ch4'], 'single', r'\(X\) is uniform on {1, 2, 3, 4}. What is \(\mathbb E[X^2]\)?',
    ['7.5', '6.25', '2.5', '10'],
    r'\((1 + 4 + 9 + 16)/4 = 30/4 = 7.5\). Note \((\mathbb E[X])^2 = 2.5^2 = 6.25\) is smaller; the gap, 1.25, is the variance.'),
  Q(['ch4'], 'single', r'\(\operatorname{Cov}(X, Y) = 1.5\). What is \(\operatorname{Cov}(2X, 3Y)\)?',
    ['9', '1.5', '7.5', '3'],
    r'Covariance scales with each factor: \(2 \times 3 \times 1.5 = 9\).'),
  Q(['ch5'], 'single', r'\(Z \sim \mathcal N(0, 1)\). What is \(P(Z > 0)\)?',
    ['0.5', '0.399', '0', '0.683'],
    r'The standard normal is symmetric about 0, so half its area is on each side. (0.399 is the density at 0, not a probability.)'),
  Q(['ch5'], 'single', r'\(X \sim \mathcal N(50, 5^2)\). About what is \(P(40 \le X \le 60)\)?',
    ['0.954', '0.683', '0.997', '0.5'],
    r'40 and 60 are \(\mu \pm 2\sigma\), which holds about 95.4% of a Gaussian.'),
  Q(['ch6'], 'single', r'\(U_1, U_2\) are independent and uniform on [0, 1]. What does the density of \(U_1 + U_2\) look like?',
    ['A triangle on [0, 2] peaking at 1', 'Flat on [0, 2]', 'Flat on [0, 1]', 'A Gaussian bell centred at 1'],
    r'Convolving two flat boxes gives a triangle: sums near 1 can be made many ways, sums near 0 or 2 only one way. It\'s the continuous version of the two-dice triangle. More uniforms would make it look more and more Gaussian.'),
  Q(['ch7'], 'single', r'A 2D Gaussian has \(\boldsymbol\mu = \mathbf 0\) and \(\Sigma = \begin{bmatrix}9 & 0\\ 0 & 4\end{bmatrix}\). Describe its 1-standard-deviation contour.',
    ['An ellipse with semi-axes 3 along x and 2 along y', 'An ellipse with semi-axes 9 along x and 4 along y', 'A circle of radius \\(\\sqrt{13}\\)', 'An ellipse tilted at 45°'],
    r'A diagonal \(\Sigma\) has eigenvectors along the axes, with eigenvalues 9 and 4. The semi-axes are \(\sqrt9 = 3\) and \(\sqrt4 = 2\): standard deviations, not variances.'),
  Q(['ch8'], 'single', r'A click-through model sees the outcomes 1, 1, 0, 1, 0, 1, 1, 1 (1 = click). What is the maximum-likelihood click probability?',
    ['0.75', '0.5', '0.6', '6'],
    r'The MLE of a Bernoulli parameter is the fraction of 1s: \(6/8 = 0.75\).'),
  Q(['ch10'], 'single', r'What is the entropy of one roll of a fair six-sided die?',
    [r'\(\log_2 6 \approx 2.585\) bits', '6 bits', '3 bits', r'\(1/6\) bit'],
    r'A uniform distribution over \(K\) outcomes has entropy \(\log_2 K\). For \(K = 6\) that\'s about 2.585 bits: between 2 questions (enough for 4 options) and 3 (enough for 8).'),
  Q(['ch12'], 'single', r'A binary classifier outputs \(q = P(y = 1) = 0.8\) and the true label is \(y = 1\). What is the binary cross-entropy loss, in nats?',
    [r'\(-\ln 0.8 \approx 0.223\)', r'\(-\ln 0.2 \approx 1.609\)', '0.2', '0.04'],
    r'\(-[y\ln q + (1-y)\ln(1-q)] = -\ln 0.8 \approx 0.223\). (1.609 would be the loss if the label were 0; 0.04 is the squared error.)'),
  # multi
  Q(['ch2', 'ch4'], 'multi', r'5% of transactions are fraud. A detector flags 80% of frauds and 2% of legitimate transactions. Out of 1000 transactions, how many do you expect to be flagged, and what fraction of the flagged ones are fraud?',
    ['59 flagged; about 68% fraud', '40 flagged; 100% fraud', '59 flagged; 80% fraud', '50 flagged; about 95% fraud'],
    r'Expected counts (linearity of expectation): \(1000 \times 0.05 \times 0.8 = 40\) frauds flagged and \(1000 \times 0.95 \times 0.02 = 19\) legitimate ones flagged, so 59 in total. Bayes: \(40/59 \approx 0.678\).'),
  Q(['ch3', 'ch6'], 'multi', r'You flip a fair coin 400 times. Using the central limit theorem, about how likely are more than 220 heads?',
    ['About 2.3%', 'About 16%', 'About 0.1%', 'About 5%'],
    r'The count is Binomial(400, 0.5): mean 200, variance \(400 \times 0.25 = 100\), standard deviation 10. By the CLT it\'s roughly \(\mathcal N(200, 10^2)\), and 220 is 2 standard deviations up: \(P(Z > 2) \approx 0.023\).'),
  Q(['ch4', 'ch7'], 'multi', r'\(\operatorname{Var}(X) = 4\), \(\operatorname{Var}(Y) = 1\) and their correlation is 0.5. What is the covariance matrix of \((X, Y)\)?',
    [r'\(\begin{bmatrix}4 & 1\\ 1 & 1\end{bmatrix}\)', r'\(\begin{bmatrix}4 & 0.5\\ 0.5 & 1\end{bmatrix}\)', r'\(\begin{bmatrix}2 & 0.5\\ 0.5 & 1\end{bmatrix}\)', r'\(\begin{bmatrix}4 & 2\\ 2 & 1\end{bmatrix}\)'],
    r'\(\operatorname{Cov}(X, Y) = \rho\,\sigma_X\sigma_Y = 0.5 \times 2 \times 1 = 1\). The diagonal holds the variances 4 and 1.'),
  Q(['ch8', 'ch12'], 'multi', r'You predict the constant \(c\) for the targets 1, 2 and 6 and choose \(c\) to minimise mean squared error. What is \(c\), and why?',
    ['3: MSE is the Gaussian NLL, whose maximum-likelihood mean is the sample mean', '2: the median minimises squared error', '6: the largest value dominates squared error', '3.5: the midpoint of the range'],
    r'Minimising \(\sum_i (y_i - c)^2\) gives \(c = \bar y = 9/3 = 3\), which is also the MLE of \(\mu\) for a Gaussian. The median, 2, minimises absolute error (the Laplace NLL) instead.'),
  Q(['ch10', 'ch11'], 'multi', r'The true distribution is uniform over 4 symbols, but you use a code built for \(q = (1/2, 1/4, 1/8, 1/8)\). What are the cross-entropy \(H(p, q)\) and \(D_{\mathrm{KL}}(p\,\|\,q)\), in bits?',
    ['2.25 bits and 0.25 bits', '2 bits and 0 bits', '1.75 bits and 0.25 bits', '2.25 bits and 0.5 bits'],
    r'Code lengths are 1, 2, 3, 3 bits, each used a quarter of the time: \(H(p,q) = (1 + 2 + 3 + 3)/4 = 2.25\). The best possible is \(H(p) = \log_2 4 = 2\), so the KL is \(0.25\) bits wasted per symbol.'),
]
T1_CODE = [
  C('probability-t1a', 'single', ['ch5'], 'Flagging outliers with z-scores',
    r'<p>Write <code>zscore_outliers(x, k=3.0)</code>: standardise the data with its own mean and standard deviation (<code>np.std</code>, which divides by \(n\)) and return a numpy array of the <b>indices</b> where \(|z| > k\), in increasing order.</p>',
    '''
import numpy as np

def zscore_outliers(x, k=3.0):
    pass
''', '''
import numpy as np

def zscore_outliers(x, k=3.0):
    x = np.asarray(x, float)
    z = (x - x.mean()) / x.std()
    return np.nonzero(np.abs(z) > k)[0]
''',
    [('one clear outlier', 'import numpy as np\nx = [10, 11, 9, 10, 12, 10, 9, 11, 10, 60]\nr = zscore_outliers(x, k=2.5)\nassert list(np.asarray(r)) == [9], f"got {r}"'),
     ('no outliers', 'import numpy as np\nr = zscore_outliers([1, 2, 3, 4, 5], k=2)\nassert len(np.asarray(r)) == 0, f"got {r}"'),
     ('seeded Gaussian data', 'import numpy as np\nx = np.random.default_rng(0).normal(size=1000); x[[17, 500]] = [8.0, -9.0]\nr = list(np.asarray(zscore_outliers(x, k=5)))\nassert r == [17, 500], f"got {r}"')]),
  C('probability-t1b', 'multi', ['ch2', 'ch3'], 'A naive Bayes classifier',
    r'''<p>Each example is a binary feature vector \(\mathbf x\) (say, which words appear in an email). Naive Bayes assumes the features are independent Bernoullis given the class: \(P(\mathbf x \mid k) = \prod_j \theta_{kj}^{x_j}(1-\theta_{kj})^{1-x_j}\).</p>
<p>Write <code>naive_bayes_posterior(x, prior, theta)</code> where <code>prior</code> has shape <code>(K,)</code> and <code>theta[k, j]</code> = \(P(x_j = 1 \mid k)\). Return the posterior \(P(k \mid \mathbf x)\) as a length-K numpy array. Work in <b>log space</b> (sum the log-likelihoods, add the log-prior, subtract the maximum, then exponentiate and normalise), so it still works with thousands of features.</p>''',
    '''
import numpy as np

def naive_bayes_posterior(x, prior, theta):
    pass
''', '''
import numpy as np

def naive_bayes_posterior(x, prior, theta):
    x = np.asarray(x, float); theta = np.asarray(theta, float)
    logp = np.log(prior) + (x * np.log(theta) + (1 - x) * np.log(1 - theta)).sum(axis=1)
    logp -= logp.max()
    p = np.exp(logp)
    return p / p.sum()
''',
    [('one word, two classes', 'import numpy as np\nr = naive_bayes_posterior([1], [0.4, 0.6], [[0.2], [0.01]])\nassert np.allclose(r, [0.08 / 0.086, 0.006 / 0.086]), f"got {r}"'),
     ('two features', 'import numpy as np\nr = naive_bayes_posterior([1, 0], [0.5, 0.5], [[0.8, 0.5], [0.2, 0.5]])\nassert np.allclose(r, [0.8, 0.2]), f"got {r}"'),
     ('thousands of features, no underflow', 'import numpy as np\nrng = np.random.default_rng(1); th = rng.uniform(0.05, 0.95, size=(3, 3000)); x = (rng.random(3000) < th[2]).astype(int)\nr = naive_bayes_posterior(x, [1/3, 1/3, 1/3], th)\nassert np.all(np.isfinite(r)) and abs(np.sum(r) - 1) < 1e-9, "work in log space"\nassert np.argmax(r) == 2, f"data drawn from class 2 should win, got {r}"')]),
]

# ============================== TEST 2 ==============================
T2 = [
  Q(['ch1'], 'single', r'You roll two fair dice. What is the probability that both show an even number?',
    ['1/4', '1/2', '1/3', '1/6'],
    r'The dice are independent: \(\frac12 \times \frac12 = \frac14\). Counting: 3 × 3 = 9 of the 36 cells.'),
  Q(['ch1'], 'single', r'\(A\) and \(B\) are independent with \(P(A) = 0.6\) and \(P(B) = 0.5\). What is \(P(A \cup B)\)?',
    ['0.8', '1.1', '0.3', '0.5'],
    r'\(P(A \cap B) = 0.6 \times 0.5 = 0.3\), so \(P(A \cup B) = 0.6 + 0.5 - 0.3 = 0.8\).'),
  Q(['ch2'], 'single', r'1% of emails are phishing. A filter flags 99% of phishing emails and 1% of legitimate ones. An email is flagged. What is the probability it is phishing?',
    ['0.5', '0.99', '0.01', '0.98'],
    r'Per 10 000 emails: 100 phishing, 99 flagged; 9900 legitimate, 99 flagged. Half the flagged emails are phishing: \(99/198 = 0.5\).'),
  Q(['ch3'], 'single', r'Each of 8 pixels is on with probability 0.25, independently. What is the expected number of pixels that are on?',
    ['2', '0.25', '1.5', '4'],
    r'The count is Binomial(8, 0.25), with mean \(np = 2\).'),
  Q(['ch3'], 'single', r'Classes are numbered 0, 1, 2, 3. What is the one-hot encoding of class 2?',
    ['(0, 0, 1, 0)', '(0, 1, 0, 0)', '(2)', '(1, 1, 1, 0)'],
    r'A single 1 in position 2 (counting from 0), zeros elsewhere.'),
  Q(['ch4'], 'single', r'Independent \(X\) and \(Y\) have \(\operatorname{Var}(X) = 2\) and \(\operatorname{Var}(Y) = 3\). What is \(\operatorname{Var}(X - Y)\)?',
    ['5', '−1', '1', '6'],
    r'\(\operatorname{Var}(X - Y) = \operatorname{Var}(X) + (-1)^2\operatorname{Var}(Y) = 5\). Subtracting doesn\'t cancel uncertainty.'),
  Q(['ch4'], 'single', r'What is the correlation between \(X\) and \(Y = -3X + 1\) (assume \(\operatorname{Var}(X) > 0\))?',
    ['−1', '−3', '1', '0'],
    r'\(Y\) is an exact decreasing linear function of \(X\), so the correlation is −1. Check: \(\operatorname{Cov} = -3\operatorname{Var}(X)\) and \(\sigma_Y = 3\sigma_X\), giving \(-3\sigma_X^2/(3\sigma_X^2) = -1\).'),
  Q(['ch5'], 'single', r'\(X \sim \mathcal N(10, 4)\), where 4 is the variance. What is the z-score of \(x = 13\)?',
    ['1.5', '0.75', '3', '2'],
    r'\(\sigma = \sqrt4 = 2\), so \(z = (13 - 10)/2 = 1.5\). (0.75 divides by the variance.)'),
  Q(['ch5'], 'single', r'\(X\) is uniform on [2, 10]. What are its mean and variance?',
    [r'6 and \(64/12 \approx 5.33\)', '6 and 8', '5 and 64', r'6 and \(8/12\)'],
    r'Mean \((2 + 10)/2 = 6\); variance \((10 - 2)^2/12 = 64/12 \approx 5.33\).'),
  Q(['ch6'], 'single', r'Each draw has standard deviation 8. What is the standard deviation of the average of 16 independent draws?',
    ['2', '0.5', '8', '4'],
    r'\(\sigma/\sqrt n = 8/4 = 2\).'),
  Q(['ch6'], 'single', r'What is the probability that three fair dice sum to 3?',
    ['1/216', '1/18', '3/216', '1/36'],
    r'Only (1, 1, 1) works, with probability \((1/6)^3 = 1/216\). In a convolution, the extreme sums have only one route.'),
  Q(['ch7'], 'single', r'\(\Sigma = \begin{bmatrix}5 & 4\\ 4 & 5\end{bmatrix}\). What is the standard deviation along the long axis of the ellipse, and which way does it point?',
    ['3, along (1, 1)', '9, along (1, 1)', '3, along (1, −1)', r'\(\sqrt5\), along (1, 0)'],
    r'\(\Sigma(1,1) = (9, 9)\) and \(\Sigma(1,-1) = (1, -1)\): eigenvalues 9 and 1. The long axis is along (1, 1) with standard deviation \(\sqrt9 = 3\).'),
  Q(['ch9'], 'single', r'A new product has 0 sales in 8 visits. With a uniform Beta(1, 1) prior, what is the posterior mean conversion rate (Laplace\'s rule)?',
    ['0.1', '0', '0.125', '0.5'],
    r'\((h + 1)/(n + 2) = 1/10 = 0.1\). The MLE would say 0, which is overconfident after only 8 visits.'),
  Q(['ch10'], 'single', r'What is the entropy of the distribution (0.5, 0.5, 0, 0)?',
    ['1 bit', '2 bits', '0 bits', '1.5 bits'],
    r'Outcomes with probability 0 contribute nothing, so this is just a fair coin: 1 bit. Having four possible labels doesn\'t matter if two never happen.'),
  Q(['ch11'], 'single', r'\(p = (1, 0)\) and \(q = (0.5, 0.5)\). What is \(D_{\mathrm{KL}}(p\,\|\,q)\) in bits?',
    ['1 bit', '0 bits', 'Infinite', '0.5 bits'],
    r'\(1 \cdot \log_2\frac{1}{0.5} + 0 = 1\) bit. (The reverse, \(D_{\mathrm{KL}}(q\|p)\), is infinite because \(p\) gives the second outcome probability 0.)'),
  # multi
  Q(['ch1', 'ch3'], 'multi', r'Three independent classifiers each make an error on a given input with probability 0.1. What is the probability that at least one of them errs?',
    ['0.271', '0.3', '0.001', '0.729'],
    r'Complement: all three are right with probability \(0.9^3 = 0.729\), so at least one errs with probability \(1 - 0.729 = 0.271\). (0.3 adds the probabilities, double-counting overlaps.)'),
  Q(['ch8', 'ch5'], 'multi', r'You fit a Gaussian by maximum likelihood to the data 4, 6, 8. What is the z-score of a new value 10 under the fitted model?',
    [r'About 2.45', '2', '1.5', r'About 1.22'],
    r'MLE: \(\hat\mu = 6\), \(\hat\sigma^2 = (4 + 0 + 4)/3 = 8/3\), so \(\hat\sigma \approx 1.633\). Then \(z = (10 - 6)/1.633 \approx 2.45\). (2 uses the \(n-1\) variance, 4, instead of the MLE.)'),
  Q(['ch9', 'ch12'], 'multi', r'Ridge regression minimises \(\sum_i (y_i - \mathbf w^\top\mathbf x_i)^2 + \lambda\|\mathbf w\|^2\). This is the MAP estimate under which assumptions?',
    ['Gaussian noise on the targets and a zero-mean Gaussian prior on the weights', 'Laplace noise and a Gaussian prior', 'Gaussian noise and a Laplace prior', 'No noise model, only a uniform prior'],
    r'The squared error is the Gaussian NLL (chapter 12) and \(\lambda\|\mathbf w\|^2\) is the negative log of a Gaussian prior (chapter 9). A Laplace prior would give \(\lambda\|\mathbf w\|_1\) (lasso).'),
  Q(['ch7', 'ch6'], 'multi', r'\((X_1, X_2)\) has covariance matrix \(\begin{bmatrix}2 & 1\\ 1 & 3\end{bmatrix}\). What is \(\operatorname{Var}(X_1 + X_2)\)?',
    ['7', '5', '6', '3'],
    r'With \(\mathbf u = (1, 1)\), \(\operatorname{Var}(\mathbf u^\top\mathbf x) = \mathbf u^\top\Sigma\mathbf u = 2 + 3 + 2 \times 1 = 7\). Only for independent (zero-covariance) variables would the variances simply add to 5.'),
  Q(['ch12', 'ch10'], 'multi', r'An untrained language model outputs the uniform distribution over a vocabulary of 50 000 tokens. What is its cross-entropy loss per token, in nats?',
    [r'\(\ln 50\,000 \approx 10.82\)', r'\(\log_2 50\,000 \approx 15.61\)', '1/50 000', '0'],
    r'Every true token gets probability 1/50 000, so the loss is \(-\ln(1/50\,000) = \ln 50\,000 \approx 10.82\) nats, the entropy of the uniform distribution. Its perplexity is 50 000. Real LLM training curves start near this number. (15.61 is the same quantity in bits.)'),
]
T2_CODE = [
  C('probability-t2a', 'single', ['ch6'], 'Watching the central limit theorem',
    r'<p>Write <code>clt_means(values, probs, n, m, seed=0)</code>: using <code>rng = np.random.default_rng(seed)</code>, draw an <code>(m, n)</code> array from the discrete distribution with <code>rng.choice(values, size=(m, n), p=probs)</code> and return the <code>m</code> row means. The CLT says they should have mean \(\mu\) and standard deviation \(\sigma/\sqrt n\).</p>',
    '''
import numpy as np

def clt_means(values, probs, n, m, seed=0):
    rng = np.random.default_rng(seed)
    pass
''', '''
import numpy as np

def clt_means(values, probs, n, m, seed=0):
    rng = np.random.default_rng(seed)
    return rng.choice(values, size=(m, n), p=probs).mean(axis=1)
''',
    [('shape', 'import numpy as np\nr = clt_means([0, 1], [0.5, 0.5], 4, 100)\nassert np.asarray(r).shape == (100,), "return one mean per row"'),
     ('mean and spread match the CLT', 'import numpy as np\nv = np.array([0, 1, 10]); p = np.array([0.6, 0.3, 0.1])\nmu = (v * p).sum(); sd = np.sqrt(((v - mu) ** 2 * p).sum())\nr = clt_means(v, p, 25, 20000, seed=2)\nassert abs(r.mean() - mu) < 0.03, f"mean {r.mean()} vs {mu}"\nassert abs(r.std() - sd / 5) < 0.01, f"sd {r.std()} vs {sd / 5}"'),
     ('reproducible', 'import numpy as np\nassert np.allclose(clt_means([1, 2, 3], [0.2, 0.3, 0.5], 3, 10, seed=5), clt_means([1, 2, 3], [0.2, 0.3, 0.5], 3, 10, seed=5))')]),
  C('probability-t2b', 'multi', ['ch7', 'ch8'], 'Fit a 2D Gaussian and measure surprise',
    r'''<ul><li><code>fit_gaussian(X)</code>: <code>X</code> has one example per row. Return the maximum-likelihood <code>(mu, Sigma)</code>: the column means and the covariance matrix dividing by \(n\) (not \(n - 1\)).</li>
<li><code>mahalanobis(x, mu, Sigma)</code>: \(\sqrt{(\mathbf x-\boldsymbol\mu)^\top\Sigma^{-1}(\mathbf x-\boldsymbol\mu)}\). Use <code>np.linalg.solve</code> rather than inverting.</li></ul>''',
    '''
import numpy as np

def fit_gaussian(X):
    pass

def mahalanobis(x, mu, Sigma):
    pass
''', '''
import numpy as np

def fit_gaussian(X):
    X = np.asarray(X, float)
    mu = X.mean(axis=0)
    Xc = X - mu
    return mu, Xc.T @ Xc / len(X)

def mahalanobis(x, mu, Sigma):
    d = np.asarray(x, float) - np.asarray(mu, float)
    return float(np.sqrt(d @ np.linalg.solve(np.asarray(Sigma, float), d)))
''',
    [('small data set', 'import numpy as np\nmu, S = fit_gaussian([[0, 0], [2, 0], [0, 2], [2, 2]])\nassert np.allclose(mu, [1, 1]) and np.allclose(S, [[1, 0], [0, 1]]), f"got {mu}, {S}; divide by n"'),
     ('matches np.cov with bias=True', 'import numpy as np\nX = np.random.default_rng(3).normal(size=(200, 3))\nmu, S = fit_gaussian(X)\nassert np.allclose(S, np.cov(X, rowvar=False, bias=True)) and np.allclose(mu, X.mean(axis=0))'),
     ('Mahalanobis distance', 'import numpy as np\nr = mahalanobis([2, 1], [0, 0], [[4, 0], [0, 1]])\nassert abs(r - np.sqrt(2)) < 1e-12, f"got {r}"'),
     ('a correlated example', 'import numpy as np\nr = mahalanobis([1, 1], [0, 0], [[3, 1], [1, 3]])\nassert abs(r - np.sqrt(0.5)) < 1e-12, f"(1,1) is an eigenvector with eigenvalue 4, so d^2 = 2/4; got {r}"')]),
]

# ============================== TEST 3 ==============================
T3 = [
  Q(['ch1'], 'single', r'Each of the next 3 days independently has a 20% chance of rain. What is the probability of no rain at all?',
    ['0.512', '0.4', '0.008', '0.6'],
    r'\(0.8^3 = 0.512\). (0.4 subtracts 3 × 0.2 from 1, which is the "adding probabilities" mistake in disguise.)'),
  Q(['ch2'], 'single', r'\(P(A) = 0.2\), \(P(B) = 0.25\) and \(P(B \mid A) = 0.5\). What is \(P(A \mid B)\)?',
    ['0.4', '0.5', '0.1', '0.625'],
    r'Bayes: \(P(A \mid B) = P(B \mid A)P(A)/P(B) = 0.5 \times 0.2/0.25 = 0.4\).'),
  Q(['ch2'], 'single', r'Your prior odds for a hypothesis are 1 : 4. Evidence arrives with likelihood ratio 6 in its favour. What is the posterior probability?',
    ['0.6', '0.2', '6/7', '0.75'],
    r'Posterior odds \(= 6 \times 1 : 4 = 6 : 4\), so the probability is \(6/10 = 0.6\).'),
  Q(['ch3'], 'single', r'\(X \sim \text{Binomial}(5, 0.4)\). What is \(P(X = 2)\)?',
    ['0.3456', '0.4', '0.0346', '0.16'],
    r'\(\binom52 (0.4)^2(0.6)^3 = 10 \times 0.16 \times 0.216 = 0.3456\).'),
  Q(['ch4'], 'single', r'What is the expected total of 10 fair dice?',
    ['35', '60', '3.5', '10'],
    r'Linearity: each die has expectation 3.5, so the total has expectation \(10 \times 3.5 = 35\).'),
  Q(['ch4'], 'single', r'\(X\) is −1 or +1 with probability ½ each. What is \(\operatorname{Var}(X)\)?',
    ['1', '0', '2', '0.5'],
    r'\(\mathbb E[X] = 0\) and \(\mathbb E[X^2] = 1\), so \(\operatorname{Var}(X) = 1\).'),
  Q(['ch5'], 'single', r'For any Gaussian, about what is \(P(X \le \mu - \sigma)\)?',
    ['0.159', '0.317', '0.341', '0.023'],
    r'About 68.3% lies within ±1σ, leaving 31.7% in the two tails, half of it below: about 0.159.'),
  Q(['ch6'], 'single', r'\(X\) and \(Y\) are independent Bernoulli(0.3). What is \(P(X + Y = 1)\)?',
    ['0.42', '0.21', '0.6', '0.09'],
    r'Two routes, (1, 0) and (0, 1), each with probability \(0.3 \times 0.7 = 0.21\): total 0.42. (0.09 is \(P(X + Y = 2)\).)'),
  Q(['ch7'], 'single', r'A 2D Gaussian has \(\Sigma = \begin{bmatrix}4 & 0\\ 0 & 4\end{bmatrix}\). What do its density contours look like?',
    ['Circles; the 1σ contour has radius 2', 'Circles; the 1σ contour has radius 4', 'Ellipses stretched along x', 'Ellipses tilted at 45°'],
    r'Both eigenvalues are 4 and every direction is an eigenvector, so the contours are circles with 1σ radius \(\sqrt4 = 2\).'),
  Q(['ch8'], 'single', r'You fit a Gaussian with known variance to the data 3, 5, 7, 9. What is the maximum-likelihood mean?',
    ['6', '5', '7', '24'],
    r'The MLE of \(\mu\) is the sample mean: \(24/4 = 6\).'),
  Q(['ch9'], 'single', r'Prior Beta(2, 2); you observe 0 heads and 2 tails. What is the MAP estimate of \(P(\text{heads})\)?',
    ['0.25', '0', '0.5', '1/3'],
    r'\(\frac{h + a - 1}{n + a + b - 2} = \frac{0 + 1}{2 + 2} = 0.25\). The MLE would be 0. (1/3 is the posterior mean, \((0 + 2)/(2 + 4)\).)'),
  Q(['ch9'], 'single', r'As the ridge penalty \(\lambda\) grows very large, the fitted weights…',
    ['shrink toward 0', 'grow without bound', 'approach the least-squares solution', 'become exactly sparse, with many exact zeros'],
    r'A huge \(\lambda\) means a very narrow Gaussian prior at 0, which overwhelms the data. L2 shrinks weights toward 0 but (unlike L1) doesn\'t set them exactly to 0 at finite \(\lambda\).'),
  Q(['ch10'], 'single', r'An event has probability 0.01. About how much information does observing it give?',
    ['About 6.64 bits', '0.01 bits', '100 bits', 'About 0.07 bits'],
    r'\(-\log_2 0.01 = \log_2 100 \approx 6.64\) bits. (0.07 bits is roughly \(0.01 \times 6.64\), its contribution to an entropy sum.)'),
  Q(['ch11'], 'single', r'A one-hot target has true class probability \(q_y = e^{-1} \approx 0.368\) under the model. What is the cross-entropy loss in nats?',
    ['1', '0.368', '0.632', '−1'],
    r'\(-\ln e^{-1} = 1\) nat. Cross-entropy with a one-hot target is just the negative log of the probability given to the true class.'),
  Q(['ch12'], 'single', r'What is \(\operatorname{softmax}(\ln 1, \ln 2, \ln 3, \ln 4)\)?',
    ['(0.1, 0.2, 0.3, 0.4)', '(0.25, 0.25, 0.25, 0.25)', r'\((\ln 1, \ln 2, \ln 3, \ln 4)/\ln 24\)', '(0, 0.2, 0.3, 0.5)'],
    r'Exponentiating gives (1, 2, 3, 4), which sum to 10. Softmax of logs is just normalising the original numbers.'),
  # multi
  Q(['ch8', 'ch3'], 'multi', r'You see 3 successes in 10 trials and fit \(p\) by maximum likelihood. Under the fitted model, what is the variance of the number of successes in the next 10 trials?',
    ['2.1', '3', '0.21', '0.3'],
    r'The MLE is \(\hat p = 0.3\). A Binomial(10, 0.3) count has variance \(np(1-p) = 10 \times 0.3 \times 0.7 = 2.1\). (3 is the mean, 0.21 the per-trial variance.)'),
  Q(['ch2', 'ch8'], 'multi', r'A coin is either fair or biased with \(P(\text{heads}) = 0.8\), each with prior probability ½. It lands heads twice. What is the posterior probability that it is biased?',
    [r'About 0.719', '0.8', '0.64', '0.5'],
    r'Likelihoods: \(0.8^2 = 0.64\) if biased, \(0.5^2 = 0.25\) if fair. With equal priors, \(P(\text{biased} \mid HH) = 0.64/(0.64 + 0.25) \approx 0.719\).'),
  Q(['ch6', 'ch12'], 'multi', r'Four independent models each predict the true value plus independent Gaussian noise with variance 1. You average their predictions. What is the expected squared error of the average?',
    ['0.25', '1', '0.5', '4'],
    r'The average\'s error is the mean of 4 independent errors, with variance \(1/4\). The expected squared error (the MSE) of an unbiased prediction is its variance: 0.25. That\'s why ensembles help.'),
  Q(['ch7', 'ch4'], 'multi', r'A 2D Gaussian has \(\Sigma = \begin{bmatrix}1 & 0.9\\ 0.9 & 1\end{bmatrix}\). What is the correlation, and what is the standard deviation along the direction \((1, -1)/\sqrt2\)?',
    [r'0.9, and \(\sqrt{0.1} \approx 0.32\)', r'0.9, and \(\sqrt{1.9} \approx 1.38\)', '0.9, and 1', r'0.81, and \(\sqrt{0.1}\)'],
    r'\(\rho = 0.9/\sqrt{1 \cdot 1} = 0.9\). The eigenvalues are \(1 \pm 0.9\), and \((1, -1)\) belongs to \(0.1\), so the cloud is very thin that way: standard deviation \(\sqrt{0.1} \approx 0.316\).'),
  Q(['ch11', 'ch12'], 'multi', r'In distillation, a teacher with logits (2, 0) gives \(\mathbf p = \operatorname{softmax}(2, 0)\). A student currently outputs logits (0, 0). What is \(D_{\mathrm{KL}}(\mathbf p\,\|\,\mathbf q)\) in nats?',
    [r'About 0.328', '0', r'About 0.693', r'About 0.367'],
    r'\(\mathbf p \approx (0.881, 0.119)\) and \(\mathbf q = (0.5, 0.5)\). \(D_{\mathrm{KL}} = 0.881\ln\frac{0.881}{0.5} + 0.119\ln\frac{0.119}{0.5} \approx 0.499 - 0.171 = 0.328\). (0.693 = ln 2 would be the KL from a one-hot target.)'),
]
T3_CODE = [
  C('probability-t3a', 'single', ['ch12'], 'Perplexity of a language model',
    r'<p>A language model assigned probabilities <code>p_true</code> to the tokens that actually came next. Write <code>perplexity(p_true)</code> = \(\exp\big(-\frac1n\sum_i \ln p_i\big)\), the exponential of the average cross-entropy in nats.</p>',
    '''
import numpy as np

def perplexity(p_true):
    pass
''', '''
import numpy as np

def perplexity(p_true):
    return float(np.exp(-np.mean(np.log(p_true))))
''',
    [('uniform over 4', 'r = perplexity([0.25] * 10)\nassert abs(r - 4) < 1e-9, f"got {r}"'),
     ('geometric mean', 'r = perplexity([0.5, 0.125])\nassert abs(r - 4) < 1e-9, f"exp((ln 2 + ln 8)/2) = 4; got {r}"'),
     ('perfect model', 'r = perplexity([1.0, 1.0, 1.0])\nassert abs(r - 1) < 1e-12, f"got {r}"')]),
  C('probability-t3b', 'multi', ['ch11', 'ch12'], 'A distillation loss',
    r'<p>Knowledge distillation trains a student to match a teacher. Write <code>distill_kl(teacher_logits, student_logits, T=1.0)</code>: both are <code>(N, K)</code> arrays. Turn each row into a distribution with \(\operatorname{softmax}(\mathbf z/T)\) and return the <b>average over rows</b> of \(D_{\mathrm{KL}}(\text{teacher}\,\|\,\text{student})\) in nats. Subtract the row maximum before exponentiating.</p>',
    '''
import numpy as np

def distill_kl(teacher_logits, student_logits, T=1.0):
    pass
''', '''
import numpy as np

def _log_softmax(Z, T):
    Z = np.asarray(Z, float) / T
    Z = Z - Z.max(axis=1, keepdims=True)
    return Z - np.log(np.exp(Z).sum(axis=1, keepdims=True))

def distill_kl(teacher_logits, student_logits, T=1.0):
    lp = _log_softmax(teacher_logits, T)
    lq = _log_softmax(student_logits, T)
    return float((np.exp(lp) * (lp - lq)).sum(axis=1).mean())
''',
    [('identical models', 'r = distill_kl([[1.0, 2.0, 3.0]], [[1.0, 2.0, 3.0]])\nassert abs(r) < 1e-12, f"got {r}"'),
     ('a known value', 'r = distill_kl([[2.0, 0.0]], [[0.0, 0.0]])\nassert abs(r - 0.3279035) < 1e-6, f"got {r}"'),
     ('average over the batch', 'r = distill_kl([[2.0, 0.0], [0.0, 0.0]], [[0.0, 0.0], [0.0, 0.0]])\nassert abs(r - 0.3279035 / 2) < 1e-6, f"got {r}"'),
     ('high temperature softens', 'import numpy as np\nZt = np.random.default_rng(0).normal(size=(5, 4)) * 3; Zs = np.random.default_rng(1).normal(size=(5, 4))\na, b = distill_kl(Zt, Zs, 1.0), distill_kl(Zt, Zs, 10.0)\nassert a > 0 and b > 0 and b < a, f"T=1: {a}, T=10: {b}"'),
     ('no overflow', 'import math\nr = distill_kl([[1000.0, 0.0]], [[0.0, 1000.0]])\nassert math.isfinite(r) and abs(r - 1000) < 1e-6, f"got {r}"')]),
]

TESTS = [
  dict(title='Final test 1', minutes=50, questions=T1, code=T1_CODE),
  dict(title='Final test 2', minutes=50, questions=T2, code=T2_CODE),
  dict(title='Final test 3', minutes=50, questions=T3, code=T3_CODE),
]
