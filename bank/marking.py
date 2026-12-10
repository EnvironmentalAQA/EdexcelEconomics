"""Helpers that write 9EC0 questions with Pearson-style mark schemes.

Pearson marks every extended answer on two grids that are added: knowledge, application and analysis (KAA) by levels, then
evaluation by levels.  8 marks = KAA 6 + E 2; 10 = 6 + 4; 12 = 8 + 4; 15 = 9 + 6; 25 = 16 + 9.  Short answers (4 and 5 marks)
are point-marked: Knowledge, Application, Analysis.  Indicative content lines: AO1 knowledge, AO2 application, AO3 analysis,
AO4 evaluation."""
from gen.model import Q, P

KAA = {
    8: [(1, 2), (3, 4), (5, 6)], 10: [(1, 2), (3, 4), (5, 6)], 12: [(1, 2), (3, 5), (6, 8)], 15: [(1, 3), (4, 6), (7, 9)],
    25: [(1, 4), (5, 8), (9, 12), (13, 16)], 20: [(1, 3), (4, 6), (7, 9), (10, 12)],
}
EV = {8: [(1, 2)], 10: [(1, 2), (3, 4)], 12: [(1, 2), (3, 4)], 15: [(1, 2), (3, 4), (5, 6)], 25: [(1, 3), (4, 6), (7, 9)], 20: [(1, 2), (3, 5), (6, 8)]}
KD = ["Displays isolated or imprecise knowledge and understanding of terms, concepts, theories and models; descriptive approach with no chains of reasoning; "
      "little or no relevant application to the context.",
      "Displays elements of knowledge and understanding of economic principles; some relevant application to the context, but chains of reasoning are "
      "incomplete or not developed (a narrow range of analysis).",
      "Displays relevant and precise knowledge and understanding; economic ideas are applied effectively to the context; analysis is clear and coherent, "
      "with developed chains of reasoning.",
      "Demonstrates accurate and precise knowledge, fully integrated with the context; analysis is perceptive, balanced and relevant, with fully "
      "developed chains of reasoning throughout."]
ED = ["Identification of generic evaluative comments, with no supporting evidence or reference to context.",
      "Evaluative comments supported by appropriate reference to evidence and the context; some appraisal of competing arguments.",
      "Evaluation is supported by relevant reasoning, recognising different viewpoints and critically appraising the evidence to reach a reasoned judgement."]


def grid(marks):
    k = KAA[marks]
    out = []
    for i in range(len(k) - 1, -1, -1):
        lo, hi = k[i]
        txt = KD[i if len(k) == 4 else [0, 1, 2][i]] if len(k) == 4 else KD[i]
        out.append(f"Level {i + 1} ({lo}–{hi}): {txt}")
    e = EV[marks]
    for i in range(len(e) - 1, -1, -1):
        lo, hi = e[i]
        txt = ED[i] if len(e) == 3 else ([ED[0], ED[2]][i] if len(e) == 2 else "Up to two evaluative comments, each developed with reference to the context (1 mark each, or 2 for one well-developed point).")
        out.append(f"Evaluation {i + 1} ({lo}–{hi}): {txt}")
    out.append("Note: 0 marks – no rewardable material.")
    return out


def ext(marks, content, text, d=3, figs=None, lines=None, msfigs=None, after=""):
    """An extended part (8, 10, 12, 15, 25 marks) marked on the two Pearson grids."""
    return P(text, marks, grid(marks) + list(content), d=d, figs=figs or [], lines=lines or min(22, marks + 6), msfigs=msfigs or [], after=after)


def SA(id, topic, intro, a_text, a_ms, stem, options, ans, why, d=2, figs=None, msfigs=None, title="", also=None, a_unit=None, a_answer=""):
    """Section A question: (a) 4-mark explain / calculate / draw, point-marked; (b) a 1-mark multiple choice ('The only correct answer is X')."""
    opts = "<br>".join(f"<b>{L}</b>&nbsp; {o}" for L, o in zip("ABCD", options))
    pa = P(a_text, 4, list(a_ms), d=d, msfigs=msfigs or [], unit=a_unit, answer=a_answer, lines=6)
    pb = P(f"{stem}<br>{opts}", 1, [f"The only correct answer is <b>{ans}</b>", f"Note: {why}"], d=max(1, d - 1), lines=0)
    return Q(id, topic, [pa, pb], intro=intro, figs=figs or [], title=title, kind="sa", also=also or [])


def DR(id, topic, case, text, marks, content, d=3, figs=None, msfigs=None, also=None):
    """One part of a data-response case.  5 marks: point-marked lines; otherwise a two-grid extended part."""
    if marks in (4, 5):
        p = P(text, marks, list(content), d=d, figs=figs or [], msfigs=msfigs or [], lines=8)
    else:
        p = ext(marks, content, text, d=d, figs=figs, msfigs=msfigs)
    return Q(id, topic, [p], case=case, kind="dr", also=also or [])


def ESS(id, topic, paper, text, content, d=4, title="", intro="", also=None):
    """A 25-mark essay (Section C of Papers 1 and 2, or a Paper 3 synoptic essay)."""
    return Q(id, topic, [ext(25, content, text, d=d)], intro=intro, kind="essay", paper=paper, title=title, also=also or [])


def X(id, topic, marks, text, content, d=3, intro="", figs=None, msfigs=None, title="", also=None):
    """A stand-alone extended question (8, 10, 12 or 15 marks) with a short context of its own."""
    p = ext(marks, content, text, d=d, msfigs=msfigs) if marks >= 8 else P(text, marks, list(content), d=d, msfigs=msfigs or [], lines=8)
    return Q(id, topic, [p], intro=intro, figs=figs or [], kind="ext", title=title, also=also or [])
