/* Math for ML: the game layer. Loaded (defer) on every page; never edits lesson content.
   It watches what the lesson engine already saves to localStorage (<ns>quiz, <ns>done, <ns>solved, <ns>tests),
   turns those actions into XP, levels, streaks, combos, daily quests and achievements, records everything in a
   local SQLite database (assets/game/db-worker.js), and draws the HUD, toasts, level-ups and the profile page.
   GENERATED: build.py copies src/game/game.js here and fills in __MODULES__. */
(function () {
'use strict';
if (window.MathForMLGame) return;
const ME = document.currentScript;
const ROOT = new URL('../../', ME && ME.src ? ME.src : location.href);
const MODULES = [{"slug": "linear-algebra", "ns": "la-", "title": "Linear Algebra", "chapters": 16, "path": "linear-algebra/"}, {"slug": "calculus", "ns": "calculus-", "title": "Calculus & Backpropagation", "chapters": 12, "path": "calculus/"}, {"slug": "probability", "ns": "probability-", "title": "Probability, Statistics & Information Theory", "chapters": 12, "path": "probability/"}, {"slug": "optimization", "ns": "optimization-", "title": "Optimization", "chapters": 12, "path": "optimization/"}, {"slug": "linear-algebra-2", "ns": "linear-algebra-2-", "title": "Linear Algebra II", "chapters": 12, "path": "linear-algebra-2/"}, {"slug": "deep-learning", "ns": "deep-learning-", "title": "Deep Learning & Transformer Math", "chapters": 12, "path": "deep-learning/"}];
const BY_NS = {}; MODULES.forEach(m => { BY_NS[m.ns] = m; });
const RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
const $ = (s, r = document) => r.querySelector(s);
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const pad = n => String(n).padStart(2, '0');
const dayOf = (d = new Date()) => d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate());
const num = n => Number(n || 0).toLocaleString('en-US');

/* ============================== levels ============================== */
const TITLES = ['Scalar', 'Vector', 'Matrix', 'Determinant', 'Eigenvector', 'Gradient', 'Jacobian', 'Hessian', 'Bayesian', 'Optimizer', 'Tensor', 'Transformer'];
const levelStart = L => 50 * L * (L - 1);                      // XP needed to reach level L (L1 = 0, L2 = 100, L3 = 300, ...)
const levelOf = xp => Math.max(1, Math.floor((1 + Math.sqrt(1 + xp / 12.5)) / 2));
const titleOf = L => L <= TITLES.length ? TITLES[L - 1] : 'Grandmaster ' + (L - TITLES.length);

/* ============================== quests & achievements ============================== */
const QUEST_POOL = [
  { id: 'answer10', text: 'Answer 10 questions correctly', target: 10, xp: 30 },
  { id: 'answer25', text: 'Answer 25 questions correctly', target: 25, xp: 60 },
  { id: 'hard3', text: 'Get 3 Think or Challenge questions right', target: 3, xp: 40 },
  { id: 'combo5', text: 'Reach a 5× combo', target: 5, xp: 30 },
  { id: 'chapter1', text: 'Finish a chapter', target: 1, xp: 40 },
  { id: 'code1', text: 'Solve a coding problem', target: 1, xp: 40 },
  { id: 'test1', text: 'Submit a final test', target: 1, xp: 50 },
  { id: 'xp150', text: 'Earn 150 XP today', target: 150, xp: 30 },
];
function questsFor(day) {               // 3 quests per day, the same for everyone on that date; always one "answer" quest
  let h = 0; for (const c of day) h = (h * 31 + c.charCodeAt(0)) >>> 0;
  const answer = QUEST_POOL[h % 2], rest = QUEST_POOL.slice(2);
  const a = rest[(h >>> 3) % rest.length], b = rest[((h >>> 3) + 1 + ((h >>> 7) % (rest.length - 1))) % rest.length];
  return [answer, a, b];
}
const ACH = [
  { id: 'first_correct', icon: '🎯', title: 'First blood', desc: 'Answer your first question correctly', xp: 20, test: s => s.correct >= 1 },
  { id: 'correct50', icon: '📗', title: 'Getting serious', desc: 'Answer 50 questions correctly', xp: 50, test: s => s.correct >= 50 },
  { id: 'correct250', icon: '📚', title: 'Question crusher', desc: 'Answer 250 questions correctly', xp: 150, test: s => s.correct >= 250 },
  { id: 'correct1000', icon: '🧠', title: 'Big brain', desc: 'Answer 1,000 questions correctly', xp: 400, test: s => s.correct >= 1000 },
  { id: 'combo5', icon: '⚡', title: 'On a roll', desc: 'Reach a 5× combo', xp: 30, test: s => s.bestCombo >= 5 },
  { id: 'combo10', icon: '🌩️', title: 'Unstoppable', desc: 'Reach a 10× combo', xp: 75, test: s => s.bestCombo >= 10 },
  { id: 'streak3', icon: '🔥', title: 'Warming up', desc: 'Learn 3 days in a row', xp: 40, test: s => s.streak >= 3 },
  { id: 'streak7', icon: '📅', title: 'A week of math', desc: 'Learn 7 days in a row', xp: 100, test: s => s.streak >= 7 },
  { id: 'streak30', icon: '🏔️', title: 'Habit formed', desc: 'Learn 30 days in a row', xp: 400, test: s => s.streak >= 30 },
  { id: 'chapter1', icon: '📖', title: 'Chapter one', desc: 'Finish your first chapter', xp: 25, test: s => s.chapters >= 1 },
  { id: 'chapter10', icon: '🗂️', title: 'Ten down', desc: 'Finish 10 chapters', xp: 100, test: s => s.chapters >= 10 },
  { id: 'chapter40', icon: '🏛️', title: 'Half the library', desc: 'Finish 40 chapters', xp: 300, test: s => s.chapters >= 40 },
  { id: 'polymath', icon: '🧭', title: 'Polymath', desc: 'Finish a chapter in every module', xp: 150, test: s => MODULES.every(m => (s.byModule[m.slug] || 0) >= 1) },
  { id: 'code1', icon: '🐍', title: 'Hello, Python', desc: 'Solve your first coding problem', xp: 25, test: s => s.code >= 1 },
  { id: 'code10', icon: '⌨️', title: 'Code machine', desc: 'Solve 10 coding problems', xp: 100, test: s => s.code >= 10 },
  { id: 'code50', icon: '🤖', title: 'Autodidact', desc: 'Solve 50 coding problems', xp: 300, test: s => s.code >= 50 },
  { id: 'test1', icon: '📝', title: 'Test taker', desc: 'Submit a final test', xp: 25, test: s => s.tests >= 1 },
  { id: 'perfect', icon: '💯', title: 'Flawless', desc: 'Score 100% on a final test', xp: 150, test: s => s.perfect >= 1 },
  { id: 'xp1000', icon: '⭐', title: 'Thousand club', desc: 'Earn 1,000 XP', xp: 50, test: s => s.xp >= 1000 },
  { id: 'xp10000', icon: '🌟', title: 'Ten thousand', desc: 'Earn 10,000 XP', xp: 250, test: s => s.xp >= 10000 },
  { id: 'night_owl', icon: '🦉', title: 'Night owl', desc: 'Get a question right between midnight and 4 am', xp: 20, test: s => s.nightOwl },
].concat(MODULES.map(m => ({ id: 'master_' + m.slug, icon: '🏆', title: m.title + ' master', desc: 'Finish all ' + m.chapters + ' chapters of ' + m.title, xp: 250,
  test: s => (s.byModule[m.slug] || 0) >= m.chapters })));
const ACH_BY_ID = {}; ACH.forEach(a => { ACH_BY_ID[a.id] = a; });

/* ============================== database client ============================== */
let worker = null, rid = 0, dbInfo = null;
const pend = {};
function rpc(op, extra, transfer) {
  return new Promise((res, rej) => {
    if (!worker) return rej(new Error('database not available'));
    const id = ++rid;
    pend[id] = m => (m.ok ? res(m.result) : rej(new Error(m.error)));
    worker.postMessage(Object.assign({ id, op }, extra || {}), transfer || []);
  });
}
const query = (sql, bind) => rpc('query', { sql, bind });
const tx = stmts => rpc('tx', { stmts });

/* ============================== in-memory summary ============================== */
const S = { xp: 0, days: new Set(), q: {}, chapters: new Set(), code: new Set(), tests: {}, ach: new Set(), quests: [],
  bestCombo: 0, combo: 0, today: { correct: 0, hard: 0, xp: 0 }, nightOwl: false };
function stats() {
  const byModule = {};
  S.chapters.forEach(k => { const m = k.split('/')[0]; byModule[m] = (byModule[m] || 0) + 1; });
  return { xp: S.xp, correct: Object.values(S.q).filter(r => r.ever).length, chapters: S.chapters.size, code: S.code.size,
    tests: Object.values(S.tests).reduce((a, t) => a + (t.attempts || 0), 0), perfect: Object.values(S.tests).filter(t => t.best >= t.of).length,
    bestCombo: S.bestCombo, streak: streak(), byModule, nightOwl: S.nightOwl };
}
function streak() {
  let d = new Date(), n = 0;
  if (!S.days.has(dayOf(d))) d.setDate(d.getDate() - 1);
  while (S.days.has(dayOf(d))) { n++; d.setDate(d.getDate() - 1); }
  return n;
}
async function load() {
  const today = dayOf();
  const [xp, days, qs, ch, code, tests, ach, quests, meta, td] = await Promise.all([
    query('SELECT coalesce(sum(xp),0) AS xp FROM events'),
    query('SELECT DISTINCT day FROM events WHERE imported = 0'),
    query('SELECT qid, attempts, correct_attempts, first_correct_ts FROM questions'),
    query('SELECT module, chapter FROM chapters'),
    query('SELECT pid FROM code'),
    query('SELECT module, test, best, of, attempts FROM tests'),
    query('SELECT id FROM achievements'),
    query('SELECT id, target, progress, done_ts FROM quests WHERE day = ?', [today]),
    query("SELECT key, value FROM meta"),
    query("SELECT coalesce(sum(xp),0) AS xp, coalesce(sum(kind='quiz' AND note IN ('first','retry')),0) AS correct, coalesce(sum(kind='quiz' AND note IN ('first','retry') AND value >= 3),0) AS hard, " +
          "coalesce(sum(kind='chapter'),0) AS chapters, coalesce(sum(kind='code'),0) AS code, coalesce(sum(kind='test'),0) AS tests FROM events WHERE day = ? AND imported = 0", [today]),
  ]);
  S.xp = xp[0].xp; S.days = new Set(days.map(r => r.day));
  S.q = {}; qs.forEach(r => { S.q[r.qid] = { a: r.attempts, c: r.correct_attempts, ever: r.first_correct_ts != null }; });
  S.chapters = new Set(ch.map(r => r.module + '/' + r.chapter));
  S.code = new Set(code.map(r => r.pid));
  S.tests = {}; tests.forEach(r => { S.tests[r.module + '/' + r.test] = r; });
  S.ach = new Set(ach.map(r => r.id));
  const M = {}; meta.forEach(r => { M[r.key] = r.value; });
  S.meta = M; S.bestCombo = +(M.best_combo || 0); S.nightOwl = M.night_owl === '1';
  S.today = { correct: td[0].correct, hard: td[0].hard, xp: td[0].xp, chapters: td[0].chapters, code: td[0].code, tests: td[0].tests };
  const want = questsFor(today);
  if (quests.length !== 3) {
    await tx(want.map(qd => ({ sql: 'INSERT OR IGNORE INTO quests(day, id, target, progress) VALUES(?,?,?,0)', bind: [today, qd.id, qd.target] })));
    S.quests = want.map(qd => ({ id: qd.id, target: qd.target, progress: 0, done: false }));
  } else {
    S.quests = want.map(qd => { const r = quests.find(x => x.id === qd.id) || { progress: 0 }; return { id: qd.id, target: qd.target, progress: r.progress, done: !!r.done_ts }; });
  }
}

/* ============================== recording actions ============================== */
const nsOf = key => { const m = /^(.+)-(quiz|done|tests|solved)$/.exec(key); return m && BY_NS[m[1] + '-'] ? { mod: BY_NS[m[1] + '-'], kind: m[2] } : null; };
let chain = Promise.resolve();
const enqueue = fn => { chain = chain.then(fn).catch(e => console.warn('[game]', e)); return chain; };
function event(kind, module, ref, xp, value, note, ts) {
  const t = ts || Date.now();
  return { sql: 'INSERT INTO events(ts, day, module, kind, ref, value, xp, note) VALUES(?,?,?,?,?,?,?,?)', bind: [t, dayOf(new Date(t)), module, kind, ref, value, xp, note] };
}

async function commit(stmts, gained, anchor, label) {
  if (!stmts.length) return;
  const before = levelOf(S.xp);
  const firstToday = !S.days.has(dayOf());
  await tx(stmts);
  S.xp += gained; S.today.xp += gained; S.days.add(dayOf());
  if (gained > 0) floatXp(anchor, '+' + gained + ' XP' + (label ? ' · ' + label : ''));
  if (firstToday) await streakBonus();
  await afterChange(before);
}
async function streakBonus() {
  const n = streak(); if (n < 2) return;
  const xp = Math.min(5 * n, 50);
  await tx([event('streak', null, String(n), xp, n, 'day ' + n)]);
  S.xp += xp; S.today.xp += xp;
  toast('🔥', 'Day ' + n + ' streak!', '+' + xp + ' XP for coming back');
}
async function afterChange(levelBefore) {
  await updateQuests();
  await checkAchievements();
  const after = levelOf(S.xp);
  renderHud();
  if (after > levelBefore) levelUp(after);
  try { bc && bc.postMessage({ type: 'changed' }); } catch (e) {}
}
async function updateQuests() {
  const st = stats(), today = dayOf();
  const vals = { answer10: S.today.correct, answer25: S.today.correct, hard3: S.today.hard, combo5: S.todayBestCombo || 0,
    chapter1: S.today.chapters || 0, code1: S.today.code || 0, test1: S.today.tests || 0, xp150: S.today.xp };
  const stmts = []; let bonus = 0;
  for (const q of S.quests) {
    if (q.done) continue;
    const p = Math.max(q.progress, Math.min(q.target, vals[q.id] || 0));   // never goes down
    if (p !== q.progress) { q.progress = p; stmts.push({ sql: 'UPDATE quests SET progress = ? WHERE day = ? AND id = ?', bind: [p, today, q.id] }); }
    if (p >= q.target) {
      q.done = true; const def = QUEST_POOL.find(d => d.id === q.id);
      stmts.push({ sql: 'UPDATE quests SET done_ts = ? WHERE day = ? AND id = ?', bind: [Date.now(), today, q.id] }, event('quest', null, q.id, def.xp, null, def.text));
      bonus += def.xp; toast('🗺️', 'Quest complete', def.text + ' · +' + def.xp + ' XP');
      if (S.quests.every(x => x.done)) { stmts.push(event('quests_all', null, today, 50, null, 'all daily quests')); bonus += 50; toast('🎉', 'All daily quests done!', '+50 bonus XP'); }
    }
  }
  if (stmts.length) { await tx(stmts); S.xp += bonus; S.today.xp += bonus; }
  void st;
}
async function checkAchievements(silent) {
  const st = stats(); const stmts = []; let gained = 0; const got = [];
  for (const a of ACH) {
    if (S.ach.has(a.id) || !a.test(st)) continue;
    S.ach.add(a.id); got.push(a); gained += a.xp;
    stmts.push({ sql: 'INSERT OR IGNORE INTO achievements(id, ts) VALUES(?,?)', bind: [a.id, Date.now()] }, event('achievement', null, a.id, a.xp, null, a.title));
  }
  if (!stmts.length) return got;
  await tx(stmts); S.xp += gained; S.today.xp += gained;
  if (!silent) got.forEach(a => toast(a.icon, 'Achievement unlocked: ' + a.title, a.desc + ' · +' + a.xp + ' XP', 'gold'));
  if (got.length && gained) { const more = await checkAchievements(silent); return got.concat(more || []); }
  return got;
}

async function onAnswer(mod, qid, correct) {
  const key = mod.slug + ':' + qid;
  const el = document.querySelector('.q[data-qid="' + qid + '"]');
  const level = el ? +el.dataset.l || 1 : 1;
  const rec = S.q[key] || { a: 0, c: 0, ever: false };
  let xp = 0, note, label = '';
  if (correct && !rec.ever) {
    const base = [10, 10, 15, 20, 25][level] || 10;
    xp = rec.a === 0 ? base : Math.round(base / 2); note = rec.a === 0 ? 'first' : 'retry';
    S.combo++; if (S.combo >= 3) { xp += Math.min(S.combo - 2, 5) * 2; label = 'combo ×' + S.combo; }
    S.todayBestCombo = Math.max(S.todayBestCombo || 0, S.combo);
    S.today.correct++; if (level >= 3) S.today.hard++;
    const h = new Date().getHours(); if (h < 4 && !S.nightOwl) S.nightOwl = true;
  } else if (correct) { note = 'again'; } else { note = 'wrong'; if (S.combo >= 3) toast('💥', 'Combo broken at ×' + S.combo, 'Read the worked solution, then keep going'); S.combo = 0; }
  const now = Date.now();
  rec.a++; if (correct) rec.c++; if (correct && !rec.ever) rec.ever = true; S.q[key] = rec;
  const stmts = [
    { sql: `INSERT INTO questions(qid, module, level, attempts, correct_attempts, first_correct_ts, last_ts, last_correct) VALUES(?,?,?,1,?,?,?,?)
            ON CONFLICT(qid) DO UPDATE SET attempts = attempts + 1, correct_attempts = correct_attempts + excluded.correct_attempts,
            first_correct_ts = coalesce(first_correct_ts, excluded.first_correct_ts), last_ts = excluded.last_ts, last_correct = excluded.last_correct, level = excluded.level`,
      bind: [key, mod.slug, level, correct ? 1 : 0, correct ? now : null, now, correct ? 1 : 0] },
    event('quiz', mod.slug, key, xp, level, note, now)];
  if (S.bestCombo < S.combo) { S.bestCombo = S.combo; stmts.push({ sql: "INSERT INTO meta(key, value) VALUES('best_combo', ?) ON CONFLICT(key) DO UPDATE SET value = excluded.value", bind: [String(S.combo)] }); }
  if (S.nightOwl && S.meta.night_owl !== '1') { S.meta.night_owl = '1'; stmts.push({ sql: "INSERT OR REPLACE INTO meta(key, value) VALUES('night_owl', '1')" }); }
  await commit(stmts, xp, el && (el.querySelector('.qrow .btn') || el), label);
  if (S.combo >= 3 && xp) comboBadge(S.combo);
}
async function onChapter(mod, ch) {
  const k = mod.slug + '/' + ch; if (S.chapters.has(k)) return;
  S.chapters.add(k); S.today.chapters = (S.today.chapters || 0) + 1;
  await commit([{ sql: 'INSERT OR IGNORE INTO chapters(module, chapter, done_ts) VALUES(?,?,?)', bind: [mod.slug, ch, Date.now()] },
    event('chapter', mod.slug, ch, 50, null, 'finished')], 50, document.querySelector('input[data-done="' + ch + '"]'), 'chapter done');
  confetti(60);
}
async function onCode(mod, pid) {
  if (S.code.has(pid)) return;
  S.code.add(pid); S.today.code = (S.today.code || 0) + 1;
  await commit([{ sql: 'INSERT OR IGNORE INTO code(pid, module, solved_ts) VALUES(?,?,?)', bind: [pid, mod.slug, Date.now()] },
    event('code', mod.slug, pid, 40, null, 'solved')], 40, document.querySelector('.codeprob[data-prob="' + pid + '"] .cp-out'), 'solved');
}
async function onTest(mod, test, t) {
  const k = mod.slug + '/' + test, prev = S.tests[k] || { best: 0, attempts: 0 };
  const improve = Math.max(0, (t.last || 0) - (prev.best || 0));
  let xp = 5 * improve, note = 'score';
  const perfect = t.last >= t.of && !(prev.best >= prev.of && prev.of);
  if (perfect) { xp += 100; note = 'perfect'; }
  S.tests[k] = { module: mod.slug, test, best: Math.max(prev.best || 0, t.last || 0), of: t.of, attempts: (prev.attempts || 0) + 1 };
  S.today.tests = (S.today.tests || 0) + 1;
  await commit([{ sql: `INSERT INTO tests(module, test, best, of, attempts, last, last_ts) VALUES(?,?,?,?,1,?,?)
      ON CONFLICT(module, test) DO UPDATE SET best = max(best, excluded.best), of = excluded.of, attempts = attempts + 1, last = excluded.last, last_ts = excluded.last_ts`,
    bind: [mod.slug, test, t.last || 0, t.of, t.last || 0, Date.now()] },
    event('test', mod.slug, test, xp, t.of ? (t.last || 0) / t.of : 0, note)], xp, document.querySelector('.tres') || document.querySelector('#tests'), perfect ? 'perfect score!' : '');
  if (perfect) confetti(160);
}

function parse(s, empty) { try { const v = JSON.parse(s); return v == null ? empty : v; } catch (e) { return empty; } }
function onStore(key, oldStr, newStr) {
  const w = nsOf(key); if (!w) return;
  const { mod, kind } = w;
  if (kind === 'quiz') {
    const a = parse(oldStr, {}), b = parse(newStr, {});
    Object.keys(b).forEach(qid => { if (!(qid in a) || a[qid] !== b[qid]) enqueue(() => onAnswer(mod, qid, b[qid] === true)); });
  } else if (kind === 'done') {
    const a = new Set(parse(oldStr, [])), b = parse(newStr, []);
    b.filter(c => /^ch\d+$/.test(c) && !a.has(c)).forEach(c => enqueue(() => onChapter(mod, c)));
  } else if (kind === 'solved') {
    const a = new Set(parse(oldStr, [])), b = parse(newStr, []);
    b.filter(p => !a.has(p)).forEach(p => enqueue(() => onCode(mod, p)));
  } else if (kind === 'tests') {
    const a = parse(oldStr, {}), b = parse(newStr, {});
    Object.keys(b).forEach(t => { if (JSON.stringify(a[t]) !== JSON.stringify(b[t])) enqueue(() => onTest(mod, t, b[t])); });
  }
}
function installBridge() {
  const orig = Storage.prototype.setItem;
  Storage.prototype.setItem = function (k, v) {
    const watch = this === window.localStorage && nsOf(k);
    let old = null;
    if (watch) { try { old = this.getItem(k); } catch (e) {} }
    orig.call(this, k, v);
    if (!watch) return;
    if (!ready) { early.push([k, old, String(v)]); return; }        // the database is still opening: handle it once it's ready
    try { onStore(k, old, String(v)); } catch (e) { console.warn('[game]', e); }
  };
}
const early = [];

/* ============================== first run: import existing progress ============================== */
async function importExisting() {
  if (S.meta.migrated) return;
  const stmts = [], now = Date.now(); let xp = 0, n = 0;
  for (const m of MODULES) {
    const read = k => { try { return localStorage.getItem(m.ns + k); } catch (e) { return null; } };
    const quiz = parse(read('quiz'), {}), done = parse(read('done'), []), solved = parse(read('solved'), []), tests = parse(read('tests'), {});
    Object.keys(quiz).forEach(qid => {
      const ok = quiz[qid] === true, key = m.slug + ':' + qid;
      stmts.push({ sql: 'INSERT OR IGNORE INTO questions(qid, module, attempts, correct_attempts, first_correct_ts, last_ts, last_correct) VALUES(?,?,1,?,?,?,?)', bind: [key, m.slug, ok ? 1 : 0, ok ? now : null, now, ok ? 1 : 0] });
      if (ok) { stmts.push(Object.assign(event('quiz', m.slug, key, 10, null, 'imported'), {})); xp += 10; n++; }
    });
    done.filter(c => /^ch\d+$/.test(c)).forEach(c => { stmts.push({ sql: 'INSERT OR IGNORE INTO chapters(module, chapter, done_ts) VALUES(?,?,?)', bind: [m.slug, c, now] }, event('chapter', m.slug, c, 50, null, 'imported')); xp += 50; n++; });
    solved.forEach(p => { stmts.push({ sql: 'INSERT OR IGNORE INTO code(pid, module, solved_ts) VALUES(?,?,?)', bind: [p, m.slug, now] }, event('code', m.slug, p, 40, null, 'imported')); xp += 40; n++; });
    Object.keys(tests).forEach(t => { const r = tests[t]; if (!r || r.best == null) return;
      const bonus = 5 * r.best + (r.of && r.best >= r.of ? 100 : 0);
      stmts.push({ sql: 'INSERT OR IGNORE INTO tests(module, test, best, of, attempts, last, last_ts) VALUES(?,?,?,?,1,?,?)', bind: [m.slug, t, r.best, r.of || r.best, r.last || r.best, now] }, event('test', m.slug, t, bonus, null, 'imported'));
      xp += bonus; n++; });
  }
  stmts.forEach(s => { if (/^INSERT INTO events/.test(s.sql)) s.sql = s.sql.replace('INSERT INTO events(ts, day, module, kind, ref, value, xp, note)', 'INSERT INTO events(ts, day, module, kind, ref, value, xp, note, imported)').replace('VALUES(?,?,?,?,?,?,?,?)', 'VALUES(?,?,?,?,?,?,?,?,1)'); });
  stmts.push({ sql: "INSERT OR REPLACE INTO meta(key, value) VALUES('migrated', ?)", bind: [String(now)] });
  await tx(stmts);
  await load();
  const got = await checkAchievements(true);
  if (n) toast('📥', 'Welcome to the game!', 'Imported your progress: ' + num(xp + got.reduce((a, x) => a + x.xp, 0)) + ' XP' + (got.length ? ', ' + got.length + ' achievement' + (got.length > 1 ? 's' : '') : ''));
}

/* ============================== UI: HUD, toasts, celebrations ============================== */
let hud = null;
function renderHud() {
  const bar = $('.topbar'); if (!bar) return;
  if (!hud) {
    hud = document.createElement('a'); hud.className = 'gm-hud'; hud.href = new URL('profile/', ROOT).href; hud.title = 'Your level, XP and streak: open your profile';
    const anchor = $('#installBtn', bar) || $('#themeBtn', bar); bar.insertBefore(hud, anchor);
  }
  const L = levelOf(S.xp), a = levelStart(L), b = levelStart(L + 1), st = streak();
  hud.innerHTML = '<span class="gm-lv" aria-label="Level ' + L + '">' + L + '</span>' +
    '<span class="gm-xpw"><span class="gm-xpbar"><i style="width:' + Math.round(100 * (S.xp - a) / (b - a)) + '%"></i></span><span class="gm-xpt">' + num(S.xp) + ' XP</span></span>' +
    '<span class="gm-streak' + (S.days.has(dayOf()) ? ' on' : '') + '" title="' + st + '-day streak">🔥 ' + st + '</span>';
}
let toasts = null;
function toast(icon, title, sub, cls) {
  if (!toasts) { toasts = document.createElement('div'); toasts.className = 'gm-toasts'; toasts.setAttribute('aria-live', 'polite'); document.body.appendChild(toasts); }
  const t = document.createElement('div'); t.className = 'gm-toast' + (cls ? ' ' + cls : '');
  t.innerHTML = '<span class="gm-ti">' + icon + '</span><span><b>' + esc(title) + '</b>' + (sub ? '<small>' + esc(sub) + '</small>' : '') + '</span>';
  toasts.appendChild(t); setTimeout(() => t.classList.add('out'), 4200); setTimeout(() => t.remove(), 4800);
}
function floatXp(el, text) {
  const r = el && el.getBoundingClientRect ? el.getBoundingClientRect() : null;
  const f = document.createElement('span'); f.className = 'gm-float'; f.textContent = text;
  f.style.left = (r && r.width ? r.left + Math.min(r.width, 160) / 2 : innerWidth / 2) + 'px';
  f.style.top = (r && r.height ? r.top : innerHeight / 2) + 'px';
  document.body.appendChild(f); setTimeout(() => f.remove(), RM ? 1200 : 1600);
}
function comboBadge(n) {
  if (!hud) return;
  hud.classList.remove('gm-pulse'); void hud.offsetWidth; hud.classList.add('gm-pulse');
  hud.dataset.combo = '×' + n;
}
function confetti(count) {
  if (RM) return;
  const cv = document.createElement('canvas'); cv.className = 'gm-confetti'; document.body.appendChild(cv);
  const d = devicePixelRatio || 1; cv.width = innerWidth * d; cv.height = innerHeight * d; const c = cv.getContext('2d'); c.scale(d, d);
  const css = getComputedStyle(document.documentElement), cols = ['--i', '--j', '--k', '--v', '--w', '--s'].map(v => css.getPropertyValue(v).trim() || '#ffc24f');
  const P = Array.from({ length: count }, () => ({ x: innerWidth / 2 + (Math.random() - .5) * 200, y: innerHeight * .35, vx: (Math.random() - .5) * 12, vy: -Math.random() * 11 - 4,
    s: 4 + Math.random() * 6, r: Math.random() * 6, vr: (Math.random() - .5) * .3, col: cols[(Math.random() * cols.length) | 0] }));
  const t0 = performance.now();
  (function frame(t) {
    c.clearRect(0, 0, innerWidth, innerHeight);
    P.forEach(p => { p.vy += .32; p.vx *= .99; p.x += p.vx; p.y += p.vy; p.r += p.vr; c.save(); c.translate(p.x, p.y); c.rotate(p.r); c.fillStyle = p.col; c.fillRect(-p.s / 2, -p.s / 4, p.s, p.s / 2); c.restore(); });
    if (t - t0 < 2600) requestAnimationFrame(frame); else cv.remove();
  })(t0);
}
function levelUp(L) {
  confetti(220);
  const o = document.createElement('div'); o.className = 'gm-modal'; o.setAttribute('role', 'dialog'); o.setAttribute('aria-label', 'Level up');
  o.innerHTML = '<div class="gm-card"><div class="gm-kicker">Level up!</div><div class="gm-big">' + L + '</div><div class="gm-title">' + esc(titleOf(L)) + '</div>' +
    '<p>You reached level ' + L + '. Next level at ' + num(levelStart(L + 1)) + ' XP.</p><button type="button" class="btn primary">Keep going</button></div>';
  document.body.appendChild(o); const close = () => o.remove();
  $('button', o).addEventListener('click', close); o.addEventListener('click', e => { if (e.target === o) close(); });
  $('button', o).focus();
}

/* ============================== home player card ============================== */
function questRows() {
  return S.quests.map(q => { const d = QUEST_POOL.find(x => x.id === q.id);
    return '<div class="gm-quest' + (q.done ? ' done' : '') + '"><span class="gm-qcheck">' + (q.done ? '✓' : '') + '</span><span class="gm-qtext">' + esc(d.text) +
      '<span class="gm-qbar"><i style="width:' + Math.round(100 * q.progress / q.target) + '%"></i></span></span><span class="gm-qxp">' + (q.done ? 'done' : q.progress + ' / ' + q.target) + ' · +' + d.xp + '</span></div>'; }).join('');
}
function renderPlayerCard() {
  const box = $('#gmPlayer'); if (!box) return;
  const L = levelOf(S.xp), a = levelStart(L), b = levelStart(L + 1), pct = Math.round(100 * (S.xp - a) / (b - a)), st = streak();
  box.hidden = false;
  box.innerHTML = '<div class="gm-player">' + ring(L, pct) +
    '<div class="gm-pinfo"><div class="gm-kicker">Your level</div><div class="gm-pname">Level ' + L + ' · ' + esc(titleOf(L)) + '</div>' +
    '<div class="gm-pmeta">' + num(S.xp) + ' XP · ' + num(b - S.xp) + ' to level ' + (L + 1) + ' · 🔥 ' + st + '-day streak · 🏅 ' + S.ach.size + ' / ' + ACH.length + ' achievements</div>' +
    '<a class="btn" href="' + new URL('profile/', ROOT).href + '">Open your profile</a></div>' +
    '<div class="gm-quests"><div class="gm-kicker">Today\'s quests</div>' + questRows() + '</div></div>';
}
function ring(L, pct) {
  const r = 34, c = 2 * Math.PI * r;
  return '<svg class="gm-ring" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="' + r + '" class="gm-ring-bg"/><circle cx="42" cy="42" r="' + r + '" class="gm-ring-fg" stroke-dasharray="' +
    (c * pct / 100).toFixed(1) + ' ' + c.toFixed(1) + '" transform="rotate(-90 42 42)"/><text x="42" y="49" text-anchor="middle">' + L + '</text></svg>';
}

/* ============================== profile page ============================== */
const EVENT_TEXT = {
  quiz: r => (r.note === 'wrong' ? 'Missed ' : 'Answered ') + qLabel(r.ref) + (r.note === 'retry' ? ' (on a retry)' : '') + (r.note === 'imported' ? ' (imported)' : ''),
  chapter: r => 'Finished ' + chLabel(r.module, r.ref), code: r => 'Solved coding problem ' + esc(r.ref) + ' · ' + modTitle(r.module),
  test: r => modTitle(r.module) + ' final test ' + esc(String(r.ref).replace('t', '')) + (r.value != null ? ': ' + Math.round(100 * r.value) + '%' : '') + (r.note === 'perfect' ? ' (perfect!)' : ''),
  achievement: r => 'Unlocked “' + esc(r.note) + '”', quest: r => 'Quest: ' + esc(r.note), quests_all: () => 'All daily quests done', streak: r => 'Day ' + esc(r.ref) + ' streak bonus',
};
const modTitle = slug => (MODULES.find(m => m.slug === slug) || { title: slug || '' }).title;
const chLabel = (slug, ch) => modTitle(slug) + ' · Chapter ' + String(ch).replace('ch', '');
const qLabel = ref => { const [slug, qid] = String(ref).split(':'); const p = (qid || '').split('-'); return modTitle(slug) + ' · ch ' + (p[0] || '').replace('ch', '') + ' Q' + (p[1] || ''); };

async function renderProfile() {
  const box = $('#gmProfile'); if (!box) return;
  const [perMod, heat, recent, size] = await Promise.all([
    query(`SELECT module, count(*) AS seen, sum(first_correct_ts IS NOT NULL) AS correct, sum(attempts) AS attempts, sum(correct_attempts) AS right FROM questions GROUP BY module`),
    query(`SELECT day, sum(xp) AS xp, count(*) AS n FROM events WHERE imported = 0 GROUP BY day`),
    query(`SELECT ts, module, kind, ref, value, xp, note FROM events ORDER BY id DESC LIMIT 30`),
    rpc('export').then(b => b.byteLength).catch(() => 0),
  ]);
  const L = levelOf(S.xp), a = levelStart(L), b = levelStart(L + 1), pct = Math.round(100 * (S.xp - a) / (b - a)), st = stats();
  const pm = {}; perMod.forEach(r => { pm[r.module] = r; });
  const best = {}; Object.values(S.tests).forEach(t => { const p = t.of ? t.best / t.of : 0; best[t.module] = Math.max(best[t.module] || 0, p); });
  let html = '<section class="gm-sec gm-hero">' + ring(L, pct) + '<div><div class="gm-kicker">Level ' + L + '</div><h1>' + esc(titleOf(L)) + '</h1>' +
    '<div class="gm-pmeta">' + num(S.xp) + ' XP · ' + num(b - S.xp) + ' XP to level ' + (L + 1) + '</div>' +
    '<div class="gm-stats">' + [['🔥', st.streak, 'day streak'], ['✅', num(st.correct), 'questions right'], ['📖', st.chapters, 'chapters done'], ['🐍', st.code, 'problems solved'], ['📝', st.tests, 'tests taken'], ['🏅', S.ach.size + '/' + ACH.length, 'achievements']]
      .map(x => '<div class="gm-stat"><b>' + x[0] + ' ' + x[1] + '</b><span>' + x[2] + '</span></div>').join('') + '</div></div></section>';
  html += '<section class="gm-sec"><h2>Today\'s quests</h2><p class="gm-muted">New quests every day. Finish all three for a +50 XP bonus.</p>' + questRows() + '</section>';
  html += '<section class="gm-sec"><h2>Activity</h2><p class="gm-muted">XP earned per day over the last 20 weeks.</p>' + heatmap(heat) + '</section>';
  html += '<section class="gm-sec"><h2>Modules</h2><div class="gm-mods">' + MODULES.map(m => {
    const done = st.byModule[m.slug] || 0, r = pm[m.slug] || {}, acc = r.attempts ? Math.round(100 * r.right / r.attempts) : null;
    return '<a class="gm-mod" href="' + new URL(m.path, ROOT).href + '"><b>' + esc(m.title) + '</b><span class="gm-qbar"><i style="width:' + Math.round(100 * done / m.chapters) + '%"></i></span>' +
      '<span class="gm-muted">' + done + ' / ' + m.chapters + ' chapters · ' + (r.correct || 0) + ' questions right' + (acc != null ? ' · ' + acc + '% accuracy' : '') +
      (best[m.slug] != null ? ' · best test ' + Math.round(100 * best[m.slug]) + '%' : '') + '</span></a>'; }).join('') + '</div></section>';
  html += '<section class="gm-sec"><h2>Achievements</h2><div class="gm-achs">' + ACH.map(x => '<div class="gm-ach' + (S.ach.has(x.id) ? ' got' : '') + '" title="' + esc(x.desc) + '"><span class="gm-ai">' + x.icon +
    '</span><b>' + esc(x.title) + '</b><small>' + esc(x.desc) + ' · +' + x.xp + ' XP</small></div>').join('') + '</div></section>';
  html += '<section class="gm-sec"><h2>Recent activity</h2>' + (recent.length ? '<ul class="gm-feed">' + recent.map(r => '<li><span>' + (EVENT_TEXT[r.kind] ? EVENT_TEXT[r.kind](r) : esc(r.kind)) +
    '</span><span class="gm-muted">' + (r.xp ? '+' + r.xp + ' XP · ' : '') + new Date(r.ts).toLocaleString() + '</span></li>').join('') + '</ul>' : '<p class="gm-muted">Nothing yet. Answer a question in any module to start earning XP.</p>') + '</section>';
  html += '<section class="gm-sec"><h2>Your data</h2><p>Everything here lives in a <b>SQLite database on this device</b>' + (dbInfo ? ' (SQLite ' + esc(dbInfo.version) + ', ' + (dbInfo.mode === 'opfs' ? 'stored in your browser\'s private file system' : 'kept in memory and saved to IndexedDB') + ')' : '') +
    ', currently ' + Math.max(1, Math.round(size / 1024)) + ' KB. Nothing is sent anywhere. Download it to back it up or to move your progress to another browser or device.</p>' +
    '<div class="gm-row"><button type="button" class="btn primary" id="gmExport">Download my data (.sqlite3)</button><label class="btn" for="gmImport">Import a .sqlite3 file</label><input type="file" id="gmImport" accept=".sqlite3,.sqlite,.db,application/x-sqlite3,application/octet-stream" hidden><button type="button" class="btn" id="gmReset">Reset all progress</button></div><p id="gmDataMsg" class="gm-muted"></p></section>';
  html += '<section class="gm-sec"><h2>Query your own progress</h2><p class="gm-muted">It\'s a real SQLite database, so you can ask it anything with SQL (read-only here). Tables: <code>events</code>, <code>questions</code>, <code>chapters</code>, <code>code</code>, <code>tests</code>, <code>achievements</code>, <code>quests</code>, <code>meta</code>.</p>' +
    '<div class="gm-row gm-samples">' + SAMPLES.map((s, i) => '<button type="button" class="btn" data-sample="' + i + '">' + esc(s[0]) + '</button>').join('') + '</div>' +
    '<textarea id="gmSql" spellcheck="false" rows="4">' + esc(SAMPLES[0][1]) + '</textarea><div class="gm-row"><button type="button" class="btn primary" id="gmRun">Run query</button><span id="gmSqlMsg" class="gm-muted"></span></div><div id="gmSqlOut" class="gm-sqlout"></div></section>';
  box.innerHTML = html;
  wireProfile();
}
const SAMPLES = [
  ['XP per module', "SELECT module, sum(xp) AS xp, count(*) AS events\nFROM events WHERE module IS NOT NULL\nGROUP BY module ORDER BY xp DESC;"],
  ['Hardest questions', "SELECT qid, attempts, correct_attempts\nFROM questions WHERE attempts > 1\nORDER BY attempts - correct_attempts DESC LIMIT 10;"],
  ['Best days', "SELECT day, sum(xp) AS xp FROM events\nGROUP BY day ORDER BY xp DESC LIMIT 7;"],
  ['Accuracy by level', "SELECT level, count(*) AS questions,\n  round(100.0 * sum(correct_attempts) / sum(attempts), 1) AS accuracy\nFROM questions WHERE level IS NOT NULL GROUP BY level;"],
];
function heatmap(rows) {
  const by = {}; rows.forEach(r => { by[r.day] = r.xp; });
  const end = new Date(), start = new Date(); start.setDate(end.getDate() - 7 * 20 + 1); start.setDate(start.getDate() - start.getDay());
  const max = Math.max(50, ...rows.map(r => r.xp)); let cells = '';
  for (let d = new Date(start), i = 0; d <= end; d.setDate(d.getDate() + 1), i++) {
    const k = dayOf(d), v = by[k] || 0, lv = v ? Math.min(4, 1 + Math.floor(3 * v / max)) : 0;
    cells += '<i class="h' + lv + '" style="grid-row:' + (d.getDay() + 1) + '" title="' + k + ': ' + v + ' XP"></i>';
  }
  return '<div class="gm-heat">' + cells + '</div><div class="gm-heatkey gm-muted">less <i class="h0"></i><i class="h1"></i><i class="h2"></i><i class="h3"></i><i class="h4"></i> more</div>';
}
function wireProfile() {
  const msg = $('#gmDataMsg');
  $('#gmExport').addEventListener('click', async () => {
    const bytes = await rpc('export'); const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([bytes], { type: 'application/x-sqlite3' })); a.download = 'mathforml-progress-' + dayOf() + '.sqlite3';
    document.body.appendChild(a); a.click(); setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
    msg.textContent = 'Downloaded ' + Math.round(bytes.byteLength / 1024) + ' KB.';
  });
  $('#gmImport').addEventListener('change', async e => {
    const f = e.target.files && e.target.files[0]; if (!f) return;
    const head = new Uint8Array(await f.slice(0, 16).arrayBuffer());
    if (String.fromCharCode(...head.slice(0, 15)) !== 'SQLite format 3') { msg.textContent = 'That file isn\'t a SQLite database.'; return; }
    if (!confirm('Replace all progress on this device with "' + f.name + '"?')) return;
    try { const buf = await f.arrayBuffer(); await rpc('import', { bytes: buf }, [buf]); await load(); renderHud(); await renderProfile(); $('#gmDataMsg').textContent = 'Imported ' + f.name + '.'; bc && bc.postMessage({ type: 'changed' }); }
    catch (err) { msg.textContent = 'Import failed: ' + err.message; }
  });
  $('#gmReset').addEventListener('click', async () => {
    if (!confirm('Delete all XP, streaks, achievements and quiz history on this device? Download your data first if you might want it back.')) return;
    if (!confirm('Really reset? This cannot be undone.')) return;
    await rpc('reset'); await tx([{ sql: "INSERT OR REPLACE INTO meta(key, value) VALUES('migrated', ?)", bind: [String(Date.now())] }]);
    await load(); renderHud(); await renderProfile(); $('#gmDataMsg').textContent = 'Progress reset. (Lesson checkmarks saved by each module stay as they are.)'; bc && bc.postMessage({ type: 'changed' });
  });
  document.querySelectorAll('[data-sample]').forEach(b => b.addEventListener('click', () => { $('#gmSql').value = SAMPLES[+b.dataset.sample][1]; runSql(); }));
  $('#gmRun').addEventListener('click', runSql);
  $('#gmSql').addEventListener('keydown', e => { if (e.key === 'Enter' && (e.metaKey || e.ctrlKey)) { e.preventDefault(); runSql(); } });
  runSql();
}
async function runSql() {
  const out = $('#gmSqlOut'), m = $('#gmSqlMsg');
  try {
    const rows = await rpc('query', { sql: $('#gmSql').value, readonly: true });
    m.textContent = rows.length + ' row' + (rows.length === 1 ? '' : 's');
    if (!rows.length) { out.innerHTML = ''; return; }
    const cols = Object.keys(rows[0]);
    out.innerHTML = '<table><tr>' + cols.map(c => '<th>' + esc(c) + '</th>').join('') + '</tr>' + rows.slice(0, 200).map(r => '<tr>' + cols.map(c => '<td>' + esc(r[c] == null ? 'NULL' : r[c]) + '</td>').join('') + '</tr>').join('') + '</table>';
  } catch (err) { m.textContent = err.message; out.innerHTML = ''; }
}

/* ============================== start ============================== */
let ready = false, bc = null;
async function start() {
  try { if (!/^https?:$/.test(location.protocol) || !window.Worker) return;
    worker = new Worker(new URL('assets/game/db-worker.js', ROOT), { type: 'module' });
    worker.onmessage = e => { const f = pend[e.data.id]; if (f) { delete pend[e.data.id]; f(e.data); } };
    worker.onerror = e => { console.warn('[game] database worker failed', e.message || e); };
    dbInfo = await rpc('init');
    await load();
    const firstRun = !S.meta.migrated;
    await importExisting();               // on the very first run this already includes anything saved while loading
    ready = true;
    if (!firstRun) early.splice(0).forEach(a => onStore(a[0], a[1], a[2]));
    early.length = 0;
    renderHud(); renderPlayerCard(); renderProfile();
    if ('BroadcastChannel' in window) { bc = new BroadcastChannel('mathforml-game'); bc.onmessage = async () => { await load(); renderHud(); renderPlayerCard(); }; }
    window.MathForMLGame = { rpc, query, stats, levelOf, titleOf, get state() { return S; }, info: dbInfo };
  } catch (e) { console.warn('[game] disabled:', e && e.message ? e.message : e); }
}
installBridge();
start();
})();
