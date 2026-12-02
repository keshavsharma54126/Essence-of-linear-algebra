"""Final tests for Module 6 (Deep Learning & Transformer Math).
A question: Q(chs, kind, stem, opts (correct first), exp). Every numeric answer is recomputed in checks.py."""
def Q(chs, kind, stem, opts, exp):
    return dict(ch=chs[0], chs=chs, kind=kind, stem=stem, opts=opts, exp=exp)

def code(id, kind, chs, title, prompt, starter, solution, tests):
    return dict(id=id, kind=kind, chs=chs, title=title, prompt=prompt, starter=starter.strip('\n') + '\n',
                solution=solution.strip('\n') + '\n', tests=[dict(name=n, code=c.strip('\n')) for n, c in tests])

# =====================================================================================================
T1_Q = [
  Q(['ch1'], 'single', r'A layer computes \(\mathbf{z} = W\mathbf{x} + \mathbf{b}\) with \(W\) of shape 4 × 6. How many inputs does it take?',
    ['6', '4', '24', '10'], r'\(W\mathbf{x}\) needs \(\mathbf{x}\) to have as many entries as \(W\) has columns: 6 inputs, 4 outputs.'),
  Q(['ch1'], 'single', r'How many parameters (weights and biases) does a 10 → 20 → 5 MLP have?',
    ['325', '300', '350', '230'], r'First layer \(10\cdot20 + 20 = 220\); second \(20\cdot5 + 5 = 105\). Total 325. (300 forgets the biases.)'),
  Q(['ch2'], 'single', r'What is \(\sigma(\ln 3)\), the sigmoid of \(\ln 3\)?',
    ['0.75', '0.25', '3', '0.5'], r'\(\sigma(z) = 1/(1+e^{-z})\) and \(e^{-\ln 3} = 1/3\), so \(\sigma = 1/(4/3) = 0.75\).'),
  Q(['ch2'], 'single', r'A leaky ReLU has slope 0.01 for negative inputs. What does it output for \(z = -5\)?',
    ['−0.05', '0', '−5', '0.05'], r'For \(z \lt 0\) it outputs \(0.01z = -0.05\). Plain ReLU would give 0.'),
  Q(['ch3'], 'single', r'What is \(\mathrm{softmax}(\ln 1, \ln 2, \ln 5)\)?',
    ['(0.125, 0.25, 0.625)', '(1/3, 1/3, 1/3)', '(0, 0.30, 0.70)', '(0.1, 0.2, 0.5)'], r'Exponentials are \(1, 2, 5\), total 8: \((1/8, 2/8, 5/8)\).'),
  Q(['ch3'], 'single', r'The model gives the correct class probability 0.5. What is the cross-entropy loss?',
    ['about 0.693', '0.5', 'about 0.301', '1'], r'\(-\ln 0.5 = \ln 2 \approx 0.693\). (0.301 is \(\log_{10} 2\).)'),
  Q(['ch4'], 'single', r'\(Z = XW\) with \(X\) of shape 16 × 8 and \(W\) of shape 8 × 3. What shape is \(\partial L/\partial X\)?',
    ['16 × 8', '8 × 3', '16 × 3', '3 × 8'], r'A gradient has the shape of its variable: \(\partial L/\partial X = (\partial L/\partial Z)W^\top\), \((16\times3)(3\times8) = 16\times8\).'),
  Q(['ch4'], 'single', r'\(y = \mathrm{ReLU}(wx)\) with \(w = -1\), \(x = 2\), and \(\partial L/\partial y = 5\). What is \(\partial L/\partial w\)?',
    ['0', '10', '−10', '5'], r'\(wx = -2 \lt 0\), so ReLU is in its flat region and its slope is 0. The gradient is \(5\cdot0\cdot2 = 0\).'),
  Q(['ch5'], 'single', r'What standard deviation does He initialization give a ReLU layer with fan-in 512?',
    ['0.0625', '0.0442', '0.0039', '0.125'], r'\(\sqrt{2/512} = \sqrt{1/256} = 1/16 = 0.0625\). (0.0442 is \(\sqrt{1/512}\); 0.0039 is the variance.)'),
  Q(['ch6'], 'single', r'Apply layer norm (\(\gamma=1\), \(\beta=0\), no \(\varepsilon\)) to \((0, 0, 6)\).',
    ['about (−0.707, −0.707, 1.414)', '(0, 0, 1)', '(−2, −2, 4)', 'about (−0.577, −0.577, 1.155)'],
    r'Mean 2, deviations \((-2, -2, 4)\), variance \((4+4+16)/3 = 8\), std \(\approx 2.828\). Divide: \((-0.707, -0.707, 1.414)\).'),
  Q(['ch7'], 'single', r"Three scalar residual blocks have \(F'\) equal to 0.1, −0.2 and 0.5. What is the slope of the whole stack?",
    ['1.32', '−0.01', '0.4', '1.4'], r"Each block contributes \(1 + F'\): \(1.1\cdot0.8\cdot1.5 = 1.32\). (−0.01 is the plain product \(0.1\cdot(-0.2)\cdot0.5\).)"),
  Q(['ch8'], 'single', r'What is the valid convolution (deep-learning style, no flip) of \((2, 0, 1, 3)\) with the kernel \((1, 2)\)?',
    ['(2, 2, 7)', '(4, 1, 5)', '(2, 2, 7, 6)', '(4, 0, 2)'], r'\(y_i = 1\cdot x_i + 2\cdot x_{i+1}\): \(2+0 = 2\), \(0+2 = 2\), \(1+6 = 7\). Flipping the kernel would give (4, 1, 5).'),
  Q(['ch9'], 'single', r'What is the cosine similarity of \((1, 1)\) and \((-1, -1)\)?',
    ['−1', '0', '1', '−2'], r'Dot product \(-2\), lengths \(\sqrt{2}\) each: \(-2/2 = -1\). Exactly opposite directions.'),
  Q(['ch10'], 'single', r'With a causal mask and \(T = 4\) tokens, how many of the 16 attention weights can be nonzero?',
    ['10', '16', '4', '6'], r'Row \(i\) can see positions \(1..i\): \(1+2+3+4 = 10\). The other 6 are masked.'),
  Q(['ch12'], 'single', r'A sinusoidal pair has frequency \(\omega = \pi/2\). What is the pair \((\sin, \cos)\) at position 2?',
    ['(0, −1)', '(1, 0)', '(0, 1)', '(−1, 0)'], r'Angle \(2\cdot\pi/2 = \pi\): \((\sin\pi, \cos\pi) = (0, -1)\). Half a turn round the circle.'),
  Q(['ch3', 'ch4'], 'multi', r'Logits \((0, 0)\), true class is the first. What is \(\partial L/\partial\mathbf{z}\) for softmax + cross-entropy?',
    ['(−0.5, 0.5)', '(0.5, −0.5)', '(−1, 0)', '(0, 0)'], r'\(\mathbf{p} = (0.5, 0.5)\), \(\mathbf{y} = (1, 0)\), gradient \(\mathbf{p}-\mathbf{y} = (-0.5, 0.5)\). Gradient descent raises the first logit and lowers the second.'),
  Q(['ch1', 'ch2'], 'multi', r'A 3-layer network with no activation functions is trained on the four XOR points. What is the best accuracy it can reach?',
    ['75%', '100%', '50%', '25%'], r'Without activations it is one linear map, so its boundary is a straight line. A line can put at most 3 of the 4 XOR points on the correct side.'),
  Q(['ch5', 'ch2'], 'multi', r'A deep tanh network has fan-in 400 and weights drawn from \(N(0, 1)\). What happens at initialization?',
    ['Pre-activations are huge, tanh saturates at ±1, and gradients vanish because tanh′ ≈ 0', 'Activations explode to infinity', 'Everything is fine because tanh is bounded', 'All activations are exactly 0'],
    r'\(\mathrm{Var}(z) = 400\cdot1\cdot\mathbb{E}[x^2]\), so \(|z|\) is around 10 or more. tanh squashes that to ±1 (bounded, so no explosion), but its slope there is about 0: the gradient dies.'),
  Q(['ch10', 'ch9'], 'multi', r'A query \((1, 0)\) attends to two keys equal to the embeddings \((2, 0)\) and \((0, 2)\), with \(d_k = 2\) scaling. What weight goes to the first key?',
    ['about 0.80', 'about 0.88', '0.5', '1'], r'Scores \((2, 0)/\sqrt{2} = (1.414, 0)\). Softmax: \(e^{1.414}/(e^{1.414}+1) \approx 4.11/5.11 \approx 0.80\). Without scaling it would be \(e^2/(e^2+1)\approx0.88\).'),
  Q(['ch11', 'ch6'], 'multi', r'A pre-norm block has width \(d = 256\), a \(4d\) MLP, no biases in its linear layers, and two layer norms with \(\gamma\) and \(\beta\). How many parameters?',
    ['787,456', '786,432', '262,144', '788,480'], r'Attention \(4d^2\) plus MLP \(8d^2\): \(12\cdot256^2 = 786{,}432\). Two layer norms add \(2\cdot2d = 1{,}024\). Total 787,456.'),
]

