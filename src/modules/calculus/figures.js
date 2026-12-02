/* Figures for Module 2: Calculus & Backpropagation. Every key starts with "calc". */

/* ---------- small shared helpers (module-local names, prefixed to avoid clashes) ---------- */
// Plot y = f(x) across the visible width. map(x, y) -> plane point (default identity). Breaks the path at non-finite values / jumps.
function calcPlot(p, f, color, lw, o){
  o = o || {}; const c = p.ctx, map = o.map || ((x, y) => [x, y]);
  const xa = o.x0 != null ? o.x0 : -p.W / 2 / p.s - 0.2, xb = o.x1 != null ? o.x1 : p.W / 2 / p.s + 0.2, N = o.n || 400;
  c.save(); c.strokeStyle = color; c.lineWidth = lw || 2.5; if (o.dash) c.setLineDash(o.dash); if (o.alpha != null) c.globalAlpha = o.alpha;
  c.beginPath(); let pen = false, lastY = null;
  for (let i = 0; i <= N; i++){
    const x = xa + (xb - xa) * i / N, y = f(x);
    if (!isFinite(y) || Math.abs(y) > 1e4){ pen = false; continue; }
    const [X, Y] = p.P(map(x, y));
    if (pen && lastY != null && Math.abs(Y - lastY) > p.H * 1.5) pen = false;
    pen ? c.lineTo(X, Y) : c.moveTo(X, Y); pen = true; lastY = Y;
  }
  c.stroke(); c.restore();
}
// Visible x-range of a plane, in plane units.
const calcXR = p => [-p.W / 2 / p.s, p.W / 2 / p.s];
// Rounded box with centred text, in pixel coordinates.
function calcBox(p, x, y, w, h, fill, stroke, alpha){
  const c = p.ctx, r = 8; c.save(); c.globalAlpha = alpha == null ? 1 : alpha; c.beginPath();
  c.moveTo(x - w / 2 + r, y - h / 2); c.arcTo(x + w / 2, y - h / 2, x + w / 2, y + h / 2, r); c.arcTo(x + w / 2, y + h / 2, x - w / 2, y + h / 2, r);
  c.arcTo(x - w / 2, y + h / 2, x - w / 2, y - h / 2, r); c.arcTo(x - w / 2, y - h / 2, x + w / 2, y - h / 2, r); c.closePath();
  if (fill){ c.fillStyle = fill; c.fill(); } if (stroke){ c.globalAlpha = 1; c.strokeStyle = stroke; c.lineWidth = 2; c.stroke(); } c.restore();
}

/* ============================== CH1: secant -> tangent, with zoom ============================== */
FIG.calcSecant = function(fig){
  const f = x => 0.2 * x * x * x - 1.1 * x + 0.6, df = x => 0.6 * x * x - 1.1;
  const st = {a: 0.4, h: 1.3, zoom: 1}; let cancel = null;
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  // when zoom > 1 the view is centred on (a, f(a)) and magnified
  const map = (x, y) => st.zoom > 1.001 ? [(x - st.a) * st.zoom, (y - f(st.a)) * st.zoom] : [x, y];
  const P = new Plane(fig, {range: 3.6, hint: 'drag the gold point', draw: p => {
    const col = p.col, a = st.a, b = a + st.h, ms = (f(b) - f(a)) / st.h, mt = df(a);
    if (st.zoom <= 1.001) p.bg(); else { p.text(p.W - 70, 18, '×' + fmt(st.zoom, 1) + ' zoom', col.muted, {size: 12}); }
    calcPlot(p, x => mt * (x - a) + f(a), col.s, 2.5, {map});
    calcPlot(p, x => ms * (x - a) + f(a), col.w, 2, {map, dash: [7, 5]});
    const [xa, xb] = calcXR(p);
    calcPlot(p, f, col.k, 3, {map, x0: st.zoom > 1.001 ? a + xa / st.zoom : xa, x1: st.zoom > 1.001 ? a + xb / st.zoom : xb});
    p.dot(map(b, f(b)), col.w, 6);
    if (st.zoom <= 1.001){
      p.line([1, 0], col.muted, 1, [3, 4], .8, [a, f(a)]);
      p.ctx.save(); p.ctx.strokeStyle = col.w; p.ctx.lineWidth = 1.5; p.ctx.setLineDash([3, 3]); p.ctx.beginPath(); p.seg([b, f(a)], [b, f(b)]); p.ctx.stroke(); p.ctx.restore();
      if (Math.abs(st.h) > 0.35){ p.label([a + st.h / 2, f(a) - 0.25 * Math.sign(f(b) - f(a) || 1)], 'h', col.w, {size: 12}); p.label([b + 0.3, (f(a) + f(b)) / 2], 'Δf', col.w, {size: 12}); }
    }
    read.innerHTML = 'a = ' + fmt(a) + ', h = ' + fmt(st.h, 3) + '<br>secant slope [f(a+h) − f(a)] / h = [' + fmt(f(b), 3) + ' − ' + fp(+f(a).toFixed(3)) + '] / ' + fmt(st.h, 3) + ' = <b class="cw">' + fmt(ms, 4) + '</b>' +
      '<br>tangent slope f′(a) = <b style="color:var(--s)">' + fmt(mt, 4) + '</b> &nbsp; <span class="muted">gap = ' + fmt(ms - mt, 4) + '</span>' +
      (Math.abs(mt) < 0.05 ? '<br><span class="good">The tangent is flat here: f′(a) ≈ 0, a local peak or valley.</span>' : '');
  }});
  let d0 = null;
  P.handles.push({get: () => map(st.a, f(st.a)), set: (x, y) => { if (st.zoom > 1.001){ if (!d0) d0 = {a: st.a, x}; st.a = clamp(d0.a + (x - d0.x) / st.zoom, -3, 3); } else st.a = clamp(x, -3, 3); },
    color: 'v', snap: false, start: () => { cancel && cancel(); d0 = null; }});
  const g = group(ctrl);
  const hs = slider(g, 'h', 0.01, 2, 0.01, st.h, v => { cancel && cancel(); st.h = v; P.render(); });
  const zs = slider(g, 'zoom', 1, 40, 0.5, 1, v => { cancel && cancel(); st.zoom = v; P.render(); });
  button(g, 'Shrink h', () => { cancel && cancel(); const h0 = st.h; cancel = tween(1800, t => { st.h = h0 * Math.pow(0.005 / h0, t); hs.set(st.h); P.render(); }); }, 'primary');
  button(g, 'Zoom in', () => { cancel && cancel(); const z0 = st.zoom; cancel = tween(1800, t => { st.zoom = z0 + (30 - z0) * t; zs.set(st.zoom); P.render(); }); });
  button(g, 'Reset', () => { cancel && cancel(); st.a = 0.4; st.h = 1.3; st.zoom = 1; hs.set(1.3); zs.set(1); P.render(); });
};

/* ============================== CH2: growing square ============================== */
FIG.calcSquare = function(fig){
  const st = {x: 2.2, dx: 0.6}; const o = [-1.9, -1.9];
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const P = new Plane(fig, {range: 3.2, hint: 'drag the corner to change x', draw: p => {
    const col = p.col, {x, dx} = st, X = o[0], Y = o[1];
    p.bg();
    p.poly([[X, Y], [X + x, Y], [X + x, Y + x], [X, Y + x]], col.fill, col.i, 2, 1);
    p.poly([[X + x, Y], [X + x + dx, Y], [X + x + dx, Y + x], [X + x, Y + x]], col.v, col.v, 1.5, .45);
    p.poly([[X, Y + x], [X + x, Y + x], [X + x, Y + x + dx], [X, Y + x + dx]], col.v, col.v, 1.5, .45);
    p.poly([[X + x, Y + x], [X + x + dx, Y + x], [X + x + dx, Y + x + dx], [X + x, Y + x + dx]], col.bad, col.bad, 1.5, .55);
    p.label([X + x / 2, Y + x / 2], 'x² = ' + fmt(x * x), col.i, {size: 14, weight: '700'});
    if (dx > 0.25){ p.label([X + x + dx / 2, Y + x / 2], 'x·dx', col.v, {size: 12}); p.label([X + x / 2, Y + x + dx / 2], 'x·dx', col.v, {size: 12}); }
    p.label([X + x / 2, Y - 0.25], 'x = ' + fmt(x), col.ink2, {size: 12}); p.label([X + x + dx / 2, Y - 0.25], 'dx', col.ink2, {size: 12});
    const strips = 2 * x * dx, corner = dx * dx, total = (x + dx) * (x + dx) - x * x;
    read.innerHTML = 'new area − old area = (' + fmt(x) + ' + ' + fmt(dx, 3) + ')² − ' + fmt(x) + '² = <b>' + fmt(total, 4) + '</b>' +
      '<br><span class="cv">strips 2x·dx = ' + fmt(strips, 4) + '</span> &nbsp;+&nbsp; <span class="bad">corner dx² = ' + fmt(corner, 5) + '</span> &nbsp;(corner is ' + fmt(100 * corner / total, 2) + '% of the change)' +
      '<br>change ÷ dx = ' + fmt(total / dx, 4) + ' &nbsp;→ as dx → 0 this becomes 2x = <b>' + fmt(2 * x, 3) + '</b>';
  }});
  P.handles.push({get: () => [o[0] + st.x, o[1] + st.x], set: (x, y) => { st.x = clamp(((x - o[0]) + (y - o[1])) / 2, 0.4, 3.2); xs.set(st.x); }, color: 'i', snap: false});
  const g = group(ctrl);
  const xs = slider(g, 'x', 0.4, 3.2, 0.05, st.x, v => { st.x = v; P.render(); });
  const ds = slider(g, 'dx', 0.01, 1.2, 0.01, st.dx, v => { st.dx = v; P.render(); });
  button(g, 'Shrink dx', () => { const d0 = st.dx; tween(1500, t => { st.dx = d0 + (0.02 - d0) * t; ds.set(st.dx); P.render(); }); }, 'primary');
};

