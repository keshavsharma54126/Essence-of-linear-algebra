// Real-Chrome sweep of one module page.  Usage: node tools/smoke_module.mjs <devtools-port> <base-url> <slug>
const port = +(process.argv[2] || 9333), BASE = process.argv[3] || 'http://127.0.0.1:8765/', SLUG = process.argv[4];
const URL0 = BASE + SLUG + '/';
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function json(path) { for (let i = 0; i < 75; i++) { try { return await (await fetch(`http://127.0.0.1:${port}${path}`)).json(); } catch { await sleep(200); } } throw new Error('Chrome DevTools not reachable'); }
const page = (await json('/json/list')).find(t => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r, { once: true }));
let id = 0; const pending = new Map(); const events = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else if (m.method) events.push(m); });
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const evalJs = async (expr, timeout = 600000) => {
  const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true, timeout });
  if (r.result?.exceptionDetails) return { __error: r.result.exceptionDetails.exception?.description || r.result.exceptionDetails.text };
  return r.result?.result?.value;
};
const fails = []; const expect = (cond, msg) => { console.log((cond ? '  ok   ' : '  FAIL ') + msg); if (!cond) fails.push(msg); };
const errorsSoFar = () => events.filter(e => e.method === 'Runtime.exceptionThrown' || (e.method === 'Runtime.consoleAPICalled' && e.params.type === 'error'))
  .map(e => (e.params.exceptionDetails?.exception?.description || JSON.stringify(e.params.args || e.params).slice(0, 300)).split('\n')[0]);

await send('Page.enable'); await send('Runtime.enable');
await send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 900, deviceScaleFactor: 1, mobile: false });
await send('Page.navigate', { url: URL0 }); await sleep(3500);
await evalJs('window.confirm = () => true; window.alert = () => {}; true');

const info = await evalJs(`({title: document.title, figs: document.querySelectorAll('figure.fig[data-fig]').length, canvases: document.querySelectorAll('figure.fig canvas').length,
  qs: document.querySelectorAll('.q').length, code: document.querySelectorAll('.codeprob').length, tests: document.querySelectorAll('.tcard').length,
  katexErrors: document.querySelectorAll('.katex-error').length, rawTex: /\\\\\\(|\\\\\\[/.test(document.querySelector('main').innerText)})`);
expect(info && !info.__error, 'page loads: ' + (info && info.title));
expect(info.canvases === info.figs && info.figs > 0, `every figure has a canvas (${info.canvases}/${info.figs})`);
expect(info.katexErrors === 0 && !info.rawTex, 'all math typeset (no raw \\( \\) left, no KaTeX errors)');

// every canvas actually draws something
const blank = await evalJs(`(async () => { const out = []; for (const f of document.querySelectorAll('figure.fig')) { f.scrollIntoView({block:'center'}); await new Promise(r => setTimeout(r, 120));
  const cv = f.querySelector('canvas'); if (!cv || !cv.width) { out.push(f.dataset.fig + ' (no size)'); continue; }
  const d = cv.getContext('2d').getImageData(0, 0, cv.width, cv.height).data; const s = new Set(); for (let i = 0; i < d.length; i += 4 * 211) s.add(d[i] + ',' + d[i+1] + ',' + d[i+2]);
  if (s.size < 6) out.push(f.dataset.fig + ' (' + s.size + ' colours)'); } return out; })()`);
expect(Array.isArray(blank) && blank.length === 0, 'every figure draws something' + (blank && blank.length ? ': blank → ' + blank.join(', ') : ''));

// press every control in every figure
const before = errorsSoFar().length;
const sweep = await evalJs(`(async () => { let n = 0; for (const f of document.querySelectorAll('figure.fig')) { f.scrollIntoView({block:'center'});
  for (const b of f.querySelectorAll('button')) { b.click(); n++; await new Promise(r => setTimeout(r, 40)); }
  for (const c of f.querySelectorAll('input[type=checkbox]')) { c.click(); n++; }
  for (const s of f.querySelectorAll('input[type=range]')) { for (const t of [0.15, 0.85]) { s.value = +s.min + t * (s.max - s.min); s.dispatchEvent(new Event('input')); n++; } }
  for (const i of f.querySelectorAll('input[type=number]')) { const v = i.value; i.value = (+v || 0) + 1; i.dispatchEvent(new Event('input')); i.value = v; i.dispatchEvent(new Event('input')); n++; }
  for (const s of f.querySelectorAll('select')) { if (s.options.length > 1) { s.selectedIndex = 1; s.dispatchEvent(new Event('change')); n++; } }
  await new Promise(r => setTimeout(r, 250)); } await new Promise(r => setTimeout(r, 2500)); return n; })()`);
const after = errorsSoFar();
expect(after.length === before, `pressed ${sweep} figure controls with no errors` + (after.length > before ? ': ' + after.slice(before, before + 3).join(' | ') : ''));
await send('Page.reload'); await sleep(3000); await evalJs('window.confirm = () => true; true');

