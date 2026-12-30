"""Split every Pearson Edexcel 9EC0 (A level Economics A) question paper and mark scheme in official-papers/ into questions.

Edexcel prints the question number in bold at the left margin ("6"), parts as "(a)" in plain text (sub-parts "(i)") and the marks
as a bold "(4)" at the right.  Data-response questions print every part twice: once on a summary page under the extracts, then
again at the top of each answer space - only the first appearance is a label; the repeats only end the part before.

Items (one per entry in data/past.json):
  * Paper 1/2 Section A: each 5-mark question whole (explain/diagram part + multiple-choice part, key read from the mark scheme);
  * data-response questions (Paper 1/2 Section B, Paper 3 Sections A and B): one item per part, with the extracts and figures
    printed before the question kept as a shared context crop (ctx_img);
  * Section C essays (7, 8) and Paper 3 (d)/(e) essays: one item each.
Printed totals (both EITHER/OR alternatives counted): Papers 1 and 2 = 125, Paper 3 = 150.

    python tools/past.py --crops --pdfdata   -> data/past.json, past/img, past/pdfdata (always pass both flags)
"""
import io, json, os, re, sys
import pymupdf
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from gen import printimg
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "official-papers")
OUT_JSON = os.path.join(ROOT, "data", "past.json")
IMG = os.path.join(ROOT, "past", "img")
PDFDATA = os.path.join(ROOT, "past", "pdfdata")
CODE = "9EC0"
TOTALS = {"01": 125, "02": 125, "03": 150}
SERIES_ORDER = ["JUN17", "JUN18", "JUN19", "OCT20", "OCT21", "JUN22", "JUN23", "JUN24", "JUN25"]
X0, X1 = 30, 566          # content column


def series_label(s):
    if s.startswith("OCT"):
        return "October 20" + s[3:]
    return {"JUN": "June", "NOV": "November"}[s[:3]] + " 20" + s[3:]


def lines_of(page):
    """Text lines (spans merged by baseline) as dicts sorted top to bottom."""
    rows = []
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                t = s["text"]
                if not t.strip():
                    continue
                x0, y0, x1, y1 = s["bbox"]
                rows.append({"t": t, "x": x0, "y": y0, "x1": x1, "y1": y1, "bold": bool(s["flags"] & 16) or "Bold" in s["font"]})
    rows.sort(key=lambda r: (r["y"], r["x"]))
    groups = []
    for r in rows:     # cluster spans into baselines, then order each line left to right
        if groups and abs(groups[-1][0]["y"] - r["y"]) < 3.5:
            groups[-1].append(r)
        else:
            groups.append([r])
    out = []
    for g in groups:
        g.sort(key=lambda r: r["x"])
        for r in g:
            if out and out[-1]["gid"] == id(g) and r["x"] >= out[-1]["x1"] - 2 and r["x"] - out[-1]["x1"] < 60:
                o = out[-1]
                o["t"] += ("" if o["t"].endswith(" ") else " ") + r["t"]
                o["x1"] = max(o["x1"], r["x1"])
                o["spans"].append(r)
            else:
                out.append({**r, "spans": [r], "gid": id(g)})
    for o in out:
        o["t"] = re.sub(r"\s+", " ", o["t"]).strip()
    return out


LAB = re.compile(r"^(\d)\s*(\d)(?:\s*\.\s*(\d{1,2}))?(?=\s|$)")
LAB_SPEC = re.compile(r"^(\d{1,2})$")
MARKS = re.compile(r"\[\s*(\d{1,2})\s+marks?\s*\]")


def content_bottom(page, ls):
    H = page.rect.height
    ys = [l["y"] for l in ls if l["y"] > H - 110 and re.search(r"Turn over|^\*P\d+|^\d{1,2}$|TOTAL FOR (SECTION|PAPER)", l["t"])]
    return min(ys) - 4 if ys else H - 60



def hlines(page):
    ys = []
    for d in page.get_drawings():
        for it in d["items"]:
            if it[0] == "l":
                a, b = it[1], it[2]
                if abs(a.y - b.y) < 1.5 and abs(a.x - b.x) > 150:
                    ys.append(a.y)
            elif it[0] == "re":
                r = it[1]
                if r.height < 2.5 and r.width > 150:
                    ys.append(r.y0)
    return sorted(set(round(y, 1) for y in ys))