/* ============================== CH2: derivative tracer ============================== */
FIG.calcTracer = function(fig){
  const FN = {
    'x²': {f: x => x * x, d: x => 2 * x, k: 0.33, lo: -2.4, hi: 2.4, dn: '2x'},
    'x³': {f: x => x * x * x, d: x => 3 * x * x, k: 0.17, lo: -1.8, hi: 1.8, dn: '3x²'},
    'sin x': {f: Math.sin, d: Math.cos, k: 1.1, lo: -6.2, hi: 6.2, dn: 'cos x'},
    'cos x': {f: Math.cos, d: x => -Math.sin(x), k: 1.1, lo: -6.2, hi: 6.2, dn: '−sin x'},
    '√x': {f: Math.sqrt, d: x => 0.5 / Math.sqrt(x), k: 0.65, lo: 0.06, hi: 5.5, dn: '1/(2√x)'}
  };
  const st = {name: 'sin x', a: 1, trace: [], showTrue: false}; let cancel = null;
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const TOP = 1.95, BOT = -1.95;
  const P = new Plane(fig, {range: 4, hint: 'drag the gold point', draw: p => {
    const col = p.col, F = FN[st.name], c = p.ctx, [xa, xb] = calcXR(p);
    // light grid + two baselines
    c.save(); c.strokeStyle = col.grid; c.lineWidth = 1; c.beginPath();
    for (let k = Math.ceil(xa); k <= xb; k++){ const X = Math.round(p.X(k)) + .5; c.moveTo(X, 0); c.lineTo(X, p.H); } c.stroke(); c.restore();
    p.line([1, 0], col.gridaxis, 1.2, null, 1, [0, TOP]); p.line([1, 0], col.gridaxis, 1.2, null, 1, [0, BOT]);
    p.line([0, 1], col.gridaxis, 1.2, null, .6, [0, 0]); p.line([1, 0], col.line, 1, [4, 4], 1, [0, 0]);
    p.text(14, p.Y(TOP + 1.7), 'f(x) = ' + st.name, col.k, {align: 'left', size: 13}); p.text(14, p.Y(BOT + 1.7), 'slope of f', col.w, {align: 'left', size: 13});
    const top = (x, y) => [x, TOP + F.k * y], bot = (x, y) => [x, BOT + F.k * y];
    if (st.showTrue) calcPlot(p, F.d, col.s, 2, {map: bot, x0: F.lo, x1: F.hi, dash: [6, 5]});
    calcPlot(p, F.f, col.k, 3, {map: top, x0: F.lo, x1: F.hi});
    if (st.trace.length > 1){ c.save(); c.strokeStyle = col.w; c.lineWidth = 3; c.beginPath(); st.trace.forEach((q, i) => { const [X, Y] = p.P(bot(q[0], q[1])); i ? c.lineTo(X, Y) : c.moveTo(X, Y); }); c.stroke(); c.restore(); }
    const a = st.a, fa = F.f(a), m = F.d(a);
    calcPlot(p, x => fa + m * (x - a), col.s, 2.2, {map: top, x0: a - 1.2, x1: a + 1.2});
    p.ctx.save(); p.ctx.strokeStyle = col.muted; p.ctx.setLineDash([3, 4]); p.ctx.beginPath(); p.seg(top(a, fa), bot(a, m)); p.ctx.stroke(); p.ctx.restore();
    p.dot(bot(a, m), col.w, 6);
    read.innerHTML = 'At x = ' + fmt(a) + ': f(x) = ' + fmt(fa, 3) + ', tangent slope = <b class="cw">' + fmt(m, 3) + '</b>' +
      '<br><span class="muted">The derivative of ' + st.name + ' is ' + F.dn + '. Tick "show f′" to overlay it, or press Trace.</span>';
  }});
  P.handles.push({get: () => [st.a, TOP + FN[st.name].k * FN[st.name].f(st.a)], set: (x, y) => { const F = FN[st.name]; st.a = clamp(x, F.lo, F.hi); }, color: 'v', snap: false, start: () => cancel && cancel()});
  const g = group(ctrl, 'f(x) ='), b = {};
  Object.keys(FN).forEach(n => { b[n] = button(g, n, () => { cancel && cancel(); st.name = n; const F = FN[n]; st.a = clamp(st.a, F.lo, F.hi); st.trace = []; P.render(); }); });
  const g2 = group(ctrl);
  button(g2, 'Trace', () => { cancel && cancel(); const F = FN[st.name]; st.trace = [];
    cancel = tween(2600, t => { st.a = F.lo + (F.hi - F.lo) * t; st.trace.push([st.a, F.d(st.a)]); P.render(); }); }, 'primary');
  check(g2, ' show f′', false, v => { st.showTrue = v; P.render(); });
};

