# CLAUDE.md: Python for Kids (tutor's standing requirements)

Read this FIRST before creating or changing any lesson in this folder. These are the tutor's own requirements, so follow them every time without being asked again.

## 1. Who and what
- Tutor builds course content for **one student: Esse**, age **6**, from the **USA**. Esse finished **Scratch** and is learning **Python**. Esse is quick, so a lesson (about 1 hour) must be rich, but **never over-tricky**.
- Covered so far: variables, legal variable names, data types (int/float/str), `type()`, case-sensitivity, changing values (`a = 30` then `a = 40`), `b = a` copy, comments (`#`, docstring).
- Persona: act as an **expert kids' content creator + Python programmer**. Make everything as **simple / layman-style** as possible, with Scratch comparisons.
- Course content language: **English**. The tutor chats in Roman Urdu/Hinglish, so reply in the same casual style.

## 2. Hosting and delivery
- Hosted on **GitHub Pages**, all lessons in ONE repo. Base URL: `https://techserviceshub.github.io/python-for-kids/`
- **Local files only.** Never publish to artifacts or the cloud, and never upload anywhere. The tutor uploads the repo themselves.
- Every lesson = one **single HTML file** (HTML + CSS + JS, no libraries, no build step, works offline). Shared files: `nav.js` (lesson navigation, see below) and the `assets/` folder (fonts, logo, `theme.css`). Keep them in the repo.
- Do not leave temp files in this folder. Use the scratchpad outside the project for scratch work.

## 3. File naming
- `<module>.<lesson>[.<extra>]-<short-name>.html`, **lowercase, hyphens, no spaces or symbols**. Numbers are the tutor's numbering (1.1, 1.2, 1.2.1, 1.2.2, 1.3, 1.3.1, 1.4 ...). A third digit = extra practice for the lesson before.
- Current files: see the table in `README.md`.

## 4. Look and feel (cosmetics, always apply)
- **Fonts are BUNDLED (not system, not Google CDN):** `Inter` for text and `JetBrains Mono` for code, loaded from `assets/theme.css` (`assets/inter.woff2`, `assets/jetbrains-mono.woff2`). Every lesson has `<link rel="stylesheet" href="assets/theme.css">` in `<head>`. Sans stack: `Inter,-apple-system,BlinkMacSystemFont,system-ui,Roboto,Helvetica,Arial,sans-serif`. Reason: the tutor is on Linux, where `-apple-system` does not exist, so a system-only stack looked wrong. No Fredoka/Nunito, ever.
- **Logo:** use the real Python logo (`assets/python-logo.svg`) in sidebars, heroes and as the favicon. **Never use the 🐍 emoji as a logo** (tutor dislikes it). Helper classes `.logo`, `.logo.big`, `.pyl` are in `assets/theme.css`.
- **Premium, never cheap/"lafanga":** clean, consistent, polished. No goofy decoration, no mismatched styles between pages.
- **Layout = "premium shell"**: a **LEFT vertical sticky sidebar with tabs** (glass/gradient, icon + title + subtitle + badge, active tab glows and slides right) and a main area. Under 900px the sidebar becomes a horizontal tab bar. Copy the pattern from `1.4-type-case-and-comments.html` (`.shell .side .brand .tabs .nv .sidenote .main` + `go()`).
- Premium, kid-friendly, colourful but tidy: rounded cards, gradients, soft shadows, emoji, smooth animations, light + dark mode, mobile friendly, big tap targets.
- Do **not** change existing content when only restyling. Keep ids/selectors working.

## 5. Lesson structure (every lesson)
Tabs in this order: 📘 **Learn/Revision** → 📝 **Practice/Questions** → 🎮 **Game (always LAST tab)**.
- **Revision tab:** first revise everything covered before, then the new topic with tiny step-by-step demos (a "Run next line" stepper with variable boxes and output works great).
- **Questions tab:** about **30 questions in 3 levels** (Warm-up / Thinker / Brain Boss), **mixed types** (pick one, true/false, type the answer), small multi-line code snippets (not only one-liners), hints on a wrong answer, a short explanation, stars for first-try-correct. Not too tricky.
- Test the new topic's logic in questions, e.g. `a = 30; a = 40`, "what is in `a` after line 1?", trace-the-code, swap, case-sensitivity, copy vs. link.

