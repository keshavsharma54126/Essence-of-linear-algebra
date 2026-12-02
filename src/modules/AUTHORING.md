# Writing a Math for ML module

A module lives in `src/modules/<slug>/` and is built into `<slug>/index.html` by `build.py`. It uses the same page shell, figure engine, quiz system, in-browser Python grader and final-test runner as the Linear Algebra module. **Look at `src/modules/_template/` first:** it is a complete one-chapter module showing every building block.

## Hard rules

1. **Only write inside `src/modules/<your-slug>/`.** The build writes `<slug>/index.html` for you. Never edit `src/linear-algebra/`, `linear-algebra/`, `frozen/`, `build.py`, `tools/`, `src/shared/`, `src/home/`, `sw.js`, `manifest.webmanifest`, other modules, or the root `index.html`. The Linear Algebra content is frozen.
2. **Never commit** to git.
3. **Original writing only.** Link to videos; never copy transcripts, captions or other sites' text. Explain in your own words.
4. **Everything must be correct.** Every numeric answer, in chapters and tests, is recomputed in `checks.py`. Every coding problem's solution must pass its tests and its starter must fail at least one.

## Files

| File | What it holds |
|---|---|
| `module.json` | `number`, `title`, `short` (one sentence for share cards), `lede` (HTML intro; math allowed), `minutes_per_test`, `playlists` [{title, url}], `resources` [{title, url, note, top?}], `credits` |
| `chapters/NN-name.html` | one chapter each, numbered in file-name order (`01-…`, `02-…`). The section id must be `ch1`, `ch2`, … in that order |
| `figures.js` | `FIG.<key> = function(fig){ … }` for each `<figure class="fig" data-fig="<key>">`. Prefix keys with your module's prefix (e.g. `calcTangent`) so they're unique |
| `problems.py` | `P` = chapter coding problems: `{id, ch, title, prompt, starter, solution, tests:[{name, code}]}`. Ids start with `<slug>-` |
| `tests.py` | `TESTS` = final tests: `{title, minutes, questions:[…], code:[…]}` (see `_template/tests.py`) |
| `checks.py` | asserts that recompute every numeric answer; must exit 0 |
| `cheat.html`, `glossary.html` | optional `<section class="extra" id="cheat" data-toc="Cheat sheet" data-group="Reference">` / `id="glossary"` |

## A chapter (copy the structure of `_template/chapters/01-derivative.html`)

```
<section class="chapter" id="chN" data-toc="N · Short title" data-group="Chapters" data-progress>
  <header><div class="chno">Chapter N</div><h2>Title</h2>
    <a class="vid" href="https://www.youtube.com/watch?v=…" target="_blank" rel="noopener"><span class="play"></span>Watch: … (Channel)</a></header>
  <p class="tldr">One sentence.</p>
  … explanation (paragraphs, lists, display math) …
  <figure class="fig" data-fig="prefixName"><figcaption>What to drag and what to notice.</figcaption></figure>
  <div class="box example"><h4><span class="tag">Worked example</span>…</h4>…</div>
  <div class="box miscon"><h4><span class="tag">Watch out</span>Common misconceptions</h4><ul><li>…</li></ul></div>
  <div class="box ml"><h4><span class="tag">In ML &amp; deep learning</span>Where this shows up</h4><p>…</p></div>
  <h3>Practice <span class="h3note">(pick one answer per question)</span></h3>
  <div class="qs">
    <div class="q" data-l="1"><p>Question</p><ol class="opts"><li data-c>correct</li><li>wrong</li><li>wrong</li><li>wrong</li></ol><div class="sol"><p>Worked solution.</p></div></div>
    …
  </div>
  <h3>Code it <span class="h3note">(optional: real Python runs in your browser and is graded by test cases)</span></h3>
  <div class="codeprob" data-prob="<slug>-chNa"></div>
  <div class="quizscore" data-sec="chN"></div>
  <label class="donebox"><input type="checkbox" data-done="chN"> Mark chapter N as done</label>
</section>
```

