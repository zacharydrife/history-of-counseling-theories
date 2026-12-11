# Data

## `queries.csv`

One row per theory: an ID (`slug`), the display name, its family, and the exact search terms used for PubMed (`pubmed`, title/abstract field tags) and ClinicalTrials.gov (`ctgov`, intervention field). Two terms were adjusted after checking:

- **Reality therapy** excludes "virtual reality". Without the exclusion, about half of the PubMed matches (647 → 336) and nearly all of the registry matches (129 → 4) were virtual reality treatments.
- **Narrative therapy** is a phrase search, so narrative exposure therapy (a separate trauma treatment) does not match.

## `raw/`

Written by `analysis/pull_counts.R` from public APIs: PubMed E-utilities (National Library of Medicine, n.d.-b) and the ClinicalTrials.gov API v2 (National Library of Medicine, n.d.-a). Counts depend on the day they are pulled; `pull_log.csv` records when. A record can match more than one theory, so counts overlap and should not be summed across theories.

| File | Contents |
| :-- | :-- |
| `pubmed_totals.csv` | All-time records and randomized controlled trials per theory |
| `pubmed_yearly.csv` | Records and RCTs per theory per publication year, 1950–2025 |
| `pubmed_all.csv` | All PubMed records per year (denominator for per-100,000 shares) |
| `ctgov_totals.csv` | Registered studies per theory, all and interventional |
| `ctgov_yearly.csv` | Registered studies per theory per start year, 2000–2025 |
| `pull_log.csv` | When the pull ran |

## `literature/`

Statistics from published research, each checked against its source. Every row includes the sentence from the source that contains the number (`verbatim_quote`) and whether it was read from the abstract or full text (`verified_from`).

| File | Contents |
| :-- | :-- |
| `effects_*.csv` | Meta-analytic effect sizes, three files by theory family |
| `history_*.csv` | Founders, founding works, years, and which theories each drew from |
| `context.csv` | Practitioner orientation surveys, common-factors findings, and evidence-based practice milestones (`id` column is cited by the paper) |
| `headline.csv` | Which effect is reported for each theory, how its sign is handled, and why |
| `citation_keys.csv`, `references_manual.bib` | Inputs to `references.bib` (built by `analysis/build_references.py`) |

## References

Retrieval dates are the pull recorded in `raw/pull_log.csv` (2026-12-11 04:32 UTC). Sources of the literature tables are listed in the [main README](../README.md#references).

National Library of Medicine. (n.d.-a). *ClinicalTrials.gov*. Retrieved December 11, 2026, from https://clinicaltrials.gov/

National Library of Medicine. (n.d.-b). *PubMed*. Retrieved December 11, 2026, from https://pubmed.ncbi.nlm.nih.gov/
