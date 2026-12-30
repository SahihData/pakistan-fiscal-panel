"""Package the checked panel: one long CSV + one Excel workbook (values only, no formulas)."""
import csv, os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."); here = os.path.join(root, "data", "series"); out = os.path.join(root, "data")
rd = lambda f: list(csv.DictReader(open(os.path.join(here, f), encoding="utf-8")))
INT, NFC, EDU = rd("federal_interest_payments_fy2002_fy2026.csv"), rd("nfc_transfers_fy2002_fy2026.csv"), rd("education_spending_fy2002_fy2026.csv")
XC, DIS = rd("education_crosscheck_es_vs_pie.csv"), list(csv.DictReader(open(os.path.join(out, "discrepancies.csv"), encoding="utf-8")))
PROV = ["punjab", "sindh", "khyber_pakhtunkhwa", "balochistan"]
GOVNAME = {"federal": "Federal", "punjab": "Punjab", "sindh": "Sindh", "khyber_pakhtunkhwa": "Khyber Pakhtunkhwa",
           "balochistan": "Balochistan", "pakistan_total": "Pakistan (total)", "all_provinces": "All provinces"}
xc = {(r["fiscal_year"], r["government"]): r for r in XC}
def nfc_regime(fy):
    y = int(fy[2:]); return "1997 NFC award" if y <= 2006 else ("2006 distribution order" if y <= 2010 else "7th NFC award")
rows = []
def add(series, gov, fy, val, unit, src, url, check, flag, note):
    rows.append({"series": series, "government": GOVNAME[gov], "fiscal_year": fy, "value": int(val) if val not in ("", None) else "",
                 "unit": unit, "source": src, "source_url": url, "second_source": check, "flag": flag, "note": note})
for r in INT:
    flag = "provisional" if "provisional" in r["estimate_type"].lower() and r["fiscal_year"] == "FY2002" else ""
    for part, col in (("Interest payments, total", "interest_total_rs_mn"), ("Interest payments, domestic debt", "interest_domestic_rs_mn"),
                      ("Interest payments, foreign debt", "interest_foreign_rs_mn")):
        add(part, "federal", r["fiscal_year"], r[col], "Rs million", r["primary_source"], r["primary_source_url"], r["check"], flag, r["coverage"])
for r in NFC:
    fy, ss = r["fiscal_year"], r["second_source"]
    indep = ss.startswith("matches SBP")
    for gov in ["all_provinces"] + PROV:
        col = "nfc_total_rs_mn" if gov == "all_provinces" else gov + "_rs_mn"
        if indep: chk = ss
        elif gov == "all_provinces": chk = ss
        else: chk = "no independent check (Finance Division only)"
        flag = ""
        if fy == "FY2026" and gov == "all_provinces": flag = "sources differ"
        elif not indep and gov != "all_provinces": flag = "single source"
        if fy == "FY2002": flag = (flag + "; " if flag else "") + "provisional"
        add("NFC transfers to provinces", gov, fy, r[col], "Rs million", r["source"], r["source_url"], chk, flag, nfc_regime(fy) + ("; " + r["note"] if r["note"] and r["note"] != nfc_regime(fy) else ""))
for r in EDU:
    fy = r["fiscal_year"]
    for gov in ["federal"] + PROV + ["pakistan_total"]:
        flag, chk = [], ""
        if r["read_method"] == "derived": flag.append("derived, not printed")
        if "July-March only" in r["note"]: flag.append("partial year (July-March)")
        if fy == "FY2025" and gov in ("punjab", "khyber_pakhtunkhwa", "pakistan_total"): flag.append("incomplete reporting")
        x = xc.get((fy, gov))
        if x:
            chk = f"Pakistan Institute of Education ({x['pie_type']}): {int(x['pie_rs_mn']):,}; gap {x['survey_vs_pie_pct']}%"
            if x["flag"]: flag.append("sources differ >10%")
        if fy == "FY2024": chk = "primary source is the PIE report (FABS actuals); no Survey figure"
        add("Education spending", gov, fy, r[gov + "_rs_mn"], "Rs million", r["source"], r["source_url"], chk, "; ".join(flag), r["note"])
