"""Build first-pass NFC transfer and provincial education tables (Rs million).

read_method:
  pdf_text  = read from the PDF's own text layer (PDFs downloaded from the publishers' websites, Dec 2026); exact
  web_text  = read from the online PDF through a web text tool; not yet checked digit by digit
Checks: provinces sum to the printed total (+/-1 for source rounding).
"""
import csv, os
FO = "https://www.finance.gov.pk/fiscal/"
PROV = ["punjab", "sindh", "khyber_pakhtunkhwa", "balochistan"]

# fiscal_year, total, [Punjab, Sindh, KP, Balochistan], read_method, source doc, url, note
NFC = [
 ("FY2002", 171466, [85465,50070,19223,16709], "pdf_text", "Fiscal Operations End June 2002 (provisional), provincial tables", FO+"maintable_jun_02.pdf", "1997 NFC award"),
 ("FY2003", 193242, [98064,55247,22737,17193], "pdf_text", "Fiscal Operations End June 2003, provincial tables", FO+"jul_jun_03.pdf", "1997 NFC award"),
 ("FY2004", 200633, [97691,63841,22623,16478], "pdf_text", "Fiscal Operations End June 2004, provincial tables", FO+"mar_june_2004.pdf", "1997 NFC award"),
 ("FY2005", 257355, [128711,79546,30604,18494], "pdf_text", "Fiscal Operations End June 2005, provincial tables", FO+"june_2005.pdf", "1997 NFC award"),
 ("FY2006", 300695, [148547,96319,35508,20320], "pdf_text", "Fiscal Operations End June 2006, provincial tables", FO+"june_2006.pdf", "1997 NFC award"),
 ("FY2007", 400129, [191504,131314,46038,31273], "pdf_text", "Fiscal Operations End June 2007, Tables 4, 6-9", FO+"FTJune2007.pdf", "2006 distribution order"),
 ("FY2008", 457418, [228009,142927,56474,30008], "pdf_text", "Fiscal Operations July-June 2008, Tables 4, 6-9", FO+"julytojune.pdf", "2006 distribution order"),
 ("FY2009", 525649, [265205,161615,65561,33268], "pdf_text", "Fiscal Operations July-June 2008-09, Tables 4, 6-9", FO+"July to june 2008-09.pdf", "2006 distribution order"),
 ("FY2010", 633452, [325064,188363,80075,39950], "pdf_text", "Fiscal Operations July-June 2009-10, Tables 4, 6-9", FO+"jul_june_2009_10.pdf", "2006 distribution order; last pre-7th NFC Award year"),
 ("FY2011", 999289, [460803,279865,157927,100694], "pdf_text", "Fiscal Operations July-June 2010-11, Tables 4, 6-9", FO+"jul_jun_11.pdf", "First 7th NFC Award year"),
 ("FY2012", 1089876, [518334,285238,178901,107403], "pdf_text", "Fiscal Operations July-June 2011-12, Tables 4, 6-9", FO+"jul_jun_2011_12.pdf", ""),
 ("FY2013", 1214984, [569317,320737,199608,125323], "pdf_text", "Fiscal Operations July-June 2012-13, Tables 4, 6-9", FO+"July_June_13.pdf", ""),
 ("FY2014", 1406280, [646265,383687,234402,141926], "pdf_text", "Fiscal Operations July-June 2013-14, Tables 4, 6-9", FO+"July_June_2013_14.pdf", ""),
 ("FY2015", 1538674, [726887,406150,250741,154896], "pdf_text", "Fiscal Operations July-June 2014-15, Tables 4, 6-9", FO+"July_June_2015.pdf", ""),
 ("FY2016", 1862162, [901453,488663,302054,169992], "pdf_text", "Fiscal Operations July-June 2015-16, Tables 4, 6-9", FO+"July_June_2015_16.pdf", ""),
 ("FY2017", 1965807, [928841,516867,315230,204869], "pdf_text", "Fiscal Operations July-June 2016-17, Tables 4, 6-9", FO+"July_June_2016_17.pdf", ""),
 ("FY2018", 2217429, [1078760,562271,363478,212920], "pdf_text", "Fiscal Operations July-June 2017-18, Tables 4, 6-9", FO+"July_June_2017_18.pdf", ""),
 ("FY2019", 2397762, [1167422,599735,393004,237601], "pdf_text", "Fiscal Operations July-June 2018-19, Tables 4, 6-9", FO+"July_June_2018_19.pdf", ""),
 ("FY2020", 2504002, [1197380,614017,401194,291411], "pdf_text", "Fiscal Operations July-June 2019-20, Tables 4, 6-9", FO+"July_June_2019_20.pdf", ""),
 ("FY2021", 2741903, [1344172,688425,446128,263177], "pdf_text", "Fiscal Operations July-June 2020-21, Tables 4, 6-9", FO+"July_Jun_2020_21.pdf", "Province labels confirmed from the PDF"),
 ("FY2022", 3589017, [1785695,902291,595963,305068], "pdf_text", "Fiscal Operations July-June 2021-22, Tables 4, 6-9", FO+"July_June_2021_22.pdf", ""),
 ("FY2023", 4223474, [2076634,1046475,698738,401628], "pdf_text", "Fiscal Operations July-June 2022-23, Tables 4, 6-9", FO+"July_June_2022_23.pdf", ""),
 ("FY2024", 5263627, [2572600,1316521,862905,511602], "pdf_text", "Fiscal Operations July-June 2023-24, Tables 4, 6-9", "https://finance.gov.pk/fiscal/July_June_2023_24.pdf", ""),
 ("FY2025", 6854016, [3326837,1704349,1102854,719976], "pdf_text", "Fiscal Operations July-June 2024-25, Tables 4, 6-9", "https://finance.gov.pk/fiscal/july_june_2024_25.pdf", ""),
 ("FY2026", 7668776, [3790034,1897504,1244514,736725], "pdf_text", "Fiscal Operations July-June 2025-26, Tables 4, 6-9", FO+"july_june_2025_26.pdf", "SBP bulletin Nov 2026 Table 10.2 prints Rs 7,688.8 billion (checked by hand); Finance Division PDF prints 7,668,776 and provinces sum to it, so the Finance Division figure is kept"),
]