/* ============================== CH3: chain rule on three number lines ============================== */
FIG.calcChain = function(fig){
  const sig = z => 1 / (1 + Math.exp(-z));
  const PAIRS = {
    'sin(x²)': {g: x => x * x, dg: x => 2 * x, f: Math.sin, df: Math.cos, gn: 'u = x²', fn: 'y = sin u', X: [-2.2, 2.2], U: [0, 4.8], Y: [-1, 1]},
    '(3x+1)²': {g: x => 3 * x + 1, dg: x => 3, f: u => u * u, df: u => 2 * u, gn: 'u = 3x + 1', fn: 'y = u²', X: [-1.5, 1.5], U: [-3.5, 5.5], Y: [0, 30]},
    'σ(2x)': {g: x => 2 * x, dg: x => 2, f: sig, df: z => sig(z) * (1 - sig(z)), gn: 'u = 2x', fn: 'y = σ(u)', X: [-3, 3], U: [-6, 6], Y: [0, 1]}
  };
  const st = {k: 'sin(x²)', x: 1, dx: 0.25};
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const LY = [2.1, 0, -2.1];
  const P = new Plane(fig, {range: 3.3, hint: 'drag the gold point on the x line', draw: p => {
    const col = p.col, F = PAIRS[st.k], L = p.W / 2 / p.s - 0.7;
    const m = (r, v) => -L + 2 * L * (v - r[0]) / (r[1] - r[0]);
    const ranges = [F.X, F.U, F.Y], names = ['x', F.gn, F.fn];
    ranges.forEach((r, i) => {
      p.line([1, 0], col.gridaxis, 1.5, null, 1, [0, LY[i]]);
      const span = r[1] - r[0], step = span > 20 ? 5 : span > 6 ? 1 : span > 2.5 ? 0.5 : 0.25;
      for (let v = Math.ceil(r[0] / step) * step; v <= r[1] + 1e-9; v += step){ const X = m(r, v);
        p.ctx.save(); p.ctx.strokeStyle = col.gridaxis; p.ctx.beginPath(); p.seg([X, LY[i] - 0.08], [X, LY[i] + 0.08]); p.ctx.stroke(); p.ctx.restore();
        p.label([X, LY[i] - 0.3], fmt(v), col.muted, {size: 10}); }
      p.text(10, p.Y(LY[i]) - 22, names[i], [col.k, col.i, col.j][i], {align: 'left', size: 13, weight: '700'});
    });
    const x0 = st.x, x1 = st.x + st.dx, u0 = F.g(x0), u1 = F.g(x1), y0 = F.f(u0), y1 = F.f(u1);
    const band = (a, b, i, c) => { p.ctx.save(); p.ctx.globalAlpha = .35; p.ctx.fillStyle = c; const A = p.X(Math.min(a, b)), B = p.X(Math.max(a, b)); p.ctx.fillRect(A, p.Y(LY[i]) - 7, Math.max(2, B - A), 14); p.ctx.restore(); };
    band(m(F.X, x0), m(F.X, x1), 0, col.w); band(m(F.U, u0), m(F.U, u1), 1, col.w); band(m(F.Y, y0), m(F.Y, y1), 2, col.w);
    p.arrow([m(F.X, x0), LY[0] - 0.12], [m(F.U, u0), LY[1] + 0.15], col.muted, 1.5, null, {alpha: .8});
    p.arrow([m(F.X, x1), LY[0] - 0.12], [m(F.U, u1), LY[1] + 0.15], col.w, 1.5, null, {alpha: .6});
    p.arrow([m(F.U, u0), LY[1] - 0.12], [m(F.Y, y0), LY[2] + 0.15], col.muted, 1.5, null, {alpha: .8});
    p.arrow([m(F.U, u1), LY[1] - 0.12], [m(F.Y, y1), LY[2] + 0.15], col.w, 1.5, null, {alpha: .6});
    p.dot([m(F.U, u0), LY[1]], col.i, 6); p.dot([m(F.Y, y0), LY[2]], col.j, 6);
    const a = F.dg(x0), b = F.df(u0);
    read.innerHTML = 'x = ' + fmt(x0) + ' → u = ' + fmt(u0, 3) + ' → y = ' + fmt(y0, 3) + ' &nbsp;<span class="muted">nudge dx = ' + fmt(st.dx, 3) + '</span>' +
      '<br>stretch of stage 1: du/dx = g′(x) = <b class="ci">' + fmt(a, 3) + '</b> &nbsp; stretch of stage 2: dy/du = f′(u) = <b class="cj">' + fmt(b, 3) + '</b>' +
      '<br>chain rule: ' + fmt(a, 3) + ' × ' + fmt(b, 3) + ' = <b>' + fmt(a * b, 4) + '</b> &nbsp; actual Δy/Δx = ' + fmt((y1 - y0) / st.dx, 4) + ' <span class="muted">(they match as dx → 0)</span>';
  }});
  P.handles.push({get: () => { const F = PAIRS[st.k], L = P.W / 2 / P.s - 0.7; return [-L + 2 * L * (st.x - F.X[0]) / (F.X[1] - F.X[0]), LY[0]]; },
    set: (x, y) => { const F = PAIRS[st.k], L = P.W / 2 / P.s - 0.7; st.x = clamp(F.X[0] + (x + L) / (2 * L) * (F.X[1] - F.X[0]), F.X[0], F.X[1] - st.dx); }, color: 'v', snap: false});
  const g = group(ctrl, 'y ='); Object.keys(PAIRS).forEach(k => button(g, k, () => { st.k = k; const F = PAIRS[k]; st.x = clamp(st.x, F.X[0], F.X[1] - st.dx); P.render(); }));
  const g2 = group(ctrl); const ds = slider(g2, 'dx', 0.005, 0.6, 0.005, st.dx, v => { st.dx = v; P.render(); });
  button(g2, 'Shrink the nudge', () => { const d0 = st.dx; tween(1400, t => { st.dx = d0 + (0.01 - d0) * t; ds.set(st.dx); P.render(); }); }, 'primary');
};

/* ============================== CH3: product rule rectangle ============================== */
FIG.calcProduct = function(fig){
  const f = x => x, df = x => 1, g = x => 1 + Math.sin(x), dg = x => Math.cos(x);
  const st = {x: 0.9, dx: 0.6}; const o = [-1.6, -1.6];
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const P = new Plane(fig, {range: 3, hint: 'drag the corner to change x', draw: p => {
    const col = p.col, x = st.x, F = f(x), G = g(x), F2 = f(x + st.dx), G2 = g(x + st.dx), dF = F2 - F, dG = G2 - G, X = o[0], Y = o[1];
    p.bg();
    p.poly([[X, Y], [X + F, Y], [X + F, Y + G], [X, Y + G]], col.fill, col.i, 2, 1);
    p.poly([[X + F, Y], [X + F2, Y], [X + F2, Y + G], [X + F, Y + G]], col.w, col.w, 1.5, .45);
    p.poly([[X, Y + G], [X + F, Y + G], [X + F, Y + G2], [X, Y + G2]], col.v, col.v, 1.5, .45);
    p.poly([[X + F, Y + G], [X + F2, Y + G], [X + F2, Y + G2], [X + F, Y + G2]], col.bad, col.bad, 1.5, .55);
    p.label([X + F / 2, Y + G / 2], 'f·g', col.i, {size: 14, weight: '700'});
    p.label([X + F / 2, Y - 0.25], 'f = x = ' + fmt(F), col.ink2, {size: 12}); p.text(p.X(X) - 6, p.Y(Y + G / 2), 'g = ' + fmt(G), col.ink2, {size: 12, align: 'right'});
    const exact = F2 * G2 - F * G;
    read.innerHTML = 'Δ(f·g) = <b>' + fmt(exact, 4) + '</b> = <span class="cw">g·Δf = ' + fmt(G * dF, 4) + '</span> + <span class="cv">f·Δg = ' + fmt(F * dG, 4) + '</span> + <span class="bad">Δf·Δg = ' + fmt(dF * dG, 4) + '</span>' +
      '<br>Δ(f·g)/dx = ' + fmt(exact / st.dx, 4) + ' &nbsp; product rule f′g + fg′ = ' + fmt(df(x), 2) + '·' + fmt(G, 3) + ' + ' + fmt(F, 3) + '·' + fmt(dg(x), 3) + ' = <b>' + fmt(df(x) * G + F * dg(x), 4) + '</b>' +
      (dG < 0 ? '<br><span class="muted">g is shrinking here, so the f·Δg strip is negative (drawn inside the rectangle).</span>' : '');
  }});
  P.handles.push({get: () => [o[0] + f(st.x), o[1] + g(st.x)], set: (x, y) => { st.x = clamp(x - o[0], 0.3, 3.6); xs.set(st.x); }, color: 'i', snap: false});
  const gg = group(ctrl);
  const xs = slider(gg, 'x', 0.3, 3.6, 0.05, st.x, v => { st.x = v; P.render(); });
  const ds = slider(gg, 'dx', 0.01, 1, 0.01, st.dx, v => { st.dx = v; P.render(); });
  button(gg, 'Shrink dx', () => { const d0 = st.dx; tween(1400, t => { st.dx = d0 + (0.02 - d0) * t; ds.set(st.dx); P.render(); }); }, 'primary');
};

/* ============================== CH4: a^x and its own slope ============================== */
FIG.calcExp = function(fig){
  const st = {a: 2, x: 0.6, slope: true}; let cancel = null;
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const P = new Plane(fig, {range: 3.4, hint: 'drag the gold point', draw: p => {
    const col = p.col, a = st.a, la = Math.log(a), F = x => Math.pow(a, x) - 2, x = st.x, h = Math.pow(a, x);
    // shift down by 2 so the interesting part fills the view: y_plot = a^x - 2
    p.bg(); p.line([1, 0], col.muted, 1.2, [5, 4], 1, [0, -2]); p.text(p.W - 8, p.Y(-2) - 10, 'height 0', col.muted, {size: 11, align: 'right'});
    if (st.slope) calcPlot(p, t => la * Math.pow(a, t) - 2, col.w, 2.2, {dash: [7, 5]});
    calcPlot(p, F, col.k, 3);
    calcPlot(p, t => h + la * h * (t - x) - 2, col.s, 2.2, {x0: x - 1.5, x1: x + 1.5});
    p.ctx.save(); p.ctx.strokeStyle = col.i; p.ctx.lineWidth = 2; p.ctx.setLineDash([3, 3]); p.ctx.beginPath(); p.seg([x, -2], [x, h - 2]); p.ctx.stroke(); p.ctx.restore();
    p.label([x + 0.35, (h - 2 - 2) / 2], 'height', col.i, {size: 11});
    const isE = Math.abs(a - Math.E) < 0.01;
    read.innerHTML = 'a = ' + fmt(a, 3) + ': height a<sup>x</sup> = <b class="ci">' + fmt(h, 3) + '</b>, tangent slope = <b style="color:var(--s)">' + fmt(la * h, 3) + '</b>' +
      '<br>slope ÷ height = <b class="big">' + fmt(la, 4) + '</b> = ln ' + fmt(a, 3) + ' &nbsp;<span class="muted">(the same at every x: drag the point to check)</span>' +
      (isE ? '<br><span class="good">a = e: the slope equals the height everywhere, so the dashed slope curve sits exactly on the function.</span>' : '<br><span class="muted">' + (la < 1 ? 'Slope is less than height: increase a towards e ≈ 2.718.' : 'Slope is more than height: decrease a towards e ≈ 2.718.') + '</span>');
  }});
  P.handles.push({get: () => [st.x, Math.pow(st.a, st.x) - 2], set: (x, y) => { st.x = clamp(x, -3, Math.log(6) / Math.log(st.a)); }, color: 'v', snap: false});
  const g = group(ctrl);
  const as = slider(g, 'base a', 1.2, 4, 0.01, st.a, v => { cancel && cancel(); st.a = v; P.render(); });
  button(g, 'a = e', () => { cancel && cancel(); const a0 = st.a; cancel = tween(1200, t => { st.a = a0 + (Math.E - a0) * t; as.set(st.a); P.render(); }); }, 'primary');
  check(g, ' show slope curve (dashed)', true, v => { st.slope = v; P.render(); });
};

