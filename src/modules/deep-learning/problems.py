"""Chapter coding problems for Module 6 (Deep Learning & Transformer Math). numpy only."""
P = []
def prob(id, ch, title, prompt, starter, solution, tests):
    P.append(dict(id=id, ch=ch, title=title, prompt=prompt, starter=starter.strip('\n') + '\n', solution=solution.strip('\n') + '\n',
                  tests=[dict(name=n, code=c.strip('\n')) for n, c in tests]))

# ---------------- Chapter 1 ----------------
prob('deep-learning-ch1a', 'ch1', 'Forward pass of an MLP, and counting its parameters',
 r'''<p>Use the batched convention: <code>X</code> has one example per row (shape <code>(N, d)</code>), <code>W1</code> is <code>(d, h)</code>, <code>b1</code> is <code>(h,)</code>, <code>W2</code> is <code>(h, k)</code>, <code>b2</code> is <code>(k,)</code>.</p>
<ul><li><code>mlp_forward(X, W1, b1, W2, b2)</code> returns \(\mathrm{ReLU}(XW_1 + b_1)\,W_2 + b_2\), shape <code>(N, k)</code>.</li>
<li><code>count_params(sizes)</code> takes layer sizes like <code>[784, 16, 16, 10]</code> and returns the total number of weights plus biases of the dense network.</li></ul>''',
'''
import numpy as np

def mlp_forward(X, W1, b1, W2, b2):
    pass

def count_params(sizes):
    pass
''', '''
import numpy as np

def mlp_forward(X, W1, b1, W2, b2):
    H = np.maximum(0, X @ W1 + b1)
    return H @ W2 + b2

def count_params(sizes):
    return sum(a * b + b for a, b in zip(sizes[:-1], sizes[1:]))
''',
[('worked example', '''import numpy as np
X = np.array([[1.0, 2.0]])
W1 = np.array([[1.0, -1.0], [2.0, 0.0]]).T   # math W1 has neurons as rows; code uses its transpose
out = mlp_forward(X, W1, np.array([0.0, -1.0]), np.array([[1.0], [1.0]]), np.array([0.5]))
assert np.allclose(out, [[1.5]]), f"expected [[1.5]], got {out}"'''),
 ('batch shape', '''import numpy as np
rng = np.random.default_rng(0)
X = rng.standard_normal((7, 3)); out = mlp_forward(X, rng.standard_normal((3, 5)), np.zeros(5), rng.standard_normal((5, 2)), np.zeros(2))
assert np.shape(out) == (7, 2), f"output shape should be (7, 2), got {np.shape(out)}"'''),
 ('ReLU really clips', '''import numpy as np
X = np.array([[1.0], [-1.0]])
out = mlp_forward(X, np.array([[1.0]]), np.array([0.0]), np.array([[1.0]]), np.array([0.0]))
assert np.allclose(out, [[1.0], [0.0]]), f"ReLU(-1) should be 0, got {out.ravel()}"'''),
 ('digit network size', 'r = count_params([784, 16, 16, 10])\nassert r == 13002, f"expected 13002, got {r}"'),
 ('one layer', 'r = count_params([3, 5])\nassert r == 20, f"3 -> 5 has 15 weights + 5 biases = 20, got {r}"')])

# ---------------- Chapter 2 ----------------
prob('deep-learning-ch2a', 'ch2', 'Activations and their slopes',
 r'''<p>Write these for numpy arrays (they must work entry by entry on arrays of any shape):</p>
<ul><li><code>relu(z)</code> and <code>relu_grad(z)</code> (slope 1 where \(z\gt0\), else 0).</li>
<li><code>sigmoid(z)</code> and <code>sigmoid_grad(z)</code> \(=\sigma(z)(1-\sigma(z))\). Make <code>sigmoid</code> safe for huge inputs: <code>sigmoid(np.array([-1000., 1000.]))</code> must give <code>[0, 1]</code> with no <code>nan</code>. <i>Hint:</i> <code>np.exp(-np.logaddexp(0, -z))</code>, or treat negative <code>z</code> as \(e^{z}/(1+e^{z})\).</li>
<li><code>tanh_grad(z)</code> \(=1-\tanh^2 z\).</li>
<li><code>dead_fraction(Z)</code>: given a matrix of ReLU pre-activations (rows = examples, columns = neurons), the fraction of <em>neurons</em> that are \(\le 0\) for every example (dead ReLUs).</li></ul>''',
'''
import numpy as np

def relu(z):
    pass

def relu_grad(z):
    pass

def sigmoid(z):
    pass

def sigmoid_grad(z):
    pass

def tanh_grad(z):
    pass

def dead_fraction(Z):
    pass
''', '''
import numpy as np

def relu(z):
    return np.maximum(0, z)

def relu_grad(z):
    return (np.asarray(z) > 0).astype(float)

def sigmoid(z):
    return np.exp(-np.logaddexp(0, -np.asarray(z, dtype=float)))

def sigmoid_grad(z):
    s = sigmoid(z)
    return s * (1 - s)

def tanh_grad(z):
    return 1 - np.tanh(z) ** 2

def dead_fraction(Z):
    return float(np.mean(np.all(np.asarray(Z) <= 0, axis=0)))
''',
[('relu and its slope', '''import numpy as np
z = np.array([-2.0, 0.0, 3.0])
assert np.allclose(relu(z), [0, 0, 3]), f"relu gave {relu(z)}"
assert np.allclose(relu_grad(z), [0, 0, 1]), f"relu_grad gave {relu_grad(z)} (use slope 0 at exactly 0)"'''),
 ('sigmoid values', '''import numpy as np
r = sigmoid(np.array([0.0, 2.0]))
assert np.allclose(r, [0.5, 0.880797], atol=1e-5), f"sigmoid([0, 2]) gave {r}"'''),
 ('sigmoid is safe for huge inputs', '''import numpy as np, warnings
with warnings.catch_warnings():
    warnings.simplefilter("error")
    r = sigmoid(np.array([-1000.0, 1000.0]))
assert np.allclose(r, [0, 1]) and not np.any(np.isnan(r)), f"sigmoid([-1000, 1000]) gave {r}"'''),
 ('slopes at 0', '''import numpy as np
assert np.isclose(sigmoid_grad(np.array([0.0]))[0], 0.25), "sigmoid'(0) should be 0.25"
assert np.isclose(tanh_grad(np.array([0.0]))[0], 1.0), "tanh'(0) should be 1"
assert np.isclose(tanh_grad(np.array([2.0]))[0], 0.0706508, atol=1e-6), "tanh'(2) should be about 0.0707"'''),
 ('works on matrices', '''import numpy as np
Z = np.array([[1.0, -1.0], [-3.0, 2.0]])
assert np.shape(sigmoid_grad(Z)) == (2, 2) and np.shape(relu_grad(Z)) == (2, 2), "keep the input shape"'''),
 ('dead neurons', '''import numpy as np
Z = np.array([[1.0, -1.0, -2.0, 0.0], [-0.5, -3.0, 4.0, -1.0], [-1.0, -0.1, -1.0, 0.0]])
r = dead_fraction(Z)
assert np.isclose(r, 0.5), f"neurons 2 and 4 are never positive, so 2/4 = 0.5; got {r}"''')])

