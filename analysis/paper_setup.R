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
