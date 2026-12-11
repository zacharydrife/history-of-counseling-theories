"""Build references.bib from the verified literature tables.

    python3 analysis/build_references.py

For every source with a DOI in data/literature/*.csv, fetch the publisher's BibTeX
record from Crossref (https://api.crossref.org, content negotiation via doi.org),
so author lists, volumes, and pages come from the registry rather than retyping.
Sources without a DOI (books, chapters, guidelines) are hand-entered in
data/literature/references_manual.bib and appended.

Writes references.bib and data/literature/citation_keys.csv (doi -> citation key).
"""
import csv, glob, re, time, unicodedata, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIT = ROOT / "data" / "literature"


def clean_doi(raw):
    m = re.search(r"10\.\d{4,9}/[^\s;,|]+", raw or "")
    return m.group(0).rstrip(".)") if m else None


def ascii_lower(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


dois = {}
for path in sorted(glob.glob(str(LIT / "*.csv"))):
    for row in csv.DictReader(open(path, newline="")):
        for field in ("doi", "pmid_or_doi_or_url"):
            d = clean_doi(row.get(field, ""))
            if d:
                dois.setdefault(d.lower(), d)

# Keys the automatic rule gets wrong (dropped diacritics, organizational authors).
KEY_OVERRIDES = {"10.1002/14651858.cd012955.pub2": "storebo2020psychological",
                 "10.1037/0003-066x.61.4.271": "apa2006evidence"}
# Fields Crossref leaves out, added when missing.
FIELD_PATCHES = {"10.1037/0003-066x.61.4.271": {
    "author": "{APA Presidential Task Force on Evidence-Based Practice}",
    "title": "Evidence-based practice in psychology"}}

entries, keys, used = [], [], {}
for low, doi in sorted(dois.items()):
    req = urllib.request.Request(f"https://doi.org/{doi}", headers={"Accept": "application/x-bibtex; charset=utf-8",
                                                                   "User-Agent": "history-of-counseling-theories (bibliography build)"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            bib = r.read().decode("utf-8").strip()
    except Exception as e:  # a DOI that does not resolve is reported, not silently dropped
        print(f"  could not fetch {doi}: {e}")
        continue
    m = re.search(r"author\s*=\s*\{([^,}]+)", bib)
    y = re.search(r"year\s*=\s*\{?(\d{4})", bib)
    t = re.search(r"title\s*=\s*\{+([^}]+)", bib)
    first = re.sub(r"[^a-z]", "", ascii_lower(m.group(1).split()[-1] if m else "anon"))
    word = next((w for w in re.findall(r"[a-z]+", ascii_lower(t.group(1) if t else "")) if len(w) > 3), "work")
    key = KEY_OVERRIDES.get(low) or f"{first}{y.group(1) if y else ''}{word}"
    n = used.get(key, 0); used[key] = n + 1
    if n: key += chr(ord("a") + n)
    bib = re.sub(r"^@(\w+)\{[^,]*,", lambda mm: f"@{mm.group(1)}{{{key},", bib, count=1)
    for field, value in FIELD_PATCHES.get(low, {}).items():
        if not re.search(rf"\b{field}\s*=", bib):
            bib = bib.replace(f"{{{key},", f"{{{key}, {field}={{{value}}},", 1)
    entries.append(bib)
    keys.append((doi, key))
    time.sleep(0.3)

manual = LIT / "references_manual.bib"
text = "\n\n".join(entries)
if manual.exists():
    text += "\n\n" + manual.read_text().strip()
(ROOT / "references.bib").write_text(text + "\n")
with open(LIT / "citation_keys.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["doi", "key"]); w.writerows(keys)
print(f"{len(keys)} DOI entries fetched; references.bib written")
