/* nav.js: shared lesson navigation (W3Schools-style).
   Adds an "All lessons" list to the left sidebar and Previous / Next buttons at the bottom of every lesson.
   TO ADD A LESSON: add one line to LESSONS below (in course order). Nothing else needs touching in the lesson pages. */
(function () {
  var LESSONS = [
    { n: '1.1',   f: '1.1-intro-to-python-and-syntax.html',        t: 'Intro to Python & Syntax',   i: '👋' },
    { n: '1.2',   f: '1.2-legal-or-illegal-variable-names.html',   t: 'Legal or Illegal Names',     i: '🚪' },
    { n: '1.2.1', f: '1.2.1-variables-quiz.html',                  t: 'Variables Quiz',             i: '📦' },
    { n: '1.2.2', f: '1.2.2-variable-names-practice-time.html',    t: 'Names: Practice Time',       i: '🔧' },
    { n: '1.3',   f: '1.3-python-data-types-for-kids.html',        t: 'Data Types for Kids',        i: '🔢' },
    { n: '1.3.1', f: '1.3.1-data-types-lesson-2.html',             t: 'Data Types: Lesson 2',       i: '💻' },
    { n: '1.4',   f: '1.4-type-case-and-comments.html',            t: 'type(), Case & Comments',    i: '🕵️' },
    { n: '1.4.1', f: '1.4.1-reserved-words-and-writing-code.html', t: 'Reserved Words & Code',   i: '🚫' },
    /* x:true = extra page: shown in the list, but not part of the Previous/Next sequence */
    { n: '🎯',    f: 'quiz-prep.html',                             t: 'Quiz Prep',                  i: '🎯', x: true }
  ];
  var SEQ = LESSONS.filter(function (l) { return !l.x; });
  var cur = -1, file = '';
  try { file = decodeURIComponent(location.pathname.split('/').pop()); } catch (e) {}
  LESSONS.forEach(function (l, k) { if (l.f === file) cur = k; });
  var seqCur = -2;
  SEQ.forEach(function (l, k) { if (l.f === file) seqCur = k; });
  var isExtra = cur >= 0 && seqCur === -2;

  var css = document.createElement('style');
  css.textContent =
    '.side{max-height:calc(100vh - 32px);overflow-y:auto;scrollbar-width:thin;scrollbar-color:rgba(255,255,255,.3) transparent}' +
    '.mini{display:flex;gap:6px;margin:-6px 0 14px}.mini a{flex:1;text-align:center;padding:5px 4px;border-radius:12px;background:rgba(255,255,255,.12);color:#fff;text-decoration:none;font-size:13px;font-weight:700;white-space:nowrap;transition:.2s}.mini a:hover{background:rgba(255,255,255,.25)}.mini a.dis{opacity:.35;pointer-events:none}' +
    '.lessons{margin-top:16px;padding-top:14px;border-top:1px solid rgba(255,255,255,.15)}' +
    '.lessons h4{margin:0 8px 8px;font:700 13px/1 Inter,-apple-system,BlinkMacSystemFont,system-ui,Roboto,Helvetica,Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:#b9c4ff}' +
    '.lessons a{display:flex;align-items:center;gap:9px;padding:6px 8px;margin-bottom:3px;border-radius:12px;color:#e9edff;text-decoration:none;font-size:14px;line-height:1.25;transition:.2s}' +
    '.lessons a:hover{background:rgba(255,255,255,.13);transform:translateX(3px)}' +
    '.lessons a b{flex:none;min-width:40px;text-align:center;font-size:12px;border-radius:999px;padding:1px 6px;background:rgba(255,255,255,.16)}' +
    '.lessons a.cur{background:rgba(255,255,255,.2);box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.5);font-weight:700;pointer-events:none}' +
    '.lessons a.home{font-weight:700;margin-bottom:8px}' +
    '.pn{display:flex;gap:12px;flex-wrap:wrap;justify-content:space-between;align-items:stretch;margin:34px 0 10px;padding-top:18px;border-top:3px solid var(--line,#D5E3F7)}' +
    '.pn a,.pn span{flex:1 1 220px;display:flex;flex-direction:column;gap:2px;padding:12px 16px;border-radius:18px;text-decoration:none;border:3px solid var(--line,#D5E3F7);background:var(--card,#fff);color:var(--ink,#1F2A44);transition:.2s}' +
    '.pn a:hover{transform:translateY(-3px);border-color:#3D8BFD;box-shadow:0 8px 20px rgba(61,139,253,.25)}' +
    '.pn small{font-size:13px;opacity:.7}.pn b{font-size:18px}' +
    '.pn .nx{text-align:right;background:linear-gradient(135deg,#3D8BFD,#8B5CF6);color:#fff;border-color:transparent}' +
    '.pn .nx small{opacity:.85}.pn .off{opacity:.55;border-style:dashed}' +
    '@media(max-width:900px){.lessons,.mini{display:none}.side{max-height:none;overflow-y:visible}.pn .nx,.pn .off{text-align:left}}';
  document.head.appendChild(css);

  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html) e.innerHTML = html; return e; }

  /* sidebar list */
  var side = document.querySelector('.side');
  if (side) {
    var box = el('div', 'lessons');
    box.appendChild(el('h4', '', '📚 All lessons'));
    box.appendChild(el('a', 'home', '<b>🏠</b>Course home')).href = 'index.html';
    LESSONS.forEach(function (l, k) {
      var a = el('a', k === cur ? 'cur' : '', '<b>' + l.n + '</b><span>' + l.t + '</span>');
      a.href = l.f; if (k === cur) a.setAttribute('aria-current', 'page');
      box.appendChild(a);
    });
    var note = side.querySelector('.sidenote');
    note ? side.insertBefore(box, note) : side.appendChild(box);
    var brand = side.querySelector('.brand');
    var pv = isExtra ? null : SEQ[seqCur - 1], nx = isExtra ? null : SEQ[seqCur + 1], mini = el('div', 'mini');
    var a1 = el('a', pv ? '' : 'dis', '◀ ' + (pv ? pv.n : '')); a1.href = pv ? pv.f : '#'; a1.title = pv ? 'Previous: ' + pv.t : '';
    var a2 = el('a', '', '🏠 Home'); a2.href = 'index.html';
    var a3 = el('a', nx ? '' : 'dis', (nx ? nx.n : '') + ' ▶'); a3.href = nx ? nx.f : '#'; a3.title = nx ? 'Next: ' + nx.t : '';
    mini.appendChild(a1); mini.appendChild(a2); mini.appendChild(a3);
    if (brand) brand.parentNode.insertBefore(mini, brand.nextSibling);
    if (brand) { brand.style.cursor = 'pointer'; brand.title = 'Course home'; brand.onclick = function () { location.href = 'index.html'; }; }
  }

  /* previous / next */
  var main = document.querySelector('.main');
  if (main) {
    var pn = el('nav', 'pn'); pn.setAttribute('aria-label', 'Lesson navigation');
    var prev = isExtra ? null : SEQ[seqCur - 1], next = isExtra ? null : SEQ[seqCur + 1];
    if (prev) { var p = el('a', 'pv', '<small>⬅ Previous lesson</small><b>' + prev.i + ' ' + prev.n + ' ' + prev.t + '</b>'); p.href = prev.f; pn.appendChild(p); }
    else { var h = el('a', 'pv', '<small>⬅ Back</small><b>🏠 Course home</b>'); h.href = 'index.html'; pn.appendChild(h); }
    if (isExtra) { /* no next lesson on extra pages */ }
    else if (next) { var n = el('a', 'nx', '<small>Next lesson ➜</small><b>' + next.i + ' ' + next.n + ' ' + next.t + '</b>'); n.href = next.f; pn.appendChild(n); }
    else if (!isExtra) pn.appendChild(el('span', 'nx off', '<small>Next lesson</small><b>🔜 Coming soon!</b>'));
    main.appendChild(pn);
  }
})();