# ---------------- Chapter 3 ----------------
prob('deep-learning-ch3a', 'ch3', 'Stable softmax, cross-entropy and its gradient',
 r'''<p><code>Z</code> is a batch of logits, shape <code>(N, K)</code>; <code>y</code> is an integer array of the correct classes, shape <code>(N,)</code>.</p>
<ul><li><code>softmax(Z)</code>: row-wise softmax. Subtract each row's max first so that logits like 1000 don't overflow.</li>
<li><code>cross_entropy(Z, y)</code>: the <em>mean</em> over the batch of \(-\log p_{y}\). Compute it stably as \(\log\sum_j e^{z_j} - z_y\) (again subtracting the max).</li>
<li><code>ce_grad(Z, y)</code>: the gradient of that mean loss with respect to <code>Z</code>, which is \((P - Y)/N\) with \(Y\) the one-hot targets.</li></ul>''',
'''
import numpy as np

def softmax(Z):
    pass

def cross_entropy(Z, y):
    pass

def ce_grad(Z, y):
    pass
''', '''
import numpy as np

def softmax(Z):
    Z = np.asarray(Z, dtype=float)
    E = np.exp(Z - Z.max(axis=1, keepdims=True))
    return E / E.sum(axis=1, keepdims=True)

def cross_entropy(Z, y):
    Z = np.asarray(Z, dtype=float)
    m = Z.max(axis=1, keepdims=True)
    lse = (m + np.log(np.exp(Z - m).sum(axis=1, keepdims=True))).ravel()
    return float(np.mean(lse - Z[np.arange(len(y)), y]))

def ce_grad(Z, y):
    P = softmax(Z)
    P[np.arange(len(y)), y] -= 1
    return P / len(y)
''',
[('worked example', '''import numpy as np
p = softmax(np.array([[2.0, 1.0, 0.0]]))
assert np.allclose(p, [[0.665241, 0.244728, 0.090031]], atol=1e-5), f"got {p}"
L = cross_entropy(np.array([[2.0, 1.0, 0.0]]), np.array([0]))
assert abs(L - 0.407606) < 1e-5, f"loss should be about 0.4076, got {L}"'''),
 ('rows sum to 1', '''import numpy as np
P = softmax(np.random.default_rng(1).standard_normal((5, 7)))
assert np.allclose(P.sum(axis=1), 1), "each row should sum to 1"'''),
 ('huge logits', '''import numpy as np, warnings
with warnings.catch_warnings():
    warnings.simplefilter("error")
    p = softmax(np.array([[1000.0, 1000.0 + np.log(3)]]))
    L = cross_entropy(np.array([[1000.0, 0.0]]), np.array([1]))
assert np.allclose(p, [[0.25, 0.75]]), f"softmax([1000, 1000+ln3]) should be [0.25, 0.75], got {p}"
assert abs(L - 1000) < 1e-6, f"loss should be 1000 (probability e^-1000), got {L}"'''),
 ('uniform loss is ln K', '''import numpy as np
L = cross_entropy(np.zeros((4, 27)), np.array([0, 5, 9, 26]))
assert abs(L - np.log(27)) < 1e-9, f"uniform over 27 classes should give ln 27 = 3.2958, got {L}"'''),
 ('gradient = (P - Y)/N, checked numerically', '''import numpy as np
rng = np.random.default_rng(2); Z = rng.standard_normal((3, 4)); y = np.array([1, 0, 3])
G = ce_grad(Z, y); num = np.zeros_like(Z); h = 1e-6
for i in range(3):
    for j in range(4):
        Zp = Z.copy(); Zp[i, j] += h; Zm = Z.copy(); Zm[i, j] -= h
        num[i, j] = (cross_entropy(Zp, y) - cross_entropy(Zm, y)) / (2 * h)
assert np.shape(G) == (3, 4) and np.allclose(G, num, atol=1e-6), f"analytic gradient doesn't match finite differences:\\n{G}\\nvs\\n{num}"''')])

