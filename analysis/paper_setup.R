# Data and helpers for paper.qmd. Sourced from the abstract, which knitr
# evaluates before any chunk, so inline numbers there have what they need.
library(data.table)
res <- function(f) fread(file.path("results", f))
vol <- res("research_volume.csv")
yr <- res("yearly.csv")
hl <- res("headline_effects.csv")
lin <- res("lineage.csv")
sm <- res("summary.csv")
ctx_dt <- fread("data/literature/context.csv")

fmt <- function(x) format(x, big.mark = ",", scientific = FALSE)
one <- function(x) { stopifnot(length(x) == 1); x }
v <- function(id, col) one(vol[slug == id][[col]])
s <- function(k) one(sm[key == k, value])
ctx <- function(i) one(ctx_dt[id == i, value])
eff <- function(id, r, what = "estimate") {
  x <- hl[slug == id & role == r][[what]]
  stopifnot(length(x) == 1)
  formatC(x, format = "f", digits = 2)
}
n_theories <- nrow(vol)
least <- vol[tier == "Least researched"]
max_least_rcts <- least[, max(rcts)]
words <- c("None", "One", "Two", "Three", "Four", "Five", "Six", "Seven")
least_older_than_cbt <- words[sum(least$founded < v("cbt", "founded")) + 1]
n_least_word <- tolower(words[nrow(least) + 1])
# Theory names in running text: lowercase unless the name starts with a proper noun.
proper <- c("bowen", "gestalt", "adlerian", "jungian")
in_text <- function(slugs) {
  nm <- vol[match(slugs, slug), theory]
  ifelse(slugs %in% proper, nm, paste0(tolower(substr(nm, 1, 1)), substr(nm, 2, nchar(nm))))
}
and_list <- function(x) if (length(x) < 2) x else paste0(paste(head(x, -1), collapse = ", "), ", and ", tail(x, 1))
r2 <- function(k) formatC(as.numeric(s(k)), format = "f", digits = 2)
sparse <- vol[slug %in% c("jungian", "adlerian", "gestalt", "bowen")]
pulled <- s("pulled")

# ---- Citation keys -------------------------------------------------------------
# Every source whose numbers or works appear in the paper must be in its reference
# list. Sources with a DOI map to keys through data/literature/citation_keys.csv
# (written by analysis/build_references.py); sources without one (books) are matched
# by first-author surname and year against the keys in references.bib. A row that
# matches nothing stops the render, so new data cannot enter the paper uncited.
bib_keys <- sub("^@\\w+\\{([^,]+),.*", "\\1", grep("^@", readLines("references.bib", warn = FALSE), value = TRUE))
doi_keys <- fread("data/literature/citation_keys.csv")[, doi := tolower(doi)]
doi_of <- function(x) {
  m <- regexpr("10\\.[0-9]{4,9}/[^[:space:];,|]+", x)
  out <- rep(NA_character_, length(x))
  out[!is.na(m) & m > 0] <- tolower(sub("[.)]$", "", regmatches(x, m)))
  out
}
key_from_citation <- function(cit) vapply(cit, function(x) {
  if (is.na(x) || !nzchar(x)) return(NA_character_)
  sur <- sub(",.*", "", x)
  sur <- tail(strsplit(sur, " ")[[1]], 1)
  sur <- gsub("[^a-z]", "", tolower(iconv(sur, "UTF-8", "ASCII//TRANSLIT")))
  yr <- sub("^[^(]*\\(([0-9]{4})[a-z]?\\).*$", "\\1", x)
  hit <- bib_keys[startsWith(bib_keys, paste0(sur, yr))]
  if (length(hit) == 1) hit else NA_character_
}, "", USE.NAMES = FALSE)
cite_key <- function(doi, citation) {
  k <- doi_keys$key[match(doi_of(doi), doi_keys$doi)]
  fifelse(is.na(k), key_from_citation(citation), k)
}
hl[, key := cite_key(doi, citation)]
lin[, key := key_from_citation(citation)]
stopifnot("headline effect without a reference" = all(!is.na(hl$key) | (is.na(hl$doi) | hl$doi == "") & (is.na(hl$citation) | hl$citation == "")),
          "founding work without a reference" = all(!is.na(lin$key)))
hist_dt <- rbindlist(lapply(Sys.glob("data/literature/history_*.csv"), fread), fill = TRUE)
# Works named in the lineage table besides the main citation (for example Bowen's
# 1966 paper) are listed by DOI in the history tables' source column.
extra_keys <- doi_keys$key[match(doi_of(hist_dt$pmid_or_doi_or_url), doi_keys$doi)]
nocite_keys <- unique(na.omit(c(hl$key, lin$key, extra_keys, key_from_citation(hist_dt$citation_apa))))
nocite <- paste0("@", nocite_keys, collapse = ", ")
cite_cell <- function(k) fifelse(is.na(k), "–", paste0("@", k))