fields = list(rows[0])
with open(os.path.join(out, "pakistan_fiscal_panel_fy2002_fy2026_long.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(rows)

CODEBOOK = [
 ("series", "Which variable: interest payments (total, domestic, foreign), NFC transfers to provinces, education spending"),
 ("government", "Federal, a province, All provinces (NFC total) or Pakistan (total) for education"),
 ("fiscal_year", "FY2002 = July 2001 to June 2002, and so on"),
 ("value", "Amount in Rs million, nominal (no inflation adjustment)"),
 ("unit", "Rs million for every row"),
 ("source", "Publication the figure was taken from"),
 ("source_url", "Address of that publication where known"),
 ("second_source", "Independent publication that confirms the figure, or the gap to it"),
 ("flag", "provisional / single source / sources differ / sources differ >10% / derived, not printed / incomplete reporting / partial year (July-March)"),
 ("note", "Coverage, NFC award in force, and any correction made"),
 ("", ""),
 ("Interest payments", "Federal government mark-up payments only; provincial interest excluded. Named 'Interest' before FY2013 and 'Mark-up payments' after."),
 ("NFC transfers", "Federal 'Transfer to Provinces' (divisible pool plus straight transfers), from Finance Division Fiscal Operations. Regime breaks: 1997 award to FY2006, 2006 distribution order FY2007-10, 7th NFC award from FY2011. KP appears as NWFP before FY2011."),
 ("Education spending", "Public education spending from PRSP budgetary expenditure tables (Economic Survey), FY2024 from the Pakistan Institute of Education report (FABS actuals). FY2006 is derived from FY2007 levels and published growth rates."),
 ("Where to look first", "Discrepancies sheet: every case where official sources disagree, with both figures and which one the panel uses."),
 ("Terms", "Figures are taken from Government of Pakistan (Finance Division, Pakistan Institute of Education) and State Bank of Pakistan publications, credited row by row; rights in those publications stay with their publishers. The compilation, codebook, flags and notes are released under CC BY 4.0. See README."),
]
wb = Workbook(); bold = Font(bold=True); head = PatternFill("solid", fgColor="DDE7F0")
def sheet(title, header, data, widths=None):
    ws = wb.create_sheet(title); ws.append(header)
    for c in ws[1]: c.font = bold; c.fill = head
    for d in data:
        ws.append(d)
    for row in ws.iter_rows():
        for c in row:
            if isinstance(c.value, str) and c.value[:1] in "={": c.data_type = "s"
    ws.freeze_panes = "A2"
    for i, wdt in enumerate(widths or [], 1): ws.column_dimensions[chr(64 + i)].width = wdt
    return ws
wb.remove(wb.active)
readme = sheet("Read me", ["Item", "Description"], CODEBOOK, [22, 120])
for r in readme.iter_rows(min_row=2):
    r[1].alignment = Alignment(wrap_text=True, vertical="top")
def num(v): return int(v) if v not in ("", None) else None
sheet("Interest", ["Fiscal year", "Total (Rs mn)", "Domestic (Rs mn)", "Foreign (Rs mn)", "Estimate type", "Source", "Second source"],
      [[r["fiscal_year"], num(r["interest_total_rs_mn"]), num(r["interest_domestic_rs_mn"]), num(r["interest_foreign_rs_mn"]), r["estimate_type"], r["primary_source"], r["check"]] for r in INT],
      [11, 14, 16, 15, 40, 50, 70])
sheet("NFC transfers", ["Fiscal year", "All provinces (Rs mn)", "Punjab", "Sindh", "Khyber Pakhtunkhwa", "Balochistan", "Award in force", "Source", "Second source"],
      [[r["fiscal_year"], num(r["nfc_total_rs_mn"])] + [num(r[p + "_rs_mn"]) for p in PROV] + [nfc_regime(r["fiscal_year"]), r["source"], r["second_source"]] for r in NFC],
      [11, 18, 12, 12, 18, 13, 22, 50, 70])
sheet("Education", ["Fiscal year", "Federal (Rs mn)", "Punjab", "Sindh", "Khyber Pakhtunkhwa", "Balochistan", "Pakistan total", "Estimate type", "Source", "Note"],
      [[r["fiscal_year"], num(r["federal_rs_mn"])] + [num(r[p + "_rs_mn"]) for p in PROV] + [num(r["pakistan_total_rs_mn"]), r["estimate_type"], r["source"], r["note"]] for r in EDU],
      [11, 14, 12, 12, 18, 13, 14, 34, 50, 70])
sheet("Education check", ["Fiscal year", "Government", "Economic Survey (Rs mn)", "Survey type", "PIE / FABS (Rs mn)", "PIE type", "Survey vs PIE (%)", "Flag"],
      [[r["fiscal_year"], GOVNAME.get(r["government"], r["government"]), num(r["economic_survey_rs_mn"]), r["economic_survey_type"], num(r["pie_rs_mn"]), r["pie_type"], float(r["survey_vs_pie_pct"]) if r["survey_vs_pie_pct"] else None, r["flag"]] for r in XC],
      [11, 18, 20, 26, 18, 14, 16, 30])
sheet("Discrepancies", [k.replace("_", " ").capitalize() for k in DIS[0]], [list(r.values()) for r in DIS], [11, 16, 18, 40, 40, 40, 40, 60, 30])
sheet("Panel (long)", fields, [list(r.values()) for r in rows], [30, 18, 11, 14, 10, 50, 40, 60, 26, 50])
for ws in wb.worksheets:
    for r in ws.iter_rows(min_row=2):
        for c in r:
            if isinstance(c.value, int): c.number_format = "#,##0"
wb.save(os.path.join(out, "pakistan_fiscal_panel_fy2002_fy2026.xlsx"))
print(len(rows), "long rows")