# ---------------- Chapter 4 ----------------
prob('deep-learning-ch4a', 'ch4', 'Backprop through a 2-layer network',
 r'''<p>The network: \(Z_1 = XW_1 + b_1\), \(H = \mathrm{ReLU}(Z_1)\), \(\hat y = HW_2 + b_2\), with loss \(L = \frac{1}{2N}\sum_{k}(\hat y_k - y_k)^2\) (mean over the batch of half the squared error). Shapes: <code>X</code> \((N, d)\), <code>W1</code> \((d, h)\), <code>b1</code> \((h,)\), <code>W2</code> \((h, 1)\), <code>b2</code> \((1,)\), <code>y</code> \((N, 1)\).</p>
<p>Write <code>forward_backward(X, y, W1, b1, W2, b2)</code> returning <code>(L, grads)</code>, where <code>grads</code> is a dict with keys <code>'W1', 'b1', 'W2', 'b2'</code>, each with the same shape as its parameter. The tests check your gradients against finite differences.</p>
<p><i>Recipe:</i> \(\partial L/\partial\hat y = (\hat y - y)/N\); then \(\partial W_2 = H^\top(\cdot)\), \(\partial b_2\) = column sums, \(\partial H = (\cdot)W_2^\top\), zero it where \(Z_1\le0\), and repeat for layer 1.</p>''',
'''
import numpy as np

def forward_backward(X, y, W1, b1, W2, b2):
    N = X.shape[0]
    Z1 = X @ W1 + b1
    H = np.maximum(0, Z1)
    yhat = H @ W2 + b2
    L = 0.5 * np.mean((yhat - y) ** 2)
    grads = {}
    # your backward pass here
    return L, grads
''', '''
import numpy as np

def forward_backward(X, y, W1, b1, W2, b2):
    N = X.shape[0]
    Z1 = X @ W1 + b1
    H = np.maximum(0, Z1)
    yhat = H @ W2 + b2
    L = 0.5 * np.mean((yhat - y) ** 2)
    dy = (yhat - y) / N
    dW2 = H.T @ dy
    db2 = dy.sum(axis=0)
    dH = dy @ W2.T
    dZ1 = dH * (Z1 > 0)
    dW1 = X.T @ dZ1
    db1 = dZ1.sum(axis=0)
    return L, {'W1': dW1, 'b1': db1, 'W2': dW2, 'b2': db2}
''',
[('worked example (one input)', '''import numpy as np
X = np.array([[1.0, 2.0]]); y = np.array([[1.0]])
W1 = np.array([[1.0, -1.0], [0.5, 1.0]]).T; b1 = np.array([2.0, 0.0]); W2 = np.array([[2.0], [-1.0]]); b2 = np.array([0.5])
L, g = forward_backward(X, y, W1, b1, W2, b2)
assert abs(L - 0.5) < 1e-12, f"loss should be 0.5, got {L}"
assert set(g) == {'W1', 'b1', 'W2', 'b2'}, f"grads needs keys W1, b1, W2, b2; got {sorted(g)}"
assert np.allclose(g['W2'], [[-1.0], [-2.5]]) and np.allclose(g['b2'], [-1.0]), f"output-layer grads wrong: {g['W2'].ravel()}, {g['b2']}"
assert np.allclose(g['W1'], np.array([[-2.0, -4.0], [1.0, 2.0]]).T), f"dW1 should be [[-2,-4],[1,2]] transposed, got {g['W1']}"'''),
 ('shapes match the parameters', '''import numpy as np
rng = np.random.default_rng(0)
X = rng.standard_normal((8, 3)); y = rng.standard_normal((8, 1)); W1 = rng.standard_normal((3, 5)); b1 = rng.standard_normal(5); W2 = rng.standard_normal((5, 1)); b2 = np.zeros(1)
L, g = forward_backward(X, y, W1, b1, W2, b2)
for k, p in [('W1', W1), ('b1', b1), ('W2', W2), ('b2', b2)]:
    assert np.shape(g[k]) == p.shape, f"grads['{k}'] has shape {np.shape(g[k])}, expected {p.shape}"'''),
 ('matches finite differences', '''import numpy as np
rng = np.random.default_rng(3)
X = rng.standard_normal((6, 3)); y = rng.standard_normal((6, 1))
P = {'W1': rng.standard_normal((3, 4)), 'b1': rng.standard_normal(4) + 0.3, 'W2': rng.standard_normal((4, 1)), 'b2': rng.standard_normal(1)}
L, g = forward_backward(X, y, P['W1'], P['b1'], P['W2'], P['b2'])
h = 1e-6
for k in P:
    num = np.zeros_like(P[k])
    for idx in np.ndindex(P[k].shape):
        Q = {a: b.copy() for a, b in P.items()}; Q[k][idx] += h; Lp, _ = forward_backward(X, y, Q['W1'], Q['b1'], Q['W2'], Q['b2'])
        Q[k][idx] -= 2 * h; Lm, _ = forward_backward(X, y, Q['W1'], Q['b1'], Q['W2'], Q['b2'])
        num[idx] = (Lp - Lm) / (2 * h)
    assert np.allclose(g[k], num, atol=1e-5), f"grads['{k}'] doesn't match the numerical gradient:\\n{g[k]}\\nvs\\n{num}"''')])