T1_CODE = [
  code('deep-learning-t1a', 'single', ['ch2'], 'GELU and leaky ReLU',
   r'''<p>Write <code>leaky_relu(z, a=0.01)</code> (\(z\) for \(z\gt0\), else \(az\)) and <code>gelu(z)</code> for numpy arrays. numpy has no <code>erf</code>, so use the standard tanh approximation:
\[\mathrm{GELU}(z)\approx \tfrac12 z\Big(1+\tanh\big(\sqrt{2/\pi}\,(z+0.044715z^3)\big)\Big).\]</p>''',
   '''
import numpy as np

def leaky_relu(z, a=0.01):
    pass

def gelu(z):
    pass
''', '''
import numpy as np

def leaky_relu(z, a=0.01):
    z = np.asarray(z, dtype=float)
    return np.where(z > 0, z, a * z)

def gelu(z):
    z = np.asarray(z, dtype=float)
    return 0.5 * z * (1 + np.tanh(np.sqrt(2 / np.pi) * (z + 0.044715 * z ** 3)))
''',
   [('leaky relu', '''import numpy as np
r = leaky_relu(np.array([-5.0, 0.0, 2.0]))
assert np.allclose(r, [-0.05, 0, 2]), f"got {r}"
assert np.allclose(leaky_relu(np.array([-1.0]), a=0.2), [-0.2]), "use the slope a"'''),
    ('gelu values', '''import numpy as np
r = gelu(np.array([-1.0, 0.0, 1.0, 3.0]))
assert np.allclose(r, [-0.158655, 0, 0.841345, 2.99595], atol=2e-3), f"expected about [-0.159, 0, 0.841, 2.996], got {r}"'''),
    ('gelu shape and big inputs', '''import numpy as np
r = gelu(np.array([[-10.0, 10.0], [0.5, -0.5]]))
assert np.shape(r) == (2, 2) and abs(r[0, 0]) < 1e-6 and abs(r[0, 1] - 10) < 1e-6, f"GELU(-10) ~ 0, GELU(10) ~ 10; got {r}"''')]),
  code('deep-learning-t1b', 'multi', ['ch1', 'ch3'], 'An MLP classifier, end to end',
   r'''<p>Write <code>classify(X, W1, b1, W2, b2, y)</code>: run \(H = \mathrm{ReLU}(XW_1+b_1)\), logits \(Z = HW_2 + b_2\), probabilities \(P = \mathrm{softmax}(Z)\) row by row (stably), and return <code>(P, loss)</code> where <code>loss</code> is the mean cross-entropy \(-\frac1N\sum_k \log P_{k, y_k}\) for the integer labels <code>y</code>. With huge logits a probability can underflow to 0, so compute the loss as \(\log\sum_j e^{z_j} - z_y\) (after subtracting the row max), not as \(\log P\).</p>''',
   '''
import numpy as np

def classify(X, W1, b1, W2, b2, y):
    pass
''', '''
import numpy as np

def classify(X, W1, b1, W2, b2, y):
    H = np.maximum(0, X @ W1 + b1)
    Z = H @ W2 + b2
    Z = Z - Z.max(axis=1, keepdims=True)
    E = np.exp(Z)
    s = E.sum(axis=1, keepdims=True)
    P = E / s
    loss = np.mean(np.log(s.ravel()) - Z[np.arange(len(y)), y])   # stable: no log(0)
    return P, float(loss)
''',
   [('uniform start', '''import numpy as np
X = np.random.default_rng(0).standard_normal((5, 3))
P, L = classify(X, np.ones((3, 4)), np.zeros(4), np.zeros((4, 10)), np.zeros(10), np.array([0, 1, 2, 3, 9]))
assert np.allclose(P, 0.1), "zero output weights give uniform probabilities"
assert abs(L - np.log(10)) < 1e-9, f"uniform over 10 classes: loss ln 10 = 2.3026, got {L}"'''),
    ('a hand-checkable case', '''import numpy as np
X = np.array([[1.0, -1.0]]); W1 = np.eye(2); b1 = np.zeros(2); W2 = np.array([[2.0, 1.0, 0.0], [5.0, 5.0, 5.0]]); b2 = np.zeros(3)
P, L = classify(X, W1, b1, W2, b2, np.array([0]))
assert np.allclose(P, [[0.665241, 0.244728, 0.090031]], atol=1e-5), f"H = (1, 0), logits (2, 1, 0); got {P}"
assert abs(L - 0.407606) < 1e-5, f"loss -ln 0.665 = 0.4076, got {L}"'''),
    ('stable and rows sum to 1', '''import numpy as np, warnings
rng = np.random.default_rng(1); X = rng.standard_normal((6, 4))
with warnings.catch_warnings():
    warnings.simplefilter("error")
    P, L = classify(X, rng.standard_normal((4, 8)) * 30, np.zeros(8), rng.standard_normal((8, 3)) * 30, np.zeros(3), np.zeros(6, dtype=int))
assert np.allclose(P.sum(axis=1), 1) and np.all(np.isfinite(P)), "probabilities must be finite and sum to 1 even for huge logits"''')]),
]

