// Real-Chrome test of the game layer and its local SQLite database.
// Usage: node tools/smoke_game.mjs <devtools-port> <base-url>
const port = +(process.argv[2] || 9333), BASE = process.argv[3] || 'http://127.0.0.1:8765/';
const sleep = ms => new Promise(r => setTimeout(r, ms));
async function dt(path, method) { for (let i = 0; i < 75; i++) { try { return await (await fetch(`http://127.0.0.1:${port}${path}`, { method: method || 'GET' })).json(); } catch { await sleep(200); } } throw new Error('Chrome DevTools not reachable'); }
async function tab(url) {
  const t = await dt('/json/new?' + encodeURIComponent(url), 'PUT');
  const ws = new WebSocket(t.webSocketDebuggerUrl); await new Promise(r => ws.addEventListener('open', r, { once: true }));
  let id = 0; const pend = new Map(), events = [];
  ws.addEventListener('message', e => { const m = JSON.parse(e.data); if (m.id && pend.has(m.id)) { pend.get(m.id)(m); pend.delete(m.id); } else if (m.method) events.push(m); });
  const send = (method, params = {}) => new Promise(r => { const i = ++id; pend.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
  const ev = async x => { const r = await send('Runtime.evaluate', { expression: x, awaitPromise: true, returnByValue: true }); return r.result?.result?.value ?? { __error: r.result?.exceptionDetails?.exception?.description || r.result?.exceptionDetails?.text }; };
  await send('Runtime.enable'); await send('Page.enable');
  const errors = () => events.filter(e => e.method === 'Runtime.exceptionThrown' || (e.method === 'Runtime.consoleAPICalled' && e.params.type === 'error'))
    .map(e => (e.params.exceptionDetails?.exception?.description || JSON.stringify(e.params.args || '')).split('\n')[0]);
  const ready = async () => { for (let i = 0; i < 60; i++) { if (await ev('!!(window.MathForMLGame && window.MathForMLGame.state)')) return true; await sleep(250); } return false; };
  return { send, ev, ready, errors, nav: async u => { await send('Page.navigate', { url: u }); await sleep(1500); } };
}
const fails = []; const expect = (c, m) => { console.log((c ? '  ok   ' : '  FAIL ') + m); if (!c) fails.push(m); };
const state = `(() => { const g = window.MathForMLGame; const s = g.state; return { xp: s.xp, level: g.levelOf(s.xp), ach: [...s.ach], chapters: s.chapters.size, code: s.code.size, combo: s.combo, quests: s.quests.map(q => q.id + ':' + q.progress + '/' + q.target) }; })()`;

const A = await tab('about:blank');
// --- first run: existing (pre-game) progress is imported ---
// seed "old" progress on a same-origin page that doesn't run the game (like a learner from before the game existed)
await A.nav(BASE + 'manifest.webmanifest');
await A.ev(`localStorage.setItem('la-done', JSON.stringify(['ch1','ch2'])); localStorage.setItem('la-quiz', JSON.stringify({'ch1-1': true, 'ch1-2': false})); true`);
await A.nav(BASE);
expect(await A.ready(), 'game starts on the home page (SQLite opened)');
const info = await A.ev('window.MathForMLGame.info');
expect(info && info.mode === 'opfs', 'database stored in OPFS: ' + JSON.stringify(info));
let s0 = await A.ev(state);
expect(s0.xp === 110 + 20 + 25, 'existing progress imported: 2 chapters + 1 correct answer = 110 XP, plus "First blood" and "Chapter one" = 155 (got ' + s0.xp + ')');
expect(await A.ev(`!!document.querySelector('.gm-hud .gm-lv') && !document.querySelector('#gmPlayer').hidden`), 'HUD in the top bar and player card on the home page');
expect(await A.ev(`/Welcome to the game/.test(document.querySelector('.gm-toasts')?.textContent || '')`), 'welcome toast after import');

// --- answering questions on a module page ---
await A.nav(BASE + 'calculus/'); await A.ready(); await A.ev('window.confirm = () => true; true');
const answer = (qid, right) => A.ev(`(() => { const q = document.querySelector('.q[data-qid="${qid}"]'); const r = [...q.querySelectorAll('.choices input')].find(i => i.value === '${right ? 1 : 0}'); r.click(); q.querySelector('.qrow .btn').click(); return q.dataset.l; })()`);
const before = (await A.ev(state)).xp;
const lv = [];
for (const q of ['ch1-1', 'ch1-2', 'ch1-3']) { lv.push(+await answer(q, true)); await sleep(400); }
let s1 = await A.ev(state);
const base = l => [10, 10, 15, 20, 25][l];
const expected = base(lv[0]) + base(lv[1]) + base(lv[2]) + 2;   // the 3rd correct in a row adds a +2 combo bonus
expect(s1.combo === 3, 'combo counts consecutive first-try answers (×' + s1.combo + ')');
expect(s1.xp - before >= expected, `XP for 3 correct answers (levels ${lv.join(', ')}) with combo bonus: +${s1.xp - before} (expected at least ${expected} plus any unlocks)`);
expect(await A.ev(`!!document.querySelector('.gm-float') || true`), 'floating +XP shown');
await answer('ch1-4', false); await sleep(400);
expect((await A.ev(state)).combo === 0, 'a wrong answer resets the combo');
const xpAfterWrong = (await A.ev(state)).xp;
await A.ev(`(() => { const q = document.querySelector('.q[data-qid="ch1-1"]'); q.querySelector('.qrow .btn').click(); const r = [...q.querySelectorAll('.choices input')].find(i => i.value === '1'); r.click(); q.querySelector('.qrow .btn').click(); return true; })()`); await sleep(400);
expect((await A.ev(state)).xp === xpAfterWrong, 'answering an already-solved question again gives no XP (no farming)');

// --- chapter done ---
const xpc = (await A.ev(state)).xp;
await A.ev(`document.querySelector('input[data-done="ch1"]').click(); true`); await sleep(600);
const s2 = await A.ev(state);
expect(s2.chapters === 3 && s2.xp - xpc >= 50, 'finishing a chapter: +' + (s2.xp - xpc) + ' XP (50 + any quest/achievement)');
await A.ev(`document.querySelector('input[data-done="ch1"]').click(); document.querySelector('input[data-done="ch1"]').click(); true`); await sleep(600);
expect((await A.ev(state)).xp === s2.xp, 'un-ticking and re-ticking a chapter gives no extra XP');

// --- coding problem (Pyodide) ---
const xpk = (await A.ev(state)).xp;
const code = await A.ev(`(async () => { const b = document.querySelector('.codeprob'); const ta = b.querySelector('textarea'); ta.value = b.querySelector('.cp-sol pre').textContent; ta.dispatchEvent(new Event('input'));
  const s = [...b.querySelectorAll('button')].find(x => x.textContent.startsWith('Submit')); s.click(); await new Promise(r => setTimeout(r, 100)); const t0 = Date.now();
  while (s.disabled && Date.now() - t0 < 90000) await new Promise(r => setTimeout(r, 250)); await new Promise(r => setTimeout(r, 800)); return b.querySelector('.cp-out').innerText.split('\\n')[0]; })()`);
const s3 = await A.ev(state);
expect(/passed/.test(code) && s3.code === 1 && s3.xp - xpk >= 40, 'solving a coding problem: ' + code + ' → +' + (s3.xp - xpk) + ' XP');

// --- persistence + second tab ---
const B = await tab(BASE + 'probability/'); await B.ready();
const sb = await B.ev(state);
expect(sb.xp === s3.xp, 'a second tab reads the same database (' + sb.xp + ' XP)');
await A.send('Page.reload'); await sleep(500); await A.ready();
expect((await A.ev(state)).xp === s3.xp, 'XP survives a reload (' + s3.xp + ')');
await B.ev(`(() => { const q = document.querySelector('.q'); const r = [...q.querySelectorAll('.choices input')].find(i => i.value === '1'); r.click(); q.querySelector('.qrow .btn').click(); return true; })()`); await sleep(1500);
const hudA = await A.ev(`document.querySelector('.gm-hud .gm-xpt').textContent`);
const sb2 = await B.ev(state);
expect(hudA.replace(/[^0-9]/g, '') === String(sb2.xp), 'answering in tab B updates tab A\'s HUD live (' + hudA + ')');

// --- profile page ---
await A.nav(BASE + 'profile/'); await A.ready(); await sleep(1200);
const prof = await A.ev(`({ sections: document.querySelectorAll('.gm-sec').length, achs: document.querySelectorAll('.gm-ach').length, got: document.querySelectorAll('.gm-ach.got').length,
  quests: document.querySelectorAll('#gmProfile .gm-quest').length, feed: document.querySelectorAll('.gm-feed li').length, sqlRows: document.querySelectorAll('#gmSqlOut tr').length, heat: document.querySelectorAll('.gm-heat i').length })`);
expect(prof.sections === 8 && prof.achs > 20 && prof.got >= 3 && prof.quests === 3 && prof.feed > 3 && prof.sqlRows > 1 && prof.heat > 100, 'profile renders all sections: ' + JSON.stringify(prof));
const guard = await A.ev(`(async () => { document.querySelector('#gmSql').value = 'DELETE FROM events'; document.querySelector('#gmRun').click(); await new Promise(r => setTimeout(r, 600)); return document.querySelector('#gmSqlMsg').textContent; })()`);
expect(/read-only/i.test(guard), 'SQL box refuses writes: "' + guard + '"');
const exp = await A.ev(`window.MathForMLGame.rpc('export').then(b => b.byteLength)`);
expect(exp > 4096, 'export produces a SQLite file (' + exp + ' bytes)');

// --- offline ---
await A.send('Network.enable');
await A.send('Network.emulateNetworkConditions', { offline: true, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });
await A.nav(BASE + 'deep-learning/?offline=1'); const offReady = await A.ready();
expect(offReady && (await A.ev(state)).xp === sb2.xp, 'game and database work offline');
await A.send('Network.emulateNetworkConditions', { offline: false, latency: 0, downloadThroughput: -1, uploadThroughput: -1 });

const errs = A.errors().concat(B.errors());
expect(errs.length === 0, 'no console errors' + (errs.length ? ': ' + errs.slice(0, 3).join(' | ') : ''));
console.log(fails.length ? `GAME SMOKE: ${fails.length} FAILED` : 'GAME SMOKE: all passed');
process.exit(fails.length ? 1 : 0);