# ---------------- Chapter 5 ----------------
prob('deep-learning-ch5a', 'ch5', 'He initialization keeps the signal alive',
 r'''<ul><li><code>he_init(fan_in, fan_out, rng)</code>: return a <code>(fan_in, fan_out)</code> matrix of normal random numbers with mean 0 and standard deviation \(\surd(2/\text{fan\_in})\). Use the generator you're given, e.g. <code>rng.standard_normal(...)</code>.</li>
<li><code>layer_rms(X, Ws)</code>: push the batch <code>X</code> through the layers \(H \leftarrow \mathrm{ReLU}(HW)\) (no biases) for each <code>W</code> in the list <code>Ws</code>, and return a list with the root-mean-square \(\surd(\mathrm{mean}(H^2))\) of the activations after each layer.</li></ul>
<p>The tests build 30-layer networks and check that He keeps the RMS near its starting value while a fixed small standard deviation makes it vanish.</p>''',
'''
import numpy as np

def he_init(fan_in, fan_out, rng):
    return rng.standard_normal((fan_in, fan_out)) * 0.01

def layer_rms(X, Ws):
    out = []
    return out
''', '''
import numpy as np

def he_init(fan_in, fan_out, rng):
    return rng.standard_normal((fan_in, fan_out)) * np.sqrt(2.0 / fan_in)

def layer_rms(X, Ws):
    H = X
    out = []
    for W in Ws:
        H = np.maximum(0, H @ W)
        out.append(float(np.sqrt(np.mean(H ** 2))))
    return out
''',
[('shape and scale', '''import numpy as np
W = he_init(500, 300, np.random.default_rng(0))
assert np.shape(W) == (500, 300), f"shape should be (500, 300), got {np.shape(W)}"
assert abs(W.std() - np.sqrt(2 / 500)) < 0.002, f"std should be about {np.sqrt(2/500):.4f}, got {W.std():.4f}"
assert abs(W.mean()) < 0.002, "mean should be about 0"'''),
 ('layer_rms by hand', '''import numpy as np
X = np.array([[1.0, -1.0]]); Ws = [np.eye(2), 2 * np.eye(2)]
r = layer_rms(X, Ws)
assert len(r) == 2, f"one value per layer, got {r}"
assert np.allclose(r, [np.sqrt(0.5), np.sqrt(2.0)]), f"expected [0.7071, 1.4142], got {r}"'''),
 ('He keeps 30 ReLU layers alive', '''import numpy as np
rng = np.random.default_rng(1); n = 256
X = rng.standard_normal((64, n))
r = layer_rms(X, [he_init(n, n, rng) for _ in range(30)])
assert 0.3 < r[-1] < 3, f"with He init the RMS after 30 layers should stay near 1, got {r[-1]:.3g}"'''),
 ('std 0.05 vanishes', '''import numpy as np
rng = np.random.default_rng(2); n = 256
X = rng.standard_normal((64, n))
r = layer_rms(X, [rng.standard_normal((n, n)) * 0.05 for _ in range(30)])
assert r[-1] < 1e-5, f"with std 0.05 (factor 256*0.0025/2 = 0.32 per layer) the signal should vanish, got {r[-1]:.3g}"''')])

# ---------------- Chapter 6 ----------------
prob('deep-learning-ch6a', 'ch6', 'Layer norm and batch norm',
 r'''<p><code>X</code> has shape <code>(N, d)</code>: rows are examples, columns are features. <code>gamma</code> and <code>beta</code> have shape <code>(d,)</code>. Use the biased variance (divide by the count, which is numpy's default) and add <code>eps</code> inside the square root.</p>
<ul><li><code>layer_norm(X, gamma, beta, eps=1e-5)</code>: normalize each <b>row</b> over its \(d\) features, then apply \(\gamma\hat x+\beta\).</li>
<li><code>batch_norm(X, gamma, beta, eps=1e-5)</code>: normalize each <b>column</b> over the \(N\) examples (training-mode batch norm), then apply \(\gamma\hat x+\beta\).</li></ul>
<p><i>Hint:</i> <code>X.mean(axis=..., keepdims=True)</code>.</p>''',
'''
import numpy as np

def layer_norm(X, gamma, beta, eps=1e-5):
    pass

def batch_norm(X, gamma, beta, eps=1e-5):
    pass
''', '''
import numpy as np

def layer_norm(X, gamma, beta, eps=1e-5):
    mu = X.mean(axis=1, keepdims=True)
    var = X.var(axis=1, keepdims=True)
    return gamma * (X - mu) / np.sqrt(var + eps) + beta

def batch_norm(X, gamma, beta, eps=1e-5):
    mu = X.mean(axis=0, keepdims=True)
    var = X.var(axis=0, keepdims=True)
    return gamma * (X - mu) / np.sqrt(var + eps) + beta
''',
[('worked example', '''import numpy as np
r = layer_norm(np.array([[2.0, 4.0, 6.0, 8.0]]), np.ones(4), np.zeros(4), eps=0)
assert np.allclose(r, [[-1.341641, -0.447214, 0.447214, 1.341641]], atol=1e-5), f"got {r}"
r2 = layer_norm(np.array([[2.0, 4.0, 6.0, 8.0]]), 2 * np.ones(4), np.ones(4), eps=0)
assert np.allclose(r2, [[-1.683282, 0.105573, 1.894427, 3.683282]], atol=1e-5), f"with gamma=2, beta=1 got {r2}"'''),
 ('layer norm: every row mean 0, std 1', '''import numpy as np
X = np.random.default_rng(0).standard_normal((5, 8)) * 7 + 3
Y = layer_norm(X, np.ones(8), np.zeros(8))
assert np.allclose(Y.mean(axis=1), 0, atol=1e-7) and np.allclose(Y.std(axis=1), 1, atol=1e-4), "each ROW should have mean 0 and std 1"'''),
 ('batch norm: every column mean 0, std 1', '''import numpy as np
X = np.random.default_rng(1).standard_normal((6, 4)) * [1, 10, 100, 0.1] + [0, 5, -50, 2]
Y = batch_norm(X, np.ones(4), np.zeros(4))
assert np.allclose(Y.mean(axis=0), 0, atol=1e-7) and np.allclose(Y.std(axis=0), 1, atol=1e-3), "each COLUMN should have mean 0 and std 1"'''),
 ('batch norm example', '''import numpy as np
Y = batch_norm(np.array([[10.0], [20.0], [30.0]]), np.ones(1), np.zeros(1), eps=0)
assert np.allclose(Y.ravel(), [-1.224745, 0, 1.224745], atol=1e-5), f"got {Y.ravel()}"'''),
 ('gamma and beta are per feature', '''import numpy as np
X = np.array([[1.0, 3.0], [3.0, 1.0]])
Y = layer_norm(X, np.array([1.0, 2.0]), np.array([0.0, 10.0]), eps=0)
assert np.allclose(Y, [[-1, 12], [1, 8]]), f"got {Y}"''')])