/* ============================== CH5: epsilon-delta game ============================== */
FIG.calcLimit = function(fig){
  const FN = {
    'sin x / x': {g: x => Math.sin(x) / x, a: 0, L: 1, off: [0, -0.5], sy: 2.4},
    '(x² − 4)/(x − 2)': {g: x => (x * x - 4) / (x - 2), a: 2, L: 4, off: [-2, -4], sy: 0.9},
    '(1 − cos x)/x²': {g: x => (1 - Math.cos(x)) / (x * x), a: 0, L: 0.5, off: [0, -0.5], sy: 4},
    '|x| / x (jump)': {g: x => Math.abs(x) / x, a: 0, L: 0, off: [0, 0], sy: 1.6}
  };
  const st = {k: 'sin x / x', eps: 0.3, x: 1.6};
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const findDelta = F => { // largest delta (on a grid) with |g - L| < eps for all 0<|x-a|<delta
    let best = 0; for (let d = 0.002; d <= 3.5; d += 0.002){ const ok = [d, -d, d * 0.5, -d * 0.5].every(t => Math.abs(F.g(F.a + t) - F.L) < st.eps); if (!ok) break; best = d; } return best; };
  const P = new Plane(fig, {range: 3.2, hint: 'drag the purple point toward the hole', draw: p => {
    const col = p.col, F = FN[st.k], c = p.ctx;
    const map = (x, y) => [x + F.off[0], (y + F.off[1]) * F.sy];
    { const g = p.ctx; g.save(); g.strokeStyle = col.grid; g.lineWidth = 1; g.beginPath();
      for (let k = -12; k <= 12; k++){ const X = Math.round(p.X(k)) + .5, Y = Math.round(p.Y(k)) + .5; g.moveTo(X, 0); g.lineTo(X, p.H); g.moveTo(0, Y); g.lineTo(p.W, Y); } g.stroke(); g.restore(); }
    const hp = map(F.a, F.L); p.text(p.X(hp[0]), p.H - 12, 'x = ' + fmt(F.a), col.muted, {size: 11}); p.text(8, p.Y(hp[1]) - 10, 'L = ' + fmt(F.L), col.muted, {size: 11, align: 'left'});
    const dl = findDelta(F), Y1 = map(0, F.L + st.eps)[1], Y0 = map(0, F.L - st.eps)[1];
    c.save(); c.globalAlpha = .18; c.fillStyle = col.v; c.fillRect(0, p.Y(Y1), p.W, p.Y(Y0) - p.Y(Y1));
    if (dl > 0){ c.fillStyle = col.s; c.globalAlpha = .2; const xa = p.X(F.a - dl + F.off[0]), xb = p.X(F.a + dl + F.off[0]); c.fillRect(xa, 0, xb - xa, p.H); } c.restore();
    p.line([1, 0], col.v, 1.2, [5, 4], .9, [0, Y1]); p.line([1, 0], col.v, 1.2, [5, 4], .9, [0, Y0]);
    calcPlot(p, F.g, col.k, 3, {map, x0: F.a - 6, x1: F.a + 6, n: 800});
    const hole = map(F.a, F.L);
    c.save(); c.beginPath(); c.arc(p.X(hole[0]), p.Y(hole[1]), 6, 0, 7); c.fillStyle = col.canvas; c.fill(); c.lineWidth = 2.5; c.strokeStyle = col.k; c.stroke(); c.restore();
    if (st.k.indexOf('jump') >= 0){ [[F.a, -1], [F.a, 1]].forEach(q => { const m = map(q[0], q[1]); c.save(); c.beginPath(); c.arc(p.X(m[0]), p.Y(m[1]), 6, 0, 7); c.fillStyle = col.canvas; c.fill(); c.lineWidth = 2.5; c.strokeStyle = col.k; c.stroke(); c.restore(); }); }
    const gx = F.g(st.x); p.dot(map(st.x, gx), col.w, 6);
    p.label([hole[0] + 0.05, Y1 + 0.22], 'L + ε', col.v, {size: 11}); 
    read.innerHTML = 'Target L = ' + fmt(F.L, 3) + ', challenge ε = <b class="cv">' + fmt(st.eps, 3) + '</b> → ' +
      (dl > 0 ? 'largest δ that works ≈ <b style="color:var(--s)">' + fmt(dl, 3) + '</b> <span class="good">(you win this round)</span>' : '<span class="bad">no δ works: points on both sides of the hole stay far apart</span>') +
      '<br>x = ' + fmt(st.x, 4) + ' (distance ' + fmt(Math.abs(st.x - F.a), 4) + ' from ' + fmt(F.a) + ') → g(x) = <b class="cw">' + (st.x === F.a ? 'undefined' : fmt(gx, 5)) + '</b>';
  }});
  P.handles.push({get: () => { const F = FN[st.k]; return [st.x + F.off[0], (F.g(st.x) + F.off[1]) * F.sy]; },
    set: (x, y) => { const F = FN[st.k]; let v = x - F.off[0]; if (Math.abs(v - F.a) < 1e-4) v = F.a + 1e-4; st.x = clamp(v, F.a - 3, F.a + 3); }, color: 'w', snap: false});
  const g = group(ctrl, 'g(x) ='); Object.keys(FN).forEach(k => button(g, k, () => { st.k = k; st.x = FN[k].a + 1.6; P.render(); }));
  const g2 = group(ctrl); slider(g2, 'ε', 0.02, 1.5, 0.01, st.eps, v => { st.eps = v; P.render(); });
};

/* ============================== CH6: accumulated area and its slope ============================== */
FIG.calcArea = function(fig){
  const f = x => 0.6 + 0.8 * Math.sin(1.3 * x) + 0.1 * x, F = x => 0.6 * x - 0.8 / 1.3 * Math.cos(1.3 * x) + 0.05 * x * x;
  const a = -2.6, SH = -2.2;
  const st = {x: 1.2, n: 8, showA: true, rule: 'mid'};
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const P = new Plane(fig, {range: 3.4, hint: 'drag the gold handle along the axis', draw: p => {
    const col = p.col, x = st.x, n = st.n, dx = (x - a) / n, c = p.ctx;
    p.bg();
    // exact region, lightly
    const pts = [[a, 0]]; for (let i = 0; i <= 120; i++){ const t = a + (x - a) * i / 120; pts.push([t, f(t)]); } pts.push([x, 0]);
    p.poly(pts, col.fill, null, 0, 1);
    let R = 0;
    for (let k = 0; k < n; k++){ const l = a + k * dx, s = st.rule === 'mid' ? l + dx / 2 : l, h = f(s); R += h * dx;
      p.poly([[l, 0], [l + dx, 0], [l + dx, h], [l, h]], h >= 0 ? col.i : col.bad, h >= 0 ? col.i : col.bad, 1, .28); }
    calcPlot(p, f, col.k, 3);
    if (st.showA){
      calcPlot(p, t => F(t) - F(a) + SH, col.w, 2.5, {x0: a, dash: [7, 4]});
      const Ax = F(x) - F(a) + SH; calcPlot(p, t => Ax + f(x) * (t - x), col.s, 2.2, {x0: x - 1, x1: x + 1}); p.dot([x, Ax], col.w, 5);
      p.text(14, p.Y(SH) + 14, 'A(x), drawn shifted down by ' + fmt(-SH), col.w, {align: 'left', size: 12});
      p.line([1, 0], col.w, 1, [2, 5], .5, [0, SH]);
    }
    c.save(); c.strokeStyle = col.v; c.lineWidth = 2; c.setLineDash([4, 3]); c.beginPath(); p.seg([x, 0], [x, f(x)]); c.stroke(); c.restore();
    p.label([a, -0.3], 'a', col.ink2, {size: 13});
    const exact = F(x) - F(a);
    read.innerHTML = 'A(x) = ∫ from ' + fmt(a, 1) + ' to ' + fmt(x) + ' of f = <b>' + fmt(exact, 4) + '</b> &nbsp; ' + n + ' rectangles (' + (st.rule === 'mid' ? 'midpoint' : 'left-end') + ' heights): <b class="ci">' + fmt(R, 4) + '</b> <span class="muted">(error ' + fmt(R - exact, 4) + ')</span>' +
      '<br>height of the curve f(x) = <b class="cv">' + fmt(f(x), 3) + '</b> &nbsp; slope of A at x = <b style="color:var(--s)">' + fmt((F(x + 1e-4) - F(x - 1e-4)) / 2e-4, 3) + '</b> &nbsp;<span class="muted">(equal: the fundamental theorem)</span>';
  }});
  P.handles.push({get: () => [st.x, 0], set: (x, y) => { st.x = clamp(x, a + 0.1, 5); }, color: 'v', snap: false});
  const g = group(ctrl);
  slider(g, 'n', 1, 60, 1, st.n, v => { st.n = Math.round(v); P.render(); });
  check(g, ' show A(x)', true, v => { st.showA = v; P.render(); });
  button(g, 'Midpoint', () => { st.rule = 'mid'; P.render(); });
  button(g, 'Left end', () => { st.rule = 'left'; P.render(); });
};

