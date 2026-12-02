// Build-time math rendering. Reads a JSON array of HTML strings on stdin and writes the same array with every
// \( inline \) and \[ display \] formula replaced by KaTeX HTML. Text inside <code>, <pre>, <textarea>, <script>
// and <style> is left alone. Any formula KaTeX cannot parse is reported and the process exits with status 1.
import { createRequire } from 'module';
const require = createRequire(import.meta.url);
const katex = require('./node_modules/katex/dist/katex.js');

const chunks = []; for await (const c of process.stdin) chunks.push(c);
const items = JSON.parse(Buffer.concat(chunks).toString('utf8'));
const errors = [];
const PROTECT = /<(code|pre|textarea|script|style)\b[\s\S]*?<\/\1>/gi;
const MATH = /\\\[([\s\S]+?)\\\]|\\\(([\s\S]+?)\\\)/g;
const decode = s => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;/g, "'").replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&');

function renderText(text, where) {
  return text.replace(MATH, (whole, disp, inl) => {
    const tex = decode(disp !== undefined ? disp : inl);
    try {
      return katex.renderToString(tex, { displayMode: disp !== undefined, throwOnError: true, strict: 'ignore', output: 'htmlAndMathml' });
    } catch (e) {
      errors.push(`${where}: ${e.message}\n    in: ${whole.slice(0, 160)}`);
      return whole;
    }
  });
}
function render(html, where) {
  let out = '', last = 0, m;
  PROTECT.lastIndex = 0;
  while ((m = PROTECT.exec(html))) { out += renderText(html.slice(last, m.index), where) + m[0]; last = PROTECT.lastIndex; }
  return out + renderText(html.slice(last), where);
}
const result = items.map((s, i) => (typeof s === 'string' ? render(s, `item ${i}`) : s));
if (errors.length) { console.error(`KaTeX: ${errors.length} formula(s) failed:\n` + errors.slice(0, 40).join('\n')); process.exit(1); }
process.stdout.write(JSON.stringify(result));
