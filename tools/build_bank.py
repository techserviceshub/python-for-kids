#!/usr/bin/env python3
"""Validate the quiz question bank and build assets/question-bank.js.

Source of truth: quiz-bank/<topic>.json   (one file per topic)
Output:          assets/question-bank.js   (loaded by quiz-prep.html)

Usage:
  python3 tools/build_bank.py                       # validate everything and rebuild the bank
  python3 tools/build_bank.py --check quiz-bank/x.json   # validate one file only (no output written)
  python3 tools/build_bank.py --min 100             # change the per-topic minimum (default 100)

Topic file format
-----------------
{
  "id": "syntax",                      # short slug, unique
  "title": "Python Syntax Basics",
  "icon": "📏",
  "lesson": "1.1",                     # which lesson it belongs to (text)
  "color": "#3D8BFF",
  "blurb": "print(), quotes, brackets, spelling, errors",
  "order": 1,                          # sort order on the topic screen
  "questions": [
    {"t":"mc", "l":1, "code":"x = 7\\nprint(type(x))", "q":"What does Python print?",
     "o":["<class 'int'>","<class 'float'>","<class 'str'>","7"], "a":0,
     "why":"7 is a whole number, so its type is int.", "v":"out"},
    {"t":"tf", "l":2, "q":"`Name` and `name` are the same variable.", "a":false,
     "why":"Python is case-sensitive, so they are different boxes."}
  ]
}
t = "mc" (exactly 4 options, "a" = index of the correct option) or "tf" ("a" = true/false, no options)
l = difficulty 1 easy, 2 medium, 3 hard
code = optional multi-line code shown above the question
v = optional automatic verification by really running the code with python3:
    "out" -> the correct option text must equal the real printed output (lines joined with \\n)
    "err" -> the code must really raise an error and the correct option must contain the error class name
"""
import hashlib, json, os, re, subprocess, sys, time, glob

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK_DIR = os.path.join(ROOT, "quiz-bank")
OUT = os.path.join(ROOT, "assets", "question-bank.js")


def norm(s):
    return re.sub(r"\s+", " ", s.strip().lower())


def run_code(code):
    p = subprocess.run([sys.executable, "-I", "-c", code], capture_output=True, text=True, timeout=5)
    return p.returncode, p.stdout, p.stderr


def validate_topic(path, minimum, seen_global):
    errs, warns = [], []
    with open(path, encoding="utf-8") as f:
        T = json.load(f)
    for k in ("id", "title", "icon", "lesson", "color", "blurb", "order", "questions"):
        if k not in T:
            errs.append(f"missing topic field '{k}'")
    if errs:
        return T, errs, warns
    tid = T["id"]
    qs = T["questions"]
    seen = {}
    lv = {1: 0, 2: 0, 3: 0}
    tf = 0
    for i, q in enumerate(qs):
        tag = f"{tid}[{i}]"
        t = q.get("t")
        if t not in ("mc", "tf"):
            errs.append(f"{tag}: t must be mc or tf"); continue
        if q.get("l") not in (1, 2, 3):
            errs.append(f"{tag}: l must be 1, 2 or 3"); continue
        lv[q["l"]] += 1
        if not isinstance(q.get("q"), str) or not q["q"].strip():
            errs.append(f"{tag}: empty q"); continue
        if len(q["q"]) > 230:
            warns.append(f"{tag}: question text is long ({len(q['q'])} chars)")
        if not isinstance(q.get("why"), str) or not q["why"].strip():
            errs.append(f"{tag}: missing why")
        code = q.get("code", "")
        if code and not isinstance(code, str):
            errs.append(f"{tag}: code must be a string"); continue
        if t == "mc":
            o = q.get("o")
            if not isinstance(o, list) or len(o) != 4 or not all(isinstance(x, str) and x != "" for x in o):
                errs.append(f"{tag}: mc needs exactly 4 non-empty string options"); continue
            if len({x.strip() for x in o}) != 4:
                errs.append(f"{tag}: options are not distinct: {o}")
            if not isinstance(q.get("a"), int) or isinstance(q.get("a"), bool) or not 0 <= q["a"] <= 3:
                errs.append(f"{tag}: a must be an index 0-3"); continue
        else:
            tf += 1
            if "o" in q:
                errs.append(f"{tag}: tf must not have options")
            if not isinstance(q.get("a"), bool):
                errs.append(f"{tag}: tf 'a' must be true/false"); continue
        key = norm(code) + "|" + norm(q["q"]) + ("|" + norm(" ".join(q["o"])) if t == "mc" else "")
        qkey = norm(code) + "|" + norm(q["q"])
        if qkey in seen:
            errs.append(f"{tag}: duplicate of [{seen[qkey]}]: {q['q'][:60]}")
        seen[qkey] = i
        if qkey in seen_global and seen_global[qkey] != tid:
            errs.append(f"{tag}: duplicate of a question in topic '{seen_global[qkey]}'")
        seen_global[qkey] = tid
        v = q.get("v")
        if v:
            if t != "mc" or not code:
                errs.append(f"{tag}: v needs an mc question with code")
            else:
                try:
                    rc, out, err = run_code(code)
                except subprocess.TimeoutExpired:
                    errs.append(f"{tag}: code timed out"); continue
                correct = q["o"][q["a"]]
                if v == "out":
                    if rc != 0:
                        errs.append(f"{tag}: code raised an error but v='out': {err.strip().splitlines()[-1] if err.strip() else ''}")
                    elif out.rstrip("\n") != correct:
                        errs.append(f"{tag}: real output {out.rstrip(chr(10))!r} != correct option {correct!r}")
                elif v == "err":
                    if rc == 0:
                        errs.append(f"{tag}: code ran fine but v='err' (output {out!r})")
                    else:
                        last = err.strip().splitlines()[-1] if err.strip() else ""
                        cls = last.split(":")[0].strip()
                        if cls and cls not in correct:
                            errs.append(f"{tag}: real error is {cls} but correct option is {correct!r}")
                else:
                    errs.append(f"{tag}: unknown v '{v}'")
    n = len(qs)
    if n < minimum:
        errs.append(f"topic '{tid}' has {n} questions, minimum is {minimum}")
    for l, need in ((1, 25), (2, 25), (3, 15)):
        if lv[l] < need:
            warns.append(f"topic '{tid}' has only {lv[l]} level-{l} questions (aim for {need}+)")
    if tf < n * 0.15:
        warns.append(f"topic '{tid}' has few true/false questions ({tf})")
    if tf > n * 0.5:
        warns.append(f"topic '{tid}' has too many true/false questions ({tf})")
    return T, errs, warns


