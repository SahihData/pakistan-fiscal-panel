"""Compare Economic Survey (PRSP) education spending with the Pakistan Institute of Education's
Public Financing in Education 2025-26, Table 1 (FABS actuals FY2020-FY2024, budget allocations FY2025-FY2026).
Rs million. Writes education_crosscheck_es_vs_pie.csv."""
import csv, os
PROV = ["federal", "punjab", "sindh", "khyber_pakhtunkhwa", "balochistan"]
ES = {  # Economic Survey 2025-26 Table 10.6 (FY2020-23, FY2025, FY2026 Jul-Mar)
 "FY2020": [114566,372940,170455,181301,61751], "FY2021": [96620,381424,194256,64066,65860],
 "FY2022": [57855,435799,220826,310626,76548], "FY2023": [149043,492728,263557,253894,91833],
 "FY2024": [None]*5, "FY2025": [183186,177985,369139,94786,136933], "FY2026": [46272,175766,105482,23990,4990]}
PIE = {  # PIE Table 1
 "FY2020": [115690,364944,169252,164413,42426], "FY2021": [124581,369522,193701,205346,63295],
 "FY2022": [125167,426008,222885,231468,73852], "FY2023": [146938,491817,260284,253101,84930],
 "FY2024": [159302,564672,328718,321413,103167], "FY2025": [191650,673315,507577,349674,161625],
 "FY2026": [168507,811079,654174,397166,157348]}
rows = []
for fy in ES:
    pie_type = "FABS actual" if fy <= "FY2024" else "ABS budget allocation"
    es_type = {"FY2025": "PRSP, full year", "FY2026": "PRSP, July-March only"}.get(fy, "PRSP provisional accounts")
    for g, e, p in zip(PROV, ES[fy], PIE[fy]):
        gap = None if e is None else round(100 * (e - p) / p, 1)
        flag = "" if gap is None or abs(gap) <= 10 or fy >= "FY2025" else "Economic Survey differs from FABS by more than 10%"
        rows.append({"fiscal_year": fy, "government": g, "economic_survey_rs_mn": e, "economic_survey_type": es_type if e else "missing",
                     "pie_rs_mn": p, "pie_type": pie_type, "survey_vs_pie_pct": gap, "flag": flag})
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "series", "education_crosscheck_es_vs_pie.csv")
with open(out, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
for r in rows:
    if r["fiscal_year"] <= "FY2023": print(r["fiscal_year"], r["government"], r["survey_vs_pie_pct"], r["flag"])
