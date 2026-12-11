# Build the results tables from the raw counts and the verified literature.
#
#   Rscript analysis/summarize.R
#
# Inputs:
#   data/queries.csv                    theories, families, search terms
#   data/raw/*.csv                      counts from analysis/pull_counts.R
#   data/literature/effects_*.csv       meta-analytic effects, each with a verbatim source quote
#   data/literature/history_*.csv       founders, founding works, and lineage
#   data/literature/context.csv         practitioner surveys, common factors, milestones
#   data/literature/headline.csv        which effect is reported for each theory, and sign handling
#
# Outputs in results/ (read by paper.qmd and the README graphics):
#   research_volume.csv   one row per theory: publications, RCTs, registered trials, growth, founding year, tier
#   yearly.csv            publications and RCTs per theory per year, and per 100,000 PubMed records
#   ctgov_yearly.csv      registered studies per theory per start year
#   headline_effects.csv  one or two effects per theory, oriented so positive favors the therapy
#   lineage.csv           founders, founding works, years, and which theories each drew from
#   orientation.csv, common_factors.csv, milestones.csv   context tables
#   summary.csv           single numbers quoted in the text
#
# Everything here is arithmetic on the inputs. Counts overlap across theories (one
# paper can match two searches), so totals across theories are never summed.

suppressPackageStartupMessages(library(data.table))
dir.create("results", showWarnings = FALSE)
csv <- function(path) as.data.table(read.csv(path, stringsAsFactors = FALSE, check.names = FALSE))

q <- csv("data/queries.csv")[, .(slug, theory, family)]
pm_tot <- fread("data/raw/pubmed_totals.csv")
ct_tot <- fread("data/raw/ctgov_totals.csv")
pm_year <- fread("data/raw/pubmed_yearly.csv")
pm_all <- fread("data/raw/pubmed_all.csv")
ct_year <- fread("data/raw/ctgov_yearly.csv")
pulled <- fread("data/raw/pull_log.csv")$pulled[1]

# ---- History and lineage ----
hist <- rbindlist(lapply(Sys.glob("data/literature/history_*.csv"), csv), fill = TRUE)
hist[, year := as.integer(substr(trimws(year), 1, 4))]
# draws_from holds theory slugs; anything else (e.g. "other: Milton Erickson") is kept as free text.
split_from <- function(x) trimws(unlist(strsplit(paste(x, collapse = ";"), ";")))
lineage <- hist[order(year), {
  parts <- split_from(draws_from)
  .(founders = founders[1], founding_work = founding_work[1], year = min(year, na.rm = TRUE),
    draws_from = paste(unique(parts[parts %in% q$slug]), collapse = ";"),
    other_influences = paste(unique(sub("^other: *", "", parts[!parts %in% q$slug & parts != ""])), collapse = "; "),
    citation = citation_apa[1])
}, by = .(slug = theory_slug)]
lineage <- merge(q, lineage, by = "slug", all.x = TRUE)
fwrite(lineage[order(year)], "results/lineage.csv")

# ---- Research volume ----
yearly <- merge(pm_year, pm_all[, .(year, all_records = records)], by = "year")
yearly[, per_100k := round(records / all_records * 1e5, 2)]
yearly <- merge(q[, .(slug, theory, family)], yearly, by = "slug")
fwrite(yearly[order(slug, year)], "results/yearly.csv")

first_year <- yearly[records > 0, .(first_indexed = min(year)), by = slug]
decade <- yearly[, .(recent = sum(records[year %between% c(2015, 2024)]),
                     earlier = sum(records[year %between% c(2000, 2009)]),
                     rcts_recent = sum(rcts[year %between% c(2015, 2024)])), by = slug]
vol <- Reduce(function(a, b) merge(a, b, by = "slug", all.x = TRUE), list(
  q, pm_tot[, .(slug, records, rcts)], ct_tot[, .(slug, ct_studies = studies, ct_interventional = interventional)],
  first_year, decade, lineage[, .(slug, founded = year)]))
vol[, `:=`(rct_share = round(rcts / records * 100, 1),
           growth = fifelse(earlier > 0, round(recent / earlier, 1), NA_real_),
           rank = frank(-records, ties.method = "min"))]
n <- nrow(vol)
vol[, tier := fifelse(rank <= ceiling(n / 3), "Most researched", fifelse(rank > n - ceiling(n / 3), "Least researched", "Middle"))]

# ---- Headline effects ----
eff_files <- Sys.glob("data/literature/effects_*.csv")
eff <- setNames(lapply(eff_files, csv), basename(eff_files))
hl <- csv("data/literature/headline.csv")
num <- function(x) suppressWarnings(as.numeric(x))
headline <- rbindlist(lapply(seq_len(nrow(hl)), function(i) {
  h <- hl[i]
  r <- eff[[h$source_file]][h$row + 1]
  est <- num(r$estimate) * h$flip
  lo <- num(r$ci_low) * h$flip
  hi <- num(r$ci_high) * h$flip
  if (h$flip < 0) { tmp <- lo; lo <- hi; hi <- tmp }
  data.table(slug = h$slug, role = h$role, evidence_level = h$evidence_level, metric = r$metric,
             estimate = est, ci_low = lo, ci_high = hi, k = r$k_studies, n = r$n_participants,
             condition = r$condition, comparator = r$comparator, outcome = r$outcome,
             citation = r$citation_apa, year = r$year, pmid = r$pmid, doi = r$doi,
             sign_flipped = h$flip < 0, note = h$note)
}))
headline <- merge(q, headline, by = "slug")
fwrite(headline, "results/headline_effects.csv")

level_rank <- c(controlled_meta = 3, uncontrolled = 2, none = 1)
best <- headline[, .(evidence = evidence_level[which.max(level_rank[evidence_level])]), by = slug]
vol <- merge(vol, best, by = "slug", all.x = TRUE)
fwrite(vol[order(rank)], "results/research_volume.csv")

# ---- Registry by year ----
fwrite(merge(q, ct_year, by = "slug")[order(slug, year)], "results/ctgov_yearly.csv")

# ---- Context ----
ctx <- csv("data/literature/context.csv")
fwrite(ctx[topic == "practitioner_orientation"], "results/orientation.csv")
fwrite(ctx[topic == "common_factors"], "results/common_factors.csv")
fwrite(ctx[topic == "milestone"][order(as.integer(substr(year, 1, 4)))], "results/milestones.csv")

# ---- Single numbers for the text ----
rho <- vol[!is.na(founded), cor(founded, records, method = "spearman")]
rho_share <- vol[!is.na(founded) & rcts > 0, cor(founded, rct_share, method = "spearman")]
summary <- data.table(
  item = c("pulled", "n_theories", "cbt_records", "cbt_rcts", "cbt_rcts_times_next_highest",
          "rho_founded_records", "rho_founded_rct_share", "n_controlled", "n_uncontrolled_or_none"),
  value = c(pulled, n, vol[slug == "cbt", records], vol[slug == "cbt", rcts],
            round(vol[slug == "cbt", rcts] / vol[slug != "cbt", max(rcts)], 1),
            round(rho, 2), round(rho_share, 2),
            vol[evidence == "controlled_meta", .N], vol[evidence != "controlled_meta", .N]))
setnames(summary, "item", "key")  # data.table(key = ) would set a sort key, not a column
fwrite(summary, "results/summary.csv")
message("results written; data pulled ", pulled)
