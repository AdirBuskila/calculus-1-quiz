# -*- coding: utf-8 -*-
"""Shared source + machine-check helpers for the guided courses written as spec.py (the Intro to Analysis
courses ana_seq / ana_flim / ana_cont; same format as integration/spec.py + check.py).

A spec builds a Course: every mcq option carries a truth value computed by sympy/python (or, for definition
questions, a hand-set truth that the blind refuter re-derives), and exactly one must be true; numeric answers
are compared with a computed truth. run(course) emits courses/<id>/C0N.js (--write) and re-checks the files.
ASCII output only.
"""
import json, pathlib, subprocess, sys

APP = pathlib.Path(__file__).resolve().parents[3]


class Course:
    def __init__(self, cid):
        self.cid = cid
        self.LEVELS, self.FACTS = [], []
        self._pos = 0
        self._ids = set()

    def fact(self, desc, cond):
        assert bool(cond), "FACT FAILED: " + desc
        self.FACTS.append(desc)

    def _id(self, qid):
        assert qid not in self._ids, qid
        self._ids.add(qid)

    def mcq(self, qid, question, opts, explanation, recap):
        self._id(qid)
        truths = [bool(tv) for _, tv in opts]
        assert sum(truths) == 1, (qid, truths)
        assert len({o for o, _ in opts}) == len(opts), qid
        k = self._pos
        self._pos += 1
        items = list(opts)
        correct = items.pop(truths.index(True))
        at = [2, 0, 3, 1][k % 4] % len(opts)
        items.insert(at, correct)
        return {"id": qid, "question": question,
                "options": [{"id": "abcdefgh"[i], "value": tx} for i, (tx, _) in enumerate(items)],
                "correctId": "abcdefgh"[at], "explanation": explanation, "recap": recap}

    def numeric(self, qid, prompt, answer, truth, explain, recap, tol=0):
        self._id(qid)
        assert abs(float(truth) - float(answer)) <= max(tol, 1e-9), (qid, answer, float(truth))
        return {"id": qid, "step": {"type": "numeric", "prompt": prompt, "answer": answer, "tol": tol,
                                    "explain": explain}, "recap": recap}

    def level(self, lid, order, icon, title, goal, lesson, questions, boss=False):
        assert 4 <= len(questions) <= 6, (lid, len(questions))
        self.LEVELS.append({"id": lid, "order": order, "icon": icon, "title": title, "goal": goal, "boss": boss,
                            "lesson": lesson, "questions": questions})


def emit(cid, lv):
    les = lv["lesson"]
    assert "`" not in les and "${" not in les, lv["id"]
    qs = json.dumps(lv["questions"], ensure_ascii=False, indent=2)
    boss = "  boss: true,\n" if lv["boss"] else ""
    return (f"/* {cid} course, level {lv['order']}: {lv['title']} */\n"
            f"COURSE_LEVEL(\"{cid}\", {{\n"
            f"  id: {json.dumps(lv['id'])}, order: {lv['order']}, icon: {json.dumps(lv['icon'], ensure_ascii=False)}, "
            f"title: {json.dumps(lv['title'], ensure_ascii=False)},\n"
            f"  goal: {json.dumps(lv['goal'], ensure_ascii=False)},\n{boss}"
            f"  source: \"ai-verified\",\n"
            f"  lesson: {{ html: String.raw`{les}` }},\n"
            f"  questions: {qs},\n}});\n")


def run(course):
    cid = course.cid
    out = APP / "courses" / cid
    if "--write" in sys.argv:
        out.mkdir(parents=True, exist_ok=True)
        for lv in course.LEVELS:
            (out / (lv["id"] + ".js")).write_text(emit(cid, lv), encoding="utf8", newline="\n")
    res = subprocess.run(["node", str(APP / "tools" / "course_load.js")], capture_output=True, cwd=str(APP))
    data = json.loads(res.stdout.decode("utf8"))
    assert not data["errors"], data["errors"]
    mine = {d["level"]["id"]: d["level"] for d in data["levels"] if d["courseId"] == cid}
    assert set(mine) == {lv["id"] for lv in course.LEVELS}, sorted(mine)
    bank = {q["id"]: q for q in json.loads((APP / "questions.json").read_text(encoding="utf8"))["questions"]}
    # a bankId is used at most once across the whole app
    used = {}
    for d in data["levels"]:
        for q in d["level"]["questions"]:
            if "bankId" in q:
                used.setdefault(q["bankId"], []).append(d["courseId"] + "/" + d["level"]["id"])
    dup = {k: v for k, v in used.items() if len(v) > 1}
    assert not dup, dup
    nq = nb = 0
    for lv in course.LEVELS:
        got = mine[lv["id"]]
        assert got["lesson"]["html"] == lv["lesson"], lv["id"] + " lesson differs"
        assert got["questions"] == lv["questions"], lv["id"] + " questions differ"
        assert got["order"] == lv["order"] and bool(got.get("boss")) == lv["boss"], lv["id"]
        assert got["source"] == "ai-verified"
        for q in lv["questions"]:
            nq += 1
            if "bankId" in q:
                nb += 1
                assert q["bankId"] in bank, q["bankId"]
    print("course=%s levels=%d questions=%d own=%d bank_pulls=%d facts=%d" % (
        cid, len(course.LEVELS), nq, nq - nb, nb, len(course.FACTS)))
    print("ALL CHECKS PASSED")