# fiscal_year, federal, [P,S,KP,B], pakistan_total, read_method, source doc, url, note
ES = "https://finance.gov.pk/survey/"
EDU = [
 ("FY2002", 11541, [27472,14427,8890,3960], 66290, "pdf_text", "I-PRSP progress report Sep 2003, Annex 1 (2001-02 column)", "", "KP shown as NWFP; matches the FY2002 total in PRSP Annual Report 2004-05"),
 ("FY2003", 14800, [31712,15663,11929,4343], 78447, "pdf_text", "PRSP fourth quarter 2003-04 report, annex (2002-03 column)", "", "Revised up from 71,057 in the Sep 2003 report; matches PRSP Annual Report 2004-05 total"),
 ("FY2004", 17594, [44729,18196,11969,5209], 97697, "pdf_text", "PRSP Annual Report 2004-05, Annex 1 (2003-04 column)", "", "Revised from 97,959 in the fourth quarter 2003-04 report"),
 ("FY2005", 25412, [50581,20641,14397,5842], 116873, "pdf_text", "PRSP Annual Report 2004-05, Annex 1 (2004-05 column)", "", ""),
 ("FY2006", 33758, [55902, 27601, 18355, 6086], 141702, "derived", "PRSP Annual Report 2006-07: FY2007 levels divided by Table 4.5 % change", "", "Derived, not printed: each figure rounded from a 2-decimal % change, so it can be off by a few million; parts sum to 141,702 against the printed 141,702. The FY2006 annual report itself is a scanned image"),
 ("FY2007", 40840, [71353,23221,19447,7223], 162084, "pdf_text", "PRSP Annual Report 2007-08, Annex 1 (2006-07 column)", "", "Sindh fell 15.9% from FY2006 in the source"),
 ("FY2008", 42242, [76159,37452,24307,7496], 187656, "pdf_text", "PRSP Annual Report 2008-09, Annex 1 (2007-08 column)", "", "Revised from 182,646 in the 2007-08 report; matches Economic Survey 2014-15"),
 ("FY2009", 44407, [103979,48875,33641,9476], 240378, "pdf_text", "PRSP Annual Report 2008-09 and FY2009-10 annex (2008-09 column)", "", "Matches Economic Survey 2014-15"),
 ("FY2010", 46440, [107319,52955,40885,11926], 259525, "pdf_text", "PRSP Budgetary Expenditures FY2010-11 and FY2009-10 (provisional)", "", "Matches Economic Survey 2014-15 national total; the earlier FY2009-10 annex had Sindh at 15,173 and a total of 224,188"),
 ("FY2011", 59986, [143497,72295,26906,20127], 322811, "pdf_text", "Economic Survey 2015-16, Table 10.5", "", "Revised from the PRSP sheet (federal 59,821, Balochistan 19,815, total 322,334); KP drop from FY2010 is in both sources"),
 ("FY2012", 57799, [174052,68568,67684,25420], 393523, "pdf_text", "Revised PRSP Budgetary Expenditures FY2011-12 and FY2012-13", "", "Matches Economic Survey 2014-15 national total; the PRSP progress report 2011-12 had a provisional 432,121"),
 ("FY2013", 71713, [196086,98425,84458,29171], 479853, "pdf_text", "Revised PRSP Budgetary Expenditures FY2011-12 and FY2012-13", "", "KP revised from 45,512 in the provisional sheet; matches Economic Survey 2014-15"),
 ("FY2014", 87051, [218041,105913,89704,36889], 537598, "web_text", "Economic Survey 2017-18, Table 10.5", "https://www.finance.gov.pk/survey/chapters_18/10-Education.pdf", "Punjab and Sindh use current + development; the printed totals (218,038 and 106,093) don't match their own parts (checked by hand in Survey 2017-18; Survey 2015-16 shows the same error, and its current and development columns add to the national totals)"),
 ("FY2015", 102022, [227090,117122,111711,41102], 599047, "web_text", "Economic Survey 2017-18, Table 10.5", "https://www.finance.gov.pk/survey/chapters_18/10-Education.pdf", ""),
 ("FY2016", 119161, [251471,135008,112231,45485], 663356, "web_text", "Economic Survey 2020-21, Table 10.6", "https://www.finance.gov.pk/survey/chapters_21/10-Education.pdf", "Same in Survey 2017-18"),
 ("FY2017", 108029, [260642,146732,136121,47698], 699222, "web_text", "Economic Survey 2020-21, Table 10.6", "https://www.finance.gov.pk/survey/chapters_21/10-Education.pdf", "Same in Survey 2017-18"),
 ("FY2018", 126923, [340803,166003,142643,52780], 829152, "web_text", "Economic Survey 2020-21, Table 10.6", "https://www.finance.gov.pk/survey/chapters_21/10-Education.pdf", ""),
 ("FY2019", 125567, [371815,162602,152711,55327], 868022, "web_text", "Economic Survey 2024-25, Table 10.5", ES+"chapter_25/10_Education.pdf", "Same in Survey 2020-21"),
 ("FY2020", 114566, [372940,170455,181301,61751], 901013, "web_text", "Economic Survey 2025-26, Table 10.6", ES+"chapter_26/10_Education.pdf", "Survey 2020-21 had provisional Punjab 217,994, KP 46,249"),
 ("FY2021", 96620, [381424,194256,64066,65860], 802226, "web_text", "Economic Survey 2025-26, Table 10.6", ES+"chapter_26/10_Education.pdf", "KP value looks wrong"),
 ("FY2022", 57855, [435799,220826,310626,76548], 1101654, "web_text", "Economic Survey 2025-26, Table 10.6", ES+"chapter_26/10_Education.pdf", "Federal value looks low"),
 ("FY2023", 149043, [492728,263557,253894,91833], 1251055, "web_text", "Economic Survey 2025-26, Table 10.6", ES+"chapter_26/10_Education.pdf", ""),
 ("FY2024", 159302, [564672,328718,321413,103167], 1477272, "pdf_text", "Pakistan Institute of Education, Public Financing in Education 2025-26, Table 1 (FABS actual expenditure)", "", "Different source: FABS accounts, not PRSP. Missing from Economic Survey 2024-25 and 2025-26. Federal = HEC plus Islamabad schools. Pakistan total here = federal + 4 provinces (excludes AJK and GB)"),
 ("FY2025", 183186, [177985,369139,94786,136933], 962029, "web_text", "Economic Survey 2025-26, Table 10.6", ES+"chapter_26/10_Education.pdf", "Punjab below Sindh looks wrong; KP marked P"),
 ("FY2026", 46272, [175766,105482,23990,4990], 356499, "web_text", "Economic Survey 2025-26, Table 10.6", ES+"chapter_26/10_Education.pdf", "July-March only, provisional"),
]
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "series")