# ----------------------------------------------------------------------------- crops
def trim_bottom(img, pad=10):
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    last = h - 1
    while last > 0 and not any(px[x, last] < 200 for x in range(0, w, 3)):
        last -= 1
    return img.crop((0, 0, w, min(h, last + pad)))


def squeeze(img, keep=36):
    """Collapse runs of blank rows longer than `keep` px (blank answer/working space)."""
    g = img.convert("L")
    w, h = g.size
    px = g.load()
    blank = [not any(px[x, y] < 215 for x in range(0, w, 2)) for y in range(h)]
    rows, run = [], 0
    for y in range(h):
        run = run + 1 if blank[y] else 0
        if run <= keep:
            rows.append(y)
    if len(rows) == h:
        return img
    out = Image.new(img.mode, (w, len(rows)), 255)
    for i, y in enumerate(rows):
        out.paste(img.crop((0, y, w, y + 1)), (0, i))
    return out


def regions(doc, start, stop, top_default=45, skip_blank=True):
    """start/stop = (page, y); stop None = to the end marker / document end."""
    out = []
    pn0, y0 = start
    pn1, y1 = stop if stop else (min(pn0 + 6, len(doc) - 1), None)
    for pn in range(pn0, pn1 + 1):
        page = doc[pn]
        ls = lines_of(page)
        bottom = content_bottom(page, ls)
        ys = y0 - 6 if pn == pn0 else top_default
        ye = (y1 - 6) if (stop and pn == pn1) else bottom
        for l in ls:   # stop before "Turn over for the next question"
            if ys < l["y"] < ye and re.search(r"Turn over for the next question|There are no questions printed on this page|DO NOT WRITE ON THIS PAGE|ANSWER IN THE SPACES PROVIDED", l["t"], re.I):
                ye = l["y"] - 6 if re.search(r"Turn over for the next", l["t"], re.I) else ye
        txt = page.get_text("text", clip=pymupdf.Rect(X0, ys, X1, ye))
        if skip_blank and (not txt.strip() or re.search(r"There are no questions printed on this page|BLANK PAGE|DO NOT WRITE ON THIS PAGE", txt)):
            continue
        if ye - ys > 12:
            out.append((pn, ys, ye))
    return out


BOOKLET_STYLE = "above"      # see tools/booklet.py


def _banner(W, text):
    from PIL import ImageDraw, ImageFont
    im = Image.new("L", (W, 34), 90)
    try:
        f = ImageFont.truetype("arialbd.ttf", 18)
    except OSError:
        f = ImageFont.load_default()
    ImageDraw.Draw(im).text((10, 7), text, fill=255, font=f)
    return im


def blank_answer_lines(img, page, clip, zoom):
    """Paint dotted answer lines (text rows of dots) and the 'Indicate which question / Chosen question
    number' box rows white. Website crops only: the printable PDFs keep the lines.
    Returns (img, number of text lines left)."""
    from PIL import ImageDraw
    dr = ImageDraw.Draw(img)
    left = 0
    for b in page.get_text("dict", clip=clip)["blocks"]:
        for l in b.get("lines", []):
            t = "".join(sp["text"] for sp in l["spans"])
            x0, y0, x1, y1 = l["bbox"]
            if re.fullmatch(r"[.\s…]{6,}", t):
                pass
            elif re.search(r"Chosen question number|Indicate which question you are answering|put a line through the box|indicate your new question with a cross|^\s*AND EITHER\s*$", t)                     or re.fullmatch(r"(\s*Question\s*\d+\s*\(?[a-z]?\)?\s*\S?\s*)+", t):
                x0, x1 = clip.x0, clip.x1          # the whole row: the tick boxes are separate glyphs
            else:
                if t.strip():
                    left += 1
                continue
            dr.rectangle([(x0 - clip.x0) * zoom - 2, (y0 - clip.y0) * zoom - 2, (x1 - clip.x0) * zoom + 2, (y1 - clip.y0) * zoom + 2], fill=255)
    return img, left


def page_shift(page):
    """June 2019 papers are printed on a wider sheet with crop marks: the content column sits further right."""
    return max(0, (page.rect.width - 596) / 2)