# ---------------- Chapter 7 ----------------
prob('deep-learning-ch7a', 'ch7', 'Residual blocks and the identity highway',
 r'''<ul><li><code>residual_mlp(X, blocks)</code>: <code>blocks</code> is a list of tuples <code>(W1, b1, W2, b2)</code>. For each one, update \(X \leftarrow X + \mathrm{ReLU}(XW_1 + b_1)W_2 + b_2\). Return the final <code>X</code>.</li>
<li><code>chain_slope(slopes, residual)</code>: the scalar picture. Given each block's slope \(F_l'\), return the slope of the whole stack: \(\prod_l F_l'\) for a plain network (<code>residual=False</code>), \(\prod_l (1 + F_l')\) for a residual one.</li></ul>''',
'''
import numpy as np

def residual_mlp(X, blocks):
    for W1, b1, W2, b2 in blocks:
        X = np.maximum(0, X @ W1 + b1) @ W2 + b2
    return X

def chain_slope(slopes, residual):
    pass
''', '''
import numpy as np

def residual_mlp(X, blocks):
    for W1, b1, W2, b2 in blocks:
        X = X + np.maximum(0, X @ W1 + b1) @ W2 + b2
    return X

def chain_slope(slopes, residual):
    out = 1.0
    for s in slopes:
        out *= (1 + s) if residual else s
    return out
''',
[('zero blocks give the identity', '''import numpy as np
X = np.random.default_rng(0).standard_normal((3, 4))
blocks = [(np.zeros((4, 8)), np.zeros(8), np.zeros((8, 4)), np.zeros(4))] * 5
assert np.allclose(residual_mlp(X, blocks), X), "blocks that output zero should leave X unchanged"'''),
 ('one block by hand', '''import numpy as np
X = np.array([[1.0, -2.0]])
W1 = np.array([[1.0], [1.0]]); b1 = np.array([0.5]); W2 = np.array([[2.0, 0.0]]); b2 = np.array([0.0, 1.0])
r = residual_mlp(X, [(W1, b1, W2, b2)])
assert np.allclose(r, [[1.0, -1.0]]), f"ReLU(1-2+0.5)=0, so X + [0, 1] = [1, -1]; got {r}"'''),
 ('worked example slopes', '''import numpy as np
w = [-0.5, 0.2, -0.3]
assert abs(chain_slope(w, False) - 0.03) < 1e-12, f"plain: (-0.5)(0.2)(-0.3) = 0.03, got {chain_slope(w, False)}"
assert abs(chain_slope(w, True) - 0.42) < 1e-12, f"residual: 0.5*1.2*0.7 = 0.42, got {chain_slope(w, True)}"'''),
 ('20 layers', '''import numpy as np
assert abs(chain_slope([0.5] * 20, False) - 0.5 ** 20) < 1e-15
assert abs(chain_slope([0.05] * 20, True) - 1.05 ** 20) < 1e-9''')])

# ---------------- Chapter 8 ----------------
prob('deep-learning-ch8a', 'ch8', 'Convolution two ways: sliding window and matrix',
 r'''<ul><li><code>conv1d(x, k)</code>: the valid (no padding, stride 1) deep-learning convolution \(y_i = \sum_j k_j\,x_{i+j}\). Return a numpy array of length \(n - m + 1\).</li>
<li><code>conv_matrix(k, n)</code>: the \((n-m+1)\times n\) matrix \(K\) with \(K\mathbf{x}\) equal to <code>conv1d(x, k)</code> for every length-\(n\) signal <code>x</code>. Row \(i\) holds the kernel starting at column \(i\).</li>
<li><code>out_len(n, m, pad, stride)</code>: \(\lfloor (n + 2p - m)/s\rfloor + 1\).</li></ul>''',
'''
import numpy as np

def conv1d(x, k):
    pass

def conv_matrix(k, n):
    pass

def out_len(n, m, pad, stride):
    pass
''', '''
import numpy as np

def conv1d(x, k):
    x = np.asarray(x, dtype=float); k = np.asarray(k, dtype=float)
    m = len(k)
    return np.array([x[i:i + m] @ k for i in range(len(x) - m + 1)])

def conv_matrix(k, n):
    m = len(k)
    K = np.zeros((n - m + 1, n))
    for i in range(n - m + 1):
        K[i, i:i + m] = k
    return K

def out_len(n, m, pad, stride):
    return (n + 2 * pad - m) // stride + 1
''',
[('worked example', '''import numpy as np
r = conv1d([1, 2, 3, 4, 5], [1, 0, -1])
assert np.allclose(r, [-2, -2, -2]), f"expected [-2, -2, -2], got {r}"
assert np.allclose(conv1d([1, 2, 3, 4, 5], [1/3, 1/3, 1/3]), [2, 3, 4]), "moving average should give [2, 3, 4]"'''),
 ('not flipped', '''import numpy as np
r = conv1d([0, 0, 1, 1, 1], [-1, 1])
assert np.allclose(r, [0, 1, 0, 0]), f"deep-learning convolution does not flip the kernel; expected [0, 1, 0, 0], got {r}"'''),
 ('matrix shape and pattern', '''import numpy as np
K = conv_matrix([1, 0, -1], 5)
assert np.shape(K) == (3, 5), f"shape should be (3, 5), got {np.shape(K)}"
assert np.allclose(K, [[1, 0, -1, 0, 0], [0, 1, 0, -1, 0], [0, 0, 1, 0, -1]]), f"got {K}"'''),
 ('matrix agrees with sliding window', '''import numpy as np
rng = np.random.default_rng(0); x = rng.standard_normal(12); k = rng.standard_normal(4)
assert np.allclose(conv_matrix(k, 12) @ x, conv1d(x, k)), "K @ x should equal conv1d(x, k)"'''),
 ('output sizes', '''assert out_len(10, 3, 0, 1) == 8 and out_len(32, 5, 2, 2) == 16 and out_len(28, 3, 1, 1) == 28, "use (n + 2p - m)//s + 1"''')])

