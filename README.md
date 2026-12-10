# 🐍 Python for Kids: Curriculum

A hands-on, game-based Python course for young learners who have finished **Scratch**.
Every lesson is a single offline-friendly HTML page: **Learn → Practice → Game**.

🌐 **Live course:** https://techserviceshub.github.io/python-for-kids/index.html

---

## 🎯 Who is this for?

- Age **6–10**, first text-based language after Scratch
- Taught 1-to-1 or in small groups (about 1 hour per lesson)
- No installation. Open the link and play.

## 🗺️ Course Map

### Module 1: Python Basics

| # | Lesson | What the kid learns | Final game | Open |
|---|--------|--------------------|-----------|------|
| **1.1** | Intro to Python and Syntax | What Python is, `print()`, quotes, brackets, spelling and case, comments, reading error messages | 🐛 Bug Squash | [Play](https://techserviceshub.github.io/python-for-kids/1.1-intro-to-python-and-syntax.html) |
| **1.2** | Legal or Illegal? Variable Names | The 5 rules for variable names | 🚪 Name Gate Runner | [Play](https://techserviceshub.github.io/python-for-kids/1.2-legal-or-illegal-variable-names.html) |
| **1.2.1** | Variables Quiz | Variables, names, data types, syntax, written and coding questions (35) | 📦 Variable Box Builder | [Play](https://techserviceshub.github.io/python-for-kids/1.2.1-variables-quiz.html) |
| **1.2.2** | Variable Names: Practice Time | Leveled practice on legal names | 🔧 Name Repair Shop | [Play](https://techserviceshub.github.io/python-for-kids/1.2.2-variable-names-practice-time.html) |
| **1.3** | Python Data Types for Kids | int, float, str, bool, list, tuple, dict, set, None (animated explainers) | 🌠 Catch & Sort | [Play](https://techserviceshub.github.io/python-for-kids/1.3-python-data-types-for-kids.html) |
| **1.3.1** | Data Types: Lesson 2 | Revision, int / float / string with a live mini-Python, 31 coding challenges | 🕵️ Type Detective Match | [Play](https://techserviceshub.github.io/python-for-kids/1.3.1-data-types-lesson-2.html) |
| **1.4** | `type()`, Case-Sensitive and Comments | `type()`, upper vs lower case, changing values, `b = a` copy, `#` comments, docstrings (30 questions) | 🦸 Hero Quest (15 stages, typing code) | [Play](https://techserviceshub.github.io/python-for-kids/1.4-type-case-and-comments.html) |
| **1.4.1** | Reserved Words and Code Writing | Reserved words (why `for`, `class`, `if`... cannot be names), True vs true, writing correct lines, fixing broken lines, a real code lab with 10 missions (30 questions) | ⚔️ Keyword Quest (15 stages, typing code) | [Play](https://techserviceshub.github.io/python-for-kids/1.4.1-reserved-words-and-writing-code.html) |

> Suggested order = the numbers. Lessons with a third digit (1.2.1, 1.2.2, 1.3.1, 1.4.1) are **extra practice** for the lesson before them.

### 🎯 Quiz Prep

A dedicated exam-preparation screen: **https://techserviceshub.github.io/python-for-kids/quiz-prep.html**

- Pick **which topics** to prepare, then **30 / 40 / 50 / 75 / 100 questions**, a difficulty and a mode (**Practice** = feedback after each question, **Exam** = answers at the end).
- At the end: **marks (score / total)**, percentage, stars, marks per topic and a full review of right and wrong answers. A "Practise my mistakes" button re-asks the ones that were wrong.
- It remembers recent scores and shows questions you have not seen yet first.

| Topic | Lesson | Questions |
|-------|--------|-----------|
| 📏 Python Syntax Basics | 1.1 | 131 |
| 📝 Comments & Docstrings | 1.4 | 121 |
| 📦 Variables & Changing Values | 1.2 | 147 |
| 🏷️ Variable Names & Case | 1.2 | 159 |
| 🔢 int, float & str | 1.3 | 193 |
| 🕵️ The type() Function | 1.4 | 134 |
| 🧺 bool, list, tuple, dict, set & None | 1.3 | 163 |
| 🚫 Reserved Words & Writing Code | 1.4.1 | 152 |
| **Total** | | **1200** |

### 🔜 Coming next

- 1.5 Numbers and operators (`+ - * /`)
- 1.6 Getting input from the user (`input()`)
- 1.7 Making decisions (`if` / `else`)
- 1.8 Repeating things (loops)

## 🧩 Lesson format

Each page uses the same layout: a **left sidebar** with tabs.

1. 📘 **Learn**: short, visual explanation with Scratch comparisons
2. 📝 **Practice**: questions of mixed difficulty with hints
3. 🎮 **Game**: timed game, 3 hearts. Time out = Game Over, then *Start again*

## 📁 File naming

`<module>.<lesson>[.<extra>]-<short-name>.html`: lowercase, hyphens, no spaces, so URLs stay clean.

## 🛠️ Notes for the tutor

- All pages are plain HTML + CSS + JS (no build step, no libraries). Fonts (Inter + JetBrains Mono) and the Python logo are bundled in `assets/`, so it looks the same on every device and works offline. Keep `assets/` and `nav.js` in the repo.
- Progress and best scores are saved in the browser (`localStorage`).
- `CLAUDE.md` holds the standing requirements (design, game rules, naming, checklist). Claude Code reads it automatically.
- **Question bank:** one JSON file per topic in `quiz-bank/` (100+ questions each). After adding or editing questions run `python3 tools/build_bank.py`. It checks every answer by really running the code, then rebuilds `assets/question-bank.js`, which you must commit and push. GitHub Pages cannot run Python, so the tool runs on your computer. A new topic appears on the Quiz Prep screen automatically.
- `index.html` is the course home page. Add a card there when you add a lesson, and a row in the table above.
- `_backup_before_redesign/` holds the original pre-redesign files. It is safe to delete (or do not upload it).