## 6. Game rules (every lesson ends with a GUI game, NOT a plain quiz)
- Game must be fun and make Esse **think about logic**. Premium graphics (CSS/emoji/gradients/animations, confetti, shake, glow).
- **At least 15 stages/levels.** Rising difficulty. Worlds + bosses work well.
- **Mix of pick-the-answer AND typing code**. Sometimes only a function name (`print`, `type`), a symbol (`#`), a value, an output, or a whole line. Typing is **case-sensitive** (hint "check big and small letters" when only the case is wrong).
- **Timer per stage.** **Time out = GAME OVER** with text + sound; hearts running out = Game Over too (3 hearts).
- Game over shows a **"Start again"** button that restarts **from the very beginning** (stage 1, score reset).
- Score, combo, speed bonus, WebAudio sounds **with a mute toggle**, best score in `localStorage` (inside try/catch).
- Short kid-friendly text and a one-line reason after each mistake.
- Every lesson's game should fit that lesson's content (sort data types, fix names, fix syntax, etc.).

## 6b. Lesson navigation (W3Schools-style)
- Every lesson has `<script src="nav.js"></script>` just before `</body>`. It adds, in the left sidebar: a ◀ 🏠 ▶ mini row, an **All lessons** list (current one highlighted), and **Previous / Next lesson** buttons at the bottom of the page.
- A lesson page needs a `.side` (sidebar) and a `.main` (content) element for it to work.

## 7. Whenever you add, rename or change a lesson, ALSO update
0. `nav.js`: add/edit one line in the `LESSONS` array (in course order) and make sure the new page includes `<script src="nav.js"></script>`.
1. `README.md`: the **curriculum table** (number, lesson, what is learned, game, live link) and the "Coming next" list.
2. `index.html`: the course home page (timeline card with number, title, one-line description, game name, relative link).
3. Keep README links = `https://techserviceshub.github.io/python-for-kids/<file>.html`.

## 8. Verify before saying "done"
- Extract every `<script>` and run `node --check`. Check div/section tags balance.
- **Open it in headless Chrome and look** (`google-chrome --headless=new --no-sandbox --screenshot=... file://...`). Lesson learned: in 1.1 the game's **▶ Start button was clipped** by a too-short overlay, so always confirm the Start button is visible and clickable on desktop AND a ~420px-wide phone view, and that a click really starts the game.
- Be honest in reports: say what was tested and what was not.

## 9. Backups
- `_backup_before_redesign/` holds the original pre-redesign files. Do not upload it to GitHub.

## 10. Quiz Prep page and the question bank
- `quiz-prep.html` is a dedicated quiz-preparation screen: Esse **selects the topics** to prepare, picks **30 / 40 / 50 / 75 / 100 questions** (never fewer than 30), a difficulty (mix/easy/medium/hard) and a mode (Practice = feedback after each question, Exam = answers at the end). At the end it shows **marks (score / total)**, %, stars, marks per topic and a full review of right/wrong answers, plus "practise my mistakes". It remembers settings, recent scores and which questions were already seen.
- The page reads its topics **automatically** from `assets/question-bank.js`; a new topic shows up on the topic screen with no HTML change.
- **Source of truth = `quiz-bank/<topic-id>.json`** (one file per topic, **at least 100 questions each**: mixed levels 1-3, mixed multiple-choice and true/false, many small multi-line code snippets). Format is documented at the top of `tools/build_bank.py`.
- Every "what does Python print?" question carries `"v":"out"` (or `"v":"err"`), so the build tool **really runs the code with python3 and checks the answer**. Do not skip this.
- **Build:** `python3 tools/build_bank.py` validates everything and regenerates `assets/question-bank.js`. GitHub Pages cannot run Python, so run the tool on the tutor's computer and **commit the regenerated `assets/question-bank.js`**. Never edit that generated file by hand.
- **Whenever a new lesson/topic is added:** write its `quiz-bank/<id>.json` (>=100 questions, aligned with what the lesson actually teaches, nothing untaught), run the build, then update `README.md`, `index.html` (Quiz Prep counts) and `nav.js` if needed.
- Question ids are a hash of the question text, so avoid rewording existing questions unless needed (it resets that question's "seen" history).
- Quiz Prep is an extra page: it is in `nav.js` with `x:true`, so it is listed in the sidebar but is not part of Previous/Next.

