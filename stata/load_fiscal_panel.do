* load_fiscal_panel.do  -  Pakistan Fiscal Panel FY2002-FY2026, version 1.1 (Sahih Data)
* Loads every CSV of this dataset, adds value and variable labels, saves a .dta for each,
* then opens the main table and runs a short example. Works in Stata 14 or later.
*
* Run it from the repository folder, from its stata/ folder, or from the folder that holds the CSVs
* (on Kaggle all files sit in one folder). Or set the folder yourself first:
*     global SAHIH_DATA "C:/path/to/the/csv/files"
* The .dta files are saved to the current folder unless you set  global SAHIH_OUT "path".
* Ready-made .dta files ship with the dataset, so you can also just  use  them.

version 14
clear all
set more off

local datadir "$SAHIH_DATA"
if "`datadir'" == "" {
    foreach d in "data" "../data" "." "/kaggle/input/pakistan-fiscal-panel-fy2002-fy2026" "/kaggle/input/datasets/faizan313354/pakistan-fiscal-panel-fy2002-fy2026" {
        if "`datadir'" == "" {
            capture confirm file "`d'/pakistan_fiscal_panel_fy2002_fy2026_long.csv"
            if !_rc local datadir "`d'"
        }
    }
}
if "`datadir'" == "" {
    display as error "Cannot find pakistan_fiscal_panel_fy2002_fy2026_long.csv. Set  global SAHIH_DATA  to the folder that holds the CSVs."
    exit 601
}
local outdir "$SAHIH_OUT"
if "`outdir'" == "" local outdir "."
display as text "Reading CSVs from: `datadir'"

* ---- pakistan_fiscal_panel_fy2002_fy2026_long.csv  ->  pakistan_fiscal_panel_fy2002_fy2026_long.dta
local f "`datadir'/pakistan_fiscal_panel_fy2002_fy2026_long.csv"
import delimited using "`f'", varnames(1) bindquotes(strict) encoding("utf-8") case(preserve) clear stringcols(1 2 3 5 6 7 8 9 10) numericcols(4)
label define series 1 `"Interest payments, total"' 2 `"Interest payments, domestic debt"' 3 `"Interest payments, foreign debt"' 4 `"NFC transfers to provinces"' 5 `"Education spending"', replace
generate byte _code = .
replace _code = 1 if series == `"Interest payments, total"'
replace _code = 2 if series == `"Interest payments, domestic debt"'
replace _code = 3 if series == `"Interest payments, foreign debt"'
replace _code = 4 if series == `"NFC transfers to provinces"'
replace _code = 5 if series == `"Education spending"'
assert !missing(_code) if series != ""
order _code, after(series)
drop series
rename _code series
label values series series
label define government 1 `"Federal"' 2 `"Punjab"' 3 `"Sindh"' 4 `"Khyber Pakhtunkhwa"' 5 `"Balochistan"' 6 `"All provinces"' 7 `"Pakistan (total)"', replace
generate byte _code = .
replace _code = 1 if government == `"Federal"'
replace _code = 2 if government == `"Punjab"'
replace _code = 3 if government == `"Sindh"'
replace _code = 4 if government == `"Khyber Pakhtunkhwa"'
replace _code = 5 if government == `"Balochistan"'
replace _code = 6 if government == `"All provinces"'
replace _code = 7 if government == `"Pakistan (total)"'
assert !missing(_code) if government != ""
order _code, after(government)
drop government
rename _code government
label values government government
generate int fy = real(substr(fiscal_year, 3, 4))
order fy, after(fiscal_year)
label variable series `"Series"'
label variable government `"Government"'
label variable fiscal_year `"Fiscal year (FY2002 = Jul 2001-Jun 2002)"'
label variable fy `"Fiscal year ending June (2002 = FY2002 = Jul 2001-Jun 2002)"'
label variable value `"Amount, Rs million, nominal"'
label variable unit `"Unit (always Rs million)"'
label variable source `"Publication and table the figure was read from"'
label variable source_url `"Address of the source publication"'
label variable second_source `"Independent publication confirming the figure, or the gap"'
label variable flag `"Data quality flag (blank = no known issue)"'
label variable note `"Coverage, NFC award in force, corrections"'
label data `"Pakistan fiscal panel FY2002-FY2026, long (Rs million) - Sahih Data v1.1"'
compress
save "`outdir'/pakistan_fiscal_panel_fy2002_fy2026_long.dta", replace