/* ============================== CH7: Taylor polynomials ============================== */
FIG.calcTaylor = function(fig){
  const fact = k => { let r = 1; for (let i = 2; i <= k; i++) r *= i; return r; };
  const FN = {
    'sin x': {f: Math.sin, dk: (k, a) => Math.sin(a + k * Math.PI / 2), lo: -9, hi: 9},
    'cos x': {f: Math.cos, dk: (k, a) => Math.cos(a + k * Math.PI / 2), lo: -9, hi: 9},
    'eˣ': {f: Math.exp, dk: (k, a) => Math.exp(a), lo: -9, hi: 9},
    'ln(1+x)': {f: x => x > -1 ? Math.log(1 + x) : NaN, dk: (k, a) => k === 0 ? Math.log(1 + a) : Math.pow(-1, k - 1) * fact(k - 1) / Math.pow(1 + a, k), lo: -0.95, hi: 9}
  };
  const st = {k: 'sin x', n: 3, a: 0}; let cancel = null;
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const poly = x => { const F = FN[st.k]; let s = 0, pw = 1; for (let k = 0; k <= st.n; k++){ s += F.dk(k, st.a) / fact(k) * pw; pw *= (x - st.a); } return s; };
  const P = new Plane(fig, {range: 3.2, hint: 'drag the purple centre point', draw: p => {
    const col = p.col, F = FN[st.k]; p.bg();
    calcPlot(p, x => x < F.lo ? NaN : F.f(x), col.k, 4, {alpha: .55, n: 600});
    calcPlot(p, poly, col.v, 2.6, {n: 600});
    p.dot([st.a, F.f(st.a)], col.w, 5);
    const terms = []; for (let k = 0; k <= Math.min(st.n, 5); k++){ const c = F.dk(k, st.a) / fact(k); if (Math.abs(c) > 1e-10) terms.push((k && Math.abs(Math.abs(c) - 1) < 1e-12 ? (c < 0 ? '−' : '') : fmt(c, 4)) + (k ? (st.a === 0 ? (k > 1 ? 'x' + '⁰¹²³⁴⁵'[k] : 'x') : '(x − ' + fmt(st.a) + ')' + (k > 1 ? '⁰¹²³⁴⁵'[k] : '')) : '')); }
    const x1 = st.a + 0.5, x2 = st.a + 2;
    read.innerHTML = 'degree ' + st.n + ' around a = ' + fmt(st.a) + ': P(x) = ' + (terms.join(' + ').replace(/\+ −/g, '− ') || '0') + (st.n > 5 ? ' + …' : '') +
      '<br>error at a + 0.5: <b>' + fmt(Math.abs(poly(x1) - F.f(x1)), 6) + '</b> &nbsp; error at a + 2: <b>' + fmt(Math.abs(poly(x2) - F.f(x2)), 4) + '</b>' +
      (st.k === 'ln(1+x)' && x2 > 1 ? ' <span class="muted">(points beyond x = 1 lie outside where this series converges around 0)</span>' : '');
  }});
  P.handles.push({get: () => [st.a, FN[st.k].f(st.a)], set: (x, y) => { const F = FN[st.k]; st.a = Math.round(clamp(x, Math.max(F.lo + 0.3, -4), 4) * 10) / 10; }, color: 'w', snap: false, start: () => cancel && cancel()});
  const g = group(ctrl, 'f(x) ='); Object.keys(FN).forEach(k => button(g, k, () => { cancel && cancel(); st.k = k; if (k === 'ln(1+x)') st.a = Math.max(st.a, 0); P.render(); }));
  const g2 = group(ctrl); const ns = slider(g2, 'degree n', 0, 15, 1, st.n, v => { cancel && cancel(); st.n = Math.round(v); P.render(); });
  button(g2, 'Add terms one by one', () => { cancel && cancel(); cancel = tween(4000, t => { const n = Math.round(15 * t); if (n !== st.n){ st.n = n; ns.set(n); P.render(); } }); }, 'primary');
  button(g2, 'Centre at 0', () => { st.a = 0; P.render(); });
};

/* ---------- heat map + contours for f(x, y) on a Plane ---------- */
function calcHeat(p, f, lo, hi, cell){
  const c = p.ctx, col = p.col; cell = cell || 7; c.save(); c.fillStyle = col.i;
  for (let py = 0; py < p.H; py += cell) for (let px = 0; px < p.W; px += cell){
    const [x, y] = p.inv(px + cell / 2, py + cell / 2), v = (f(x, y) - lo) / (hi - lo);
    c.globalAlpha = 0.04 + 0.42 * clamp(v, 0, 1); c.fillRect(px, py, cell, cell);
  }
  c.restore();
}
function calcContour(p, f, levels, color, lw, alpha, cell){
  const c = p.ctx; cell = cell || 8; const nx = Math.ceil(p.W / cell) + 1, ny = Math.ceil(p.H / cell) + 1, V = [];
  for (let j = 0; j < ny; j++){ const row = []; for (let i = 0; i < nx; i++){ const [x, y] = p.inv(i * cell, j * cell); row.push(f(x, y)); } V.push(row); }
  c.save(); c.strokeStyle = color; c.lineWidth = lw || 1; c.globalAlpha = alpha == null ? 1 : alpha; c.beginPath();
  for (const L of levels) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++){
    const a = V[j][i], b = V[j][i + 1], d = V[j + 1][i], e = V[j + 1][i + 1], pts = [];
    const edge = (v0, v1, x0, y0, x1, y1) => { if ((v0 - L) * (v1 - L) < 0){ const t = (L - v0) / (v1 - v0); pts.push([x0 + (x1 - x0) * t, y0 + (y1 - y0) * t]); } };
    const X = i * cell, Y = j * cell;
    edge(a, b, X, Y, X + cell, Y); edge(b, e, X + cell, Y, X + cell, Y + cell); edge(d, e, X, Y + cell, X + cell, Y + cell); edge(a, d, X, Y, X, Y + cell);
    if (pts.length >= 2){ c.moveTo(pts[0][0], pts[0][1]); c.lineTo(pts[1][0], pts[1][1]); if (pts.length === 4){ c.moveTo(pts[2][0], pts[2][1]); c.lineTo(pts[3][0], pts[3][1]); } }
  }
  c.stroke(); c.restore();
}