# =====================================================================================================
T2_Q = [
  Q(['ch1'], 'single', r'In the batched code convention \(Z = XW + \mathbf{b}\), what shape is \(W\) for a layer from 784 inputs to 128 outputs?',
    ['784 × 128', '128 × 784', '784 × 784', '128 × 128'], r'\(X\) is \(N\times784\) and \(Z\) must be \(N\times128\), so \(W\) is \(784\times128\) (the transpose of the math convention).'),
  Q(['ch2'], 'single', r"At some input, \(\sigma(z) = 0.9\). What is the sigmoid’s slope \(\sigma'(z)\) there?",
    ['0.09', '0.9', '0.1', '0.81'], r"\(\sigma' = \sigma(1-\sigma) = 0.9\cdot0.1 = 0.09\). The curve is already flattening out."),
  Q(['ch2'], 'single', r'Which activation is zero-centred with outputs bounded in \((-1, 1)\)?',
    ['tanh', 'sigmoid', 'ReLU', 'GELU'], r'tanh ranges over \((-1, 1)\) and is symmetric about 0. Sigmoid is in \((0, 1)\); ReLU and GELU are unbounded above.'),
  Q(['ch3'], 'single', r'A language model has an average cross-entropy loss of \(\ln 50\) per token. What is its perplexity?',
    ['50', '3.91', '0.02', '25'], r'Perplexity is \(e^{L} = e^{\ln 50} = 50\): the model is as unsure as a uniform choice among 50 tokens.'),
  Q(['ch3'], 'single', r'Logits \((2, 0)\) are sampled at temperature \(T = 2\). What is the probability of the first class?',
    ['about 0.731', 'about 0.881', '0.5', '1'], r'\(\mathrm{softmax}(2/2, 0/2) = \mathrm{softmax}(1, 0)\): \(e/(e+1) \approx 0.731\). At \(T = 1\) it would be \(\approx0.881\).'),
  Q(['ch4'], 'single', r'For \(Z = XW + \mathbf{b}\) in a batch of 3, \(\partial L/\partial Z\) has rows \((1, 2)\), \((3, -1)\), \((0, 4)\). What is \(\partial L/\partial\mathbf{b}\)?',
    ['(4, 5)', '(3, 2, 4)', '(1.33, 1.67)', '(1, 2)'], r'The same bias is added to every row, so its gradient is the sum over the batch: \((1+3+0,\ 2-1+4) = (4, 5)\).'),
  Q(['ch4'], 'single', r'\(L = (3w)^2\). What is \(dL/dw\) at \(w = 1\)?',
    ['18', '6', '9', '3'], r'Chain rule: \(u = 3w\), \(L = u^2\), \(dL/dw = 2u\cdot3 = 18w = 18\).'),
  Q(['ch5'], 'single', r'What standard deviation does LeCun initialization (variance \(1/n\)) give a layer with fan-in 100?',
    ['0.1', '0.01', '0.141', '1'], r'\(\sqrt{1/100} = 0.1\). (0.01 is the variance; 0.141 is He.)'),
  Q(['ch6'], 'single', r'A batch-norm layer runs at inference time on a single example. Which mean and variance does it use?',
    ['Running averages collected during training', 'The single example’s own statistics', 'Mean 0 and variance 1', 'The statistics of the last training batch only'],
    r'One example has no meaningful batch statistics (its variance would be 0), so BN uses running averages accumulated in training.'),
  Q(['ch7'], 'single', r"Expanding \(\prod_{l=1}^{5}(1 + F_l')\) gives one term per path through or around each block. How many terms?",
    ['32', '5', '6', '25'], r'Each of the 5 blocks is used or skipped independently: \(2^5 = 32\).'),
  Q(['ch8'], 'single', r'A 1D convolution has kernel size 5, 8 input channels and 4 output channels, with biases. How many parameters?',
    ['164', '160', '44', '20'], r'Weights \(4\cdot8\cdot5 = 160\), biases 4: total 164.'),
  Q(['ch8'], 'single', r'Length 100 input, kernel 7, padding 3, stride 1. Output length?',
    ['100', '94', '97', '106'], r'\((100 + 2\cdot3 - 7)/1 + 1 = 100\). Padding \((m-1)/2\) keeps the length ("same" padding).'),
  Q(['ch9'], 'single', r'A model ties its unembedding to its \(V\times d\) embedding matrix \(E\) (\(V = 1000\), \(d = 64\)). For a final vector \(\mathbf{h}\) of length 64, how many logits does \(\mathbf{h}E^\top\) give?',
    ['1000', '64', '64,000', '1064'], r'\(\mathbf{h}E^\top\) is \((1\times64)(64\times1000)\): one logit per vocabulary token, each a dot product with that token’s embedding.'),
  Q(['ch10'], 'single', r'A head has \(d_k = 256\). What are the attention scores divided by?',
    ['16', '256', '128', '8'], r'\(\sqrt{256} = 16\).'),
  Q(['ch12'], 'single', r'RoPE uses \(\theta_i = 10000^{-2i/d}\). With \(d = 64\), what is \(\theta_{16}\)?',
    ['0.01', '0.1', '0.5', '0.0001'], r'\(10000^{-32/64} = 10000^{-1/2} = 0.01\) radians per position.'),
  Q(['ch3', 'ch10'], 'multi', r'Dividing attention scores by \(\sqrt{d_k}\) before the softmax is the same as using softmax with which temperature, for \(d_k = 100\)?',
    ['T = 10', 'T = 100', 'T = 0.1', 'T = 1'], r'\(\mathrm{softmax}(\mathbf{s}/\sqrt{d_k})\) is softmax at temperature \(T = \sqrt{d_k} = 10\): it flattens the scores just enough to undo their growth with dimension.'),
  Q(['ch5', 'ch7'], 'multi', r'GPT-2 scales the weights of layers that write into the residual stream by \(1/\sqrt{2L}\). For \(L = 12\) blocks, what factor is that?',
    ['about 0.204', 'about 0.289', 'about 0.042', 'about 0.5'], r'\(2L = 24\) sublayers add into the stream; their variances add, so each is scaled by \(1/\sqrt{24} \approx 0.204\) to keep the total variance from growing with depth. (0.289 is \(1/\sqrt{12}\).)'),
  Q(['ch4', 'ch8'], 'multi', r'\(y_i = k_0x_i + k_1x_{i+1}\) (valid convolution) on \(\mathbf{x} = (1, 2, 3, 4)\), and the loss is \(L = \sum_i y_i\). What is \(\partial L/\partial\mathbf{k}\)?',
    ['(6, 9)', '(10, 10)', '(1, 2)', '(3, 3)'], r'\(k_0\) multiplies \(x_0, x_1, x_2\) (one per output) and \(k_1\) multiplies \(x_1, x_2, x_3\). Shared weights add up their gradients: \((1+2+3,\ 2+3+4) = (6, 9)\).'),
  Q(['ch10', 'ch11'], 'multi', r'A causal model has 4 heads and processes \(T = 8\) tokens. How many unmasked attention weights does one layer compute in total?',
    ['144', '256', '36', '64'], r'Each head has \(1+2+\dots+8 = 36\) allowed (row, column) pairs; 4 heads give 144. (256 counts the masked ones too.)'),
  Q(['ch6', 'ch12'], 'multi', r'A 2D vector \((3, 4)\) goes through RMSNorm (\(\gamma = 1\)) and then a RoPE rotation by 90°. What comes out?',
    ['about (−1.131, 0.849)', 'about (0.849, 1.131)', '(−4, 3)', 'about (1.131, −0.849)'],
    r'RMSNorm: divide by \(\sqrt{(9+16)/2}\approx3.536\) to get \((0.849, 1.131)\). Rotating \((x, y)\) by 90° gives \((-y, x) = (-1.131, 0.849)\). The rotation keeps the length.'),
]

