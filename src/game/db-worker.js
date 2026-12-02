/* Math for ML: the local SQLite database (runs in a module Worker).
   Storage: SQLite's OPFS "SAH pool" VFS, which needs no special server headers. The pool locks its files, so
   every operation takes a cross-tab Web Lock, re-opens the pool, works, then pauses it again: any number of
   tabs can share one database. If OPFS isn't available, it falls back to an in-memory SQLite database whose
   bytes are saved to IndexedDB after every write.
   Messages in:  {id, op: 'init'|'query'|'tx'|'export'|'import'|'reset', sql, bind, stmts, bytes, readonly}
   Messages out: {id, ok: true, result} or {id, ok: false, error} */
import sqlite3InitModule from '../sqlite/sqlite3.mjs';

const DB_NAME = '/mathforml.sqlite3';
const LOCK = 'mathforml-sqlite';
const SCHEMA_VERSION = 1;
const SCHEMA = `
CREATE TABLE IF NOT EXISTS events(
  id INTEGER PRIMARY KEY, ts INTEGER NOT NULL, day TEXT NOT NULL, module TEXT, kind TEXT NOT NULL,
  ref TEXT, value REAL, xp INTEGER NOT NULL DEFAULT 0, imported INTEGER NOT NULL DEFAULT 0, note TEXT);
CREATE INDEX IF NOT EXISTS events_day ON events(day);
CREATE INDEX IF NOT EXISTS events_kind ON events(kind, ref);
CREATE TABLE IF NOT EXISTS questions(
  qid TEXT PRIMARY KEY, module TEXT NOT NULL, level INTEGER, attempts INTEGER NOT NULL DEFAULT 0,
  correct_attempts INTEGER NOT NULL DEFAULT 0, first_correct_ts INTEGER, last_ts INTEGER, last_correct INTEGER);
CREATE TABLE IF NOT EXISTS chapters(module TEXT NOT NULL, chapter TEXT NOT NULL, done_ts INTEGER NOT NULL, PRIMARY KEY(module, chapter));
CREATE TABLE IF NOT EXISTS code(pid TEXT PRIMARY KEY, module TEXT NOT NULL, solved_ts INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS tests(module TEXT NOT NULL, test TEXT NOT NULL, best INTEGER NOT NULL, of INTEGER NOT NULL,
  attempts INTEGER NOT NULL DEFAULT 0, last INTEGER, last_ts INTEGER, PRIMARY KEY(module, test));
CREATE TABLE IF NOT EXISTS achievements(id TEXT PRIMARY KEY, ts INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS quests(day TEXT NOT NULL, id TEXT NOT NULL, target INTEGER NOT NULL, progress INTEGER NOT NULL DEFAULT 0,
  done_ts INTEGER, PRIMARY KEY(day, id));
CREATE TABLE IF NOT EXISTS meta(key TEXT PRIMARY KEY, value TEXT);
`;

let sqlite3 = null, pool = null, mode = null, memDb = null;
const hasLocks = typeof navigator !== 'undefined' && navigator.locks && navigator.locks.request;
const withLock = (fn) => (hasLocks ? navigator.locks.request(LOCK, fn) : fn());

/* ---------- IndexedDB fallback persistence ---------- */
function idb() {
  return new Promise((res, rej) => { const r = indexedDB.open('mathforml', 1); r.onupgradeneeded = () => r.result.createObjectStore('db'); r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error); });
}
async function idbGet() { const d = await idb(); return new Promise((res, rej) => { const t = d.transaction('db').objectStore('db').get('bytes'); t.onsuccess = () => res(t.result || null); t.onerror = () => rej(t.error); }); }
async function idbPut(bytes) { const d = await idb(); return new Promise((res, rej) => { const t = d.transaction('db', 'readwrite'); t.objectStore('db').put(bytes, 'bytes'); t.oncomplete = res; t.onerror = () => rej(t.error); }); }
function loadBytesInto(db, bytes) {
  const capi = sqlite3.capi, wasm = sqlite3.wasm;
  const p = wasm.allocFromTypedArray(bytes);
  const rc = capi.sqlite3_deserialize(db.pointer, 'main', p, bytes.byteLength, bytes.byteLength,
    capi.SQLITE_DESERIALIZE_FREEONCLOSE | capi.SQLITE_DESERIALIZE_RESIZEABLE);
  db.checkRc(rc);
}