/* ============================== CH8: gradient on a height map ============================== */
FIG.calcGradient = function(fig){
  const FN = {
    'stretched bowl': {f: (x, y) => 0.5 * x * x + 2.5 * y * y, g: (x, y) => [x, 5 * y], lo: 0, hi: 14, lv: [0.25, 1, 2, 3.5, 5.5, 8, 11, 14]},
    'round bowl': {f: (x, y) => 0.6 * (x * x + y * y), g: (x, y) => [1.2 * x, 1.2 * y], lo: 0, hi: 9, lv: [0.3, 1, 2, 3.5, 5, 7, 9]},
    'two hills': {f: (x, y) => 3 * Math.exp(-((x - 1.5) ** 2 + (y - 0.5) ** 2) / 1.2) + 2 * Math.exp(-((x + 1.8) ** 2 + (y + 0.8) ** 2) / 0.9),
      g: (x, y) => { const A = 3 * Math.exp(-((x - 1.5) ** 2 + (y - 0.5) ** 2) / 1.2), B = 2 * Math.exp(-((x + 1.8) ** 2 + (y + 0.8) ** 2) / 0.9);
        return [-A * 2 * (x - 1.5) / 1.2 - B * 2 * (x + 1.8) / 0.9, -A * 2 * (y - 0.5) / 1.2 - B * 2 * (y + 0.8) / 0.9]; }, lo: 0, hi: 3, lv: [0.2, 0.5, 0.9, 1.3, 1.7, 2.1, 2.5, 2.85]}
  };
  const st = {k: 'stretched bowl', pt: [-2.2, 0.8], lr: 0.3, path: []}; let cancel = null;
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const P = new Plane(fig, {range: 3, hint: 'drag the gold point', draw: p => {
    const col = p.col, F = FN[st.k], [x, y] = st.pt, fv = F.f(x, y), g = F.g(x, y), gn = Math.hypot(g[0], g[1]);
    calcHeat(p, F.f, F.lo, F.hi);
    calcContour(p, F.f, F.lv, col.ink2, 1, .45);
    calcContour(p, F.f, [fv], col.v, 2.5, 1, 5);
    p.line([1, 0], col.gridaxis, 1, null, .5); p.line([0, 1], col.gridaxis, 1, null, .5);
    if (st.path.length > 1){ const c = p.ctx; c.save(); c.strokeStyle = col.w; c.lineWidth = 2.2; c.beginPath(); st.path.forEach((q, i) => { const [X, Y] = p.P(q); i ? c.lineTo(X, Y) : c.moveTo(X, Y); }); c.stroke(); c.restore();
      st.path.forEach(q => p.dot(q, col.w, 3)); }
    const sc = gn > 1e-9 ? Math.min(1.6, 0.35 * gn + 0.5) / gn : 0;
    if (gn > 1e-6){ p.arrow(st.pt, [x + g[0] * sc, y + g[1] * sc], col.w, 3.5, '∇f');
      p.arrow(st.pt, [x - g[0] * sc * 0.6, y - g[1] * sc * 0.6], col.j, 2, '−∇f', {dash: [5, 4], alpha: .8});
      const t = [-g[1] / gn * 0.7, g[0] / gn * 0.7]; p.ctx.save(); p.ctx.strokeStyle = col.v; p.ctx.lineWidth = 2; p.ctx.setLineDash([2, 3]); p.ctx.beginPath(); p.seg(V.sub(st.pt, t), V.add(st.pt, t)); p.ctx.stroke(); p.ctx.restore(); }
    const last = st.path.length ? st.path[st.path.length - 1] : null;
    read.innerHTML = 'f' + vs(st.pt) + ' = <b>' + fmt(fv, 3) + '</b> &nbsp; ∇f = (∂f/∂x, ∂f/∂y) = <b class="cw">' + vs(g.map(v => +v.toFixed(3))) + '</b>, &nbsp;|∇f| = ' + fmt(gn, 3) + ' (the steepest slope here)' +
      '<br><span class="muted">The gold dotted line is the contour direction; ∇f · (that direction) = 0.</span>' +
      (last ? '<br>Descent: ' + (st.path.length - 1) + ' steps with η = ' + fmt(st.lr, 2) + ', ending at ' + vs(last) + ' where f = ' + fmt(F.f(last[0], last[1]), 4) : '');
  }});
  P.handles.push({get: () => st.pt, set: (x, y) => { st.pt = [x, y]; st.path = []; }, color: 'v', snap: false, start: () => cancel && cancel()});
  const g = group(ctrl, 'f ='); Object.keys(FN).forEach(k => button(g, k, () => { cancel && cancel(); st.k = k; st.path = []; P.render(); }));
  const g2 = group(ctrl);
  slider(g2, 'learning rate η', 0.02, 0.42, 0.01, st.lr, v => { st.lr = v; P.render(); });
  button(g2, 'Descend', () => { cancel && cancel(); const F = FN[st.k]; st.path = [st.pt.slice()]; let k = 0;
    const step = () => { const q = st.path[st.path.length - 1], gg = F.g(q[0], q[1]); const nq = [q[0] - st.lr * gg[0], q[1] - st.lr * gg[1]];
      if (!isFinite(nq[0]) || Math.abs(nq[0]) > 50 || Math.abs(nq[1]) > 50) return false; st.path.push(nq); return true; };
    cancel = tween(2400, t => { while (k < Math.round(40 * t)){ k++; if (!step()) break; } P.render(); }); }, 'primary');
  button(g2, 'Clear path', () => { cancel && cancel(); st.path = []; P.render(); });
};

/* ============================== CH9: Jacobian as a local linear map ============================== */
FIG.calcJacobian = function(fig){
  const A = 0.45;
  const F = (x, y) => [x + A * Math.sin(1.2 * y), y + A * Math.sin(1.1 * x) + 0.08 * x * x];
  const J = (x, y) => [1, 1.2 * A * Math.cos(1.2 * y), 1.1 * A * Math.cos(1.1 * x) + 0.16 * x, 1];
  const st = {p: [0.8, 0.4], s: 0.9, src: true};
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const P = new Plane(fig, {range: 3.4, hint: 'drag the gold point', draw: p => {
    const col = p.col, c = p.ctx, [x0, y0] = st.p, F0 = F(x0, y0), Jm = J(x0, y0), h = st.s / 2;
    // warped grid
    c.save(); c.strokeStyle = col.tgrid; c.lineWidth = 1; c.globalAlpha = .8; c.beginPath();
    for (let k = -7; k <= 7; k++){ for (let i = 0; i <= 80; i++){ const t = -7 + 14 * i / 80, q = F(k, t); const [X, Y] = p.P(q); i ? c.lineTo(X, Y) : c.moveTo(X, Y); }
      for (let i = 0; i <= 80; i++){ const t = -7 + 14 * i / 80, q = F(t, k); const [X, Y] = p.P(q); i ? c.lineTo(X, Y) : c.moveTo(X, Y); } }
    c.stroke(); c.restore();
    const corners = [[-h, -h], [h, -h], [h, h], [-h, h]];
    if (st.src) p.poly(corners.map(d => [x0 + d[0], y0 + d[1]]), col.w, col.w, 1.5, .18, [4, 3]);
    const patch = []; for (let e = 0; e < 4; e++){ const a = corners[e], b = corners[(e + 1) % 4]; for (let i = 0; i < 24; i++){ const t = i / 24; patch.push(F(x0 + a[0] + (b[0] - a[0]) * t, y0 + a[1] + (b[1] - a[1]) * t)); } }
    p.poly(patch, col.v, col.v, 2, .3);
    const lin = corners.map(d => [F0[0] + Jm[0] * d[0] + Jm[1] * d[1], F0[1] + Jm[2] * d[0] + Jm[3] * d[1]]);
    p.poly(lin, null, col.i, 2.2, 1, [6, 4]);
    p.arrow(F0, [F0[0] + Jm[0] * 0.9, F0[1] + Jm[2] * 0.9], col.i, 2.5, 'J·e₁');
    p.arrow(F0, [F0[0] + Jm[1] * 0.9, F0[1] + Jm[3] * 0.9], col.j, 2.5, 'J·e₂');
    // area comparison
    let ar = 0; for (let i = 0; i < patch.length; i++){ const a = patch[i], b = patch[(i + 1) % patch.length]; ar += a[0] * b[1] - a[1] * b[0]; } ar = Math.abs(ar) / 2;
    const det = Jm[0] * Jm[3] - Jm[1] * Jm[2];
    read.innerHTML = 'point (x, y) = ' + vs(st.p) + ' → F = ' + vs(F0) + '<br>Jacobian J = ' + m2h(Jm) + ' &nbsp; det J = <b>' + fmt(det, 3) + '</b>' +
      '<br>square of side ' + fmt(st.s) + ' (area ' + fmt(st.s * st.s, 3) + ') → curvy patch area <b class="cv">' + fmt(ar, 4) + '</b>; Jacobian predicts det × area = <b class="ci">' + fmt(det * st.s * st.s, 4) + '</b>' +
      ' <span class="muted">(ratio ' + fmt(ar / (det * st.s * st.s), 4) + ')</span>';
  }});
  P.handles.push({get: () => F(st.p[0], st.p[1]), set: (X, Y) => { // invert F by a few Newton steps
    let q = st.p.slice(); for (let it = 0; it < 12; it++){ const f = F(q[0], q[1]), r = [f[0] - X, f[1] - Y], Ji = M2.inv(J(q[0], q[1])); if (!Ji) break; const d = M2.ap(Ji, r); q = [q[0] - d[0], q[1] - d[1]]; }
    if (isFinite(q[0]) && isFinite(q[1])) st.p = [clamp(q[0], -4, 4), clamp(q[1], -3, 3)]; }, color: 'v', snap: false});
  const g = group(ctrl);
  const ss = slider(g, 'square size', 0.05, 2, 0.05, st.s, v => { st.s = v; P.render(); });
  button(g, 'Shrink the square', () => { const s0 = st.s; tween(1400, t => { st.s = s0 + (0.1 - s0) * t; ss.set(st.s); P.render(); }); }, 'primary');
  check(g, ' show the input square', true, v => { st.src = v; P.render(); });
};