T2_CODE = [
  code('deep-learning-t2a', 'single', ['ch8'], '2D convolution of an image',
   r'''<p>Write <code>conv2d(img, k)</code>: the valid deep-learning convolution (no flip, no padding, stride 1) of a 2D array <code>img</code> of shape <code>(H, W)</code> with a kernel <code>k</code> of shape <code>(kh, kw)</code>. Output shape \((H-k_h+1,\ W-k_w+1)\), with entry \((i, j)\) equal to \(\sum_{a,b} k_{ab}\,\text{img}_{i+a,\,j+b}\).</p>''',
   '''
import numpy as np

def conv2d(img, k):
    pass
''', '''
import numpy as np

def conv2d(img, k):
    img = np.asarray(img, dtype=float); k = np.asarray(k, dtype=float)
    kh, kw = k.shape
    H, W = img.shape
    out = np.zeros((H - kh + 1, W - kw + 1))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = np.sum(img[i:i + kh, j:j + kw] * k)
    return out
''',
   [('shape', '''import numpy as np
r = conv2d(np.zeros((6, 5)), np.ones((3, 2)))
assert np.shape(r) == (4, 4), f"(6-3+1, 5-2+1) = (4, 4), got {np.shape(r)}"'''),
    ('vertical edge detector', '''import numpy as np
img = np.array([[0, 0, 1, 1]] * 3, dtype=float)
r = conv2d(img, np.array([[-1.0, 1.0]]))
assert np.allclose(r, [[0, 1, 0]] * 3), f"the kernel [-1, 1] should fire at the step: got {r}"'''),
    ('random check, no flip', '''import numpy as np
rng = np.random.default_rng(0); img = rng.standard_normal((5, 6)); k = rng.standard_normal((2, 3))
r = conv2d(img, k)
assert np.isclose(r[1, 2], np.sum(img[1:3, 2:5] * k)), "entry (i, j) is sum(img[i:i+kh, j:j+kw] * k), without flipping k"
assert np.isclose(r[3, 3], np.sum(img[3:5, 3:6] * k))''')]),
  code('deep-learning-t2b', 'multi', ['ch3', 'ch4'], 'Gradients of a softmax regression layer',
   r'''<p>A linear classifier: logits \(Z = XW + b\) (<code>X</code> \((N, d)\), <code>W</code> \((d, K)\), <code>b</code> \((K,)\)), softmax, mean cross-entropy with integer labels <code>y</code>. Write <code>grads(X, W, b, y)</code> returning <code>(loss, dW, db)</code>.</p>
<p>Use chapter 3's result \(\partial L/\partial Z = (P - Y)/N\) and chapter 4's layer rules.</p>''',
   '''
import numpy as np

def grads(X, W, b, y):
    pass
''', '''
import numpy as np

def grads(X, W, b, y):
    N = X.shape[0]
    Z = X @ W + b
    Z = Z - Z.max(axis=1, keepdims=True)
    P = np.exp(Z); P = P / P.sum(axis=1, keepdims=True)
    loss = -np.mean(np.log(P[np.arange(N), y]))
    G = P.copy(); G[np.arange(N), y] -= 1; G /= N
    return float(loss), X.T @ G, G.sum(axis=0)
''',
   [('shapes', '''import numpy as np
rng = np.random.default_rng(0)
L, dW, db = grads(rng.standard_normal((7, 4)), rng.standard_normal((4, 3)), np.zeros(3), rng.integers(0, 3, 7))
assert np.shape(dW) == (4, 3) and np.shape(db) == (3,), f"dW should be (4, 3) and db (3,), got {np.shape(dW)}, {np.shape(db)}"'''),
    ('zero weights', '''import numpy as np
X = np.array([[1.0, 2.0], [3.0, -1.0]]); y = np.array([0, 1])
L, dW, db = grads(X, np.zeros((2, 2)), np.zeros(2), y)
assert abs(L - np.log(2)) < 1e-12, f"uniform over 2 classes: loss ln 2, got {L}"
assert np.allclose(db, [0, 0]) and np.allclose(dW, [[0.5, -0.5], [-0.75, 0.75]]), f"got dW = {dW}, db = {db}"'''),
    ('matches finite differences', '''import numpy as np
rng = np.random.default_rng(1); X = rng.standard_normal((5, 3)); W = rng.standard_normal((3, 4)); b = rng.standard_normal(4); y = np.array([0, 3, 1, 1, 2])
L, dW, db = grads(X, W, b, y); h = 1e-6
num = np.zeros_like(W)
for i in range(3):
    for j in range(4):
        Wp = W.copy(); Wp[i, j] += h; Wm = W.copy(); Wm[i, j] -= h
        num[i, j] = (grads(X, Wp, b, y)[0] - grads(X, Wm, b, y)[0]) / (2 * h)
assert np.allclose(dW, num, atol=1e-6), f"dW doesn't match the numerical gradient"
numb = np.array([(grads(X, W, b + h * np.eye(4)[j], y)[0] - grads(X, W, b - h * np.eye(4)[j], y)[0]) / (2 * h) for j in range(4)])
assert np.allclose(db, numb, atol=1e-6), "db doesn't match the numerical gradient"''')]),
]

