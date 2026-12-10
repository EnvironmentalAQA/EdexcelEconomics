"""Download every public Pearson Edexcel A level Economics A (9EC0) question paper, mark scheme and examiners' report into
official-papers/ (June 2017 to June 2025, October 2020 and October 2021; June 2026 is behind Pearson's secure login).

Papers (100 marks, 2 hours each): 01 Markets and business behaviour; 02 The national and global economy;
03 Microeconomics and macroeconomics.  Clean names: EDX-9EC0-{01|02|03}-{QP|MS|ER}-{SERIES}.pdf
File paths come from the Exam materials list on Pearson's course-materials page (an Angular app, so they are listed here).
Usage: python tools/fetch_edexcel.py
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "official-papers")
BASE = "https://qualifications.pearson.com/content/dam/pdf/A-Level/Economics/2015/Exam-materials/"
SPEC = "https://qualifications.pearson.com/content/dam/pdf/A%20Level/Economics%20A/2015/Specification%20and%20sample%20assessments/9780446914307_GCE2015_A_EconA_Spec.pdf"
UA = {"User-Agent": "Mozilla/5.0"}
FILES = """
9ec0-03-que-20250606 9ec0-02-que-20250520 9ec0-01-que-20250513 9ec0-03-rms-20250814 9ec0-02-rms-20250814 9ec0-01-rms-20250814 9ec0-03-pef-20250814 9ec0-02-pef-20250814 9ec0-01-pef-20250814
9ec0-03-que-20240608 9ec0-02-que-20240521 9ec0-01-que-20240516 9ec0-03-rms-20240815 9ec0-02-rms-20240815 9ec0-01-rms-20240815 9ec0-03-pef-20240815 9ec0-02-pef-20240815 9ec0-01-pef-20240815
9ec0-03-que-20230606 9ec0-02-que-20230523 9ec0-01-que-20230519 9ec0-03-rms-20230817 9ec0-02-rms-20230817 9ec0-01-rms-20230817 9ec0-03-pef-20230817 9ec0-02-pef-20230817 9ec0-01-pef-20230817
9ec0-03-que-20220614 9ec0-02-que-20220607 9ec0-01-que-20220524 9ec0-03-rms-20220818 9ec0-02-rms-20220818 9ec0-01-rms-20220818 9ec0-03-pef-20220818 9ec0-02-pef-20220818 9ec0-01-pef-20220818
9EC0_03_que_20211015 9EC0_02_que_20211009 9EC0_01_que_20211005 9ec0-03-rms-20211216 9ec0-02-rms-20211216 9EC0_01_rms_20211216 9EC0_03_pef_20211216 9EC0_02_pef_20211216 9EC0_01_pef_20211216
9EC0_03_que_20201016 9EC0_02_que_20201010 9EC0_01_que_20201006 9EC0-03-pef-20201217-v2 9EC0_02_pef_20201217 9EC0_01_pef_20201712 9ec0-03-msc-202001217 9ec0-02-msc-202001217 9ec0-01-msc-20201217
9EC0_03_que_20190605 9EC0_02_que_20190524 9EC0_01_que_20190521 9EC0_03_rms_20190815 9EC0_03_pef_20190815 9EC0_02_pef_20190815 9EC0_01_pef_20190815 9ec0-02-rms-20190815 9ec0-01-rms-20190815
9EC0_03_que_20180616 9EC0_02_que_20180613 9EC0_01_que_20180606 9EC0_03_pef_20180815 9EC0_02_pef_20180815 9EC0_01_pef_20180815 9ec0-03-rms-20180815 9ec0-02-rms-20180815 9ec0-01-rms-20180815
9EC0_03_que_20170619 9EC0_02_que_20170613 9EC0_01_que_20170606 9EC0_03_pef_20170816 9EC0_02_pef_20170816 9EC0_01_pef_20170816 9ec0-03-rms-20170816 9ec0-02-rms-20170816 9ec0-01-rms-20170816
""".split()
SERIES = {"20250": "JUN25", "20240": "JUN24", "20230": "JUN23", "20220": "JUN22", "2021": "OCT21", "2020": "OCT20", "2019": "JUN19", "2018": "JUN18", "2017": "JUN17"}


def clean_name(f):
    m = re.match(r"9ec0[-_](0[123])[-_](que|rms|msc|pef)[-_](\d+)", f, re.I)
    if not m:
        return None
    paper, kind, d = m.group(1), m.group(2).lower(), m.group(3)
    kind = {"que": "QP", "rms": "MS", "msc": "MS", "pef": "ER"}[kind]
    year = d[:4]
    series = ("OCT" if year in ("2020", "2021") else "JUN") + year[2:]
    return f"EDX-9EC0-{paper}-{kind}-{series}.pdf"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = [{"name": clean_name(f), "url": BASE + f + ".pdf"} for f in FILES if clean_name(f)]
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        try:
            data = get(r["url"])
        except Exception as e:
            print("  ! failed:", r["name"], e)
            continue
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["name"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:30s} {len(data) // 1024:6d} KB")
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
