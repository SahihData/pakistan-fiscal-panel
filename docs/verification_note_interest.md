# Verification note: federal interest payments, FY2002-FY2026

Dataset: data/series/federal_interest_payments_fy2002_fy2026.csv (Rs million). Built by scripts/build_interest_table.py on 29 Dec 2026.

## What the figures are
- Federal government mark-up (interest) payments, total, domestic and foreign.
- Full-year July-June accounts as printed in each year's Finance Division "Pakistan Fiscal Operations" report.
  Every one of those reports is marked "Provisional"; no later "final accounts" figure was used.
- Not budget or revised estimates. Provincial interest is excluded (the Fiscal Operations "Mark-up Payments"
  line equals the federal figure; the Economic Survey 2015-16 annex shows provincial mark-up separately,
  e.g. Rs 12,930 million in FY2015).

## How each figure was checked
- Every year FY2002-FY2026 was re-read from the text layer of the Fiscal Operations PDFs downloaded from finance.gov.pk (Dec 2026).
  The earlier web-tool readings for FY2010-FY2022 all matched exactly.
- Check 1: domestic + foreign = total. Holds exactly except FY2002, FY2004 and FY2026, which differ by Rs 1 million (rounding in the source).
- Check 2: every total, domestic and foreign figure matches a separate publication:
  - FY2002-FY2003: Economic Survey 2009-10 public finance annex (FY2002 total there is 245,763, the sum of its parts).
  - FY2004-FY2009: Economic Survey 2011-12, Table 4.5 Debt Servicing (exact; FY2004 total off by Rs 1 million).
  - FY2010-FY2012: SBP Monthly Statistical Bulletin, June 2015 (Rs billion, 1 decimal).
  - FY2013-FY2015: SBP Monthly Statistical Bulletin, January 2018 (Rs billion, 1 decimal). FY2015 also matches the
    Economic Survey 2015-16 annex exactly.
  - FY2016-FY2020: SBP Monthly Statistical Bulletin, December 2020 (Rs billion, 1 decimal). FY2019 also matches the
    Economic Survey 2024-25 Table 4.5 exactly.
  - FY2021-FY2025: Pakistan Economic Survey 2025-26, Table 4.5 (Rs million, exact).
  - FY2026: SBP Monthly Statistical Bulletin, November 2026, Table 10.3 (Rs billion, 1 decimal); the Jul-Mar FY2026
    figure in the Economic Survey 2025-26 also matches the Fiscal Operations Jul-Mar column.
- A Rs-billion match confirms a figure to within Rs 100 million, not to the last digit. Years confirmed only to
  that level: FY2010-FY2014, FY2016-FY2018 and FY2026. All of them are also exact against their own PDF.

## Not checked
- Economic Survey 2007-08 and 2008-09 print a different, older federal interest series for FY2002-FY2008 (see discrepancies.csv). The panel follows Fiscal Operations, which later Surveys also follow.
- FY2002 comes from the End June 2002 report, which is marked provisional.
- No figure was checked against the Controller General of Accounts' audited annual accounts.
- Whether later Fiscal Operations reports revised earlier years beyond Rs 0.1 billion was not checked
  systematically; the SBP bulletins (published years later) show no revisions at that level.
