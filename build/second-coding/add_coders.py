"""Add second coders to the 20 November 2026 sample, so more items are coded by two people.

Usage:
  python3 build/second-coding/add_coders.py SHEETS_DIR KEYS_DIR OUTDIR "New Name=First Coder" ...

Each new coder shadows one of the first five coders: they get every item on that coder's sheet that
so far has only one coder (items already double-coded are left out). If the first coder returns the
sheet, those items are coded by two people; if not, the new coder's sheet still covers them. Either
way the tested sample (which entries are in it) does not change.

SHEETS_DIR  the blank workbooks written by make_paper_sheets.py (second-coding-*.xlsx). Their item rows
            (case, links, benchmarks, starting instruments) are copied, so new coders see exactly what
            the first five coders see, and no IMR code.
KEYS_DIR    holds assignment.csv from make_paper_sheets.py.
OUTDIR      gets one blank workbook per new coder and keys/assignment-v2.csv, which keeps every earlier
            line unchanged and adds a column extra_coders. If KEYS_DIR already has assignment-v2.csv, it is read
            and extended, so earlier additions stay; (names separated by ';'). kappa_papers.py reads
            either file. Keep keys/ out of the public repository.
"""
import csv, sys
from collections import defaultdict
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.styles import PatternFill

TABS = {"court": "Court decisions", "domestic-workers": "Domestic workers", "pages": "Comparison pages"}
YOU = PatternFill("solid", fgColor="FFF4D6")


def main(sheets, keys, out, names):
    out = Path(out); (out / "keys").mkdir(parents=True, exist_ok=True)
    v2 = Path(keys) / "assignment-v2.csv"  # run again to add more coders: earlier additions are kept
    rows = list(csv.DictReader(open(v2 if v2.exists() else Path(keys) / "assignment.csv", encoding="utf-8")))
    pool, template = {}, None
    for p in sorted(Path(sheets).glob("second-coding-*.xlsx")):
        wb = load_workbook(p)
        template = template or p
        for ds, tab in TABS.items():
            for r in wb[tab].iter_rows(min_row=2, values_only=True):
                if r[0]:
                    pool[r[0]] = list(r)
    taken = defaultdict(list)
    for r in rows:
        taken[r["item"]] += [c.strip() for c in (r.get("extra_coders") or "").split(";") if c.strip()]
    for pair in names:
        new, first = [x.strip() for x in pair.split("=", 1)]
        for r in rows:
            if r["primary_coder"] == first and not r["overlap_coder"] and not taken.get(r["item"]) and r["item"] in pool:
                taken[r["item"]].append(new)
    names = [p.split("=", 1)[0].strip() for p in names]

    with open(out / "keys/assignment-v2.csv", "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh); w.writerow(["item", "dataset", "primary_coder", "overlap_coder", "extra_coders"])
        for r in rows:
            w.writerow([r["item"], r["dataset"], r["primary_coder"], r["overlap_coder"], ";".join(taken.get(r["item"], []))])

    for name in names:
        wb = load_workbook(template)
        mine = {ds: [i for i, ns in taken.items() if name in ns and dict((r["item"], r["dataset"]) for r in rows)[i] == ds] for ds in TABS}
        for ds, tab in TABS.items():
            ws = wb[tab]
            ws.delete_rows(2, ws.max_row)
            ws.data_validations.dataValidation = []
            for i in sorted(mine[ds]):
                blank = [c if j < first_input(ds) else None for j, c in enumerate(pool[i])]
                ws.append(blank)
            for row in ws.iter_rows(min_row=2):
                for j, c in enumerate(row):
                    if j >= first_input(ds):
                        c.fill = YOU
            for col, opts in LISTS[ds].items():
                if mine[ds]:
                    dv = DataValidation(type="list", formula1='"' + ",".join(opts) + '"', allow_blank=True)
                    ws.add_data_validation(dv)
                    letter = ws.cell(row=1, column=col + 1).column_letter
                    dv.add(f"{letter}2:{letter}{len(mine[ds]) + 1}")
        rm = wb["Read me"]
        rm["A1"] = f"Second coding for IMR's data papers: worksheet for {name}"
        rm["A6"] = (f"Your sample: {len(mine['court'])} court decisions, {len(mine['domestic-workers'])} domestic-worker cells and "
                    f"{len(mine['pages'])} comparison-page cells. Every item on your sheet is also coded by another colleague; that is deliberate, "
                    "so do not discuss items with anyone until all sheets are back.")
        rm["A11"] = f"Drawn on 20 November 2026 (seed 20261120); comparison-page cells 18 November 2026; your items assigned 4 December 2026."
        slug = "-".join(name.lower().split())
        wb.save(out / f"second-coding-{slug}.xlsx")
        print(name, {ds: len(v) for ds, v in mine.items()})


def first_input(ds):
    return {"court": 7, "domestic-workers": 9, "pages": 9}[ds]


LISTS = {
    "court": {7: ["criminal", "private", "administrative", "constitutional", "unclear"],
              8: ["won", "lost", "advisory", "unclear"],
              9: ["carried", "partly", "not", "unknown", "none", "unclear"],
              10: ["yes", "no"], 11: ["yes", "no"], 12: ["yes", "no"], 13: ["yes", "no"], 14: ["yes", "no"]},
    "domestic-workers": {9: ["2", "1", "0", "unclear"]},
    "pages": {9: ["2", "1", "0", "unclear"]},
}

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:])