// drag on every figure (handles and 3D rotation)
const dragBefore = errorsSoFar().length;
await evalJs(`(async () => { for (const cv of document.querySelectorAll('figure.fig canvas')) { cv.scrollIntoView({block:'center'}); const r = cv.getBoundingClientRect();
  const ev = (t, x, y) => cv.dispatchEvent(new PointerEvent(t, {clientX: x, clientY: y, bubbles: true, pointerId: 1, pointerType: 'mouse', isPrimary: true}));
  for (const [fx, fy] of [[0.5, 0.5], [0.6, 0.4], [0.35, 0.6]]) { const x = r.left + r.width * fx, y = r.top + r.height * fy; ev('pointerdown', x, y);
    for (let k = 1; k <= 4; k++) ev('pointermove', x + 12 * k, y - 8 * k); ev('pointerup', x + 48, y - 32); }
  await new Promise(r => setTimeout(r, 60)); } return true; })()`);
await sleep(500);
expect(errorsSoFar().length === dragBefore, 'dragging on every figure causes no errors');

// every practice question: pick the correct option -> marked correct
const mcq = await evalJs(`(() => { const bad = []; for (const q of document.querySelectorAll('.q')) { const r = [...q.querySelectorAll('.choices input')].find(i => i.value === '1');
  if (!r) { bad.push(q.dataset.qid + ' (no correct option)'); continue; } r.click(); q.querySelector('.qrow .btn').click();
  if (!/Correct/.test(q.querySelector('.qrow').textContent) || !q.querySelector('details').open) bad.push(q.dataset.qid); } return {n: document.querySelectorAll('.q').length, bad}; })()`);
expect(mcq.bad.length === 0, `all ${mcq.n} practice questions grade correctly` + (mcq.bad.length ? ': ' + mcq.bad.slice(0, 5).join(', ') : ''));

// every chapter coding problem: reference solution passes in Pyodide
const code = await evalJs(`(async () => { const bad = []; let n = 0; for (const b of document.querySelectorAll('.codeprob')) { n++; const ta = b.querySelector('textarea');
  ta.value = b.querySelector('.cp-sol pre').textContent; ta.dispatchEvent(new Event('input'));
  const s = [...b.querySelectorAll('button')].find(x => x.textContent.startsWith('Submit')); s.click(); await new Promise(r => setTimeout(r, 80));
  const t0 = Date.now(); while (s.disabled && Date.now() - t0 < 120000) await new Promise(r => setTimeout(r, 200));
  const first = b.querySelector('.cp-out').innerText.split('\\n')[0]; if (!/All \\d+ tests passed/.test(first)) bad.push((b.dataset.prob) + ': ' + b.querySelector('.cp-out').innerText.slice(0, 300)); } return {n, bad}; })()`);
expect(code && code.bad && code.bad.length === 0, `all ${code && code.n} chapter coding problems pass in the browser's Python` + (code && code.bad && code.bad.length ? ':\n       ' + code.bad.slice(0, 4).join('\n       ') : ''));

// every final test: all-correct answers + reference code -> full marks
const tests = await evalJs(`(async () => { const res = []; const cards = document.querySelectorAll('[data-start]').length;
  for (let i = 0; i < cards; i++) { document.querySelector('[data-start="' + i + '"]').click(); document.querySelector('#tUseTimer').checked = false; document.querySelector('#tBegin').click();
    for (const d of document.querySelectorAll('.tq')) { const r = [...d.querySelectorAll('input')].find(x => x.value === '0'); r.click(); }
    for (const b of document.querySelectorAll('#tCode .codeprob')) { const ta = b.querySelector('textarea'); ta.value = b.querySelector('.cp-sol pre').textContent; ta.dispatchEvent(new Event('input')); }
    document.querySelector('#tSubmit').click(); const t0 = Date.now();
    while (!(document.querySelector('.tscore') && /\\(/.test(document.querySelector('.tscore').textContent)) && Date.now() - t0 < 180000) await new Promise(r => setTimeout(r, 250));
    const sc = (document.querySelector('.tscore') || {}).textContent || 'no score'; const m = sc.match(/(\\d+) \\/ (\\d+)/);
    res.push({i: i + 1, score: sc.trim(), full: !!m && m[1] === m[2]}); document.querySelector('#tHub').click(); }
  return res; })()`);
expect(Array.isArray(tests) && tests.length > 0 && tests.every(t => t.full), 'every final test gives full marks for correct answers: ' + JSON.stringify(tests && tests.map ? tests.map(t => t.i + ': ' + t.score) : tests));

// phone width: no sideways scrolling
await send('Emulation.setDeviceMetricsOverride', { width: 375, height: 812, deviceScaleFactor: 2, mobile: true });
await send('Page.reload'); await sleep(3000);
const wide = await evalJs(`(() => { const W = innerWidth; return [...document.querySelectorAll('main *')].filter(e => { const r = e.getBoundingClientRect(); return r.right > W + 2 && !e.closest('.tblwrap,.katex-display,.katex,.read,pre,textarea,.cp-wrap,.eq'); }).slice(0, 5).map(e => e.tagName + '.' + e.className + ' ' + Math.round(e.getBoundingClientRect().right)); })()`);
const hs = await evalJs('document.documentElement.scrollWidth > innerWidth + 1');
expect(!hs && wide.length === 0, 'no sideways scrolling on a phone' + (wide.length ? ': ' + wide.join(', ') : ''));

const errs = errorsSoFar();
expect(errs.length === 0, 'no console errors overall' + (errs.length ? ': ' + errs.slice(0, 3).join(' | ') : ''));
console.log(fails.length ? `MODULE ${SLUG} SMOKE: ${fails.length} FAILED` : `MODULE ${SLUG} SMOKE: all passed`);
ws.close(); process.exit(fails.length ? 1 : 0);
