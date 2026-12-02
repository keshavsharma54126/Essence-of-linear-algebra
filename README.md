# Math for ML

Free, interactive lessons on the math behind machine learning and deep learning. Live at https://learnlinearalgebra.vercel.app/

- `/` is the home page.
- `/linear-algebra/` is Module 1: all 16 chapters of 3Blue1Brown's *Essence of Linear Algebra*, with figures, quizzes, Python problems and 10 full-length tests.

The site is static HTML: the files at the repo root are what Vercel serves. Everything else (`src/`, `tools/`, `design/`, `frozen/`) is the source and the checks, which `.vercelignore` keeps off the website.

## Working on it

```sh
make setup    # once: creates .venv with numpy
make build    # writes index.html and linear-algebra/index.html from src/
make check    # frozen-content check, answer checks, coding-problem checks, data reproducibility, JS syntax
make smoke    # real-Chrome test: installable, offline pages, offline Python (needs Google Chrome + Node 22+)
```

Commit the built files (`index.html`, `linear-algebra/index.html`) together with their sources.

## The Linear Algebra content is frozen

Its text, figures, questions, answers, coding problems and tests must not change. `make check` compares the built page with `frozen/linear-algebra.json` and fails on any difference. Its address, the site name, navigation and app wiring may change. See `tools/frozen.py` and `ROADMAP.md`.
