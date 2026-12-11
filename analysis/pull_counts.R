# Pull publication and trial-registry counts for each theory in data/queries.csv.
#
#   Rscript analysis/pull_counts.R            full pull (about 25 minutes, rate-limited)
#   Rscript analysis/pull_counts.R --totals   all-time totals only (quick check of the queries)
#
# Sources (public APIs, no key needed):
#   PubMed E-utilities esearch  https://www.ncbi.nlm.nih.gov/books/NBK25499/
#   ClinicalTrials.gov API v2   https://clinicaltrials.gov/data-api/api
#
# Writes to data/raw/:
#   pubmed_totals.csv   all-time records and randomized controlled trials per theory
#   pubmed_yearly.csv   records and RCTs per theory per publication year
#   pubmed_all.csv      all PubMed records per year (denominator for shares)
#   ctgov_totals.csv    registered studies per theory, all and interventional
#   ctgov_yearly.csv    registered studies per theory per study start year
#   pull_log.csv        when the pull ran
#
# Counts depend on the day they are pulled: databases grow and get re-indexed.
# Search terms match titles and abstracts ([tiab]) so every theory is searched
# the same way; MeSH headings were not used because several of these therapies
# have none, and the CBT heading nests DBT and ACT beneath it. A record can match
# more than one theory, so counts overlap and should not be summed.

suppressPackageStartupMessages({ library(data.table); library(jsonlite) })

YEARS_PM <- 1950:2025
YEARS_CT <- 2000:2025
# read.csv follows standard CSV quote escaping for the phrase searches; fread does not here.
q <- as.data.table(read.csv("data/queries.csv", stringsAsFactors = FALSE))
dir.create("data/raw", recursive = TRUE, showWarnings = FALSE)
totals_only <- "--totals" %in% commandArgs(TRUE)

get_json <- function(url, pause) {
  for (attempt in 1:5) {
    Sys.sleep(pause)
    res <- tryCatch(fromJSON(url), error = function(e) NULL)
    if (!is.null(res)) return(res)
    Sys.sleep(2 * attempt)
  }
  stop("Request failed after 5 attempts: ", url)
}

pubmed_count <- function(term) {
  url <- paste0("https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&rettype=count&retmode=json",
                "&tool=history-of-counseling-theories&term=", URLencode(term, reserved = TRUE))
  as.integer(get_json(url, 0.4)$esearchresult$count)
}

ctgov_count <- function(intr, extra = "") {
  url <- paste0("https://clinicaltrials.gov/api/v2/studies?countTotal=true&pageSize=1&fields=NCTId",
                "&query.intr=", URLencode(intr, reserved = TRUE), extra)
  as.integer(get_json(url, 1.3)$totalCount)
}

rct <- function(term) sprintf("(%s) AND randomized controlled trial[pt]", term)
in_year <- function(term, y) sprintf("(%s) AND %d[dp]", term, y)
ct_year <- function(y) paste0("&filter.advanced=", URLencode(sprintf("AREA[StartDate]RANGE[%d-01-01,%d-12-31]", y, y), reserved = TRUE))
ct_interventional <- paste0("&filter.advanced=", URLencode("AREA[StudyType]INTERVENTIONAL", reserved = TRUE))

stamp <- format(Sys.time(), "%Y-%m-%d %H:%M %Z")
message("PubMed totals")
pm_tot <- q[, .(records = pubmed_count(pubmed), rcts = pubmed_count(rct(pubmed))), by = .(slug, theory, family)]
fwrite(pm_tot, "data/raw/pubmed_totals.csv")
message("ClinicalTrials.gov totals")
ct_tot <- q[, .(studies = ctgov_count(ctgov), interventional = ctgov_count(ctgov, ct_interventional)), by = .(slug, theory, family)]
fwrite(ct_tot, "data/raw/ctgov_totals.csv")

if (!totals_only) {
  message("PubMed by year")
  pm_year <- q[, {
    message("  ", slug)
    .(year = YEARS_PM,
      records = vapply(YEARS_PM, function(y) pubmed_count(in_year(pubmed, y)), 1L),
      rcts = vapply(YEARS_PM, function(y) pubmed_count(in_year(rct(pubmed), y)), 1L))
  }, by = slug]
  fwrite(pm_year, "data/raw/pubmed_yearly.csv")
  pm_all <- data.table(year = YEARS_PM, records = vapply(YEARS_PM, function(y) pubmed_count(sprintf("%d[dp]", y)), 1L))
  fwrite(pm_all, "data/raw/pubmed_all.csv")
  message("ClinicalTrials.gov by start year")
  ct_year_dt <- q[, {
    message("  ", slug)
    .(year = YEARS_CT, studies = vapply(YEARS_CT, function(y) ctgov_count(ctgov, ct_year(y)), 1L))
  }, by = slug]
  fwrite(ct_year_dt, "data/raw/ctgov_yearly.csv")
}
fwrite(data.table(pulled = stamp, mode = if (totals_only) "totals" else "full"), "data/raw/pull_log.csv")
message("done ", stamp)
