# Roadmap: Math for ML

**Goal:** one free, interactive, offline-capable site that teaches all the math used in machine learning and deep learning. Every idea gets a figure you can play with, a quiz that tells you *why* you were wrong, code you can run, and a link to where it shows up in real models.

**Where we are (v1.0):** one module, Linear Algebra (16 chapters) at https://learnlinearalgebra.vercel.app/, with 18 interactive figures, 120 chapter MCQs, 23 chapter coding problems, 10 full tests (250 MCQs + 30 coding problems), a PWA with offline Python, and a share banner.

Sizes below are relative: **S** ≈ one focused session, **M** ≈ 2–3 sessions, **L** ≈ a module's worth of work (5+ sessions).

---

## Rule 1: the linear algebra content is frozen

The existing linear algebra module keeps its content **exactly** as it is in v1.0:

- every chapter's explanations, worked examples, misconception boxes, "In ML & deep learning" boxes, cheat sheet, glossary and resource list;
- all 18 figures and how they behave;
- all 120 chapter MCQs (questions, options, which option is correct, solutions);
- all 23 chapter coding problems (prompts, starter code, reference solutions, tests);
- all 10 final tests (250 MCQs and 30 coding problems, with their answers and working).

**What may change around it:** its address (it moves to `/linear-algebra/`), the site name and top-bar heading (e.g. "Math for ML"), the navigation, the home page, the share banner, the app name and icons, and the shared engine *as long as the figures and grading behave identically*.

**How this is enforced:** in Phase 0 we save a **content snapshot**, a normalised copy of every chapter's text, every question and answer, every coding problem and its tests, and every final-test question. `make check` rebuilds the module and compares it with the snapshot. **Any difference in content fails the check.** Changes to the heading, links or paths are allowed by design. The snapshot is only ever updated if you explicitly ask for a content change.

New interactive features (Phase 1) are built into the shared engine and used by the **new** modules. They are added to linear algebra only if you ask, and then only as additions around the frozen content.

---

## Quality bar (applies to every phase)

A piece of work is done only when all of these hold:

1. **Every computed answer is machine-checked.** Question generators assert their answers against numpy. Handwritten numeric answers are re-computed by a check script.
2. **Every coding problem is verified twice:** the reference solution passes all tests and the starter code fails at least one, both locally and in the browser's Python (Pyodide).
3. **Every multiple-choice question has exactly one correct option,** and in new modules every wrong option is tied to a named mistake.
4. **The site works:** no console errors, phone layout without sideways scrolling, light and dark themes, offline after the first visit, and installable (0 installability errors in Chrome).
5. **`make check` passes:** a single command runs all of the above, plus the frozen-content comparison and a headless-Chrome smoke test.

---

## Phase 0: Foundation ✅ done (v1.1)

**Status:** 0.1–0.4 done. Sources are in `src/`, `tools/` and `build.py`; `make check` and `make smoke` pass; the content snapshot is in `frozen/linear-algebra.json`; the home page is at `/` and linear algebra at `/linear-algebra/`. Two pieces moved to the start of 2.1, where they're first needed: extracting the shared `assets/engine.js` and `assets/style.css` (there's only one module so far), and vendoring KaTeX (0.5).


| # | Task | Size | Done when |
|---|------|------|-----------|
| 0.1 | **Move the source into the repo.** Chapter content, figure engine, quiz/code/test JS, CSS, the Python question generators, the coding problems and their tests, and the build script currently live only in a temporary folder. Lay them out as `src/` (content, js, css), `tools/` (generators, checks) and `build.py`. | S | A fresh clone plus `python build.py` reproduces the current page exactly (same bytes). |
| 0.2 | **Frozen-content snapshot.** Extract and save the linear algebra content snapshot (see Rule 1) and add the comparison to `make check`. | S | Changing even one word of a solution makes the check fail. |
| 0.3 | **Check harness.** `make check`: frozen-content comparison, answer checks, coding solution/starter checks, JS syntax, and the headless-Chrome scripts (installability, offline page, offline Python). Optional: GitHub Actions running it on every push. | S | One command reports pass/fail for the whole quality bar. |
| 0.4 | **Rebrand and restructure.** Site becomes **"Math for ML"** (final name is your call). `/` becomes the home page and learning path, and linear algebra moves to `/linear-algebra/` with its content untouched. Shared `assets/engine.js` and `assets/style.css`. Updated banner, app name and icons. The service worker caches each module. Old links like `/#ch6` forward to `/linear-algebra/#ch6`, so links already shared keep working. | M | All checks pass (including frozen content); old anchors redirect; offline still works. |
| 0.5 | **Math typesetting for new modules.** KaTeX, stored with the site (not loaded from a CDN) so offline still works. Linear algebra keeps its current notation, since that's content. | S | Formulas render offline in new modules. |