* ---- federal_interest_payments_fy2002_fy2026.csv  ->  federal_interest_payments_fy2002_fy2026.dta
local f "`datadir'/federal_interest_payments_fy2002_fy2026.csv"
capture confirm file "`datadir'/series/federal_interest_payments_fy2002_fy2026.csv"
if !_rc local f "`datadir'/series/federal_interest_payments_fy2002_fy2026.csv"
import delimited using "`f'", varnames(1) bindquotes(strict) encoding("utf-8") case(preserve) clear stringcols(1 2 6 7 8 9 10) numericcols(3 4 5)
generate int fy = real(substr(fiscal_year, 3, 4))
order fy, after(fiscal_year)
label variable fiscal_year `"Fiscal year (FY2002 = Jul 2001-Jun 2002)"'
label variable fy `"Fiscal year ending June (2002 = FY2002 = Jul 2001-Jun 2002)"'
label variable period `"Period covered"'
label variable interest_total_rs_mn `"Interest payments, total, Rs million"'
label variable interest_domestic_rs_mn `"Interest on domestic debt, Rs million"'
label variable interest_foreign_rs_mn `"Interest on foreign debt, Rs million"'
label variable estimate_type `"Provisional or final"'
label variable coverage `"Coverage of the figure"'
label variable primary_source `"Primary source publication"'
label variable primary_source_url `"Address of the primary source"'
label variable check `"Second source used to check the figure"'
label data `"Federal interest payments FY2002-FY2026, wide (Rs million) - Sahih Data v1.1"'
compress
save "`outdir'/federal_interest_payments_fy2002_fy2026.dta", replace

* ---- nfc_transfers_fy2002_fy2026.csv  ->  nfc_transfers_fy2002_fy2026.dta
local f "`datadir'/nfc_transfers_fy2002_fy2026.csv"
capture confirm file "`datadir'/series/nfc_transfers_fy2002_fy2026.csv"
if !_rc local f "`datadir'/series/nfc_transfers_fy2002_fy2026.csv"
import delimited using "`f'", varnames(1) bindquotes(strict) encoding("utf-8") case(preserve) clear stringcols(1 7 8 9 10 11) numericcols(2 3 4 5 6)
generate int fy = real(substr(fiscal_year, 3, 4))
order fy, after(fiscal_year)
label variable fiscal_year `"Fiscal year (FY2002 = Jul 2001-Jun 2002)"'
label variable fy `"Fiscal year ending June (2002 = FY2002 = Jul 2001-Jun 2002)"'
label variable nfc_total_rs_mn `"NFC transfers, all provinces, Rs million"'
label variable punjab_rs_mn `"NFC transfers to Punjab, Rs million"'
label variable sindh_rs_mn `"NFC transfers to Sindh, Rs million"'
label variable khyber_pakhtunkhwa_rs_mn `"NFC transfers to Khyber Pakhtunkhwa, Rs million"'
label variable balochistan_rs_mn `"NFC transfers to Balochistan, Rs million"'
label variable read_method `"How the figure was read"'
label variable source `"Source publication"'
label variable source_url `"Address of the source"'
label variable note `"Notes"'
label variable second_source `"Second source used to check the figure"'
label data `"NFC transfers to provinces FY2002-FY2026, wide (Rs million) - Sahih Data v1.1"'
compress
save "`outdir'/nfc_transfers_fy2002_fy2026.dta", replace

* ---- education_spending_fy2002_fy2026.csv  ->  education_spending_fy2002_fy2026.dta
local f "`datadir'/education_spending_fy2002_fy2026.csv"
capture confirm file "`datadir'/series/education_spending_fy2002_fy2026.csv"
if !_rc local f "`datadir'/series/education_spending_fy2002_fy2026.csv"
import delimited using "`f'", varnames(1) bindquotes(strict) encoding("utf-8") case(preserve) clear stringcols(1 8 9 10 11 12) numericcols(2 3 4 5 6 7)
generate int fy = real(substr(fiscal_year, 3, 4))
order fy, after(fiscal_year)
label variable fiscal_year `"Fiscal year (FY2002 = Jul 2001-Jun 2002)"'
label variable fy `"Fiscal year ending June (2002 = FY2002 = Jul 2001-Jun 2002)"'
label variable federal_rs_mn `"Federal education spending, Rs million"'
label variable punjab_rs_mn `"Punjab education spending, Rs million"'
label variable sindh_rs_mn `"Sindh education spending, Rs million"'
label variable khyber_pakhtunkhwa_rs_mn `"Khyber Pakhtunkhwa education spending, Rs million"'
label variable balochistan_rs_mn `"Balochistan education spending, Rs million"'
label variable pakistan_total_rs_mn `"Pakistan total education spending, Rs million"'
label variable estimate_type `"Type of estimate"'
label variable read_method `"How the figure was read"'
label variable source `"Source publication"'
label variable source_url `"Address of the source"'
label variable note `"Notes"'
label data `"Public education spending FY2002-FY2026, wide (Rs million) - Sahih Data v1.1"'
compress
save "`outdir'/education_spending_fy2002_fy2026.dta", replace

