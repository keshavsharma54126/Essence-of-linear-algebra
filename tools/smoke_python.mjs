// Runs a coding problem online, then offline, to check Pyodide is served from the service-worker cache.
// Usage: node tools/smoke_python.mjs <devtools-port> <base-url>
const port = +(process.argv[2] || 9333), BASE = process.argv[3] || 'http://127.0.0.1:8765/';
const PAGE = BASE + 'linear-algebra/';
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function json(path) { for (let i = 0; i < 75; i++) { try { return await (await fetch(`http://127.0.0.1:${port}${path}`)).json(); } catch { await sleep(200); } } throw new Error('Chrome DevTools not reachable'); }
const page = (await json('/json/list')).find(t => t.type === 'page');
const ws = new WebSocket(page.webSocketDebuggerUrl);
await new Promise(r => ws.addEventListener('open', r, { once: true }));
let id = 0; const pending = new Map();
ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pending.has(m.id)) { pending.get(m.id)(m); pending.delete(m.id); } });
const send = (method, params = {}) => new Promise(r => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const evalJs = async (expr) => { const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true }); return r.result?.result?.value ?? r.result?.exceptionDetails?.text; };
const RUN = `(async () => {
  const b = document.querySelector('.codeprob[data-prob=ch1b]'); const ta = b.querySelector('textarea');
  ta.value = b.querySelector('.cp-sol pre').textContent; ta.dispatchEvent(new Event('input'));
  const s = [...b.querySelectorAll('button')].find(x => x.textContent.startsWith('Submit')); s.click();
  await new Promise(r => setTimeout(r, 100)); const t0 = Date.now();
  while (s.disabled && Date.now() - t0 < 90000) await new Promise(r => setTimeout(r, 250));
  return b.querySelector('.cp-out').innerText.split('\\n')[0];
})()`;
const fails = []; const expect = (cond, msg) => { console.log((cond ? '  ok   ' : '  FAIL ') + msg); if (!cond) fails.push(msg); };
await send('Page.enable'); await send('Runtime.enable'); await send('Network.enable');
await send('Page.navigate', { url: PAGE }); await sleep(3000);
await send('Page.reload'); await sleep(3000);
const online = await evalJs(RUN);
expect(/All 5 tests passed/.test(online || ''), 'Python runs online: ' + online);
await send('Network.emulateNetworkConditions', { offline: true, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });
await send('Page.navigate', { url: PAGE + '?offline=1' }); await sleep(3000);
const offline = await evalJs(RUN);
expect(/All 5 tests passed/.test(offline || ''), 'Python runs offline: ' + offline);
console.log(fails.length ? `Python smoke test: ${fails.length} FAILED` : 'Python smoke test: all passed');
ws.close(); process.exit(fails.length ? 1 : 0);
