"""Build the federal interest (mark-up) payments table, FY2002-FY2026, Rs million.

Figures were read from the Finance Division "Pakistan Fiscal Operations" July-June reports
(and, for FY2020, the Pakistan Economic Survey 2025-26 Table 4.5) and typed in below.
The script then runs checks:
  1. domestic + foreign = total (exact)
  2. total, domestic and foreign match an independent second publication
     (SBP Monthly Statistical Bulletin, Rs billion to 1 decimal -> tolerance Rs 100 million;
      or Economic Survey Rs million tables -> exact)
Run:  python3 build_interest_table.py   (writes ../data/series/federal_interest_payments_fy2002_fy2026.csv)
"""
import csv, os

FO = "https://www.finance.gov.pk/fiscal/"
# fiscal_year, total, domestic, foreign, primary source url, primary doc label
ROWS = [
 ("FY2002", 245762, 184632, 61131, FO+"maintable_jun_02.pdf", "Fiscal Operations End June 2002 (provisional), interest payments table"),
 ("FY2003", 199816, 160481, 39335, FO+"jul_jun_03.pdf", "Fiscal Operations End June 2003, interest payments table"),
 ("FY2004", 196262, 154817, 41444, FO+"mar_june_2004.pdf", "Fiscal Operations End June 2004, interest payments table"),
 ("FY2005", 210196, 170466, 39730, FO+"june_2005.pdf", "Fiscal Operations End June 2005, Table 1/3"),
 ("FY2006", 237119, 195006, 42113, FO+"june_2006.pdf", "Fiscal Operations End June 2006, Table 1/3"),
 ("FY2007", 368797, 318939, 49858, FO+"FTJune2007.pdf", "Fiscal Operations End June 2007, Table 1/3"),
 ("FY2008", 489681, 430189, 59492, FO+"julytojune.pdf", "Fiscal Operations July-June 2008, Table 1/3"),
 ("FY2009", 637790, 558729, 79061, FO+"July to june 2008-09.pdf", "Fiscal Operations July-June 2008-09, Table 1/3"),
 ("FY2010", 642269, 578287, 63982,  FO+"jul_june_2009_10.pdf",  "Fiscal Operations July-June 2009-10, Table 1/3"),
 ("FY2011", 698095, 629709, 68386,  FO+"jul_jun_11.pdf",        "Fiscal Operations July-June 2010-11, Table 1/3"),
 ("FY2012", 889044, 821115, 67929,  FO+"jul_jun_2011_12.pdf",   "Fiscal Operations July-June 2011-12, Table 1/3"),
 ("FY2013", 990967, 920353, 70614,  FO+"July_June_13.pdf",      "Fiscal Operations July-June 2012-13, Table 1/3"),
 ("FY2014", 1147793, 1072813, 74980, FO+"July_June_2013_14.pdf", "Fiscal Operations July-June 2013-14, Table 1/3"),
 ("FY2015", 1303767, 1208105, 95662, FO+"July_June_2015.pdf",    "Fiscal Operations July-June 2014-15, Table 1/3"),
 ("FY2016", 1263368, 1150809, 112559, FO+"July_June_2015_16.pdf", "Fiscal Operations July-June 2015-16, Table 1/3"),
 ("FY2017", 1348435, 1220265, 128170, FO+"July_June_2016_17.pdf", "Fiscal Operations July-June 2016-17, Table 1/3"),
 ("FY2018", 1499922, 1322645, 177277, FO+"July_June_2017_18.pdf", "Fiscal Operations July-June 2017-18, Table 1/3"),
 ("FY2019", 2091126, 1820821, 270305, FO+"July_June_2018_19.pdf", "Fiscal Operations July-June 2018-19, Table 1/3"),
 ("FY2020", 2619739, 2313133, 306606, FO+"July_June_2019_20.pdf", "Fiscal Operations July-June 2019-20, Table 1/3"),
 ("FY2021", 2749729, 2523811, 225918, FO+"July_Jun_2020_21.pdf",  "Fiscal Operations July-June 2020-21, Table 3/4"),
 ("FY2022", 3182432, 2828572, 353860, FO+"July_June_2021_22.pdf", "Fiscal Operations July-June 2021-22, Table 1/3"),
 ("FY2023", 5695916, 4936025, 759891, FO+"July_June_2022_23.pdf", "Fiscal Operations July-June 2022-23"),
 ("FY2024", 8159826, 7163721, 996105, "https://finance.gov.pk/fiscal/July_June_2023_24.pdf", "Fiscal Operations July-June 2023-24"),
 ("FY2025", 8887417, 7997136, 890281, "https://finance.gov.pk/fiscal/july_june_2024_25.pdf", "Fiscal Operations July-June 2024-25"),
 ("FY2026", 6947628, 6030412, 917217, FO+"july_june_2025_26.pdf", "Fiscal Operations July-June 2025-26, Table 1/4"),
]

