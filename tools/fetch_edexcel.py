"""Download every public Pearson Edexcel A level Mathematics (9MA0) question paper, mark scheme
and examiners' report (Principal Examiner Feedback), plus the specification and the formulae booklet,
from qualifications.pearson.com into official-papers/.

Pearson's course-materials page builds its document list in the browser; the public (non-secure)
9MA0 file paths it lists are copied into FILES below.  June 2026 is still behind the secure login.

Clean names:   EDX-9MA0-{01|02|03|31|32}-{QP|MS|ER}-{JUN18..JUN25|OCT20|OCT21}.pdf
               EDX-9MA0-SPEC.pdf, EDX-9MA0-FORMULAE.pdf

Paper 3 was one 100-mark paper (9MA0/03, Section A Statistics, Section B Mechanics) in June 2018;
from 2019 the two halves are sat as 9MA0/31 (Statistics) and 9MA0/32 (Mechanics), 50 marks each.

Usage: python tools/fetch_edexcel.py    (re-runnable: skips files already present)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "official-papers")
BASE = "https://qualifications.pearson.com/content/dam/"
UA = {"User-Agent": "Mozilla/5.0"}
D = "pdf/A-Level/Mathematics/2017/Exam-materials/"
S = "pdf/A%20Level/Mathematics/2017/specification-and-sample-assesment/"

FILES = [
    # June 2025
    "9ma0-01-que-20250605.pdf", "9ma0-02-que-20250613.pdf", "9ma0-31-que-20250620.pdf", "9ma0-32-que-20250620.pdf",
    "9ma0-01-rms-20250814.pdf", "9ma0-02-rms-20250814.pdf", "9ma0-31-rms-20250814.pdf", "9ma0-32-rms-20250814.pdf",
    "9ma0-01-pef-20250814.pdf", "9ma0-02-pef-20250814.pdf", "9ma0-31-pef-20250814.pdf", "9ma0-32-pef-20250814.pdf",
    # June 2024
    "9ma0-01-que-20240605.pdf", "9ma0-02-que-20240612.pdf", "9ma0-31-que-20240621.pdf", "9ma0-32-que-20240621.pdf",
    "9ma0-01-rms-20240815.pdf", "9ma0-02-rms-20240815.pdf", "9ma0-31-rms-20240815.pdf", "9ma0-32-rms-20240815.pdf",
    "9ma0-01-pef-20240815.pdf", "9ma0-02-pef-20240815.pdf", "9ma0-31-pef-20240815.pdf", "9ma0-32-pef-20240815.pdf",
    # June 2023
    "9ma0-01-que-20230607.pdf", "9ma0-02-que-20230614.pdf", "9ma0-31-que-20230621.pdf", "9ma0-32-que-20230621.pdf",
    "9ma0-01-rms-20230817.pdf", "9ma0-02-rms-20230817.pdf", "9ma0-31-rms-20230817.pdf", "9ma0-32-rms-20230817.pdf",
    "9ma0-01-pef-20230817.pdf", "9ma0-02-pef-20230817.pdf", "9ma0-31-pef-20230817.pdf", "9ma0-32-pef-20230817.pdf",
    # June 2022
    "9ma0-01-que-20220608.pdf", "9ma0-02-que-20220615.pdf", "9ma0-31-que-20220622.pdf", "9ma0-32-que-20220622.pdf",
    "9ma0-01-rms-20220818.pdf", "9ma0-02-rms-20220818.pdf", "9ma0-31-rms-20220818.pdf", "9ma0-32-rms-20220818.pdf",
    "9ma0-01-pef-20220818.pdf", "9ma0-02-pef-20220818.pdf", "9ma0-31-pef-20220818.pdf", "9ma0-32-pef-20220818.pdf",
    # October 2021
    "9MA0_01_que_20211007.pdf", "9MA0_02_que_20211014.pdf", "9MA0_31_que_20211019.pdf", "9MA0_32_que_20211019.pdf",
    "9MA0_01_rms_20211216.pdf", "9MA0_02_rms_20211216.pdf", "9MA0_31_rms_20211216.pdf", "9MA0_32_rms_20211216.pdf",
    "9MA0_01_pef_20211216.pdf", "9MA0_02_pef_20211216.pdf", "9MA0_31_pef_20211216.pdf", "9MA0_32_pef_20211216.pdf",
    # October 2020
    "9MA0_01_que_20201008.pdf", "9MA0_02_que_20201015.pdf", "9MA0_31_que_20201020.pdf", "9MA0_32_que_20201020.pdf",
    "9MA0_01_msc_20201217.pdf", "9MA0_02_msc_20201217.pdf", "9MA0_31_msc_20201217.pdf", "9MA0_32_msc_20201217.pdf",
    "9MA0_01_pef_20201217.pdf", "9MA0_02_pef_20201217.pdf", "9MA0_31_pef_20201217.pdf", "9MA0_32_pef_20201217.pdf",
    # June 2019
    "9MA0_01_que_20190606.pdf", "9MA0_02_que_20190613.pdf", "9MA0_31_que_20190615.pdf", "9MA0_32_que_20190615.pdf",
    "9MA0_01_rms_20190815.pdf", "9MA0_02_rms_20190815.pdf", "9MA0_31_rms_20190815.pdf", "9MA0_32_rms_20190815.pdf",
    "9MA0_01_pef_20190815.pdf", "9MA0_02_pef_20190815.pdf", "9MA0_31_pef_20190815.pdf", "9MA0_32_pef_20190815.pdf",
    # June 2018 (Paper 3 = 9MA0/03, Statistics + Mechanics)
    "9ma0-01-que-2018.pdf", "9ma0-02-que-2018.pdf", "9ma0-03-que-2018.pdf",
    "9ma0-01-ms-2018.pdf", "9ma0-02-ms-2018.pdf", "9ma0-03-ms-2018.pdf",
    "9MA0_01_pef_20180815.pdf", "9MA0_02_pef_20180815.pdf", "9MA0_03_pef_20180815.pdf",
]
EXTRA = {
    "EDX-9MA0-SPEC.pdf": S + "a-level-l3-mathematics-specification-issue4.pdf",
    "EDX-9MA0-FORMULAE.pdf": S + "pearson-edexcel-a-level-gce-in-mathematics-formulae-book.pdf",
}


def clean_name(f):
    m = re.match(r"9ma0[-_](0[123]|3[12])[-_](que|rms|msc|ms|pef)[-_](\d{4})(\d\d)?", f, re.I)
    paper, kind, year, month = m.group(1), m.group(2).lower(), m.group(3), m.group(4)
    kind = {"que": "QP", "pef": "ER"}.get(kind, "MS")
    if kind != "QP" and month in ("08", None) or kind == "QP" and month in ("06", None):
        ser = "JUN"
    else:
        ser = "OCT"
    if year == "2018":
        ser = "JUN"
    # mark schemes / reports for the autumn series are dated December
    if month == "12":
        ser = "OCT"
    return f"EDX-9MA0-{paper}-{kind}-{ser}{year[2:]}.pdf"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def main():
    os.makedirs(OUT, exist_ok=True)
    rows = [{"name": clean_name(f), "orig": f, "url": BASE + D + f} for f in FILES]
    rows += [{"name": n, "orig": u.rsplit("/", 1)[1], "url": BASE + u} for n, u in EXTRA.items()]
    assert len({r["name"] for r in rows}) == len(rows), "name clash"
    for r in rows:
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        data = get(r["url"])
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["orig"])
            continue
        open(path, "wb").write(data)
        print(f"  {r['name']:34s} {len(data) // 1024:6d} KB  <- {r['orig']}")
    json.dump(rows, open(os.path.join(OUT, "manifest.json"), "w"), indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
