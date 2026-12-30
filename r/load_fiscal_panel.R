# load_fiscal_panel.R  -  Pakistan Fiscal Panel FY2002-FY2026, version 1.1 (Sahih Data)
# Loads every CSV of this dataset with readr, turns coded columns into labelled factors,
# adds a numeric fiscal year (fy) and column labels, then runs a short example.
# Needs R 4.0+ and the readr package (install.packages("readr")). haven is optional:
# with it, the script also shows how to read the ready-made Stata .dta files.
#
# Run it from the repository folder, its r/ folder, or the folder that holds the CSVs
# (on Kaggle all files sit in one folder), or set SAHIH_DATA first:
#     Sys.setenv(SAHIH_DATA = "C:/path/to/the/csv/files")

suppressPackageStartupMessages(library(readr))

find_data_dir <- function() {
  env <- Sys.getenv("SAHIH_DATA")
  if (nzchar(env)) return(env)
  for (d in c("data", "../data", ".", "/kaggle/input/pakistan-fiscal-panel-fy2002-fy2026", "/kaggle/input/datasets/faizan313354/pakistan-fiscal-panel-fy2002-fy2026")) {
    if (file.exists(file.path(d, "pakistan_fiscal_panel_fy2002_fy2026_long.csv"))) return(d)
  }
  stop("Cannot find pakistan_fiscal_panel_fy2002_fy2026_long.csv. Set Sys.setenv(SAHIH_DATA = ...) to the folder that holds the CSVs.")
}
data_dir <- find_data_dir()
csv_path <- function(file, sub = "") {
  p <- file.path(data_dir, sub, file)
  if (nzchar(sub) && file.exists(p)) p else file.path(data_dir, file)
}
add_fy <- function(df) {
  if ("fiscal_year" %in% names(df) && all(grepl("^FY[0-9]{4}$", df$fiscal_year))) {
    pos <- match("fiscal_year", names(df))
    df$fy <- as.integer(substr(df$fiscal_year, 3, 6))
    attr(df$fy, "label") <- "Fiscal year ending June (2002 = FY2002 = Jul 2001-Jun 2002)"
    df <- df[, append(setdiff(names(df), "fy"), "fy", after = pos)]
  }
  df
}
set_labels <- function(df, labels) {
  for (v in names(labels)) attr(df[[v]], "label") <- labels[[v]]
  df
}

sahih <- list()

# ---- pakistan_fiscal_panel_fy2002_fy2026_long.csv
df <- read_csv(csv_path("pakistan_fiscal_panel_fy2002_fy2026_long.csv", ""), col_types = "cccdcccccc", na = "", progress = FALSE)
df$series <- factor(df$series, levels = c("Interest payments, total", "Interest payments, domestic debt", "Interest payments, foreign debt", "NFC transfers to provinces", "Education spending"),
                 labels = c("Interest payments, total", "Interest payments, domestic debt", "Interest payments, foreign debt", "NFC transfers to provinces", "Education spending"))
stopifnot(!anyNA(df$series))
df$government <- factor(df$government, levels = c("Federal", "Punjab", "Sindh", "Khyber Pakhtunkhwa", "Balochistan", "All provinces", "Pakistan (total)"),
                 labels = c("Federal", "Punjab", "Sindh", "Khyber Pakhtunkhwa", "Balochistan", "All provinces", "Pakistan (total)"))
stopifnot(!anyNA(df$government))
df <- add_fy(df)
df <- set_labels(df, list(series = "Series", government = "Government", fiscal_year = "Fiscal year (FY2002 = Jul 2001-Jun 2002)", value = "Amount, Rs million, nominal", unit = "Unit (always Rs million)", source = "Publication and table the figure was read from", source_url = "Address of the source publication", second_source = "Independent publication confirming the figure, or the gap", flag = "Data quality flag (blank = no known issue)", note = "Coverage, NFC award in force, corrections"))
sahih$pakistan_fiscal_panel_fy2002_fy2026_long <- df

# ---- federal_interest_payments_fy2002_fy2026.csv
df <- read_csv(csv_path("federal_interest_payments_fy2002_fy2026.csv", "series"), col_types = "ccdddccccc", na = "", progress = FALSE)
df <- add_fy(df)
df <- set_labels(df, list(fiscal_year = "Fiscal year (FY2002 = Jul 2001-Jun 2002)", period = "Period covered", interest_total_rs_mn = "Interest payments, total, Rs million", interest_domestic_rs_mn = "Interest on domestic debt, Rs million", interest_foreign_rs_mn = "Interest on foreign debt, Rs million", estimate_type = "Provisional or final", coverage = "Coverage of the figure", primary_source = "Primary source publication", primary_source_url = "Address of the primary source", check = "Second source used to check the figure"))
sahih$federal_interest_payments_fy2002_fy2026 <- df