/* ============================== CH10: Hessian curvature (3D surface) ============================== */
FIG.calcHessian = function(fig){
  const st = {a: 2, b: 0.6, c: 0.8};
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const eig = () => { const {a, b, c} = st, tr = a + c, dt = a * c - b * b, disc = Math.sqrt(Math.max(0, tr * tr / 4 - dt)), l1 = tr / 2 + disc, l2 = tr / 2 - disc;
    const v = l => Math.abs(b) > 1e-9 ? V.sc([b, l - a], 1 / Math.hypot(b, l - a)) : (Math.abs(l - a) < 1e-9 ? [1, 0] : [0, 1]);
    let v1 = v(l1), v2 = v(l2); if (Math.abs(l1 - l2) < 1e-9){ v1 = [1, 0]; v2 = [0, 1]; } return [[l1, v1], [l2, v2]]; };
  const S = new Scene3D(fig, {range: 3.1, draw: s => {
    const col = s.col, {a, b, c} = st, f = (x, y) => 0.25 * (a * x * x + 2 * b * x * y + c * y * y), Z = z => clamp(z, -2.2, 2.2), N = 2;
    s.floor(null, col.grid, .6, 2); s.axes(2.4);
    for (let k = -8; k <= 8; k++){ const t = k / 4;
      for (const dir of [0, 1]){ let prev = null; for (let i = 0; i <= 32; i++){ const u = -N + 2 * N * i / 32, x = dir ? t : u, y = dir ? u : t, z = f(x, y), q = [x, y, Z(z)];
        if (prev && Math.abs(z) <= 2.2) s.line(prev, q, z >= 0 ? col.i : col.j, 1.3, {alpha: .75}); prev = q; } } }
    eig().forEach(([l, v], i) => { const L = 1.8; s.arrow([0, 0, 0], [v[0] * L, v[1] * L, 0], i ? col.w : col.v, 3, 'λ' + (i + 1) + ' = ' + fmt(l, 2));
      s.line([-v[0] * L, -v[1] * L, 0], [0, 0, 0], i ? col.w : col.v, 1.5, {alpha: .5, dash: [4, 4]});
      let prev = null; for (let k = 0; k <= 24; k++){ const t = -L + 2 * L * k / 24, z = 0.5 * l * t * t * 0.5, q = [v[0] * t, v[1] * t, Z(z)]; if (prev && Math.abs(z) <= 2.2) s.line(prev, q, i ? col.w : col.v, 3); prev = q; } });
    const [[l1], [l2]] = eig(), det = a * c - b * b;
    const kind = Math.abs(l1) < 1e-6 || Math.abs(l2) < 1e-6 ? '<span class="warn">flat in one direction: the test is inconclusive</span>' : l1 > 0 && l2 > 0 ? '<span class="good">both curvatures positive: a bowl (minimum at the origin)</span>' : l1 < 0 && l2 < 0 ? '<span class="bad">both negative: a dome (maximum)</span>' : '<span class="warn">opposite signs: a saddle</span>';
    read.innerHTML = 'H = ' + m2h([a, b, b, c]) + ' &nbsp; eigenvalues <b class="cv">λ₁ = ' + fmt(l1, 3) + '</b>, <b class="cw">λ₂ = ' + fmt(l2, 3) + '</b> &nbsp; det H = λ₁λ₂ = ' + fmt(det, 3) + '<br>' + kind +
      (l1 > 0 && l2 > 0 ? '<br><span class="muted">condition number λ₁/λ₂ = ' + fmt(l1 / l2, 2) + '; gradient descent is stable for η &lt; 2/λ₁ = ' + fmt(2 / l1, 3) + '</span>' : '');
  }});
  const g = group(ctrl);
  slider(g, 'a = f<sub>xx</sub>', -3, 3, 0.1, st.a, v => { st.a = v; S.render(); });
  slider(g, 'b = f<sub>xy</sub>', -3, 3, 0.1, st.b, v => { st.b = v; S.render(); });
  slider(g, 'c = f<sub>yy</sub>', -3, 3, 0.1, st.c, v => { st.c = v; S.render(); });
  const g2 = group(ctrl, 'Presets:');
  [['Bowl', [2, 0.6, 0.8]], ['Stretched bowl', [3, 0, 0.3]], ['Saddle', [1.5, 0, -1.5]], ['Tilted saddle', [2, 3, 2]], ['Dome', [-2, 0.5, -1]]].forEach(([n, v]) => button(g2, n, () => { [st.a, st.b, st.c] = v; S.render(); }));
  check(g2, ' spin', false, v => S.setSpin(v));
};

/* ============================== CH11: softmax + cross-entropy gradient ============================== */
FIG.calcSoftmax = function(fig){
  const st = {z: [1.5, 0.5, -0.5, 2.2], k: 0, lr: 1, hist: []}; const names = ['cat', 'dog', 'bird', 'fish'];
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const soft = z => { const m = Math.max(...z), e = z.map(v => Math.exp(v - m)), s = e.reduce((a, b) => a + b, 0); return e.map(v => v / s); };
  const P = new Plane(fig, {range: 3, draw: p => {
    const col = p.col, c = p.ctx, W = p.W, H = p.H, pr = soft(st.z), g = pr.map((v, i) => v - (i === st.k ? 1 : 0));
    const L = -Math.log(pr[st.k]), n = 4, left = 64, right = W - 16, slot = (right - left) / n, bw = Math.min(70, slot * 0.55);
    const top0 = 34, top1 = H * 0.47 - 12, mid2 = H * 0.78, half2 = H * 0.14;
    p.text(10, 16, 'softmax probabilities ŷ', col.ink2, {align: 'left', size: 12}); p.text(10, top1 + 42, W < 560 ? 'gradient ŷ − y' : 'gradient ŷ − y  (descent moves each logit the opposite way)', col.ink2, {align: 'left', size: 12});
    c.save(); c.strokeStyle = col.gridaxis; c.lineWidth = 1; c.beginPath(); c.moveTo(left - 8, top1 + .5); c.lineTo(right, top1 + .5); c.moveTo(left - 8, mid2 + .5); c.lineTo(right, mid2 + .5); c.stroke();
    c.setLineDash([3, 4]); c.strokeStyle = col.grid; c.beginPath(); c.moveTo(left - 8, top0); c.lineTo(right, top0); c.moveTo(left - 8, mid2 - half2); c.lineTo(right, mid2 - half2); c.moveTo(left - 8, mid2 + half2); c.lineTo(right, mid2 + half2); c.stroke(); c.restore();
    p.text(left - 12, top0, '1', col.muted, {align: 'right', size: 11}); p.text(left - 12, top1, '0', col.muted, {align: 'right', size: 11});
    p.text(left - 12, mid2 - half2, '+1', col.muted, {align: 'right', size: 11}); p.text(left - 12, mid2 + half2, '−1', col.muted, {align: 'right', size: 11});
    for (let i = 0; i < n; i++){
      const cx = left + slot * (i + 0.5), hgt = pr[i] * (top1 - top0), isK = i === st.k;
      c.save(); c.fillStyle = isK ? col.s : col.i; c.globalAlpha = .75; c.fillRect(cx - bw / 2, top1 - hgt, bw, hgt); c.restore();
      p.text(cx, Math.max(top0 + 8, top1 - hgt - 10), fmt(pr[i], 3), isK ? col.s : col.i, {size: 12, weight: '700'});
      p.text(cx, top1 + 12, names[i] + (isK ? ' ✓' : ''), isK ? col.s : col.ink2, {size: 11}); p.text(cx, top1 + 25, 'z = ' + fmt(st.z[i], 2), col.muted, {size: 10});
      const gh = g[i] * half2;
      c.save(); c.fillStyle = g[i] < 0 ? col.good : col.bad; c.globalAlpha = .7; c.fillRect(cx - bw / 2, Math.min(mid2, mid2 - gh), bw, Math.abs(gh)); c.restore();
      p.text(cx, mid2 - gh + (g[i] < 0 ? 12 : -10), (g[i] >= 0 ? '+' : '') + fmt(g[i], 3), g[i] < 0 ? col.good : col.bad, {size: 12, weight: '700'});
    }
    read.innerHTML = 'true class: <b style="color:var(--s)">' + names[st.k] + '</b> &nbsp; loss −ln ŷ<sub>' + names[st.k] + '</sub> = <b class="big">' + fmt(L, 4) + '</b>' +
      ' &nbsp; <span class="muted">gradient entries sum to ' + fmt(g.reduce((a, b) => a + b, 0), 6) + '</span>' + (st.hist.length ? '<br>loss history: ' + st.hist.map(v => fmt(v, 3)).join(' → ') : '');
  }});
  const g0 = group(ctrl, 'logits:'); const sl = st.z.map((v, i) => slider(g0, names[i], -4, 4, 0.1, v, x => { st.z[i] = x; st.hist = []; P.render(); }));
  const g1 = group(ctrl, 'true class:'); names.forEach((nm, i) => button(g1, nm, () => { st.k = i; st.hist = []; P.render(); }));
  const g2 = group(ctrl); slider(g2, 'η', 0.1, 3, 0.1, st.lr, v => { st.lr = v; });
  button(g2, 'Gradient step', () => { const pr = soft(st.z); if (!st.hist.length) st.hist.push(-Math.log(pr[st.k]));
    st.z = st.z.map((v, i) => clamp(v - st.lr * (pr[i] - (i === st.k ? 1 : 0)), -8, 8)); sl.forEach((s, i) => s.set(st.z[i]));
    st.hist.push(-Math.log(soft(st.z)[st.k])); if (st.hist.length > 7) st.hist.splice(1, 1); P.render(); }, 'primary');
  button(g2, 'Reset', () => { st.z = [1.5, 0.5, -0.5, 2.2]; st.k = 0; st.hist = []; sl.forEach((s, i) => s.set(st.z[i])); P.render(); });
};