---

## Phase 1: More interactive (built into the shared engine, used by new modules)

| # | Feature | Size | Done when |
|---|---------|------|-----------|
| 1.1 | **Endless practice mode.** Question generators in JS give each chapter unlimited fresh questions. Difficulty rises with your streak. Missed questions return later (spaced review, saved on your device). **Correctness:** generate 5,000+ questions in JS and verify every one with numpy in `make check`. | M | Available to every new module; the cross-check passes. |
| 1.2 | **"Explain my mistake."** Every wrong option says which mistake leads to it: rows instead of columns, wrong multiplication order, forgetting to centre data, and so on. Generators emit these tags automatically. | M | 100% of wrong options in new modules carry an explanation. |
| 1.3 | **Tiered hints.** Two hints before the full solution. | M | Every new question has two hints. |
| 1.4 | **New question types.** Numeric and matrix input (with tolerance, so 0.333 counts as ⅓), and **drag to answer** on a figure, graded by position. | M | Usable by any module's quiz. |
| 1.5 | **Predict-then-reveal and figure challenges.** Figures ask for a prediction before they animate, and offer goals ("make the loss flat", "find the saddle point"), each auto-checked with feedback. | M | Engine support plus 2–3 challenges per new figure. |
| 1.6 | **Live numpy code beside figures.** It shows the figure's current state as code, and editing the code moves the figure. Coding problems can plot results with matplotlib. | M | Two-way sync works in the engine. |
| 1.7 | **Shareable states and export.** Figure settings saved in the link, plus PNG export (GIF later). | S | A pasted link restores the exact figure. |
| 1.8 | **Motivation layer.** XP, streaks and a daily challenge across all modules, stored only on your device. Linear algebra's existing progress ticks and quiz scores count towards it without changing its content. | S | Works offline; no accounts. |

*Optional, only if you ask:* add 1.1 practice mode and 1.7 share links to linear algebra as **extra** buttons. Its existing content and the snapshot stay unchanged.

---

## Phase 2: New modules

**Status:** 2.1–2.5 done (v2.0). Calculus, Probability, Optimization, Linear Algebra II and Deep Learning are live: 12 chapters each, 3Blue1Brown videos wherever they cover the topic plus Karpathy, StatQuest, Brunton, Strang, Khan Academy and Andrew Ng, every module passing `check_module --online` and the real-Chrome sweep. 2.6 (extras) and the Phase 1 interactivity features are next. The shared engine and KaTeX (from Phase 0) are in place.

Each module has 10–16 chapters, figures, MCQs with mistake explanations and hints, coding problems, an "in ML & deep learning" box per chapter, practice mode, and 5–10 full tests (single- and multi-concept, MCQ + coding). Each ends with a **capstone project** built in browser Python.