# =====================================================================================================
T3_Q = [
  Q(['ch1'], 'single', r'In code, \(H = \mathrm{ReLU}(XW_1 + \mathbf{b}_1)\) with \(W_1\) of shape 20 × 64. How many hidden neurons are there?',
    ['64', '20', '1280', '84'], r'In the \(XW\) convention the columns of \(W_1\) are the neurons: 64 of them, each with 20 input weights.'),
  Q(['ch2'], 'single', r'Using \(\Phi(3)\approx0.99865\), what is \(\mathrm{GELU}(3) = 3\,\Phi(3)\)?',
    ['about 2.996', '3', 'about 0.999', 'about 2.5'], r'\(3\cdot0.99865\approx2.996\). For large positive inputs GELU is almost the identity, like ReLU.'),
  Q(['ch2'], 'single', r'After initialization, a large fraction of a network’s ReLU units are dead. Which setting most likely caused it?',
    ['Large negative biases', 'Biases initialized to zero', 'He initialization', 'Using a small learning rate'],
    r'A large negative bias pushes the pre-activation below 0 for every input, so the unit outputs 0 and gets zero gradient. (A very large learning rate can also kill units during training.)'),
  Q(['ch3'], 'single', r'The model puts probability 0.1 on the correct class. What is the cross-entropy loss?',
    ['about 2.303', '0.1', '0.9', '1'], r'\(-\ln 0.1 = \ln 10 \approx 2.303\).'),
  Q(['ch3'], 'single', r'What is \(\mathrm{softmax}(5, 5, 6)\)?',
    ['about (0.212, 0.212, 0.576)', '(5/16, 5/16, 6/16)', '(0, 0, 1)', '(1/3, 1/3, 1/3)'],
    r'Subtract 5: same as \(\mathrm{softmax}(0, 0, 1) = (1, 1, e)/(2+e) \approx (0.212, 0.212, 0.576)\). Probabilities are not proportional to the logits.'),
  Q(['ch4'], 'single', r'\(y = wx + b\), \(L = \tfrac12(y - t)^2\), with \(w = 2\), \(b = 1\), \(x = 3\), \(t = 4\). What is \(\partial L/\partial w\)?',
    ['9', '3', '7', '27'], r'\(y = 7\), \(\partial L/\partial y = y - t = 3\), \(\partial L/\partial w = 3\cdot x = 9\) (and \(\partial L/\partial b = 3\)).'),
  Q(['ch5'], 'single', r'\(z = \sum_{i=1}^{200} w_ix_i\), weights with mean 0 and variance 0.02, independent inputs with \(\mathbb{E}[x^2] = 0.5\). What is \(\mathrm{Var}(z)\)?',
    ['2', '0.01', '200', '4'], r'\(n\,\mathrm{Var}(w)\,\mathbb{E}[x^2] = 200\cdot0.02\cdot0.5 = 2\).'),
  Q(['ch6'], 'single', r'A feature has the value 4 for every example in a batch. What does batch norm produce for it before \(\gamma\) and \(\beta\)?',
    ['0 for every example', '1 for every example', '4 for every example', 'It divides by zero and gives NaN'],
    r'Mean 4, variance 0: \((4-4)/\sqrt{0+\varepsilon} = 0\). The \(\varepsilon\) is what prevents a division by zero. After \(\gamma, \beta\) the output is just \(\beta\).'),
  Q(['ch7'], 'single', r'A plain 10-layer chain has slope 2 at every layer (scalar picture). By what factor is the gradient at layer 1 scaled?',
    ['1024', '20', '2', '512'], r'\(2^{10} = 1024\): exploding instead of vanishing. Products are unforgiving in both directions.'),
  Q(['ch8'], 'single', r'Written as a matrix, a valid convolution with a length-3 kernel on length-10 signals has how many possibly nonzero entries?',
    ['24', '30', '100', '3'], r'It is \(8\times10\) (8 outputs), and each row holds the 3 kernel weights: \(8\cdot3 = 24\) entries, but only 3 distinct parameters.'),
  Q(['ch9'], 'single', r'What is the cosine similarity of \((1, 0, 1)\) and \((0, 1, 1)\)?',
    ['0.5', '1', '0', '0.707'], r'Dot product 1, lengths \(\sqrt{2}\) each: \(1/2 = 0.5\), an angle of 60°.'),
  Q(['ch10'], 'single', r'A row of attention scores is \((1, 1, 1, 1)\). What are the weights?',
    ['(0.25, 0.25, 0.25, 0.25)', '(1, 1, 1, 1)', '(1, 0, 0, 0)', '(0.1, 0.2, 0.3, 0.4)'], r'Equal scores give equal weights; they must sum to 1. The output is then the plain average of the values.'),
  Q(['ch11'], 'single', r'GPT-2 small has \(d = 768\) and 12 heads. What is the head size?',
    ['64', '768', '12', '9216'], r'\(768/12 = 64\).'),
  Q(['ch12'], 'single', r'In RoPE with \(\theta = 20°\) per position, a query is at position 7 and a key at position 4. Which relative rotation \(R((n-m)\theta)\) appears in their score?',
    ['R(−60°)', 'R(60°)', 'R(220°)', 'R(140°)'], r'\(\mathbf{q}_m\cdot\mathbf{k}_n = \mathbf{q}^\top R((n-m)\theta)\mathbf{k}\) with \(n - m = 4 - 7 = -3\): \(R(-60°)\).'),
  Q(['ch12'], 'single', r'Sinusoidal positional encodings with \(d = 512\) (256 sin/cos pairs). What is \(\mathbf{p}_{\text{pos}}\cdot\mathbf{p}_{\text{pos}}\) for any position?',
    ['256', '512', '1', '0'], r'Each pair contributes \(\sin^2 + \cos^2 = 1\), and there are 256 pairs.'),
  Q(['ch1', 'ch11'], 'multi', r'A transformer MLP has \(d = 512\), hidden width \(4d\), and biases on both layers. How many parameters?',
    ['2,099,712', '2,097,152', '1,050,624', '4,196,352'], r'\(512\cdot2048 + 2048 + 2048\cdot512 + 512 = 2{,}099{,}712\). (2,097,152 is \(8d^2\) without biases.)'),
  Q(['ch9', 'ch3'], 'multi', r'Final vector \(\mathbf{h} = (1, 2)\). Token embeddings (tied unembedding) are \((1, 0)\), \((0, 1)\), \((1, 1)\). What probability does the third token get?',
    ['about 0.665', 'about 0.333', 'about 0.245', '0.5'], r'Logits are dot products: \((1, 2, 3)\). \(\mathrm{softmax}(1, 2, 3)\approx(0.090, 0.245, 0.665)\).'),
  Q(['ch2', 'ch4'], 'multi', r'A chain of 3 sigmoid neurons, each with weight 1 and pre-activation 0. By what factor do the activations’ slopes scale the gradient from the last to the first?',
    ['0.015625', '0.25', '0.75', '0.125'], r"Each sigmoid contributes \(\sigma'(0) = 0.25\), each weight 1: \(0.25^3 = 0.015625\). Already 64× smaller after three layers."),
  Q(['ch10', 'ch12'], 'multi', r'RoPE with \(\theta = 60°\) per position, no other scaling. A query \((1, 0)\) at position 5 attends to two keys, both \((1, 0)\), at positions 2 and 4. What weight goes to the key at position 4?',
    ['about 0.818', 'about 0.182', '0.5', '1'], r'Scores are \(\cos((n-m)\cdot60°)\): position 2 gives \(\cos(-180°) = -1\), position 4 gives \(\cos(-60°) = 0.5\). \(\mathrm{softmax}(-1, 0.5)\approx(0.182, 0.818)\).'),
  Q(['ch5', 'ch6'], 'multi', r'Every weight of the layer feeding a layer norm is multiplied by 10 (no biases, \(\varepsilon\) ignored). What happens to the layer norm’s output?',
    ['Nothing: layer norm removes the overall scale', 'It is multiplied by 10', 'It is multiplied by 100', 'It becomes zero'],
    r'Each row is scaled by 10, so its mean and standard deviation scale by 10 too, and \((x-\mu)/\sigma\) is unchanged. This is why normalized networks are less sensitive to initialization scale.'),
]

