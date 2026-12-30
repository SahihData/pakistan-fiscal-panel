# Changelog

## 1.1 (30 December 2026)

Stata and R files. No figures changed.

- `stata/`: every table as a .dta file (Stata 14 or later) with variable labels, value labels for series and government, and a numeric fiscal year `fy`.
- `stata/load_fiscal_panel.do`: builds the .dta files from the CSVs with all labels and runs a short example.
- `r/load_fiscal_panel.R`: loads every CSV with readr, adds factors, labels and `fy`, and runs the same example.
- README: new section "Using it in Stata or R".

## 1.0 (30 December 2026)

First public release.

- Federal interest payments (total, domestic, foreign), FY2002-FY2026.
- NFC transfers to provinces (total and four provinces), FY2002-FY2026.
- Public education spending (federal, four provinces, Pakistan total), FY2002-FY2026.
- 350-row long panel with source, second source, flag and note per row; Excel workbook; discrepancies log (14 cases); Economic Survey against FABS cross-check for education.
- Added the flag `partial year (July-March)` to education FY2026, which was previously stated only in the note.