* ---- education_crosscheck_es_vs_pie.csv  ->  education_crosscheck_es_vs_pie.dta
local f "`datadir'/education_crosscheck_es_vs_pie.csv"
capture confirm file "`datadir'/series/education_crosscheck_es_vs_pie.csv"
if !_rc local f "`datadir'/series/education_crosscheck_es_vs_pie.csv"
import delimited using "`f'", varnames(1) bindquotes(strict) encoding("utf-8") case(preserve) clear stringcols(1 2 4 6 8) numericcols(3 5 7)
label define government 1 `"Federal"' 2 `"Punjab"' 3 `"Sindh"' 4 `"Khyber Pakhtunkhwa"' 5 `"Balochistan"', replace
generate byte _code = .
replace _code = 1 if government == `"federal"'
replace _code = 2 if government == `"punjab"'
replace _code = 3 if government == `"sindh"'
replace _code = 4 if government == `"khyber_pakhtunkhwa"'
replace _code = 5 if government == `"balochistan"'
assert !missing(_code) if government != ""
order _code, after(government)
drop government
rename _code government
label values government government
generate int fy = real(substr(fiscal_year, 3, 4))
order fy, after(fiscal_year)
label variable fiscal_year `"Fiscal year (FY2020 = Jul 2019-Jun 2020)"'
label variable fy `"Fiscal year ending June (2002 = FY2002 = Jul 2001-Jun 2002)"'
label variable government `"Government"'
label variable economic_survey_rs_mn `"Economic Survey figure, Rs million"'
label variable economic_survey_type `"Type of Economic Survey figure"'
label variable pie_rs_mn `"Pakistan Institute of Education (FABS) figure, Rs million"'
label variable pie_type `"Type of PIE figure"'
label variable survey_vs_pie_pct `"Survey minus PIE, % of PIE"'
label variable flag `"Flag"'
label data `"Education: Economic Survey vs FABS actuals FY2020-FY2026 - Sahih Data v1.1"'
compress
save "`outdir'/education_crosscheck_es_vs_pie.dta", replace

* ---- discrepancies.csv  ->  fiscal_panel_discrepancies.dta
local f "`datadir'/discrepancies.csv"
import delimited using "`f'", varnames(1) bindquotes(strict) encoding("utf-8") case(preserve) clear stringcols(1 2 3 4 5 6 7 8 9)
label variable series `"Series"'
label variable fiscal_year `"Fiscal year(s)"'
label variable where `"Government"'
label variable figure_a `"Figure(s) in source A"'
label variable source_a `"Source A"'
label variable figure_b `"Figure(s) in source B"'
label variable source_b `"Source B"'
label variable what_it_means `"What the difference means"'
label variable status `"Which figure the panel uses / status"'
label data `"Pakistan fiscal panel: where official sources disagree - Sahih Data v1.1"'
compress
save "`outdir'/fiscal_panel_discrepancies.dta", replace

* ======================================================================
* Example: main table
use "`outdir'/pakistan_fiscal_panel_fy2002_fy2026_long.dta", clear
describe, short
tabulate series government
tabulate flag, missing

* One panel unit per series and government, yearly
egen panel_id = group(series government), label
xtset panel_id fy

* Average yearly growth of federal interest payments, FY2002-FY2026 (log-linear trend)
generate ln_value = ln(value)
regress ln_value fy if series == 1 & government == 1
display as result "Federal interest payments grew about " %4.1f 100*(exp(_b[fy]) - 1) "% a year"

* Federal interest payments against NFC transfers to the provinces
preserve
keep if (series == 1 & government == 1) | (series == 4 & government == 6)
keep series fy value
reshape wide value, i(fy) j(series)
rename (value1 value4) (interest nfc)
generate interest_to_nfc = interest / nfc
format interest_to_nfc %4.2f
list fy interest nfc interest_to_nfc, noobs separator(0)
restore