T3_CODE = [
  code('deep-learning-t3a', 'single', ['ch6'], 'RMSNorm',
   r'''<p>Write <code>rms_norm(X, gamma, eps=1e-6)</code>: for each row \(\mathbf{x}\) of <code>X</code> (shape <code>(N, d)</code>), return \(\gamma\odot\mathbf{x}/\sqrt{\mathrm{mean}(\mathbf{x}^2) + \varepsilon}\). No mean is subtracted.</p>''',
   '''
import numpy as np

def rms_norm(X, gamma, eps=1e-6):
    pass
''', '''
import numpy as np

def rms_norm(X, gamma, eps=1e-6):
    return gamma * X / np.sqrt(np.mean(X ** 2, axis=1, keepdims=True) + eps)
''',
   [('example', '''import numpy as np
r = rms_norm(np.array([[3.0, 4.0]]), np.ones(2), eps=0)
assert np.allclose(r, [[0.848528, 1.131371]], atol=1e-5), f"RMS of (3, 4) is 3.536; got {r}"'''),
    ('rows have RMS 1, signs kept', '''import numpy as np
X = np.random.default_rng(0).standard_normal((4, 10)) * 5 + 2
r = rms_norm(X, np.ones(10))
assert np.allclose(np.sqrt(np.mean(r ** 2, axis=1)), 1, atol=1e-6) and np.all(np.sign(r) == np.sign(X)), "each row should have RMS 1 and keep its signs"'''),
    ('gamma per feature', '''import numpy as np
r = rms_norm(np.array([[1.0, -1.0]]), np.array([2.0, 3.0]), eps=0)
assert np.allclose(r, [[2.0, -3.0]]), f"got {r}"''')]),
  code('deep-learning-t3b', 'multi', ['ch6', 'ch7', 'ch10', 'ch11'], 'A pre-norm transformer block',
   r'''<p>Write <code>block(X, Wq, Wk, Wv, Wo, W1, W2)</code> for a single-head, causal, pre-norm transformer block on <code>X</code> of shape <code>(T, d)</code>:</p>
<ol><li>\(A = \mathrm{LN}(X)\), where LN normalizes each row to mean 0 and variance 1 (<code>eps = 1e-5</code>, no \(\gamma, \beta\)).</li>
<li>\(X \leftarrow X + \mathrm{Attn}(AW_q, AW_k, AW_v)\,W_o\), with causal scaled dot-product attention (scale \(1/\sqrt{d} \), since the head has the full width).</li>
<li>\(X \leftarrow X + \mathrm{ReLU}(\mathrm{LN}(X)\,W_1)\,W_2\).</li></ol>
<p>Return the new <code>X</code>. Shapes: <code>Wq, Wk, Wv, Wo</code> are <code>(d, d)</code>, <code>W1</code> is <code>(d, 4d)</code>, <code>W2</code> is <code>(4d, d)</code>.</p>''',
   '''
import numpy as np

def block(X, Wq, Wk, Wv, Wo, W1, W2):
    pass
''', '''
import numpy as np

def ln(X, eps=1e-5):
    return (X - X.mean(axis=1, keepdims=True)) / np.sqrt(X.var(axis=1, keepdims=True) + eps)

def block(X, Wq, Wk, Wv, Wo, W1, W2):
    T, d = X.shape
    A = ln(X)
    Q, K, V = A @ Wq, A @ Wk, A @ Wv
    S = Q @ K.T / np.sqrt(d)
    S = np.where(np.triu(np.ones((T, T), dtype=bool), k=1), -np.inf, S)
    S = S - S.max(axis=1, keepdims=True)
    P = np.exp(S); P = P / P.sum(axis=1, keepdims=True)
    X = X + (P @ V) @ Wo
    X = X + np.maximum(0, ln(X) @ W1) @ W2
    return X
''',
   [('zero output weights give the identity', '''import numpy as np
rng = np.random.default_rng(0); T, d = 5, 4
X = rng.standard_normal((T, d)); Wq, Wk, Wv = rng.standard_normal((3, d, d))
r = block(X, Wq, Wk, Wv, np.zeros((d, d)), rng.standard_normal((d, 4 * d)), np.zeros((4 * d, d)))
assert np.shape(r) == (T, d) and np.allclose(r, X), "with Wo = 0 and W2 = 0 both residual branches add nothing"'''),
    ('first token attends only to itself', '''import numpy as np
rng = np.random.default_rng(1); T, d = 4, 4
X = rng.standard_normal((T, d)); I = np.eye(d); Z1 = np.zeros((d, 4 * d)); Z2 = np.zeros((4 * d, d))
r = block(X, rng.standard_normal((d, d)), rng.standard_normal((d, d)), I, I, Z1, Z2)
A0 = (X[0] - X[0].mean()) / np.sqrt(X[0].var() + 1e-5)
assert np.allclose(r[0], X[0] + A0), "token 0 can only see itself, so it adds its own normalized vector (Wv = Wo = I)"'''),
    ('causal: the future cannot change the past', '''import numpy as np
rng = np.random.default_rng(2); T, d = 6, 8
X = rng.standard_normal((T, d)); W = [rng.standard_normal((d, d)) / 3 for _ in range(4)]; W1 = rng.standard_normal((d, 4 * d)) / 3; W2 = rng.standard_normal((4 * d, d)) / 3
r1 = block(X, *W, W1, W2); X2 = X.copy(); X2[4:] += 5.0; r2 = block(X2, *W, W1, W2)
assert np.allclose(r1[:4], r2[:4]), "changing tokens 4 and 5 must not change outputs 0-3"
assert not np.allclose(r1[4:], r2[4:]), "outputs 4-5 should change"'''),
    ('MLP branch uses layer norm then ReLU', '''import numpy as np
X = np.array([[1.0, 3.0], [2.0, 2.5]]); Z = np.zeros((2, 2))
W1 = np.array([[1.0, 0, 0, 0], [0, 1.0, 0, 0]]); W2 = np.vstack([np.eye(2), np.zeros((2, 2))])
r = block(X, Z, Z, Z, Z, W1, W2)
n = lambda v: (v - v.mean()) / np.sqrt(v.var() + 1e-5)
assert np.allclose(r[0], X[0] + np.maximum(0, n(X[0]))) and np.allclose(r[1], X[1] + np.maximum(0, n(X[1]))), f"got {r}"''')]),
]

TESTS = [
  dict(title='Final test 1', minutes=50, questions=T1_Q, code=T1_CODE),
  dict(title='Final test 2', minutes=50, questions=T2_Q, code=T2_CODE),
  dict(title='Final test 3', minutes=50, questions=T3_Q, code=T3_CODE),
]
