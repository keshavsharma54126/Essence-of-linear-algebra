// Drives real Chrome over the DevTools protocol: installability, service worker, and both pages offline.
// Usage: node tools/smoke_pwa.mjs <devtools-port> <base-url>
const port = +(process.argv[2] || 9333), BASE = process.argv[3] || 'http://127.0.0.1:8765/';
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function json(path) { for (let i = 0; i < 75; i++) { try { return await (await fetch(`http://127.0.0.1:${port}${path}`)).json(); } catch { await sleep(200); } } throw new Error('Chrome DevTools not reachable'); }
const page = (await json('/json/list')).find(t => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r, { once: true }));
let id = 0; const pending = new Map(); const events = [];
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } else if (m.method) events.push(m); });
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const evalJs = async (expr) => (await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true })).result?.result?.value;
const fails = []; const expect = (cond, msg) => { console.log((cond ? '  ok   ' : '  FAIL ') + msg); if (!cond) fails.push(msg); };
await send('Page.enable'); await send('Runtime.enable'); await send('Network.enable');

await send('Page.navigate', { url: BASE }); await sleep(3500);
expect((await evalJs('document.title')).startsWith('Math for ML'), 'home page loads');
const man = await send('Page.getAppManifest');
const parsed = JSON.parse(man.result?.data || '{}');
expect(parsed.name === 'Math for ML' && (man.result?.errors || []).length === 0, 'manifest parsed without errors (' + parsed.name + ')');
const inst = (await send('Page.getInstallabilityErrors')).result?.installabilityErrors || [];
expect(inst.length === 0, 'installable (installability errors: ' + JSON.stringify(inst) + ')');
const sw = await evalJs('navigator.serviceWorker.ready.then(r => r.active && r.active.state)');
expect(sw === 'activated', 'service worker active');
await send('Page.reload'); await sleep(2500);
expect(await evalJs('!!navigator.serviceWorker.controller'), 'service worker controls the page');
expect(await evalJs(`Promise.all(['icons/icon-192.png','icons/icon-512.png','icons/maskable-512.png','icons/apple-touch-icon.png','og-math-for-ml.jpg','og-image.jpg'].map(u=>fetch(u).then(r=>r.status))).then(a=>a.every(s=>s===200))`), 'icons and banners load');

await send('Page.navigate', { url: 'about:blank' }); await sleep(300);
await send('Page.navigate', { url: BASE + '#ch6' }); await sleep(2500);
expect((await evalJs('location.pathname + location.hash')) === '/linear-algebra/#ch6', 'old link /#ch6 forwards to /linear-algebra/#ch6');
await send('Page.navigate', { url: BASE + 'linear-algebra/' }); await sleep(3500);
const la = await evalJs(`({t: document.title, f: document.querySelectorAll('figure.fig canvas').length, q: document.querySelectorAll('.q').length, c: document.querySelectorAll('.codeprob').length, tc: document.querySelectorAll('.tcard').length, home: (document.querySelector('.homelink')||{}).getAttribute && document.querySelector('.homelink').getAttribute('href')})`);
expect(la.f === 18 && la.q === 120 && la.c === 23 && la.tc === 10, `linear algebra page complete (figures ${la.f}, questions ${la.q}, coding ${la.c}, tests ${la.tc})`);
expect(la.home === '../', 'linear algebra page links back to home');

const others = (parsed.shortcuts || []).map(s => s.url).filter(u => u !== 'linear-algebra/');
for (const u of others) {
  await send('Page.navigate', { url: BASE + u }); await sleep(3500);
  const m = await evalJs(`({t: document.title, f: document.querySelectorAll('figure.fig canvas').length, q: document.querySelectorAll('.q').length, home: (document.querySelector('.homelink')||{getAttribute(){}}).getAttribute('href')})`);
  expect(m && m.f > 0 && m.q > 0 && m.home === '../', `module ${u} loads (${m && m.t}: figures ${m && m.f}, questions ${m && m.q})`);
}
const homeCards = await (async () => { await send('Page.navigate', { url: BASE }); await sleep(2000); return evalJs(`document.querySelectorAll('.card.live').length`); })();
expect(homeCards === 1 + others.length, `home page shows ${homeCards} live module cards (expected ${1 + others.length})`);

await send('Network.emulateNetworkConditions', { offline: true, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });
await send('Page.navigate', { url: BASE + '?offline=1' }); await sleep(2500);
expect((await evalJs('document.title')).startsWith('Math for ML'), 'home page works offline');
await send('Page.navigate', { url: BASE + 'linear-algebra/?offline=1' }); await sleep(3000);
const off = await evalJs(`({f: document.querySelectorAll('figure.fig canvas').length, q: document.querySelectorAll('.q').length})`);
expect(off && off.f === 18 && off.q === 120, 'linear algebra works offline (' + JSON.stringify(off) + ')');
for (const u of others) {
  await send('Page.navigate', { url: BASE + u + '?offline=1' }); await sleep(3000);
  const o = await evalJs(`({f: document.querySelectorAll('figure.fig canvas').length, q: document.querySelectorAll('.q').length, katexCss: [...document.styleSheets].some(s => (s.href||'').includes('katex') && s.cssRules.length > 0)})`);
  expect(o && o.f > 0 && o.q > 0 && o.katexCss, `module ${u} works offline, math fonts included (${JSON.stringify(o)})`);
}
await send('Network.emulateNetworkConditions', { offline: false, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });

const errs = events.filter(e => e.method === 'Runtime.exceptionThrown' || (e.method === 'Runtime.consoleAPICalled' && e.params.type === 'error'));
expect(errs.length === 0, 'no console errors' + (errs.length ? ': ' + JSON.stringify(errs[0].params).slice(0, 300) : ''));
console.log(fails.length ? `PWA smoke test: ${fails.length} FAILED` : 'PWA smoke test: all passed');
ws.close(); process.exit(fails.length ? 1 : 0);