/* ---------- open / close around every operation ---------- */
async function openDb() {
  if (mode === 'opfs') { if (pool.isPaused()) await pool.unpauseVfs(); return new pool.OpfsSAHPoolDb(DB_NAME); }
  return memDb;
}
function closeDb(db) { if (mode === 'opfs') { db.close(); pool.pauseVfs(); } }
async function persist(db, wrote) { if (mode === 'memory' && wrote) await idbPut(sqlite3.capi.sqlite3_js_db_export(db)); }
function migrate(db) {
  const v = db.selectValue('PRAGMA user_version');
  if (v < SCHEMA_VERSION) { db.exec(SCHEMA); db.exec('PRAGMA user_version=' + SCHEMA_VERSION); }
}
const rowsOf = (db, sql, bind) => db.exec({ sql, bind, rowMode: 'object', returnValue: 'resultRows' });

async function init() {
  sqlite3 = await sqlite3InitModule();
  return withLock(async () => {
    try {
      pool = await sqlite3.installOpfsSAHPoolVfs({ name: 'mathforml-pool', initialCapacity: 6 });
      mode = 'opfs';
    } catch (e) {
      mode = 'memory';
      memDb = new sqlite3.oo1.DB(':memory:', 'c');
      try { const bytes = await idbGet(); if (bytes) loadBytesInto(memDb, new Uint8Array(bytes)); } catch (e2) { /* start empty */ }
    }
    const db = await openDb();
    try { migrate(db); await persist(db, true); return { mode, version: sqlite3.version.libVersion, schema: SCHEMA_VERSION }; }
    finally { closeDb(db); }
  });
}

async function run(op, msg) {
  return withLock(async () => {
    const db = await openDb();
    try {
      if (op === 'query') {
        if (msg.readonly) {
          const st = db.prepare(msg.sql);
          try { if (!sqlite3.capi.sqlite3_stmt_readonly(st.pointer)) throw new Error('Only read-only queries (SELECT …) can run here.'); } finally { st.finalize(); }
        }
        return rowsOf(db, msg.sql, msg.bind);
      }
      if (op === 'tx') {
        const out = [];
        db.transaction(() => { for (const s of msg.stmts) out.push(rowsOf(db, s.sql, s.bind)); });
        await persist(db, true);
        return out;
      }
      if (op === 'export') return sqlite3.capi.sqlite3_js_db_export(db);
      throw new Error('unknown op ' + op);
    } finally { closeDb(db); }
  });
}

async function replaceWith(bytes) {
  return withLock(async () => {
    if (mode === 'opfs') {
      if (pool.isPaused()) await pool.unpauseVfs();
      if (bytes) await pool.importDb(DB_NAME, bytes); else pool.unlink(DB_NAME);
      const db = new pool.OpfsSAHPoolDb(DB_NAME);
      try { migrate(db); db.selectValue('SELECT count(*) FROM events'); } finally { db.close(); pool.pauseVfs(); }
    } else {
      memDb.close(); memDb = new sqlite3.oo1.DB(':memory:', 'c');
      if (bytes) loadBytesInto(memDb, new Uint8Array(bytes));
      migrate(memDb); memDb.selectValue('SELECT count(*) FROM events');
      await persist(memDb, true);
    }
    return true;
  });
}

let ready = null;
self.onmessage = async (e) => {
  const msg = e.data || {};
  try {
    if (!ready) ready = init();
    const info = await ready;
    let result;
    if (msg.op === 'init') result = info;
    else if (msg.op === 'import') result = await replaceWith(new Uint8Array(msg.bytes));
    else if (msg.op === 'reset') result = await replaceWith(null);
    else result = await run(msg.op, msg);
    self.postMessage({ id: msg.id, ok: true, result }, result instanceof Uint8Array ? [result.buffer] : []);
  } catch (err) {
    self.postMessage({ id: msg.id, ok: false, error: String((err && err.message) || err) });
  }
};