# ---------------- Chapter 9 ----------------
prob('deep-learning-ch9a', 'ch9', 'Embedding lookup, cosine similarity and analogies',
 r'''<p><code>E</code> is an embedding matrix of shape <code>(V, d)</code> and <code>words</code> is a list of the <code>V</code> words, in row order.</p>
<ul><li><code>embed(E, ids)</code>: the embeddings of a list of token ids, shape <code>(len(ids), d)</code>. Do it with a one-hot matrix product <em>or</em> with indexing; both give the same answer.</li>
<li><code>cosine_matrix(E)</code>: the <code>(V, V)</code> matrix of cosine similarities between all pairs of rows. <i>Hint:</i> normalize every row to length 1, then one matrix product.</li>
<li><code>analogy(E, words, a, b, c)</code>: "a is to b as c is to ?". Compute \(\mathbf{v}_b - \mathbf{v}_a + \mathbf{v}_c\) and return the word with the highest cosine similarity to it, <b>excluding</b> a, b and c.</li></ul>''',
'''
import numpy as np

def embed(E, ids):
    pass

def cosine_matrix(E):
    pass

def analogy(E, words, a, b, c):
    pass
''', '''
import numpy as np

def embed(E, ids):
    onehot = np.eye(E.shape[0])[ids]
    return onehot @ E

def cosine_matrix(E):
    U = E / np.linalg.norm(E, axis=1, keepdims=True)
    return U @ U.T

def analogy(E, words, a, b, c):
    idx = {w: i for i, w in enumerate(words)}
    t = E[idx[b]] - E[idx[a]] + E[idx[c]]
    sims = (E @ t) / (np.linalg.norm(E, axis=1) * np.linalg.norm(t))
    best, best_s = None, -np.inf
    for w, s in zip(words, sims):
        if w not in (a, b, c) and s > best_s:
            best, best_s = w, s
    return best
''',
[('lookup', '''import numpy as np
E = np.arange(12.0).reshape(4, 3)
r = embed(E, [2, 0, 2])
assert np.allclose(r, [[6, 7, 8], [0, 1, 2], [6, 7, 8]]), f"rows 2, 0, 2 of E expected, got {r}"'''),
 ('cosine values', '''import numpy as np
C = cosine_matrix(np.array([[1.0, 2.0], [2.0, 1.0], [3.0, 6.0], [0.0, -5.0]]))
assert np.shape(C) == (4, 4), f"shape should be (4, 4), got {np.shape(C)}"
assert np.isclose(C[0, 1], 0.8) and np.isclose(C[0, 2], 1.0), f"cos((1,2),(2,1)) = 0.8 and cos((1,2),(3,6)) = 1; got {C[0,1]:.4f}, {C[0,2]:.4f}"
assert np.allclose(np.diag(C), 1) and np.allclose(C, C.T), "diagonal should be 1 and C symmetric"'''),
 ('worked analogy', '''import numpy as np
words = ['man', 'woman', 'king', 'queen', 'prince', 'apple']
E = np.array([[1, 0], [1, 1], [3, 0], [3, 1.1], [2.8, -0.3], [-1, 2.0]])
r = analogy(E, words, 'man', 'woman', 'king')
assert r == 'queen', f"man : woman :: king : ? should be queen, got {r}"'''),
 ('excludes the inputs', '''import numpy as np
words = ['a', 'b', 'c', 'd']
E = np.array([[1.0, 0.0], [1.0, 0.1], [5.0, 0.0], [0.0, 1.0]])
r = analogy(E, words, 'a', 'b', 'c')
assert r == 'd', f"the nearest vector is c itself, but a, b, c must be excluded; expected d, got {r}"''')])