rows = []

# Second source: SBP Annual Report Statistical Supplement (Rs billion, 1 decimal): total = Table 4.2 "Transfer to Provinces",
# provinces = Table 4.5 "Provincial Share in Federal Revenue". Match = every figure within Rs 0.05 billion.
SBP2223 = "SBP Statistical Supplement 2022-23, Tables 4.2, 4.4, 4.5"
SBP24 = "SBP Statistical Supplement FY24, Tables 4.2, 4.5"
SBP14 = "SBP Annual Report FY14, statistical tables (federal receipts; provincial operations)"
SBP18 = "SBP Annual Report FY18, statistical tables (federal receipts; provincial operations)"
NFC_CHECK = {
 "FY2011": ((999.3,460.8,279.9,157.9,100.7), SBP14),
 "FY2012": ((1089.9,518.3,285.2,178.9,107.4), SBP14),
 "FY2013": ((1215.0,569.3,320.7,199.6,125.3), SBP14),
 "FY2014": ((1406.3,646.3,383.7,234.4,141.9), SBP18),
 "FY2015": ((1538.7,726.9,406.2,250.7,154.9), SBP18),
 "FY2016": ((1862.2,901.5,488.7,302.1,170.0), SBP18),
 "FY2017": ((1965.8,928.8,516.9,315.2,204.9), SBP18),
 "FY2018": ((2217.4,1078.8,562.3,363.5,212.9), SBP18),
 "FY2019": ((2397.8,1167.4,599.7,393.0,237.6), SBP2223),
 "FY2020": ((2504.0,1197.4,614.0,401.2,291.4), SBP2223),
 "FY2021": ((2741.9,1344.2,688.4,446.1,263.2), SBP2223),
 "FY2022": ((3589.0,1785.7,902.3,596.0,305.1), SBP2223),
 "FY2023": ((4223.5,2076.6,1046.5,698.7,401.6), SBP2223),
 "FY2024": ((5263.6,2572.6,1316.5,862.9,511.6), SBP24),
 "FY2025": ((6854.0,3326.8,1704.3,1102.9,720.0), "SBP Statistical Supplement FY25 (provisional), Tables 4.2 and 4.5"),
}
# Total only: Economic Survey Table 4.8 "Share in Federal Taxes" (Rs billion). Same ministry, built from Fiscal Operations,
# so a consistency check rather than an independent source.
ES_TOT = {"FY2009": (525.6, "2014-15"), "FY2010": (633.5, "2014-15"), "FY2011": (999.3, "2014-15"), "FY2012": (1089.9, "2014-15"),
          "FY2013": (1215.0, "2014-15"), "FY2014": (1406.3, "2014-15"), "FY2015": (1538.7, "2018-19"), "FY2016": (1862.2, "2018-19"),
          "FY2017": (1965.8, "2018-19"), "FY2018": (2217.4, "2018-19")}