def qid(tid, q):
    h = hashlib.sha1((norm(q.get("code", "")) + "|" + norm(q["q"])).encode()).hexdigest()[:6]
    return f"{tid}-{h}"


def main():
    args = sys.argv[1:]
    minimum = 100
    if "--min" in args:
        minimum = int(args[args.index("--min") + 1])
    files = sorted(glob.glob(os.path.join(BANK_DIR, "*.json")))
    check_only = None
    if "--check" in args:
        check_only = os.path.abspath(args[args.index("--check") + 1])
        files = [check_only]
    seen_global = {}
    # when checking one file, still load the others so cross-topic duplicates are caught
    if check_only:
        for other in sorted(glob.glob(os.path.join(BANK_DIR, "*.json"))):
            if os.path.abspath(other) != check_only:
                _, _, _ = validate_topic(other, 0, seen_global)
    topics, bad = [], False
    for path in files:
        T, errs, warns = validate_topic(path, minimum, seen_global)
        name = os.path.basename(path)
        n = len(T.get("questions", [])) if isinstance(T, dict) else 0
        print(f"{name}: {n} questions, {len(errs)} errors, {len(warns)} warnings")
        for w in warns:
            print("  warn:", w)
        for e in errs[:40]:
            print("  ERROR:", e)
        if len(errs) > 40:
            print(f"  ... and {len(errs) - 40} more errors")
        if errs:
            bad = True
        else:
            topics.append(T)
    if bad:
        print("FAILED: fix the errors above.")
        sys.exit(1)
    if check_only:
        print("OK (check only, nothing written)")
        return
    topics.sort(key=lambda t: (t["order"], t["id"]))
    ids = [t["id"] for t in topics]
    if len(set(ids)) != len(ids):
        print("FAILED: duplicate topic ids"); sys.exit(1)
    out = {"version": time.strftime("%Y-%m-%d"), "topics": []}
    total = 0
    for T in topics:
        qs = []
        for q in T["questions"]:
            item = {"id": qid(T["id"], q), "t": q["t"], "l": q["l"], "q": q["q"], "a": q["a"], "w": q["why"]}
            if q.get("code"):
                item["c"] = q["code"]
            if q["t"] == "mc":
                item["o"] = q["o"]
            qs.append(item)
        total += len(qs)
        out["topics"].append({"id": T["id"], "title": T["title"], "icon": T["icon"], "lesson": T["lesson"],
                              "color": T["color"], "blurb": T["blurb"], "questions": qs})
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("/* AUTO-GENERATED by tools/build_bank.py from quiz-bank/*.json. Do not edit by hand. */\n")
        f.write("window.QBANK=" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";\n")
    print(f"BUILT {OUT}: {len(topics)} topics, {total} questions")


if __name__ == "__main__":
    main()
