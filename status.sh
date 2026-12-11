#!/bin/bash
# Live status of the build: data pull progress, ETA, and pipeline stages.
#   bash status.sh          one snapshot
#   bash status.sh --watch  refresh every 10 seconds (Ctrl-C to stop)
cd "$(dirname "$0")"

snapshot() {
  clear
  echo "History of Counseling Theories: build status   $(date '+%H:%M:%S')"
  echo "-----------------------------------------------------------------"
  total=$(($(wc -l < data/queries.csv) - 1))
  log=data/raw/pull.out
  if pgrep -f "analysis/pull_counts.R" >/dev/null; then state="RUNNING"; else state="stopped"; fi
  pm_done=0; ct_done=0; phase="not started"
  if [ -f "$log" ]; then
    if grep -q "ClinicalTrials.gov by start year" "$log"; then
      phase="ClinicalTrials.gov by start year"; pm_done=$total
      ct_done=$(( $(sed -n '/ClinicalTrials.gov by start year/,$p' "$log" | grep -c '^  ') - 1 ))
    elif grep -q "PubMed by year" "$log"; then
      phase="PubMed by year"
      # The last name listed is the theory in progress, so it is not counted as done.
      pm_done=$(( $(sed -n '/PubMed by year/,$p' "$log" | grep -c '^  ') - 1 ))
    fi
    grep -q "^done" "$log" && { phase="finished"; state="done"; pm_done=$total; ct_done=$total; }
  fi
  bar() {
    local n=$1 t=$2 f=$(( $1 * 30 / $2 )) fill=""
    [ $f -gt 0 ] && fill=$(printf '#%.0s' $(seq 1 $f))
    printf "[%-30s] %2d/%d" "$fill" "$n" "$t"
  }
  echo "Data pull ($state): $phase"
  printf "  PubMed, yearly counts         "; bar $pm_done $total; echo
  printf "  ClinicalTrials.gov, by year   "; bar $ct_done $total; echo
  if [ "$state" = "RUNNING" ] && [ -f "$log" ]; then
    started=$(stat -f %B "$log"); now=$(date +%s); elapsed=$(( now - started ))
    units=$(( pm_done * 2 + ct_done )); left=$(( (total - pm_done) * 2 + (total - ct_done) ))
    if [ $units -gt 0 ]; then
      eta=$(( elapsed * left / units ))
      echo "  Elapsed $(( elapsed / 60 )) min; about $(( eta / 60 + 1 )) min left (finishes ~$(date -v+${eta}S '+%H:%M'))"
    fi
    echo "  Working on: $(tail -1 "$log" | sed 's/^ *//')"
  fi
  echo
  echo "Pipeline"
  step() { if eval "$2"; then echo "  [x] $1"; else echo "  [ ] $1"; fi; }
  step "Search terms defined (data/queries.csv)"              "[ -f data/queries.csv ]"
  step "Totals pulled (data/raw/*_totals.csv)"                "[ -f data/raw/pubmed_totals.csv ] && [ -f data/raw/ctgov_totals.csv ]"
  step "Literature verified (data/literature/, 4 reviews)"    "[ \$(ls data/literature/effects_*.csv 2>/dev/null | wc -l) -ge 3 ] && [ -f data/literature/context.csv ]"
  step "Bibliography built (references.bib)"                   "[ -f references.bib ]"
  step "Paper drafted (paper.qmd)"                             "[ -f paper.qmd ]"
  step "Yearly counts pulled (data/raw/*_yearly.csv)"          "[ -f data/raw/ctgov_yearly.csv ]"
  step "Results built (results/)"                              "[ -f results/research_volume.csv ]"
  step "Paper rendered (_output/paper.html)"                   "[ -f _output/paper.html ]"
  step "README graphics (assets/*.svg)"                        "ls assets/*.svg >/dev/null 2>&1"
  step "On GitHub (origin remote)"                             "git remote get-url origin >/dev/null 2>&1"
}

if [ "$1" = "--watch" ]; then while true; do snapshot; sleep 10; done; else snapshot; fi