| # | Module | Signature playgrounds | Capstone | Size |
|---|--------|----------------------|----------|------|
| 2.1 | **Calculus & backpropagation:** derivatives, partials, gradients, chain rule, Jacobian, Hessian, matrix calculus, Taylor expansion | zoom-to-tangent; gradient field on a surface; step-through computation graph (forward and backward) | **micrograd**: a tiny autodiff engine, then train a small network with it | L |
| 2.2 | **Probability, statistics & information theory:** random variables, expectation and variance, Gaussians, Bayes' rule, MLE/MAP, entropy, cross-entropy, KL divergence | distribution explorer; covariance ellipse = eigenvectors; Bayes updating; KL slider | derive MSE and cross-entropy as likelihoods, then fit by MLE | L |
| 2.3 | **Optimization:** gradient descent, learning rates, momentum, RMSProp, Adam, convexity, L1/L2 regularization, Lagrange multipliers | optimizers racing on loss surfaces; L1 vs L2 geometry; saddle-point escape | implement Adam and compare it with SGD | L |
| 2.4 | **Linear algebra II:** orthogonality, QR, **SVD**, low-rank approximation, pseudoinverse, positive-definite matrices, norms, condition number, tensors / einsum / broadcasting. A *new* module that continues from linear algebra; the original stays as it is. | SVD image-compression lab; PCA lab; einsum shape trainer | PCA + SVD on real images | L |
| 2.5 | **Deep-learning math:** MLP backprop by hand, initialization, vanishing/exploding gradients, normalization, residual connections; **transformers** (attention, √d, multi-head, positional encodings / RoPE as rotations) | train a tiny network live (decision boundary); attention heatmap on your own sentence; RoPE rotation viewer | a mini transformer attention block, tested | L |
| 2.6 | **Extras:** kernels & SVMs, graph Laplacians, numerical stability (log-sum-exp, floating point), Markov chains & RL basics, convolution & Fourier, generative-model math (VAE ELBO, diffusion) | kernel trick lab; spectral clustering; diffusion noise schedule | pick per topic | L each |

**Order:** 2.1 → 2.2 → 2.3 → 2.4 → 2.5 → 2.6. Calculus unlocks deep learning; probability and optimization explain losses and training; transformers come last because they use everything.

---

## Game layer ✅ (v2.1)

XP, levels, daily streaks, combos, daily quests, ~30 achievements, a top-bar HUD, celebrations and a `/profile/` page, all stored local-first in SQLite (WASM + OPFS) with export, import and reset and a read-only SQL playground. It covers part of Phase 1.8 (motivation layer) and works across all modules without touching the frozen Linear Algebra content. Next ideas: spaced review of missed questions (the `questions` table already records every attempt), optional sync between devices, and sound effects.

## Phase 3: Platform features

| # | Feature | Size |
|---|---------|------|
| 3.1 | **Home page skill map:** a clickable prerequisite graph across modules (linear algebra included, linked as it is), with progress, a suggested next step, and "you'll need this for…" links. | M |
| 3.2 | **Notation decoder:** Σ, ∇, ∂, 𝔼, ‖·‖, argmin, ⊙, ⊗ and more, each with a plain-English reading, an example and the numpy equivalent. | S |
| 3.3 | **"Read the paper" walkthroughs:** key equations from *Attention Is All You Need*, Adam, ResNet, VAE and DDPM, explained line by line with links to the relevant chapters. | M each |
| 3.4 | **Build-from-scratch projects page:** linear and logistic regression, k-means, PCA, an MLP, attention, all in browser Python with tests. | M |
| 3.5 | **Site-wide search** with a pre-built index, so it works offline. | S |
| 3.6 | **Guided explainer mode:** each new chapter as captioned, scrubbable steps; GIF export of figures. | M |
| 3.7 | *(Optional, last)* **AI tutor ("ask about this figure"):** a Vercel function calling an AI API. Needs an API key, a monthly budget cap, rate limits and moderation. | M |

---

## Release plan

- **v1.1:** Phase 0. The site becomes "Math for ML" with a home page; linear algebra moves to `/linear-algebra/` with identical content; old links still work.
- **v1.2:** Phase 1 engine features, ready for new modules.
- **v2.0:** Calculus & backprop module plus the skill map and notation decoder.
- **v2.x:** one new module per release, in Phase 2 order, with paper walkthroughs added alongside the modules they depend on.

---

## Open decisions

1. **Name and address.** *Recommendation:* "Math for ML" (or your choice) as the site name. At v1.1, either rename the Vercel project or add your own domain, and keep `learnlinearalgebra.vercel.app` working so shared links don't break.
2. **Where the build runs.** *Recommendation:* build locally and commit the output. That needs no Vercel build configuration, and Vercel keeps serving static files.
3. **AI tutor.** *Recommendation:* skip until the core modules exist. It's the only feature with ongoing costs.