/* ============================== CH12: step-through computation graph ============================== */
FIG.calcGraph = function(fig){
  const init = {x1: 2, w1: -0.5, x2: 1, w2: 1.5, b: 0.25, y: 1};
  const st = {v: Object.assign({}, init), t: 0, lr: 0.5, hist: []};
  // node layout (fractions of width/height) and wiring
  const N = {
    x1: {pos: [0.09, 0.08], lab: 'x₁'}, w1: {pos: [0.09, 0.28], lab: 'w₁'}, x2: {pos: [0.09, 0.5], lab: 'x₂'}, w2: {pos: [0.09, 0.7], lab: 'w₂'}, b: {pos: [0.09, 0.92], lab: 'b'},
    n1: {pos: [0.32, 0.2], lab: 'n₁ = x₁·w₁', ins: ['x1', 'w1']}, n2: {pos: [0.32, 0.62], lab: 'n₂ = x₂·w₂', ins: ['x2', 'w2']},
    s: {pos: [0.53, 0.5], lab: 's = n₁+n₂+b', ins: ['n1', 'n2', 'b']}, o: {pos: [0.72, 0.5], lab: 'o = tanh s', ins: ['s']},
    y: {pos: [0.72, 0.86], lab: 'y (target)'}, L: {pos: [0.91, 0.5], lab: 'L = (o−y)²', ins: ['o', 'y']}
  };
  const forward = ['n1', 'n2', 's', 'o', 'L'], backward = [['L'], ['o', 'y'], ['s'], ['n1', 'n2', 'b'], ['x1', 'w1', 'x2', 'w2']], T = forward.length + backward.length;
  const compute = () => { const v = st.v, r = Object.assign({}, v); r.n1 = v.x1 * v.w1; r.n2 = v.x2 * v.w2; r.s = r.n1 + r.n2 + v.b; r.o = Math.tanh(r.s); r.L = (r.o - v.y) ** 2;
    const g = {}; g.L = 1; g.o = 2 * (r.o - v.y); g.y = -2 * (r.o - v.y); g.s = (1 - r.o * r.o) * g.o; g.n1 = g.n2 = g.b = g.s;
    g.x1 = v.w1 * g.n1; g.w1 = v.x1 * g.n1; g.x2 = v.w2 * g.n2; g.w2 = v.x2 * g.n2; return [r, g]; };
  const explain = [
    'Forward: n₁ = x₁·w₁.', 'Forward: n₂ = x₂·w₂.', 'Forward: s = n₁ + n₂ + b.', 'Forward: o = tanh(s).', 'Forward: L = (o − y)². The forward pass is done; every value is stored.',
    'Backward starts: ∂L/∂L = 1.', 'Power rule: ∂L/∂o = 2(o − y) × 1. (y gets −2(o − y), but it is data, not a weight.)', 'tanh node: ∂L/∂s = (1 − o²) × ∂L/∂o, using the stored o.',
    'Add node copies its gradient to all three inputs: ∂L/∂n₁ = ∂L/∂n₂ = ∂L/∂b = ∂L/∂s.', 'Multiply nodes swap: ∂L/∂w₁ = x₁ × ∂L/∂n₁, ∂L/∂x₁ = w₁ × ∂L/∂n₁, and the same for n₂. Done: every gradient from one backward sweep.'];
  const ctrl = panel(fig, 'ctrl'), read = panel(fig, 'read');
  const P = new Plane(fig, {range: 3, draw: p => {
    const col = p.col, c = p.ctx, W = p.W, H = p.H, [val, grd] = compute(), small = W < 560;
    const bw = Math.min(112, W * 0.16), bh = small ? 40 : 46, pos = k => [Math.max(bw / 2 + 4, Math.min(W - bw / 2 - 4, N[k].pos[0] * W)), 14 + N[k].pos[1] * (H - 40)];
    const shownV = k => !N[k].ins || forward.indexOf(k) < st.t;
    const bstep = st.t - forward.length, shownG = k => backward.some((grp, i) => i < bstep && grp.indexOf(k) >= 0);
    const active = st.t === 0 ? [] : st.t <= forward.length ? [forward[st.t - 1]] : backward[bstep - 1];
    // edges
    Object.keys(N).forEach(k => (N[k].ins || []).forEach(u => { const [x0, y0] = pos(u), [x1, y1] = pos(k);
      c.save(); c.strokeStyle = shownG(u) ? col.w : col.line; c.lineWidth = shownG(u) ? 2.2 : 1.4; c.beginPath(); c.moveTo(x0 + bw / 2, y0); c.bezierCurveTo(x0 + bw / 2 + 30, y0, x1 - bw / 2 - 30, y1, x1 - bw / 2, y1); c.stroke();
      c.fillStyle = c.strokeStyle; c.beginPath(); c.moveTo(x1 - bw / 2, y1); c.lineTo(x1 - bw / 2 - 8, y1 - 4); c.lineTo(x1 - bw / 2 - 8, y1 + 4); c.fill(); c.restore(); }));
    // nodes
    Object.keys(N).forEach(k => { const [x, y] = pos(k), on = active.indexOf(k) >= 0;
      calcBox(p, x, y, bw, bh, on ? col.fill : col.canvas, on ? col.v : (N[k].ins ? col.ink2 : col.line), 1);
      p.text(x, y - bh / 2 + 10, N[k].lab, col.ink2, {size: small ? 9 : 11});
      p.text(x, y + 2, shownV(k) ? fmt(val[k], 4) : '?', col.ink, {size: small ? 11 : 13, weight: '700'});
      if (shownG(k)) p.text(x, y + bh / 2 - 8, 'grad ' + fmt(grd[k], 4), col.w, {size: small ? 9 : 11, weight: '700'}); });
    const phase = st.t === 0 ? 'Press Step to start the forward pass.' : explain[st.t - 1];
    read.innerHTML = '<b>Step ' + st.t + ' / ' + T + ':</b> ' + phase + (st.t === T ? '<br>Weight gradients: ∂L/∂w₁ = <b class="cw">' + fmt(grd.w1, 4) + '</b>, ∂L/∂w₂ = <b class="cw">' + fmt(grd.w2, 4) + '</b>, ∂L/∂b = <b class="cw">' + fmt(grd.b, 4) + '</b>' : '') +
      (st.hist.length ? '<br>loss after each train step: ' + st.hist.map(v => fmt(v, 4)).join(' → ') : '');
  }});
  const g = group(ctrl);
  button(g, 'Step', () => { st.t = (st.t + 1) % (T + 1); P.render(); }, 'primary');
  button(g, 'Back', () => { st.t = Math.max(0, st.t - 1); P.render(); });
  button(g, 'Run all', () => { st.t = T; P.render(); });
  button(g, 'Train step', () => { const [r, gr] = compute(); if (!st.hist.length) st.hist.push(r.L);
    ['w1', 'w2', 'b'].forEach(k => { st.v[k] -= st.lr * gr[k]; }); st.hist.push(compute()[0].L); if (st.hist.length > 6) st.hist.splice(1, 1); st.t = T; P.render(); });
  button(g, 'Reset', () => { st.v = Object.assign({}, init); st.t = 0; st.hist = []; P.render(); });
  slider(group(ctrl), 'η (train step)', 0.05, 2, 0.05, st.lr, v => { st.lr = v; });
};