NFC_NOTE = {
 "FY2004": "SBP Annual Report FY04, Table 4.5 has only the revised estimate (211.4 billion), not final accounts; no second source for the actual",
 "FY2002": "total matches SBP Annual Report FY04, Table 4.5 (171.5 billion); provinces not second-sourced",
 "FY2003": "SBP Annual Report FY04, Table 4.5 prints 192.8 billion (0.2% lower, likely revised estimate); provinces not second-sourced",
 "FY2005": "total matches SBP Annual Report FY07, Table 4.6 (257.4 billion, taken from Finance Division); provinces not second-sourced",
 "FY2006": "total matches SBP Annual Report FY07, Table 4.6 (300.7 billion, taken from Finance Division); provinces not second-sourced",
 "FY2007": "total matches SBP Annual Report FY07, Table 4.6 (400.1 billion); SBP FY10 provincial tables use a narrower budget-statement measure, see discrepancies.csv",
 "FY2008": "SBP FY10/FY11 provincial tables use a narrower budget-statement measure, see discrepancies.csv","FY2026": "SBP Monthly Statistical Bulletin Nov 2026, Table 10.2 prints 7,688.8 billion (Rs 20 billion higher); Finance Division kept because provinces sum to it"}
def second(fy, tot, p):
    if fy in NFC_CHECK:
        vals, src = NFC_CHECK[fy]
        ok = all(abs(a/1000 - b) <= 0.051 for a, b in zip([tot]+list(p), vals))
        assert ok, f"{fy} differs from {src}"
        return "matches " + src
    if fy in ES_TOT:
        v, ed = ES_TOT[fy]; assert abs(tot/1000 - v) <= 0.051, fy
        return f"total matches Economic Survey {ed}, Table 4.8 (built from Fiscal Operations, so not independent); provinces not second-sourced"
    return NFC_NOTE.get(fy, "no second source checked yet")