# ---- nfc_transfers_fy2002_fy2026.csv
df <- read_csv(csv_path("nfc_transfers_fy2002_fy2026.csv", "series"), col_types = "cdddddccccc", na = "", progress = FALSE)
df <- add_fy(df)
df <- set_labels(df, list(fiscal_year = "Fiscal year (FY2002 = Jul 2001-Jun 2002)", nfc_total_rs_mn = "NFC transfers, all provinces, Rs million", punjab_rs_mn = "NFC transfers to Punjab, Rs million", sindh_rs_mn = "NFC transfers to Sindh, Rs million", khyber_pakhtunkhwa_rs_mn = "NFC transfers to Khyber Pakhtunkhwa, Rs million", balochistan_rs_mn = "NFC transfers to Balochistan, Rs million", read_method = "How the figure was read", source = "Source publication", source_url = "Address of the source", note = "Notes", second_source = "Second source used to check the figure"))
sahih$nfc_transfers_fy2002_fy2026 <- df

# ---- education_spending_fy2002_fy2026.csv
df <- read_csv(csv_path("education_spending_fy2002_fy2026.csv", "series"), col_types = "cddddddccccc", na = "", progress = FALSE)
df <- add_fy(df)
df <- set_labels(df, list(fiscal_year = "Fiscal year (FY2002 = Jul 2001-Jun 2002)", federal_rs_mn = "Federal education spending, Rs million", punjab_rs_mn = "Punjab education spending, Rs million", sindh_rs_mn = "Sindh education spending, Rs million", khyber_pakhtunkhwa_rs_mn = "Khyber Pakhtunkhwa education spending, Rs million", balochistan_rs_mn = "Balochistan education spending, Rs million", pakistan_total_rs_mn = "Pakistan total education spending, Rs million", estimate_type = "Type of estimate", read_method = "How the figure was read", source = "Source publication", source_url = "Address of the source", note = "Notes"))
sahih$education_spending_fy2002_fy2026 <- df

# ---- education_crosscheck_es_vs_pie.csv
df <- read_csv(csv_path("education_crosscheck_es_vs_pie.csv", "series"), col_types = "ccdcdcdc", na = "", progress = FALSE)
df$government <- factor(df$government, levels = c("federal", "punjab", "sindh", "khyber_pakhtunkhwa", "balochistan"),
                 labels = c("Federal", "Punjab", "Sindh", "Khyber Pakhtunkhwa", "Balochistan"))
stopifnot(!anyNA(df$government))
df <- add_fy(df)
df <- set_labels(df, list(fiscal_year = "Fiscal year (FY2020 = Jul 2019-Jun 2020)", government = "Government", economic_survey_rs_mn = "Economic Survey figure, Rs million", economic_survey_type = "Type of Economic Survey figure", pie_rs_mn = "Pakistan Institute of Education (FABS) figure, Rs million", pie_type = "Type of PIE figure", survey_vs_pie_pct = "Survey minus PIE, % of PIE", flag = "Flag"))
sahih$education_crosscheck_es_vs_pie <- df

# ---- discrepancies.csv
df <- read_csv(csv_path("discrepancies.csv", ""), col_types = "ccccccccc", na = "", progress = FALSE)
df <- add_fy(df)
df <- set_labels(df, list(series = "Series", fiscal_year = "Fiscal year(s)", where = "Government", figure_a = "Figure(s) in source A", source_a = "Source A", figure_b = "Figure(s) in source B", source_b = "Source B", what_it_means = "What the difference means", status = "Which figure the panel uses / status"))
sahih$fiscal_panel_discrepancies <- df

# ======================================================================
# Example: main table
p <- sahih$pakistan_fiscal_panel_fy2002_fy2026_long
print(table(p$series, p$government))

# Average yearly growth of federal interest payments, FY2002-FY2026 (log-linear trend)
interest <- subset(p, series == "Interest payments, total" & government == "Federal")
fit <- lm(log(value) ~ fy, data = interest)
print(summary(fit)$coefficients)
cat(sprintf("Federal interest payments grew about %.1f%% a year\n", 100 * (exp(coef(fit)[["fy"]]) - 1)))

# Federal interest payments against NFC transfers to the provinces
nfc <- subset(p, series == "NFC transfers to provinces" & government == "All provinces")
both <- merge(interest[, c("fy", "value")], nfc[, c("fy", "value")], by = "fy", suffixes = c("_interest", "_nfc"))
both$interest_to_nfc <- round(both$value_interest / both$value_nfc, 2)
print(as.data.frame(both), row.names = FALSE)

# ---- Optional: the same table from the ready-made Stata file (needs haven)
if (requireNamespace("haven", quietly = TRUE)) {
  dta <- Filter(file.exists, file.path(c("stata", "../stata", ".", data_dir, file.path(data_dir, "..", "stata")), "pakistan_fiscal_panel_fy2002_fy2026_long.dta"))
  if (length(dta) > 0) {
    d <- haven::read_dta(dta[1])
    d$series <- haven::as_factor(d$series)
    stopifnot(nrow(d) == nrow(sahih$pakistan_fiscal_panel_fy2002_fy2026_long))
    cat("Read", dta[1], "-", nrow(d), "rows\n")
  }
}
