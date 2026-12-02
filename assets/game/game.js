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
const ICONS = {"academic-cap": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M4.26 10.147a60.438 60.438 0 0 0-.491 6.347A48.62 48.62 0 0 1 12 20.904a48.62 48.62 0 0 1 8.232-4.41 60.46 60.46 0 0 0-.491-6.347m-15.482 0a50.636 50.636 0 0 0-2.658-.813A59.906 59.906 0 0 1 12 3.493a59.903 59.903 0 0 1 10.399 5.84c-.896.248-1.783.52-2.658.814m-15.482 0A50.717 50.717 0 0 1 12 13.489a50.702 50.702 0 0 1 7.74-3.342M6.75 15a.75.75 0 1 0 0-1.5.75.75 0 0 0 0 1.5Zm0 0v-3.675A55.378 55.378 0 0 1 12 8.443m-7.007 11.55A5.981 5.981 0 0 0 6.75 15.75v-1.5\"/>", "arrow-down-tray": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5M16.5 12 12 16.5m0 0L7.5 12m4.5 4.5V3\"/>", "arrow-right": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M13.5 4.5 21 12m0 0-7.5 7.5M21 12H3\"/>", "arrow-trending-up": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M2.25 18 9 11.25l4.306 4.306a11.95 11.95 0 0 1 5.814-5.518l2.74-1.22m0 0-5.94-2.281m5.94 2.28-2.28 5.941\"/>", "bars-3": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M3.75 6.75h16.5M3.75 12h16.5m-16.5 5.25h16.5\"/>", "beaker": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M9.75 3.104v5.714a2.25 2.25 0 0 1-.659 1.591L5 14.5M9.75 3.104c-.251.023-.501.05-.75.082m.75-.082a24.301 24.301 0 0 1 4.5 0m0 0v5.714c0 .597.237 1.17.659 1.591L19.8 15.3M14.25 3.104c.251.023.501.05.75.082M19.8 15.3l-1.57.393A9.065 9.065 0 0 1 12 15a9.065 9.065 0 0 0-6.23-.693L5 14.5m14.8.8 1.402 1.402c1.232 1.232.65 3.318-1.067 3.611A48.309 48.309 0 0 1 12 21c-2.773 0-5.491-.235-8.135-.687-1.718-.293-2.3-2.379-1.067-3.61L5 14.5\"/>", "bolt": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"m3.75 13.5 10.5-11.25L12 10.5h8.25L9.75 21.75 12 13.5H3.75Z\"/>", "book-open": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M12 6.042A8.967 8.967 0 0 0 6 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 0 1 6 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 0 1 6-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0 0 18 18a8.967 8.967 0 0 0-6 2.292m0-14.25v14.25\"/>", "bookmark-square": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M16.5 3.75V16.5L12 14.25 7.5 16.5V3.75m9 0H18A2.25 2.25 0 0 1 20.25 6v12A2.25 2.25 0 0 1 18 20.25H6A2.25 2.25 0 0 1 3.75 18V6A2.25 2.25 0 0 1 6 3.75h1.5m9 0h-9\"/>", "building-library": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M12 21v-8.25M15.75 21v-8.25M8.25 21v-8.25M3 9l9-6 9 6m-1.5 12V10.332A48.36 48.36 0 0 0 12 9.75c-2.551 0-5.056.2-7.5.582V21M3 21h18M12 6.75h.008v.008H12V6.75Z\"/>", "calendar-days": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M6.75 3v2.25M17.25 3v2.25M3 18.75V7.5a2.25 2.25 0 0 1 2.25-2.25h13.5A2.25 2.25 0 0 1 21 7.5v11.25m-18 0A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75m-18 0v-7.5A2.25 2.25 0 0 1 5.25 9h13.5A2.25 2.25 0 0 1 21 11.25v7.5m-9-6h.008v.008H12v-.008ZM12 15h.008v.008H12V15Zm0 2.25h.008v.008H12v-.008ZM9.75 15h.008v.008H9.75V15Zm0 2.25h.008v.008H9.75v-.008ZM7.5 15h.008v.008H7.5V15Zm0 2.25h.008v.008H7.5v-.008Zm6.75-4.5h.008v.008h-.008v-.008Zm0 2.25h.008v.008h-.008V15Zm0 2.25h.008v.008h-.008v-.008Zm2.25-4.5h.008v.008H16.5v-.008Zm0 2.25h.008v.008H16.5V15Z\"/>", "chart-bar": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M3 13.125C3 12.504 3.504 12 4.125 12h2.25c.621 0 1.125.504 1.125 1.125v6.75C7.5 20.496 6.996 21 6.375 21h-2.25A1.125 1.125 0 0 1 3 19.875v-6.75ZM9.75 8.625c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125v11.25c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 0 1-1.125-1.125V8.625ZM16.5 4.125c0-.621.504-1.125 1.125-1.125h2.25C20.496 3 21 3.504 21 4.125v15.75c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 0 1-1.125-1.125V4.125Z\"/>", "check-badge": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M9 12.75 11.25 15 15 9.75M21 12c0 1.268-.63 2.39-1.593 3.068a3.745 3.745 0 0 1-1.043 3.296 3.745 3.745 0 0 1-3.296 1.043A3.745 3.745 0 0 1 12 21c-1.268 0-2.39-.63-3.068-1.593a3.746 3.746 0 0 1-3.296-1.043 3.745 3.745 0 0 1-1.043-3.296A3.745 3.745 0 0 1 3 12c0-1.268.63-2.39 1.593-3.068a3.745 3.745 0 0 1 1.043-3.296 3.746 3.746 0 0 1 3.296-1.043A3.746 3.746 0 0 1 12 3c1.268 0 2.39.63 3.068 1.593a3.746 3.746 0 0 1 3.296 1.043 3.746 3.746 0 0 1 1.043 3.296A3.745 3.745 0 0 1 21 12Z\"/>", "check": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"m4.5 12.75 6 6 9-13.5\"/>", "chevron-right": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"m8.25 4.5 7.5 7.5-7.5 7.5\"/>", "clock": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M12 6v6h4.5m4.5 0a9 9 0 1 1-18 0 9 9 0 0 1 18 0Z\"/>", "code-bracket": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M17.25 6.75 22.5 12l-5.25 5.25m-10.5 0L1.5 12l5.25-5.25m7.5-3-4.5 16.5\"/>", "command-line": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"m6.75 7.5 3 2.25-3 2.25m4.5 0h3m-9 8.25h13.5A2.25 2.25 0 0 0 21 18V6a2.25 2.25 0 0 0-2.25-2.25H5.25A2.25 2.25 0 0 0 3 6v12a2.25 2.25 0 0 0 2.25 2.25Z\"/>", "computer-desktop": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M9 17.25v1.007a3 3 0 0 1-.879 2.122L7.5 21h9l-.621-.621A3 3 0 0 1 15 18.257V17.25m6-12V15a2.25 2.25 0 0 1-2.25 2.25H5.25A2.25 2.25 0 0 1 3 15V5.25m18 0A2.25 2.25 0 0 0 18.75 3H5.25A2.25 2.25 0 0 0 3 5.25m18 0V12a2.25 2.25 0 0 1-2.25 2.25H5.25A2.25 2.25 0 0 1 3 12V5.25\"/>", "cpu-chip": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M8.25 3v1.5M4.5 8.25H3m18 0h-1.5M4.5 12H3m18 0h-1.5m-15 3.75H3m18 0h-1.5M8.25 19.5V21M12 3v1.5m0 15V21m3.75-18v1.5m0 15V21m-9-1.5h10.5a2.25 2.25 0 0 0 2.25-2.25V6.75a2.25 2.25 0 0 0-2.25-2.25H6.75A2.25 2.25 0 0 0 4.5 6.75v10.5a2.25 2.25 0 0 0 2.25 2.25Zm.75-12h9v9h-9v-9Z\"/>", "document-check": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M10.125 2.25h-4.5c-.621 0-1.125.504-1.125 1.125v17.25c0 .621.504 1.125 1.125 1.125h12.75c.621 0 1.125-.504 1.125-1.125v-9M10.125 2.25h.375a9 9 0 0 1 9 9v.375M10.125 2.25A3.375 3.375 0 0 1 13.5 5.625v1.5c0 .621.504 1.125 1.125 1.125h1.5a3.375 3.375 0 0 1 3.375 3.375M9 15l2.25 2.25L15 12\"/>", "exclamation-triangle": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126ZM12 15.75h.007v.008H12v-.008Z\"/>", "fire": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M15.362 5.214A8.252 8.252 0 0 1 12 21 8.25 8.25 0 0 1 6.038 7.047 8.287 8.287 0 0 0 9 9.601a8.983 8.983 0 0 1 3.361-6.867 8.21 8.21 0 0 0 3 2.48Z\"/><path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M12 18a3.75 3.75 0 0 0 .495-7.468 5.99 5.99 0 0 0-1.925 3.547 5.975 5.975 0 0 1-2.133-1.001A3.75 3.75 0 0 0 12 18Z\"/>", "flag": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M3 3v1.5M3 21v-6m0 0 2.77-.693a9 9 0 0 1 6.208.682l.108.054a9 9 0 0 0 6.086.71l3.114-.732a48.524 48.524 0 0 1-.005-10.499l-3.11.732a9 9 0 0 1-6.085-.711l-.108-.054a9 9 0 0 0-6.208-.682L3 4.5M3 15V4.5\"/>", "globe-alt": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M12 21a9.004 9.004 0 0 0 8.716-6.747M12 21a9.004 9.004 0 0 1-8.716-6.747M12 21c2.485 0 4.5-4.03 4.5-9S14.485 3 12 3m0 18c-2.485 0-4.5-4.03-4.5-9S9.515 3 12 3m0 0a8.997 8.997 0 0 1 7.843 4.582M12 3a8.997 8.997 0 0 0-7.843 4.582m15.686 0A11.953 11.953 0 0 1 12 10.5c-2.998 0-5.74-1.1-7.843-2.918m15.686 0A8.959 8.959 0 0 1 21 12c0 .778-.099 1.533-.284 2.253m0 0A17.919 17.919 0 0 1 12 16.5c-3.162 0-6.133-.815-8.716-2.247m0 0A9.015 9.015 0 0 1 3 12c0-1.605.42-3.113 1.157-4.418\"/>", "inbox-arrow-down": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M9 3.75H6.912a2.25 2.25 0 0 0-2.15 1.588L2.35 13.177a2.25 2.25 0 0 0-.1.661V18a2.25 2.25 0 0 0 2.25 2.25h15A2.25 2.25 0 0 0 21.75 18v-4.162c0-.224-.034-.447-.1-.661L19.24 5.338a2.25 2.25 0 0 0-2.15-1.588H15M2.25 13.5h3.86a2.25 2.25 0 0 1 2.012 1.244l.256.512a2.25 2.25 0 0 0 2.013 1.244h3.218a2.25 2.25 0 0 0 2.013-1.244l.256-.512a2.25 2.25 0 0 1 2.013-1.244h3.859M12 3v8.25m0 0-3-3m3 3 3-3\"/>", "information-circle": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"m11.25 11.25.041-.02a.75.75 0 0 1 1.063.852l-.708 2.836a.75.75 0 0 0 1.063.853l.041-.021M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0Zm-9-3.75h.008v.008H12V8.25Z\"/>", "light-bulb": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M12 18v-5.25m0 0a6.01 6.01 0 0 0 1.5-.189m-1.5.189a6.01 6.01 0 0 1-1.5-.189m3.75 7.478a12.06 12.06 0 0 1-4.5 0m3.75 2.383a14.406 14.406 0 0 1-3 0M14.25 18v-.192c0-.983.658-1.823 1.508-2.316a7.5 7.5 0 1 0-7.517 0c.85.493 1.509 1.333 1.509 2.316V18\"/>", "map": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M9 6.75V15m6-6v8.25m.503 3.498 4.875-2.437c.381-.19.622-.58.622-1.006V4.82c0-.836-.88-1.38-1.628-1.006l-3.869 1.934c-.317.159-.69.159-1.006 0L9.503 3.252a1.125 1.125 0 0 0-1.006 0L3.622 5.689C3.24 5.88 3 6.27 3 6.695V19.18c0 .836.88 1.38 1.628 1.006l3.869-1.934c.317-.159.69-.159 1.006 0l4.994 2.497c.317.158.69.158 1.006 0Z\"/>", "moon": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M21.752 15.002A9.72 9.72 0 0 1 18 15.75c-5.385 0-9.75-4.365-9.75-9.75 0-1.33.266-2.597.748-3.752A9.753 9.753 0 0 0 3 11.25C3 16.635 7.365 21 12.75 21a9.753 9.753 0 0 0 9.002-5.998Z\"/>", "pencil-square": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"m16.862 4.487 1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Zm0 0L19.5 7.125M18 14v4.75A2.25 2.25 0 0 1 15.75 21H5.25A2.25 2.25 0 0 1 3 18.75V8.25A2.25 2.25 0 0 1 5.25 6H10\"/>", "play": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M5.25 5.653c0-.856.917-1.398 1.667-.986l11.54 6.347a1.125 1.125 0 0 1 0 1.972l-11.54 6.347a1.125 1.125 0 0 1-1.667-.986V5.653Z\"/>", "puzzle-piece": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M14.25 6.087c0-.355.186-.676.401-.959.221-.29.349-.634.349-1.003 0-1.036-1.007-1.875-2.25-1.875s-2.25.84-2.25 1.875c0 .369.128.713.349 1.003.215.283.401.604.401.959v0a.64.64 0 0 1-.657.643 48.39 48.39 0 0 1-4.163-.3c.186 1.613.293 3.25.315 4.907a.656.656 0 0 1-.658.663v0c-.355 0-.676-.186-.959-.401a1.647 1.647 0 0 0-1.003-.349c-1.036 0-1.875 1.007-1.875 2.25s.84 2.25 1.875 2.25c.369 0 .713-.128 1.003-.349.283-.215.604-.401.959-.401v0c.31 0 .555.26.532.57a48.039 48.039 0 0 1-.642 5.056c1.518.19 3.058.309 4.616.354a.64.64 0 0 0 .657-.643v0c0-.355-.186-.676-.401-.959a1.647 1.647 0 0 1-.349-1.003c0-1.035 1.008-1.875 2.25-1.875 1.243 0 2.25.84 2.25 1.875 0 .369-.128.713-.349 1.003-.215.283-.4.604-.4.959v0c0 .333.277.599.61.58a48.1 48.1 0 0 0 5.427-.63 48.05 48.05 0 0 0 .582-4.717.532.532 0 0 0-.533-.57v0c-.355 0-.676.186-.959.401-.29.221-.634.349-1.003.349-1.035 0-1.875-1.007-1.875-2.25s.84-2.25 1.875-2.25c.37 0 .713.128 1.003.349.283.215.604.401.96.401v0a.656.656 0 0 0 .658-.663 48.422 48.422 0 0 0-.37-5.36c-1.886.342-3.81.574-5.766.689a.578.578 0 0 1-.61-.58v0Z\"/>", "rocket-launch": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M15.59 14.37a6 6 0 0 1-5.84 7.38v-4.8m5.84-2.58a14.98 14.98 0 0 0 6.16-12.12A14.98 14.98 0 0 0 9.631 8.41m5.96 5.96a14.926 14.926 0 0 1-5.841 2.58m-.119-8.54a6 6 0 0 0-7.381 5.84h4.8m2.581-5.84a14.927 14.927 0 0 0-2.58 5.84m2.699 2.7c-.103.021-.207.041-.311.06a15.09 15.09 0 0 1-2.448-2.448 14.9 14.9 0 0 1 .06-.312m-2.24 2.39a4.493 4.493 0 0 0-1.757 4.306 4.493 4.493 0 0 0 4.306-1.758M16.5 9a1.5 1.5 0 1 1-3 0 1.5 1.5 0 0 1 3 0Z\"/>", "sparkles": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M9.813 15.904 9 18.75l-.813-2.846a4.5 4.5 0 0 0-3.09-3.09L2.25 12l2.846-.813a4.5 4.5 0 0 0 3.09-3.09L9 5.25l.813 2.846a4.5 4.5 0 0 0 3.09 3.09L15.75 12l-2.846.813a4.5 4.5 0 0 0-3.09 3.09ZM18.259 8.715 18 9.75l-.259-1.035a3.375 3.375 0 0 0-2.455-2.456L14.25 6l1.036-.259a3.375 3.375 0 0 0 2.455-2.456L18 2.25l.259 1.035a3.375 3.375 0 0 0 2.456 2.456L21.75 6l-1.035.259a3.375 3.375 0 0 0-2.456 2.456ZM16.894 20.567 16.5 21.75l-.394-1.183a2.25 2.25 0 0 0-1.423-1.423L13.5 18.75l1.183-.394a2.25 2.25 0 0 0 1.423-1.423l.394-1.183.394 1.183a2.25 2.25 0 0 0 1.423 1.423l1.183.394-1.183.394a2.25 2.25 0 0 0-1.423 1.423Z\"/>", "square-3-stack-3d": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M6.429 9.75 2.25 12l4.179 2.25m0-4.5 5.571 3 5.571-3m-11.142 0L2.25 7.5 12 2.25l9.75 5.25-4.179 2.25m0 0L21.75 12l-4.179 2.25m0 0 4.179 2.25L12 21.75 2.25 16.5l4.179-2.25m11.142 0-5.571 3-5.571-3\"/>", "star": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M11.48 3.499a.562.562 0 0 1 1.04 0l2.125 5.111a.563.563 0 0 0 .475.345l5.518.442c.499.04.701.663.321.988l-4.204 3.602a.563.563 0 0 0-.182.557l1.285 5.385a.562.562 0 0 1-.84.61l-4.725-2.885a.562.562 0 0 0-.586 0L6.982 20.54a.562.562 0 0 1-.84-.61l1.285-5.386a.562.562 0 0 0-.182-.557l-4.204-3.602a.562.562 0 0 1 .321-.988l5.518-.442a.563.563 0 0 0 .475-.345L11.48 3.5Z\"/>", "sun": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M12 3v2.25m6.364.386-1.591 1.591M21 12h-2.25m-.386 6.364-1.591-1.591M12 18.75V21m-4.773-4.227-1.591 1.591M5.25 12H3m4.227-4.773L5.636 5.636M15.75 12a3.75 3.75 0 1 1-7.5 0 3.75 3.75 0 0 1 7.5 0Z\"/>", "trophy": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M16.5 18.75h-9m9 0a3 3 0 0 1 3 3h-15a3 3 0 0 1 3-3m9 0v-3.375c0-.621-.503-1.125-1.125-1.125h-.871M7.5 18.75v-3.375c0-.621.504-1.125 1.125-1.125h.872m5.007 0H9.497m5.007 0a7.454 7.454 0 0 1-.982-3.172M9.497 14.25a7.454 7.454 0 0 0 .981-3.172M5.25 4.236c-.982.143-1.954.317-2.916.52A6.003 6.003 0 0 0 7.73 9.728M5.25 4.236V4.5c0 2.108.966 3.99 2.48 5.228M5.25 4.236V2.721C7.456 2.41 9.71 2.25 12 2.25c2.291 0 4.545.16 6.75.47v1.516M7.73 9.728a6.726 6.726 0 0 0 2.748 1.35m8.272-6.842V4.5c0 2.108-.966 3.99-2.48 5.228m2.48-5.492a46.32 46.32 0 0 1 2.916.52 6.003 6.003 0 0 1-5.395 4.972m0 0a6.726 6.726 0 0 1-2.749 1.35m0 0a6.772 6.772 0 0 1-3.044 0\"/>", "user-circle": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M17.982 18.725A7.488 7.488 0 0 0 12 15.75a7.488 7.488 0 0 0-5.982 2.975m11.963 0a9 9 0 1 0-11.963 0m11.963 0A8.966 8.966 0 0 1 12 21a8.966 8.966 0 0 1-5.982-2.275M15 9.75a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z\"/>", "x-mark": "<path stroke-linecap=\"round\" stroke-linejoin=\"round\" d=\"M6 18 18 6M6 6l12 12\"/>"};   // Heroicons v2 outline paths (MIT), filled in by tools/build_home.py
const ic = (n, cls) => '<svg class="' + (cls || 'ic') + '" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.35" aria-hidden="true" focusable="false">' + (ICONS[n] || ICONS.star) + '</svg>';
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
  { id: 'first_correct', icon: 'check-badge', title: 'First blood', desc: 'Answer your first question correctly', xp: 20, test: s => s.correct >= 1 },
  { id: 'correct50', icon: 'book-open', title: 'Getting serious', desc: 'Answer 50 questions correctly', xp: 50, test: s => s.correct >= 50 },
  { id: 'correct250', icon: 'chart-bar', title: 'Question crusher', desc: 'Answer 250 questions correctly', xp: 150, test: s => s.correct >= 250 },
  { id: 'correct1000', icon: 'light-bulb', title: 'Big brain', desc: 'Answer 1,000 questions correctly', xp: 400, test: s => s.correct >= 1000 },
  { id: 'combo5', icon: 'bolt', title: 'On a roll', desc: 'Reach a 5× combo', xp: 30, test: s => s.bestCombo >= 5 },
  { id: 'combo10', icon: 'sparkles', title: 'Unstoppable', desc: 'Reach a 10× combo', xp: 75, test: s => s.bestCombo >= 10 },
  { id: 'streak3', icon: 'fire', title: 'Warming up', desc: 'Learn 3 days in a row', xp: 40, test: s => s.streak >= 3 },
  { id: 'streak7', icon: 'calendar-days', title: 'A week of math', desc: 'Learn 7 days in a row', xp: 100, test: s => s.streak >= 7 },
  { id: 'streak30', icon: 'arrow-trending-up', title: 'Habit formed', desc: 'Learn 30 days in a row', xp: 400, test: s => s.streak >= 30 },
  { id: 'chapter1', icon: 'bookmark-square', title: 'Chapter one', desc: 'Finish your first chapter', xp: 25, test: s => s.chapters >= 1 },
  { id: 'chapter10', icon: 'square-3-stack-3d', title: 'Ten down', desc: 'Finish 10 chapters', xp: 100, test: s => s.chapters >= 10 },
  { id: 'chapter40', icon: 'building-library', title: 'Half the library', desc: 'Finish 40 chapters', xp: 300, test: s => s.chapters >= 40 },
  { id: 'polymath', icon: 'globe-alt', title: 'Polymath', desc: 'Finish a chapter in every module', xp: 150, test: s => MODULES.every(m => (s.byModule[m.slug] || 0) >= 1) },
  { id: 'code1', icon: 'code-bracket', title: 'Hello, Python', desc: 'Solve your first coding problem', xp: 25, test: s => s.code >= 1 },
  { id: 'code10', icon: 'command-line', title: 'Code machine', desc: 'Solve 10 coding problems', xp: 100, test: s => s.code >= 10 },
  { id: 'code50', icon: 'cpu-chip', title: 'Autodidact', desc: 'Solve 50 coding problems', xp: 300, test: s => s.code >= 50 },
  { id: 'test1', icon: 'pencil-square', title: 'Test taker', desc: 'Submit a final test', xp: 25, test: s => s.tests >= 1 },
  { id: 'perfect', icon: 'document-check', title: 'Flawless', desc: 'Score 100% on a final test', xp: 150, test: s => s.perfect >= 1 },
  { id: 'xp1000', icon: 'star', title: 'Thousand club', desc: 'Earn 1,000 XP', xp: 50, test: s => s.xp >= 1000 },
  { id: 'xp10000', icon: 'rocket-launch', title: 'Ten thousand', desc: 'Earn 10,000 XP', xp: 250, test: s => s.xp >= 10000 },
  { id: 'night_owl', icon: 'moon', title: 'Night owl', desc: 'Get a question right between midnight and 4 am', xp: 20, test: s => s.nightOwl },
].concat(MODULES.map(m => ({ id: 'master_' + m.slug, icon: 'trophy', title: m.title + ' master', desc: 'Finish all ' + m.chapters + ' chapters of ' + m.title, xp: 250,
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
  toast('fire', 'Day ' + n + ' streak.', '+' + xp + ' XP for coming back');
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
      bonus += def.xp; toast('map', 'Quest complete', def.text + ' · +' + def.xp + ' XP');
      if (S.quests.every(x => x.done)) { stmts.push(event('quests_all', null, today, 50, null, 'all daily quests')); bonus += 50; toast('sparkles', 'All daily quests done.', '+50 bonus XP'); }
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
  } else if (correct) { note = 'again'; } else { note = 'wrong'; if (S.combo >= 3) toast('bolt', 'Combo broken at ×' + S.combo, 'Read the worked solution, then keep going'); S.combo = 0; }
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
  if (n) toast('inbox-arrow-down', 'Welcome to the game!', 'Imported your progress: ' + num(xp + got.reduce((a, x) => a + x.xp, 0)) + ' XP' + (got.length ? ', ' + got.length + ' achievement' + (got.length > 1 ? 's' : '') : ''));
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
    '<span class="gm-streak' + (S.days.has(dayOf()) ? ' on' : '') + '" title="' + st + '-day streak">' + ic('fire') + st + '</span>';
}
let toasts = null;
function toast(icon, title, sub, cls) {
  if (!toasts) { toasts = document.createElement('div'); toasts.className = 'gm-toasts'; toasts.setAttribute('aria-live', 'polite'); document.body.appendChild(toasts); }
  const t = document.createElement('div'); t.className = 'gm-toast' + (cls ? ' ' + cls : '');
  t.innerHTML = '<span class="gm-ti">' + ic(icon) + '</span><span><b>' + esc(title) + '</b>' + (sub ? '<small>' + esc(sub) + '</small>' : '') + '</span>';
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
  o.innerHTML = '<div class="gm-card"><div class="gm-kicker">Level up</div><div class="gm-big">' + L + '</div><div class="gm-title">' + esc(titleOf(L)) + '</div>' +
    '<p>You reached level ' + L + '. Next level at ' + num(levelStart(L + 1)) + ' XP.</p><button type="button" class="btn primary">Keep going</button></div>';
  document.body.appendChild(o); const close = () => o.remove();
  $('button', o).addEventListener('click', close); o.addEventListener('click', e => { if (e.target === o) close(); });
  $('button', o).focus();
}

/* ============================== home player card ============================== */
function questRows() {
  return S.quests.map(q => { const d = QUEST_POOL.find(x => x.id === q.id);
    return '<div class="gm-quest' + (q.done ? ' done' : '') + '"><span class="gm-qcheck">' + (q.done ? ic('check') : '') + '</span><span class="gm-qtext">' + esc(d.text) +
      '<span class="gm-qbar"><i style="width:' + Math.round(100 * q.progress / q.target) + '%"></i></span></span><span class="gm-qxp">' + (q.done ? 'done' : q.progress + ' / ' + q.target) + ' · +' + d.xp + '</span></div>'; }).join('');
}
function renderPlayerCard() {
  const box = $('#gmPlayer'); if (!box) return;
  const L = levelOf(S.xp), a = levelStart(L), b = levelStart(L + 1), pct = Math.round(100 * (S.xp - a) / (b - a)), st = streak();
  box.hidden = false;
  box.innerHTML = '<div class="gm-player">' + ring(L, pct) +
    '<div class="gm-pinfo"><div class="gm-kicker">Your level</div><div class="gm-pname">Level ' + L + ' · ' + esc(titleOf(L)) + '</div>' +
    '<div class="gm-pmeta">' + num(S.xp) + ' XP · ' + num(b - S.xp) + ' to level ' + (L + 1) + ' · ' + st + '-day streak · ' + S.ach.size + ' / ' + ACH.length + ' achievements</div>' +
    '<a class="btn" href="' + new URL('profile/', ROOT).href + '">Open your profile</a></div>' +
    '<div class="gm-quests"><div class="gm-kicker">Today\'s quests</div>' + questRows() + '</div></div>';
}
function ring(L, pct) {
  const r = 34, c = 2 * Math.PI * r;
  return '<svg class="gm-ring" viewBox="0 0 84 84" aria-hidden="true"><circle cx="42" cy="42" r="' + r + '" class="gm-ring-bg"/><circle cx="42" cy="42" r="' + r + '" class="gm-ring-fg"' + (pct > 0 ? '' : ' stroke-opacity="0"') + ' stroke-dasharray="' +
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
    '<div class="gm-stats">' + [['fire', st.streak, 'day streak'], ['check-badge', num(st.correct), 'questions right'], ['book-open', st.chapters, 'chapters done'], ['code-bracket', st.code, 'problems solved'], ['pencil-square', st.tests, 'tests taken'], ['trophy', S.ach.size + ' / ' + ACH.length, 'achievements']]
      .map(x => '<div class="gm-stat">' + ic(x[0]) + '<b>' + x[1] + '</b><span>' + x[2] + '</span></div>').join('') + '</div></div></section>';
  html += '<section class="gm-sec"><h2>Today\'s quests</h2><p class="gm-muted">New quests every day. Finish all three for a +50 XP bonus.</p>' + questRows() + '</section>';
  html += '<section class="gm-sec"><h2>Activity</h2><p class="gm-muted">XP earned per day over the last 20 weeks.</p>' + heatmap(heat) + '</section>';
  html += '<section class="gm-sec"><h2>Modules</h2><div class="gm-mods">' + MODULES.map(m => {
    const done = st.byModule[m.slug] || 0, r = pm[m.slug] || {}, acc = r.attempts ? Math.round(100 * r.right / r.attempts) : null;
    return '<a class="gm-mod" href="' + new URL(m.path, ROOT).href + '"><b>' + esc(m.title) + '</b><span class="gm-qbar"><i style="width:' + Math.round(100 * done / m.chapters) + '%"></i></span>' +
      '<span class="gm-muted">' + done + ' / ' + m.chapters + ' chapters · ' + (r.correct || 0) + ' questions right' + (acc != null ? ' · ' + acc + '% accuracy' : '') +
      (best[m.slug] != null ? ' · best test ' + Math.round(100 * best[m.slug]) + '%' : '') + '</span></a>'; }).join('') + '</div></section>';
  html += '<section class="gm-sec"><h2>Achievements</h2><div class="gm-achs">' + ACH.map(x => '<div class="gm-ach' + (S.ach.has(x.id) ? ' got' : '') + '" title="' + esc(x.desc) + '"><span class="gm-ai">' + ic(x.icon) +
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
