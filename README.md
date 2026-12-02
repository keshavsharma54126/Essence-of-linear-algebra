# Math for ML

Free, interactive lessons on the math behind machine learning and deep learning. Live at https://learnlinearalgebra.vercel.app/

- `/` is the home page.
- `/linear-algebra/` is Module 1: all 16 chapters of 3Blue1Brown's *Essence of Linear Algebra*, with figures, quizzes, Python problems and 10 full-length tests (frozen content).
- `/calculus/`, `/probability/`, `/optimization/`, `/linear-algebra-2/` and `/deep-learning/` are Modules 2–6. Each has 12 chapters with videos, interactive figures, quizzes, Python problems, a cheat sheet, a glossary and 3 final tests. Their sources are in `src/modules/<slug>/`; see `src/modules/AUTHORING.md`.

The site is static HTML: the files at the repo root are what Vercel serves. Everything else (`src/`, `tools/`, `design/`, `frozen/`) is the source and the checks, which `.vercelignore` keeps off the website.

## Working on it

```sh
make setup    # once: creates .venv with numpy
cd tools && npm install   # once: KaTeX, which typesets the math at build time
make build    # writes index.html and linear-algebra/index.html from src/
make check    # frozen-content check, answer checks, coding checks, data reproducibility, JS syntax, every module's checks
make check ONLINE=--online   # ...and confirm every video/resource link still resolves
make smoke    # real-Chrome test: installable, every module online and offline, offline Python (needs Google Chrome + Node 22+)
make module M=calculus   # build, check and real-Chrome sweep one module (figures, every quiz, every coding problem, every test)
```

Commit the built files (`index.html`, `linear-algebra/index.html`) together with their sources.

## The Linear Algebra content is frozen

Its text, figures, questions, answers, coding problems and tests must not change. `make check` compares the built page with `frozen/linear-algebra.json` and fails on any difference. Its address, the site name, navigation and app wiring may change. See `tools/frozen.py` and `ROADMAP.md`.