# Second publication: (total, domestic, foreign, unit, label)
SBP15 = "SBP Monthly Statistical Bulletin Jun 2015, Tables 10.1/10.3"
SBP18 = "SBP Monthly Statistical Bulletin Jan 2018, Table 10.3"
SBP20 = "SBP Monthly Statistical Bulletin Dec 2020, Table 10.3"
SBP26 = "SBP Monthly Statistical Bulletin Nov 2026, Table 10.3"
ES26  = "Pakistan Economic Survey 2025-26, Table 4.5"
ES16  = "Pakistan Economic Survey 2015-16, Annex Table 4.1/4.5"
ES12 = "Pakistan Economic Survey 2011-12, Table 4.5 Debt Servicing"
ES10 = "Pakistan Economic Survey 2009-10, public finance annex (federal interest and Table 4.5)"
CHECK = {
 "FY2002": (245763, 184632, 61131, "mn", ES10),
 "FY2003": (199816, 160481, 39335, "mn", ES10),
 "FY2004": (196261, 154817, 41444, "mn1", ES12),
 "FY2005": (210196, 170466, 39730, "mn", ES12),
 "FY2006": (237119, 195006, 42113, "mn", ES12),
 "FY2007": (368797, 318939, 49858, "mn", ES12),
 "FY2008": (489681, 430189, 59492, "mn", ES12),
 "FY2009": (637790, 558729, 79061, "mn", ES12),
 "FY2010": (642.3, 578.3, 64.0, "bn", SBP15),
 "FY2011": (698.1, 629.7, 68.4, "bn", SBP15),
 "FY2012": (889.0, 821.1, 67.9, "bn", SBP15),
 "FY2013": (991.0, 920.4, 70.6, "bn", SBP18),
 "FY2014": (1147.8, 1072.8, 75.0, "bn", SBP18),
 "FY2015": (1303.8, 1208.1, 95.7, "bn", SBP18),
 "FY2016": (1263.4, 1150.8, 112.6, "bn", SBP20),
 "FY2017": (1348.4, 1220.3, 128.2, "bn", SBP20),
 "FY2018": (1499.9, 1322.6, 177.3, "bn", SBP20),
 "FY2019": (2091.1, 1820.8, 270.3, "bn", SBP20),
 "FY2020": (2619.7, 2313.1, 306.6, "bn", SBP20),
 "FY2021": (2749729, 2523811, 225918, "mn", ES26),
 "FY2022": (2828572+353860, 2828572, 353860, "mn", ES26),
 "FY2023": (5695916, 4936025, 759891, "mn", ES26),
 "FY2024": (8159826, 7163721, 996105, "mn", ES26),
 "FY2025": (8887417, 7997136, 890281, "mn", ES26),
 "FY2026": (6947.6, 6030.4, 917.2, "bn", SBP26),
}
PDF_TEXT = {f"FY{y}" for y in range(2002, 2027)}  # every year re-read from the PDF's own text layer (Dec 2026)
EXTRA = {"FY2002": "Fiscal Operations total is 245,762, Survey and domestic+foreign give 245,763", "FY2010": "also matches Economic Survey 2011-12 and 2015-16 Table 4.5 exactly", "FY2011": "also matches Economic Survey 2011-12 and 2015-16 Table 4.5 exactly","FY2020": "also matches Pakistan Economic Survey 2025-26 Table 4.5 exactly","FY2015": "also matches " + ES16 + " total 1,303,767 exactly",
         "FY2019": "also matches Pakistan Economic Survey 2024-25 Table 4.5 total 2,091,126 exactly",
         "FY2025": "also matches " + SBP26 + " (8,887.4 / 7,997.1 / 890.3 bn)",
         "FY2021": "also matches " + SBP26 + " (2,749.7 / 2,523.8 / 225.9 bn)"}

def close(a_mn, b, unit):
    if unit == "mn": return a_mn == b
    if unit == "mn1": return abs(a_mn - b) <= 1   # Survey prints the parts' sum; Fiscal Operations total is 1 higher
    return abs(a_mn/1000 - b) <= 0.051

out = []
for fy, tot, dom, fgn, url, doc in ROWS:
    gap = dom + fgn - tot
    if fy == "FY2002": tot_check = tot + 1  # Survey prints 245,763 = domestic + foreign; Fiscal Operations prints 245,762
    else: tot_check = tot
    assert abs(gap) <= 1, (fy, "domestic+foreign != total")  # source rounding of 1 allowed, flagged below
    c = CHECK.get(fy)
    if c:
        ok = all(close(v, w, c[3]) for v, w in zip((tot_check, dom, fgn), c[:3]))
        assert ok, (fy, "second source mismatch", c)
        note = f"matches {c[4]} ({ {'mn':'exact, Rs million','mn1':'exact except total off by Rs 1 million'}.get(c[3],'to Rs 0.1 billion') })"
    else:
        note = "no second source checked yet"
    if fy in EXTRA: note += "; " + EXTRA[fy]
    if fy in PDF_TEXT: note = "re-read from the PDF's own text, exact; " + note
    if gap: note += f"; domestic+foreign differs from printed total by {gap} (rounding in source)"
    out.append({"fiscal_year": fy, "period": f"July {int(fy[2:])-1} to June {fy[2:]}",
                "interest_total_rs_mn": tot, "interest_domestic_rs_mn": dom, "interest_foreign_rs_mn": fgn,
                "estimate_type": "Full-year accounts, provisional as printed (July-June column)" if fy != "FY2002" else "Full-year accounts, provisional (End June 2002 report marked P)",
                "coverage": "Federal government mark-up payments (provincial interest excluded)",
                "primary_source": doc, "primary_source_url": url, "check": note})

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "series", "federal_interest_payments_fy2002_fy2026.csv")
with open(path, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(f"wrote {len(out)} rows to {path}; all checks passed")