- **Questions:** `data-l` is the difficulty, 1 = Warm-up, 2 = Practice, 3 = Think, 4 = Challenge. Order them easy → hard. Exactly one `<li data-c>`. Make wrong options plausible mistakes. The page shuffles options, so never write "both of the above".
- **Video links:** prefer 3Blue1Brown wherever it covers the topic. Otherwise use well-known, reputable sources such as Andrej Karpathy, StatQuest, Steve Brunton, MIT OpenCourseWare (Strang), Khan Academy, DeepLearning.AI (Andrew Ng), or Visually Explained. Each chapter needs at least one `<a class="vid">`. Verify every URL (see Commands). Label the channel in the link text.
- **Math:** write `\( … \)` inline and `\[ … \]` display; it's typeset at build time with KaTeX. In HTML text write `<` as `&lt;`. In Python files use raw strings (`r'…'`, or `r"…"` when the text contains `'`). Use `\top` for transpose.
- **Explanations:** plain language for a beginner, but with real depth, in the voice of the Linear Algebra module (see `src/linear-algebra/chapters-01-06.html`). Every chapter says how the idea is used in ML / deep learning.

## Figures

The engine gives you (see `_template/figures.js` and `src/linear-algebra/figures-1.js`, `-2.js`, `-3.js` for many examples):

- `new Plane(fig, {range, hint, draw: p => {…}, cls})`: a 2D canvas. In `draw`: `p.bg()` (grid), `p.X(x)`, `p.Y(y)`, `p.P([x,y])`, `p.inv(px,py)`, `p.s` (pixels per unit), `p.W`, `p.H`, `p.ctx`, `p.col` (theme colours: `ink ink2 muted line acc i j k v w s grid gridaxis tgrid fill fillneg canvas halo good bad warn`), `p.line(dir, color, lw, dash, alpha, through)`, `p.arrow(p0, p1, color, lw, label, {dash, alpha})`, `p.poly(pts, fill, stroke, lw, alpha)`, `p.dot(pt, color, r)`, `p.text(px, py, str, color, {size, weight, align})`, `p.label(pt, str, color)`, `p.tgrid(M2matrix, color, alpha)`. Draggable points: `P.handles.push({get: () => [x, y], set: (x, y) => {…}, color: 'v', snap: false})`.
- `new Scene3D(fig, {range, draw: s => {…}})`: drag-to-rotate 3D, with `s.line`, `s.arrow`, `s.poly`, `s.faces`, `s.box`, `s.axes`, `s.floor`, `s.label`, `s.setSpin(bool)`.
- Controls: `panel(fig, 'ctrl')` and `panel(fig, 'read')` (call in that order before creating the Plane), `group(parent, label)`, `button(parent, label, fn, 'primary')`, `slider(parent, label, min, max, step, value, fn)`, `check(parent, label, value, fn)`, `matInput(parent, rows, cols, values, onChange, colClasses)`.
- Helpers: `tween(ms, t => …, done)`, `fmt(x, digits)`, `vs(v)`, `mat(rows)`, `M2`, `M3`, `V`, `clamp`, `lerp`, `snap`. For continuous animation: `tickers.push({fig, active: () => bool, step: dt => …}); kick();`.
- Readouts are HTML (`read.innerHTML = …`), so they can't use `\( \)`. Write plain Unicode there (e.g. f′(x), x², ∑, √).
- Figures must work by mouse and touch, in light and dark themes (always use `p.col` colours), and must draw something visible straight away.

## Python problems

They run in Pyodide 0.26 (Python 3.12 + **numpy only**; no scipy, pandas, sklearn or torch). Keep each test fast. Tests are Python snippets with `assert cond, "helpful message"` that run after the student's code. Make problems ML-flavoured where it's natural.

## Final tests

At least 3 tests, each with **≥ 15 single-concept and ≥ 5 multi-concept** MCQs (a multi-concept question uses 2+ chapters) and **2–3 coding problems** (≥ 1 single, ≥ 1 multi). Put the correct option first; the page shuffles. Write new questions, not copies of the chapter questions. Give every question a worked explanation (`exp`).

## Commands (run from the repo root)

```sh
.venv/bin/python build.py --module <slug>                 # build only your module page
.venv/bin/python tools/check_module.py <slug> --online    # structure, answers, coding, tests, links
sh tools/smoke_module.sh <slug> <http-port> <devtools-port>   # real-Chrome sweep (use your own ports)
```

Do not run `make build` or `make check`: they rewrite shared pages. The module is done when the last two commands both pass.
