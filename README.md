# Math for ML

Free, interactive lessons on the math behind machine learning and deep learning. Live at https://learnlinearalgebra.vercel.app/

- `/` is the home page.
- `/linear-algebra/` is Module 1: all 16 chapters of 3Blue1Brown's *Essence of Linear Algebra*, with figures, quizzes, Python problems and 10 full-length tests (frozen content).
- `/calculus/`, `/probability/`, `/optimization/`, `/linear-algebra-2/` and `/deep-learning/` are Modules 2–6. Each has 12 chapters with videos, interactive figures, quizzes, Python problems, a cheat sheet, a glossary and 3 final tests. Their sources are in `src/modules/<slug>/`; see `src/modules/AUTHORING.md`.

The site is static HTML: the files at the repo root are what Vercel serves. Everything else (`src/`, `tools/`, `design/`, `frozen/`) is the source and the checks, which `.vercelignore` keeps off the website.

## The game layer and your local database

Every page loads `assets/game/game.js` (source: `src/game/`). It turns learning into a game: XP for correct answers (more for harder questions, half for a retry, combo bonuses for streaks of first-try answers), chapters (+50), coding problems (+40), final-test improvements and perfect scores, plus levels, daily streaks, three daily quests and about 30 achievements. A HUD in the top bar shows your level, XP and streak; `/profile/` shows everything.

All of it is stored **locally** in a real SQLite database: the official SQLite WebAssembly build (`assets/sqlite/`, version 3.54.1) running in a worker (`assets/game/db-worker.js`). The data lives in the browser's private file system (OPFS) via SQLite's "SAH pool", which needs no special server headers, and a Web Lock lets several tabs share it. If OPFS isn't available, it falls back to in-memory SQLite saved to IndexedDB. Nothing is uploaded. From the profile you can download the database as a `.sqlite3` file, import it on another device, reset it, or run read-only SQL against it. The game never edits lesson content: it watches what each module already saves, and on first run it imports that existing progress.

## Design system

The look follows `design.md` ("Minimalistic": Inter and JetBrains Mono, monochrome chrome with one blue accent, glass only on the navigation bar and controls, Heroicons instead of emoji). The colour tokens live at the top of `src/linear-algebra/head.html` and are shared by every page; light and dark switch with the theme button (`data-theme`) or the OS setting. The shared component layer is `src/shared/ds.css`, built into `assets/ds/ds.css` and loaded last on every page. Fonts are vendored in `assets/fonts/` so the app works offline, and the Heroicons outline set (MIT) used by the build is in `src/shared/icons/` (`tools/icons.py`). The share banners and app icons come from `design/*.html`; re-render them with `sh tools/render_banners.sh`.

## Working on it

```sh
make setup    # once: creates .venv with numpy
cd tools && npm install   # once: KaTeX (typesets math at build time) and the SQLite WASM package (copied into assets/sqlite/)
make build    # writes index.html and linear-algebra/index.html from src/
make check    # frozen-content check, answer checks, coding checks, data reproducibility, JS syntax, every module's checks
make check ONLINE=--online   # ...and confirm every video/resource link still resolves
make smoke    # real-Chrome test: installable, every module online and offline, offline Python, and the game + SQLite flows (needs Google Chrome + Node 22+)
make module M=calculus   # build, check and real-Chrome sweep one module (figures, every quiz, every coding problem, every test)
```

Commit the built files (`index.html`, `linear-algebra/index.html`) together with their sources.

## The Linear Algebra content is frozen

Its text, figures, questions, answers, coding problems and tests must not change. `make check` compares the built page with `frozen/linear-algebra.json` and fails on any difference. Its address, the site name, navigation and app wiring may change. See `tools/frozen.py` and `ROADMAP.md`.