# ---------------- Chapter 10 ----------------
prob('deep-learning-ch10a', 'ch10', 'Scaled dot-product attention with a causal mask',
 r'''<p>Write <code>attention(Q, K, V, causal=False)</code> for <code>Q</code>, <code>K</code> of shape <code>(T, dk)</code> and <code>V</code> of shape <code>(T, dv)</code>. Return <code>(out, A)</code>: the output \(AV\) (shape <code>(T, dv)</code>) and the weight matrix \(A = \mathrm{softmax}(QK^\top/\surd(d_k))\) (shape <code>(T, T)</code>, softmax over each row).</p>
<p>If <code>causal</code> is true, position \(i\) may only attend to positions \(j\le i\): set the other scores to <code>-np.inf</code> before the softmax (<code>np.triu(np.ones((T, T)), k=1)</code> marks them). Remember to subtract each row's max for stability.</p>''',
'''
import numpy as np

def attention(Q, K, V, causal=False):
    S = Q @ K.T
    A = np.exp(S) / np.exp(S).sum(axis=1, keepdims=True)
    return A @ V, A
''', '''
import numpy as np

def attention(Q, K, V, causal=False):
    T, dk = Q.shape
    S = Q @ K.T / np.sqrt(dk)
    if causal:
        S = np.where(np.triu(np.ones((T, S.shape[1]), dtype=bool), k=1), -np.inf, S)
    S = S - S.max(axis=1, keepdims=True)
    E = np.exp(S)
    A = E / E.sum(axis=1, keepdims=True)
    return A @ V, A
''',
[('worked example (one query)', '''import numpy as np
Q = np.array([[1.0, 1.0]]); K = np.array([[1.0, 0.0], [0.0, 2.0], [-1.0, 0.0]]); V = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])
out, A = attention(Q, K, V)
assert np.allclose(A, [[0.305695, 0.619985, 0.074320]], atol=1e-5), f"weights should be about [0.306, 0.620, 0.074] (did you divide by sqrt(dk)?), got {A}"
assert np.allclose(out, [[0.380015, 0.694305]], atol=1e-5), f"output should be about [0.380, 0.694], got {out}"'''),
 ('rows sum to 1, shapes', '''import numpy as np
rng = np.random.default_rng(0); Q, K = rng.standard_normal((2, 5, 4)); V = rng.standard_normal((5, 3))
out, A = attention(Q, K, V)
assert np.shape(out) == (5, 3) and np.shape(A) == (5, 5), f"shapes {np.shape(out)}, {np.shape(A)}"
assert np.allclose(A.sum(axis=1), 1), "each row of A should sum to 1"'''),
 ('causal mask', '''import numpy as np
rng = np.random.default_rng(1); Q, K = rng.standard_normal((2, 4, 8)); V = rng.standard_normal((4, 2))
out, A = attention(Q, K, V, causal=True)
assert np.allclose(np.triu(A, k=1), 0), f"weights above the diagonal must be 0, got\\n{np.round(A, 3)}"
assert np.allclose(A.sum(axis=1), 1) and np.isclose(A[0, 0], 1), "row 0 can only see itself, so A[0,0] = 1"
assert np.allclose(out[0], V[0]), "the first output must equal the first value"'''),
 ('stable for large scores', '''import numpy as np, warnings
Q = np.array([[100.0, 100.0], [0.0, 0.0]]); K = np.array([[100.0, 100.0], [-100.0, 0.0]]); V = np.eye(2)
with warnings.catch_warnings():
    warnings.simplefilter("error")
    out, A = attention(Q, K, V)
assert not np.any(np.isnan(A)) and np.allclose(A[0], [1, 0]) and np.allclose(A[1], [0.5, 0.5]), f"got {A}"''')])

# ---------------- Chapter 11 ----------------
prob('deep-learning-ch11a', 'ch11', 'Multi-head attention: the reshape and the heads',
 r'''<ul><li><code>split_heads(X, h)</code>: reshape <code>(T, d)</code> to <code>(h, T, d//h)</code>. Head <code>i</code> must get columns <code>i*dk</code> to <code>(i+1)*dk</code> (reshape to <code>(T, h, dk)</code>, then transpose).</li>
<li><code>merge_heads(H)</code>: the inverse, <code>(h, T, dk)</code> to <code>(T, h*dk)</code>.</li>
<li><code>mha(X, Wq, Wk, Wv, Wo, h, causal=True)</code>: compute \(Q=XW_q\), \(K=XW_k\), \(V=XW_v\) (all <code>(d, d)</code> matrices), split each into heads, run scaled dot-product attention in every head (scale by \(1/\surd(d_k)\), causal mask if asked), merge, and multiply by \(W_o\). Return shape <code>(T, d)</code>.</li></ul>
<p><i>Hint:</i> <code>Qh @ Kh.transpose(0, 2, 1)</code> gives all heads' <code>(T, T)</code> score matrices at once.</p>''',
'''
import numpy as np

def split_heads(X, h):
    T, d = X.shape
    return X.reshape(h, T, d // h)

def merge_heads(H):
    h, T, dk = H.shape
    return H.reshape(T, h * dk)

def mha(X, Wq, Wk, Wv, Wo, h, causal=True):
    pass
''', '''
import numpy as np

def split_heads(X, h):
    T, d = X.shape
    return X.reshape(T, h, d // h).transpose(1, 0, 2)

def merge_heads(H):
    h, T, dk = H.shape
    return H.transpose(1, 0, 2).reshape(T, h * dk)

def mha(X, Wq, Wk, Wv, Wo, h, causal=True):
    T, d = X.shape
    Qh, Kh, Vh = (split_heads(X @ W, h) for W in (Wq, Wk, Wv))
    S = Qh @ Kh.transpose(0, 2, 1) / np.sqrt(d // h)
    if causal:
        S = np.where(np.triu(np.ones((T, T), dtype=bool), k=1), -np.inf, S)
    S = S - S.max(axis=-1, keepdims=True)
    A = np.exp(S); A = A / A.sum(axis=-1, keepdims=True)
    return merge_heads(A @ Vh) @ Wo
''',
[('split puts the right columns in each head', '''import numpy as np
X = np.arange(24.0).reshape(3, 8)
H = split_heads(X, 4)
assert np.shape(H) == (4, 3, 2), f"shape should be (4, 3, 2), got {np.shape(H)}"
assert np.allclose(H[1], X[:, 2:4]), f"head 1 should be columns 2:4 of X, got\\n{H[1]}"'''),
 ('merge undoes split', '''import numpy as np
X = np.random.default_rng(0).standard_normal((5, 12))
for h in (1, 2, 3, 4, 6):
    assert np.allclose(merge_heads(split_heads(X, h)), X), f"merge_heads(split_heads(X, {h})) should give X back"'''),
 ('one head = single-head attention', '''import numpy as np
rng = np.random.default_rng(1); T, d = 5, 8
X = rng.standard_normal((T, d)); Wq, Wk, Wv = rng.standard_normal((3, d, d)) / np.sqrt(d)
S = (X @ Wq) @ (X @ Wk).T / np.sqrt(d); S[np.triu_indices(T, 1)] = -np.inf
A = np.exp(S - S.max(1, keepdims=True)); A /= A.sum(1, keepdims=True)
r = mha(X, Wq, Wk, Wv, np.eye(d), 1)
assert np.shape(r) == (T, d) and np.allclose(r, A @ (X @ Wv)), "with h = 1 and Wo = I, mha should equal causal single-head attention"'''),
 ('heads really are separate', '''import numpy as np
rng = np.random.default_rng(2); T, d, h = 4, 6, 2
X = rng.standard_normal((T, d)); Wq, Wk, Wv = rng.standard_normal((3, d, d))
full = mha(X, Wq, Wk, Wv, np.eye(d), h, causal=False)
def one(cols):
    q, k, v = (X @ Wq)[:, cols], (X @ Wk)[:, cols], (X @ Wv)[:, cols]
    S = q @ k.T / np.sqrt(q.shape[1]); A = np.exp(S - S.max(1, keepdims=True)); A /= A.sum(1, keepdims=True)
    return A @ v
ref = np.hstack([one(slice(0, 3)), one(slice(3, 6))])
assert np.allclose(full, ref), "each head must attend using only its own 3 columns, scaled by 1/sqrt(3)"''')])