def render(doc, regs, path, x0=X0, x1=X1, zoom=1.5, extra=None, extra_label="", nolines=False):
    """extra: booklet regions shown below the question under a banner (extra_label)."""
    if extra:
        a = render(doc, regs, path, x0, x1, zoom, nolines=nolines)
        if a is None:
            return None
        top = Image.open(path).convert("L")
        b = render(doc, extra, path + ".bk.png", 30, doc[extra[0][0]].rect.width - 25, zoom)
        if b is None:
            return a
        low = Image.open(path + ".bk.png").convert("L")
        os.remove(path + ".bk.png")
        W = max(top.width, low.width)
        ban = _banner(W, extra_label)
        out = Image.new("L", (W, top.height + 18 + ban.height + 8 + low.height), 255)
        out.paste(top, (0, 0))
        out.paste(ban, (0, top.height + 18))
        out.paste(low, (0, top.height + 18 + ban.height + 8))
        out.quantize(colors=16).save(path, optimize=True)
        return list(out.size)
    ims = []
    for pn, ys, ye in regs:
        page = doc[pn]
        off = page_shift(page) if x1 == X1 else 0
        clip = pymupdf.Rect(x0 + off, ys, x1 + off, min(ye, page.rect.height))
        pix = page.get_pixmap(clip=clip, matrix=pymupdf.Matrix(zoom, zoom), colorspace=pymupdf.csGRAY)
        im = Image.open(io.BytesIO(pix.tobytes("png")))
        if nolines:
            im, left = blank_answer_lines(im, page, clip, zoom)
            if not left:                     # a page of nothing but answer lines
                continue
        im = squeeze(trim_bottom(im))
        ims.append(im)
    if not ims:
        return None
    W = max(i.width for i in ims)
    gap = 12
    Ht = sum(i.height for i in ims) + gap * (len(ims) - 1)
    canvas = Image.new("L", (W, Ht), 255)
    y = 0
    for i, im in enumerate(ims):
        canvas.paste(im, (0, y))
        y += im.height
        if i < len(ims) - 1:
            for x in range(0, W, 8):
                for dx in range(4):
                    if x + dx < W:
                        canvas.putpixel((x + dx, y + gap // 2), 185)
            y += gap
    canvas.quantize(colors=16).save(path, optimize=True)
    return list(canvas.size)


# ----------------------------------------------------------------------------- print images (PDF export)
PX0, PX1 = 30, 566


def print_regions_qp(doc, regs, ps):
    """OCR prints the question number as bold text at the left margin: it is blanked and its position recorded
    ("ocr" label) so the paper builder can write its own number there.  Part letters are kept."""
    out = []
    first = ps[0]
    for pn, ys, ye in regs:
        page = doc[pn]
        labels = []
        for l in lines_of(page):
            sp = l["spans"][0]
            if pn == first["page"] and abs(l["y"] - first["y"]) < 2 and l["x"] < 62:
                m = re.match(r"^\d{1,2}", sp["t"].strip())
                if m:
                    w = pymupdf.get_text_length(m.group(0), fontsize=sp["y1"] - sp["y"]) if hasattr(pymupdf, "get_text_length") else 10
                    labels.append((sp["x"], sp["y"], max(8, min(w * 0.9, 16)), sp["y1"] - sp["y"], "ocr", None))
        out.append(printimg.region(page, PX0 + page_shift(page), PX1 + page_shift(page), ys, ye, labels, []))
    return out


def print_regions_ms(doc, regs, qn):
    out = []
    for pn, ys, ye in regs:
        page = doc[pn]
        lines = lines_of(page)
        head = [l["y1"] for l in lines if re.match(r"^Question\b", l["t"]) and l["y"] < 110]
        if head and ys < head[0] + 10:
            ys = head[0] + 10
        if ye - ys < 8:
            continue
        out.append(printimg.region(page, 30, page.rect.width - 25, ys, ye, []))
    return out


# ----------------------------------------------------------------------------- question papers
QRE = re.compile(r"^(\d{1,2})(?:\s*\(([a-h])\))?(?:\s*\(([ivx]+)\))?(?=\s|$)")
PRE = re.compile(r"^\(([a-h])\)(?:\s*\(([ivx]+)\))?(?=\s|$)")
SRE = re.compile(r"^\(([ivx]+)\)(?=\s|$)")
MRE = re.compile(r"\((\d{1,2})\)\s*$")


def pos(pn, y):
    return pn * 10000 + y


def parse_qp(path):
    """-> labels [(pn, y, q, key, dup)], marks {label index: n}, texts {label index: str}, events [(pn, y, kind, val)], n_pages."""
    doc = pymupdf.open(path)
    labels, events, marks, texts = [], [], {}, {}
    q, letter, end = 0, None, None
    seen = set()
    owner = None
    for pn in range(1, len(doc)):
        page = doc[pn]
        ls = [l for l in lines_of(page) if 25 < l["x"] < 575 and not re.search(r"DO NOT WRITE IN THIS AREA|^\*P\d+", l["t"])]
        bottom = content_bottom(page, ls)
        for l in ls:
            t, x, y = l["t"], l["x"], l["y"]
            if re.search(r"TOTAL FOR PAPER", t):
                end = (pn, y)
                break
            if y < 45 or y > bottom + 2:
                continue
            bold = l["spans"][0]["bold"]
            m = re.search(r"Total for Question (\d{1,2}) = (\d{1,3}) marks", t, re.I)
            if m:
                events.append((pn, y, "qtot", int(m.group(1)), int(m.group(2))))
                owner = None
                continue
            if re.search(r"TOTAL FOR SECTION|SECTION [A-D] BEGINS", t, re.I):
                events.append((pn, y, "stot", t))
                owner = None
                continue
            m = re.match(r"^SECTION\s+([A-D])\s*$", t)
            if m and bold:
                events.append((pn, y, "sec", m.group(1)))
                owner = None
                continue
            m = QRE.match(t)
            if m and bold and x < 90 and q < int(m.group(1)) <= q + 2 or (m and bold and x < 90 and int(m.group(1)) == q and m.group(2)):
                q = int(m.group(1))
                letter = m.group(2)
                key = (letter + (f"({m.group(3)})" if m.group(3) else "")) if letter else None
                dup = key is not None and (q, key) in seen
                seen.add((q, key))
                labels.append((pn, y, q, key, dup))
                owner = len(labels) - 1
                t = t[m.end():].strip()
                if not t:
                    continue
            elif q and (PRE.match(t) and 44 <= x < 110):
                m = PRE.match(t)
                letter = m.group(1)
                qfirst = next(pos(l_[0], l_[1]) for l_ in labels if l_[2] == q)
                if letter == "a" and any(e[2] == "sec" and pos(e[0], e[1]) > qfirst for e in events):
                    q += 1                                   # a question whose number is not printed as text (June 2017)
                key = letter + (f"({m.group(2)})" if m.group(2) else "")
                dup = (q, key) in seen
                seen.add((q, key))
                labels.append((pn, y, q, key, dup))
                owner = len(labels) - 1
                t = t[m.end():].strip()
                if not t:
                    continue
            elif q and letter and SRE.match(t) and 65 <= x < 125:
                m = SRE.match(t)
                key = f"{letter}({m.group(1)})"
                dup = (q, key) in seen
                seen.add((q, key))
                labels.append((pn, y, q, key, dup))
                owner = len(labels) - 1
                t = t[m.end():].strip()
                if not t:
                    continue
            mm = MRE.search(t)
            if mm and l["x1"] > 430 and (l["spans"][-1]["bold"] or len(t) <= 5):
                if owner is not None and not labels[owner][4]:
                    marks[owner] = marks.get(owner, 0) + int(mm.group(1))
                t = t[:mm.start()].strip()
            if owner is not None and not labels[owner][4] and t and not re.fullmatch(r"[.\s…]+", t):
                texts[owner] = texts.get(owner, "") + " " + t
        if end:
            break
    n = len(doc)
    doc.close()
    return labels, marks, texts, events, end, n


# ----------------------------------------------------------------------------- mark schemes
MSRE = re.compile(r"^(\d{1,2})\s*(?:\(([a-h])\))?(?:\s*\(([ivx]+)\))?(?=\s|$)")


def parse_ms(path):
    """[(pn, top, q, letter)] - the first row of each (question, part) in the Question Number column."""
    doc = pymupdf.open(path)
    out, seen, last = [], set(), (0, "")
    for pn, page in enumerate(doc):
        hl = hlines(page)
        for l in lines_of(page):
            if l["x"] > 130 or not l["spans"][0]["bold"] or l["y"] > page.rect.height - 45 or l["y"] < 25:
                continue
            m = MSRE.match(l["t"])
            if not m:
                continue
            q, let = int(m.group(1)), m.group(2) or ""
            if not 1 <= q <= 9 or (q, let) in seen or q < last[0]:
                continue
            seen.add((q, let))
            last = (q, let)
            above = [y for y in hl if y < l["y"] - 1]
            top = above[-1] if above and l["y"] - above[-1] < 40 else l["y"] - 8
            out.append((pn, top, q, let))
    n = len(doc)
    doc.close()
    return out


def ms_keys(path):
    """{q: letter} for Section A multiple-choice parts: 'The only correct answer is B'."""
    doc = pymupdf.open(path)
    txt = "\n".join(p.get_text() for p in doc)
    doc.close()
    out = {}
    for m in re.finditer(r"\n\s*(\d)\s*\(?([a-e])\)?[^\n]{0,40}?(?:\n[^\n]{0,60}){0,3}?(?:only )?correct answer is:?\s*\(?([A-D])\b", txt):
        out.setdefault((int(m.group(1)), m.group(2)), m.group(3))
    for m in re.finditer(r"\n\s*(\d)\s*\(([a-e])\)\s*\n(?:\s*\n)*\s*([A-D])\s*\n", txt):     # older schemes: the letter alone
        out.setdefault((int(m.group(1)), m.group(2)), m.group(3))
    return out


# ----------------------------------------------------------------------------- main
def files():
    out = {}
    for n in os.listdir(SRC):
        m = re.match(rf"EDX-{CODE}-(0[123])-(QP|MS|ER)-([A-Z0-9]+)\.pdf$", n)
        if m:
            out.setdefault((m.group(1), m.group(3)), {})[m.group(2)] = n
    return out


def section_of(events, p):
    s = [e for e in events if e[2] == "sec" and pos(e[0], e[1]) < p]
    return (s[-1][3], (s[-1][0], s[-1][1])) if s else (None, None)


def kind_of(paper, sec, q):
    if paper == "03":
        return "dr"
    if sec:
        return {"A": "whole", "B": "dr", "C": "whole"}[sec]
    return "dr" if q == 6 else "whole"


def booklet_sections(doc, after):
    """Papers from June 2025 print the extracts in a Source Booklet appended to the question paper.  Returns
    {section letter: (start, stop)} positions in that booklet ({} for papers with the extracts inside the paper)."""
    start = None
    for pn in range(after, len(doc)):
        top = " ".join(l["t"] for l in lines_of(doc[pn])[:25])
        if re.search(r"\bSource Booklet\b", top) and re.search(r"Do not return", top):
            start = pn
            break
    if start is None:
        return {}
    heads = []
    for pn in range(start + 1, len(doc)):
        for l in lines_of(doc[pn]):
            m = re.match(r"^(?:Sources for use with )?SECTION\s+([A-D])\b", l["t"].strip())
            if m:
                heads.append((m.group(1), pn, l["y"]))
    out = {}
    for k, (sec, pn, y) in enumerate(heads):
        stop = (heads[k + 1][1], heads[k + 1][2] - 2) if k + 1 < len(heads) else None
        out[sec] = ((pn, y - 2), stop)
    return out


def main():
    crops = "--crops" in sys.argv
    pdfdata = "--pdfdata" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    for d in (IMG, PDFDATA, os.path.dirname(OUT_JSON)):
        os.makedirs(d, exist_ok=True)
    allp, ok = [], True
    for (paper, series), fs in sorted(files().items(), key=lambda kv: (kv[0][0], SERIES_ORDER.index(kv[0][1]))):
        if "QP" not in fs or (only and f"{paper}-{series}" not in only):
            continue
        qp_path = os.path.join(SRC, fs["QP"])
        labels, marks, texts, events, end, npg = parse_qp(qp_path)
        if not labels:
            print(f"-- {CODE}/{paper} {series}: no questions found - skipped")
            continue
        msl = parse_ms(os.path.join(SRC, fs["MS"])) if fs.get("MS") else []
        keys = ms_keys(os.path.join(SRC, fs["MS"])) if fs.get("MS") else {}
        doc = pymupdf.open(qp_path)
        msdoc = pymupdf.open(os.path.join(SRC, fs["MS"])) if fs.get("MS") else None
        allpos = [pos(l[0], l[1]) for l in labels]
        qtot = {e[3]: (e[0], e[1]) for e in events if e[2] == "qtot"}
        qtot_m = {e[3]: e[4] for e in events if e[2] == "qtot"}
        stops = sorted([pos(e[0], e[1]) for e in events if e[2] in ("qtot", "stot", "sec")] + ([pos(*end)] if end else []))

        def stop_after(i):
            """Where the crop that starts at label i ends: the next label (repeats included), section/total line, or paper end."""
            p0 = allpos[i]
            cands = [p for p in allpos[i + 1:] if p > p0 + 1][:1] + [p for p in stops if p > p0 + 1][:1]
            if not cands:
                return None
            p = min(cands)
            return (int(p // 10000), p % 10000)

        def ms_regions(q, lets):
            """Mark-scheme rows for question q, parts lets (None = the whole question)."""
            mine = [k for k, m in enumerate(msl) if m[2] == q and (lets is None or m[3] in lets or (not m[3] and lets == {""}))]
            if not mine or msdoc is None:
                return None, []
            a = mine[0]
            b = mine[-1] + 1
            st = (msl[a][0], msl[a][1] + 1)
            sp = (msl[b][0], msl[b][1] + 1) if b < len(msl) else None
            regs = regions(msdoc, st, sp, top_default=40, skip_blank=False)
            if sp is None:
                regs = regs[:4]
            return msl[a][0] + 1, regs

        bsec = booklet_sections(doc, (end[0] if end else 1))
        qnums = []
        for l in labels:
            if l[2] not in qnums:
                qnums.append(l[2])
        rec = {"paper": paper, "series": series, "label": series_label(series), "qp": fs["QP"], "ms": fs.get("MS"), "er": fs.get("ER"), "items": []}
        total = 0
        for qn in qnums:
            idx = [i for i, l in enumerate(labels) if l[2] == qn and not l[4]]
            first = labels[idx[0]]
            sec, sec_at = section_of(events, allpos[idx[0]])
            kind = kind_of(paper, sec, qn)
            stem = " ".join(texts.get(i, "") for i in idx if labels[i][3] is None).strip()
            if kind == "whole":
                subs = [{"part": labels[i][3], "marks": marks.get(i, 0), "text": re.sub(r"\s+", " ", texts.get(i, "")).strip()} for i in idx if labels[i][3]]
                if not subs:
                    subs = [{"part": None, "marks": sum(marks.get(i, 0) for i in idx), "text": re.sub(r"\s+", " ", stem)}]
                    stem = ""
                got = sum(s_["marks"] for s_ in subs)
                if qn in qtot_m and got < qtot_m[qn]:          # an essay's 25 marks are printed only in its total line
                    subs[-1]["marks"] += qtot_m[qn] - got
                nxt = next((i for i, l in enumerate(labels) if l[2] > qn), None)
                stp = (labels[nxt][0], labels[nxt][1]) if nxt is not None else (qtot.get(qn) or end)
                if qn in qtot and (nxt is None or pos(*qtot[qn]) < pos(labels[nxt][0], labels[nxt][1])):
                    stp = (qtot[qn][0], qtot[qn][1] + 14)
                groups = [(f"{qn:02d}", f"{qn}", subs, stem, (first[0], first[1]), stp, None, None)]
            else:
                lets = []
                for i in idx:
                    if labels[i][3]:
                        L_ = labels[i][3][0]
                        if L_ not in [x[0] for x in lets]:
                            lets.append((L_, i))
                ctx_start = sec_at if sec_at and pos(*sec_at) < allpos[idx[0]] else None
                if ctx_start is None:
                    prev = [e for e in events if e[2] in ("qtot", "stot") and pos(e[0], e[1]) < allpos[idx[0]]]
                    ctx_start = (prev[-1][0], prev[-1][1] + 14) if prev else (1, 45)
                ctx = (ctx_start, (first[0], first[1]))
                if sec in bsec:
                    ctx = bsec[sec]
                groups = []
                for L_, i0 in lets:
                    mine = [i for i in idx if labels[i][3] and labels[i][3][0] == L_]
                    sb = [{"part": L_, "marks": sum(marks.get(i, 0) for i in mine),
                           "text": re.sub(r"\s+", " ", " ".join(texts.get(i, "") for i in mine)).strip()}]
                    groups.append((f"{qn:02d}{L_}", f"{qn}({L_})", sb, stem, (labels[i0][0], labels[i0][1]), stop_after(mine[-1]), ctx, L_))
            for gid, glabel, subs, gstem, st, sp, ctx, L_ in groups:
                mk = sum(s["marks"] for s in subs)
                total += mk
                regs = regions(doc, st, sp)
                item = {"id": f"{paper}-{series}-{gid}", "q": qn, "qlabel": glabel, "part": L_, "marks": mk, "essay": False, "stem": re.sub(r"\s+", " ", gstem),
                        "section": sec, "option": None, "subs": subs, "page": regs[0][0] + 1 if regs else st[0] + 1, "pages": sorted({r[0] + 1 for r in regs})}
                key = keys.get((qn, next((s["part"][0] for s in subs if s["part"] and s["marks"] == 1), "")))
                if kind == "whole" and key:
                    item["mcq_key"] = key
                cregs = regions(doc, ctx[0], ctx[1]) if ctx else []
                if crops and regs:
                    item["img"] = f"{item['id']}.png"
                    item["size"] = render(doc, regs, os.path.join(IMG, item["img"]), nolines=True)
                    if cregs:
                        item["ctx_img"] = f"{paper}-{series}-{qn:02d}-ctx.png"
                        item["ctx_label"] = f"Extracts and figures for Question {qn}"
                        if not os.path.exists(os.path.join(IMG, item["ctx_img"])) or L_ == "a":
                            render(doc, cregs, os.path.join(IMG, item["ctx_img"]))
                ms_page, mregs = ms_regions(qn, {L_} if L_ else None)
                if ms_page:
                    item["ms_page"] = ms_page
                    if crops and mregs:
                        item["ms_img"] = f"{item['id']}-ms.png"
                        item["ms_size"] = render(msdoc, mregs, os.path.join(IMG, item["ms_img"]), x0=25, x1=msdoc[0].rect.width - 20, zoom=1.3)
                if pdfdata and regs:
                    pq = [printimg.region(doc[pn], PX0 + page_shift(doc[pn]), PX1 + page_shift(doc[pn]), ys, ye, [], []) for pn, ys, ye in cregs]
                    pq += print_regions_qp(doc, regs, [{"page": st[0], "y": st[1]}])
                    pms = print_regions_ms(msdoc, mregs, qn) if mregs else []
                    with open(os.path.join(PDFDATA, item["id"] + ".json"), "w") as f:
                        json.dump({"q": pq, "ms": pms}, f, separators=(",", ":"))
                rec["items"].append(item)
        rec["total"] = total
        flag = "OK" if total == TOTALS[paper] else "!!"
        ok &= flag == "OK"
        nms = len({(m[2], m[3]) for m in msl})
        print(f"{flag} {CODE}/{paper} {series:5s} questions={len(qnums):2d} items={len(rec['items']):3d} marks={total:3d}/{TOTALS[paper]} ms_rows={nms:3d}"
              f" keys={sum(1 for it in rec['items'] if it.get('mcq_key'))} no_ms={[it['qlabel'] for it in rec['items'] if not it.get('ms_page')]}")
        doc.close()
        if msdoc:
            msdoc.close()
        allp.append(rec)
    if only and os.path.exists(OUT_JSON):
        old = [r for r in json.load(open(OUT_JSON, encoding="utf-8")) if f"{r['paper']}-{r['series']}" not in only]
        allp = sorted(old + allp, key=lambda r: (r["paper"], SERIES_ORDER.index(r["series"])))
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(allp, f, indent=1, ensure_ascii=False)
    print("all totals OK" if ok else "SOME TOTALS WRONG")


if __name__ == "__main__":
    main()
