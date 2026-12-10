"""Assemble mock papers to the 9EC0 structure (100 marks, 2 hours), the way Pearson prints them:
  Papers 1 and 2: SECTION A Questions 1-5, each an explain/diagram part (4) and a multiple-choice part (1) ("sa" questions);
                  SECTION B Question 6, one data-response case (parts 5, 8, 10, 12, 15 = 50);
                  SECTION C Question 7 OR Question 8, two 25-mark essays ("essay", written for that paper).
  Paper 3:        Questions 1 and 2, each a data-response case for Paper 3: (a) 5, (b) 8, (c) 12 and EITHER (d) OR (e) 25.
Least-used first; reproducible (seeded)."""
import random
from collections import Counter, defaultdict
from dataclasses import replace
from bank.topics import BY_SLUG, PAPERS
from gen.model import Q


def sec(q):
    return BY_SLUG[q.topic]["module"]


def eligible(q, paper):
    if q.kind in ("dr", "essay") and q.paper:
        return q.paper == paper or (paper == 3 and q.kind == "essay")
    return sec(q) in PAPERS[paper]["sections"]


def take(pool, k, rng, used, distinct=True):
    cands = pool[:]
    rng.shuffle(cands)
    cands.sort(key=lambda q: used[q.id] + rng.random() * 0.6)
    out, seen = [], set()
    for q in cands:
        if distinct and q.topic in seen and len({c.topic for c in cands}) >= k:
            continue
        out.append(q)
        seen.add(q.topic)
        if len(out) == k:
            break
    return out if len(out) == k else None


def cases_of(questions, paper, cases):
    by = defaultdict(list)
    for q in questions:
        if q.kind == "dr" and q.case and cases[q.case].paper == paper:
            by[q.case].append(q)
    want = 50 if paper in (1, 2) else 75
    return {c: sorted(qs, key=lambda q: q.id) for c, qs in by.items() if sum(q.marks for q in qs) == want}


def combine(qid, parts, title, case=None):
    main = Counter(q.topic for q in parts).most_common(1)[0][0]
    out = Q(qid, main, [replace(p) for q in parts for p in q.parts], also=sorted({q.topic for q in parts} - {main}), title=title, kind="dr" if case else parts[0].kind)
    if case:
        out.case_obj = case
    return out


def assemble(paper, n, questions, used, cases, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    qs, sections, ok = [], [], True
    if paper in (1, 2):
        s1, s2 = PAPERS[paper]["sections"]
        sa = [q for q in questions if q.kind == "sa" and sec(q) in (s1, s2)]
        pick = take(sa, 5, rng, used)
        sections.append(("SECTION A – answer ALL questions", 0))
        if pick:
            for i, q in enumerate(pick, 1):
                used[q.id] += 1
                qs.append(combine(f"P{paper}-{n:02d}-Q{i}", [q], q.title or BY_SLUG[q.topic]["name"]))
        else:
            ok = False
        cs = cases_of(questions, paper, cases)
        order = sorted(cs, key=lambda c: (used["case:" + c], rng.random()))
        sections.append(("SECTION B – read the extracts, then answer ALL parts of Question 6", len(qs)))
        if order:
            c = order[0]
            used["case:" + c] += 1
            qs.append(combine(f"P{paper}-{n:02d}-Q6", cs[c], cases[c].title, cases[c]))
        else:
            ok = False
        ess = [q for q in questions if q.kind == "essay" and q.paper == paper]
        pick = take(ess, 2, rng, used)
        sections.append(("SECTION C – answer EITHER Question 7 OR Question 8", len(qs)))
        if pick:
            for i, q in enumerate(pick, 7):
                used[q.id] += 1
                qs.append(combine(f"P{paper}-{n:02d}-Q{i}", [q], ("EITHER – " if i == 7 else "OR – ") + (q.title or "Essay")))
        else:
            ok = False
    else:
        cs = cases_of(questions, 3, cases)
        order = sorted(cs, key=lambda c: (used["case:" + c], rng.random()))
        if len(order) < 2:
            ok = False
        for i, c in enumerate(order[:2], 1):
            used["case:" + c] += 1
            sections.append((f"SECTION {'AB'[i - 1]} – answer Questions {i}(a) to {i}(c), and EITHER {i}(d) OR {i}(e)", len(qs)))
            qs.append(combine(f"P3-{n:02d}-Q{i}", cs[c], cases[c].title, cases[c]))
    printed = sum(q.marks for q in qs)
    d = round(sum(q.d * q.marks for q in qs) / (printed or 1))
    topics = sorted({t for q in qs for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": qs, "mcqs": [], "essays": [], "marks": 100 if ok else 0, "printed": printed,
            "sections": sections, "option": None, "d": max(1, min(5, d)), "topics": topics, "ok": ok}