# ---------------- Chapter 12 ----------------
prob('deep-learning-ch12a', 'ch12', 'RoPE and sinusoidal encodings',
 r'''<ul><li><code>rope(X, base=10000.0)</code>: <code>X</code> has shape <code>(T, d)</code> with <code>d</code> even; row <code>m</code> is the vector at position <code>m</code>. For each pair \(i = 0,\dots,d/2-1\), rotate \((x_{2i}, x_{2i+1})\) by the angle \(m\,\theta_i\), \(\theta_i = \text{base}^{-2i/d}\):
\((x\cos\alpha - y\sin\alpha,\; x\sin\alpha + y\cos\alpha)\). Return the rotated array (same shape).</li>
<li><code>sinusoidal(T, d)</code>: the <code>(T, d)</code> matrix with \(P_{m,2i} = \sin(m\,\omega_i)\), \(P_{m,2i+1} = \cos(m\,\omega_i)\), \(\omega_i = 10000^{-2i/d}\).</li></ul>
<p>The tests check that RoPE keeps lengths and that \(\mathrm{rope}(Q)_m\cdot\mathrm{rope}(K)_n\) depends only on \(n - m\).</p>''',
'''
import numpy as np

def rope(X, base=10000.0):
    pass

def sinusoidal(T, d):
    pass
''', '''
import numpy as np

def rope(X, base=10000.0):
    T, d = X.shape
    theta = base ** (-np.arange(0, d, 2) / d)
    ang = np.arange(T)[:, None] * theta[None, :]
    c, s = np.cos(ang), np.sin(ang)
    x, y = X[:, 0::2], X[:, 1::2]
    out = np.empty_like(X, dtype=float)
    out[:, 0::2] = x * c - y * s
    out[:, 1::2] = x * s + y * c
    return out

def sinusoidal(T, d):
    w = 10000.0 ** (-np.arange(0, d, 2) / d)
    ang = np.arange(T)[:, None] * w[None, :]
    P = np.empty((T, d))
    P[:, 0::2] = np.sin(ang)
    P[:, 1::2] = np.cos(ang)
    return P
''',
[('position 0 is unchanged', '''import numpy as np
X = np.random.default_rng(0).standard_normal((3, 8))
assert np.allclose(rope(X)[0], X[0]), "row 0 (position 0) is rotated by angle 0"'''),
 ('worked example', '''import numpy as np
X = np.array([[2.0, 1.0], [2.0, 1.0], [2.0, 1.0]])
r = rope(X, base=1.0)        # d = 2, base 1: theta = 1 radian per position
assert np.allclose(r[1], [2*np.cos(1) - np.sin(1), 2*np.sin(1) + np.cos(1)]), f"position 1 should be rotated by 1 radian, got {r[1]}"
assert np.allclose(r[2], [2*np.cos(2) - np.sin(2), 2*np.sin(2) + np.cos(2)]), f"position 2 should be rotated by 2 radians, got {r[2]}"'''),
 ('lengths preserved', '''import numpy as np
X = np.random.default_rng(1).standard_normal((10, 16))
assert np.allclose(np.linalg.norm(rope(X), axis=1), np.linalg.norm(X, axis=1)), "rotations don't change length"'''),
 ('scores depend only on n - m', '''import numpy as np
rng = np.random.default_rng(2); q, k = rng.standard_normal((2, 16)); T = 12
Q = rope(np.tile(q, (T, 1))); K = rope(np.tile(k, (T, 1)))
S = Q @ K.T
for off in range(-3, 4):
    diag = np.diagonal(S, offset=off)
    assert np.allclose(diag, diag[0]), f"all scores with n - m = {off} should be equal; got {np.round(diag, 4)}"'''),
 ('sinusoidal values', '''import numpy as np
P = sinusoidal(4, 6)
assert np.shape(P) == (4, 6), f"shape should be (4, 6), got {np.shape(P)}"
assert np.allclose(P[0], [0, 1, 0, 1, 0, 1]), f"position 0 should be [0, 1, 0, 1, 0, 1], got {P[0]}"
assert np.allclose(P[1, :2], [np.sin(1), np.cos(1)]), f"position 1, first pair should be (sin 1, cos 1), got {P[1, :2]}"
assert np.isclose(P[2, 2], np.sin(2 * 10000 ** (-2 / 6))), "check the frequency of pair 1"''')])