for fy, tot, p, how, doc, url, note in NFC:
    if None not in p:
        gap = sum(p) - tot; assert abs(gap) <= 1, (fy, gap)
        if gap: note = (note + "; " if note else "") + f"provinces sum to total {gap:+d} (rounding)"
    rows.append({"fiscal_year": fy, "nfc_total_rs_mn": tot, **{f"{k}_rs_mn": v for k, v in zip(PROV, p)},
                 "read_method": how, "source": doc, "source_url": url, "note": note,
                 "second_source": second(fy, tot, p)})
with open(os.path.join(here, "nfc_transfers_fy2002_fy2026.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

rows = []
for fy, fed, p, tot, how, doc, url, note in EDU:
    if tot is not None:
        gap = fed + sum(p) - tot
        if how == "pdf_text": assert abs(gap) <= 1, (fy, gap)
        if how == "derived": gap = 0
        if abs(gap) > 1: note = (note + "; " if note else "") + f"federal + provinces differ from printed total by {gap:+,d}; check the PDF"
    rows.append({"fiscal_year": fy, "federal_rs_mn": fed, **{f"{k}_rs_mn": v for k, v in zip(PROV, p)},
                 "pakistan_total_rs_mn": tot, "estimate_type": ("FABS actual expenditure" if fy == "FY2024" else "PRSP budgetary expenditure (provisional accounts)") if tot else "",
                 "read_method": how, "source": doc, "source_url": url, "note": note})
with open(os.path.join(here, "education_spending_fy2002_fy2026.csv"), "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
print("wrote nfc_transfers_fy2002_fy2026.csv and education_spending_fy2002_fy2026.csv; PDF-read rows passed the sum check, other mismatches are flagged in the note column")
