"""Build references.bib from the verified literature tables.

    python3 analysis/build_references.py

For every source with a DOI in data/literature/*.csv, fetch the publisher's BibTeX
record from Crossref (https://api.crossref.org, content negotiation via doi.org),
so author lists, volumes, and pages come from the registry rather than retyping.
Sources without a DOI (books, chapters, guidelines, databases) are hand-entered in
data/literature/references_manual.bib and appended.

Registry records are not always APA-ready, so each record then passes through:
  1. the year of the final (print/issue) version, when Crossref lists one, because
     APA 7 dates an article by its final published version, not its online-first date;
  2. FIELD_PATCHES, which set or replace fields Crossref gets wrong or leaves out
     (all-caps names, missing end pages, Cochrane article numbers). Every patch
     value was checked against Crossref, PubMed, or the article landing page;
  3. PROTECT, which brace-protects words that sentence casing would lowercase
     (proper nouns, a capital after a colon);
  4. general clean-up: HTML entities, Unicode hyphens, doubled spaces, and
     useprefix so "van Oppen" prints as "van Oppen, P.", not "Oppen, P. van".
Anything still in capitals afterwards is printed as a warning.

Writes references.bib and data/literature/citation_keys.csv (doi -> citation key).
"""
import csv, glob, json, re, time, unicodedata, urllib.parse, urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIT = ROOT / "data" / "literature"
UA = "history-of-counseling-theories (bibliography build)"


def clean_doi(raw):
    m = re.search(r"10\.\d{4,9}/[^\s;,|]+", raw or "")
    return m.group(0).rstrip(".)") if m else None


def ascii_lower(s):
    return unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()


def fetch(url, accept):
    req = urllib.request.Request(url, headers={"Accept": accept, "User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")


def field_span(bib, field):
    """(start, end) of `field = value` in a one-line Crossref record, or None."""
    m = re.search(rf"(?<=[\s,{{]){field}\s*=\s*", bib, flags=re.I)
    if not m:
        return None
    i = m.end()
    if bib[i] == "{":
        depth = 0
        for j in range(i, len(bib)):
            depth += {"{": 1, "}": -1}.get(bib[j], 0)
            if depth == 0:
                return m.start(), j + 1
    j = re.search(r"[,}]", bib[i:])
    return m.start(), i + (j.start() if j else len(bib) - i)


def set_field(bib, key, field, value):
    """Replace a field (or add it after the key); value None removes it."""
    span = field_span(bib, field)
    if span:
        s, e = span
        if value is None:
            e += len(re.match(r"\s*,?\s*", bib[e:]).group(0))
            return bib[:s] + bib[e:]
        return bib[:s] + f"{field}={{{value}}}" + bib[e:]
    if value is None:
        return bib
    return bib.replace(f"{{{key},", f"{{{key}, {field}={{{value}}},", 1)


def get_field(bib, field):
    span = field_span(bib, field)
    if not span:
        return ""
    return re.sub(rf"^{field}\s*=\s*\{{?|\}}?$", "", bib[span[0]:span[1]], flags=re.I)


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

# Fields set or replaced after download (None removes the field). Sources:
# Crossref (api.crossref.org/works/<doi>) unless a PubMed ID or landing page is named.
FIELD_PATCHES = {
    "10.1037/0003-066x.61.4.271": {  # byline of the article
        "author": "{APA Presidential Task Force on Evidence-Based Practice}",
        "title": "Evidence-based practice in psychology"},
    "10.1001/archneurpsyc.1954.02330020073007": {  # Crossref has capitals and a start page only; PubMed 13180056
        "author": "Wolpe, Joseph",
        "title": "Reciprocal inhibition as the main basis of psychotherapeutic effects",
        "journal": "A.M.A. Archives of Neurology and Psychiatry",
        "pages": "205--226"},
    "10.1001/archpsyc.1963.01720160014002": {  # capitals; end page from PubMed 14045261
        "author": "Beck, Aaron T.",
        "pages": "324--333"},
    "10.1001/archpsyc.1991.01810360024003": {  # Crossref lists only the first author; PubMed 1845222
        "author": "Linehan, Marsha M. and Armstrong, H. E. and Suarez, A. and Allmon, D. and Heard, H. L.",
        "pages": "1060--1064"},
    "10.1001/jamapsychiatry.2016.0076": {"pages": "565--574"},  # end page from PubMed 27119968
    "10.1111/j.1545-5300.1986.00207.x": {  # capitals in Crossref; PubMed 3732502
        "author": "de Shazer, Steve and Berg, Insoo Kim and Lipchik, Eve and Nunnally, Elam and "
                  "Molnar, Alex and Gingerich, Wallace and Weiner-Davis, Michele"},
    "10.3892/etm.2013.929": {  # capitals in Crossref; PubMed 23599732
        "author": "Liu, Xiaomin and Cao, Yuping and Shi, Qijia and Jiang, Changqing and Liu, Jianxin and "
                  "Wei, Hong and Ma, Xueyao and Wan, Jianqun and Lv, Shuyun and Hu, Li and Liu, Ying and "
                  "Zhou, Chunying and Zhang, Jun and Zhang, Yalin"},
    "10.1080/16506073.2019.1703801": {  # Crossref puts "van" in the given name
        "author": "Cuijpers, Pim and van Veen, Suzanne C. and Sijbrandij, Marit and Yoder, Whitney and Cristea, Ioana A."},
    "10.22251/jlcci.2025.25.7.295": {  # Crossref lists the publisher as an author and as the journal;
        # authors and journal from the landing page (scholar.kyobobook.co.kr) and the DOI prefix
        "author": "Kang, Yun-Sim and Choi, Bo-Young",
        "journal": "Journal of Learner-Centered Curriculum and Instruction"},
    "10.4236/jss.2019.76005": {"volume": "7", "number": "6"},  # Crossref pads with zeros
    "10.1002/jclp.22208": {  # doi.org appends Wiley's running head (Crossref `subtitle`) to the title
        "title": "Current trends in theoretical orientation of psychologists: The case of Quebec clinicians"},
    # Online first, no volume or issue yet: APA 7 prints "Advance online publication"
    # instead of the PDF's 1-15 page numbers. Remove when Crossref lists an issue.
    "10.1080/10503307.2026.2650152": {"pages": None, "pubstate": "Advance online publication"},
    # Article numbers Crossref leaves out (see ARTICLE below). Cochrane numbers and
    # issues from PubMed (32368793, 38084817, 32628293). Storebø: PubMed and the
    # 2020-05-04 publication date give issue 5; Crossref's journal-issue says 11,
    # which contradicts its own date.
    "10.1002/14651858.cd012955.pub2": {"number": "5", "pages": "Article CD012955"},
    "10.1002/14651858.cd008063.pub3": {"pages": "Article CD008063"},
    "10.1002/14651858.cd013305.pub2": {"pages": "Article CD013305"},
    "10.1186/1471-244x-11-181": {"number": None, "pages": "Article 181"},  # BMC: article 181, no issue
}
# APA 7 prints an article number as "Article 102512". Pandoc passes only `pages` from
# a biblatex article to the CSL (it drops `eid`), so article numbers from Crossref's
# `article-number` are written as pages = {Article N}.

# Words sentence casing must not lowercase (proper nouns, capital after a colon,
# an abbreviation the APA style keeps in lower case).
PROTECT = {
    "10.3390/bs3040562": ["Jungian"],
    "10.1111/j.1468-2850.2012.01269.x": ["APA", "division of clinical psychology"],
    "10.1037/a0033512": ["Division 29"],
    "10.1016/j.cpr.2013.01.004": ["Redux"],
    "10.1002/wps.21069": ["vs. control"],
    "10.1002/jclp.22208": ["Quebec"],
    "10.1002/j.1556-6676.2013.00090.x": ["Australia"],
    "10.3892/etm.2013.929": ["China"],
    "10.1016/j.cpr.2021.102101": ["Bowen"],
    "10.1159/000440726": ["Type I"],
}
PROTECT_AS = {"division of clinical psychology": "Division of Clinical Psychology"}


def crossref(doi):
    """Crossref's JSON record for a DOI, or {}."""
    for d in dict.fromkeys([doi, re.sub(r"/{2,}", "/", doi)]):  # "10.1037//..." aliases fail on the API
        try:
            msg = json.loads(fetch(f"https://api.crossref.org/works/{urllib.parse.quote(d, safe='/')}",
                                   "application/json"))["message"]
            break
        except Exception:
            msg = None
    return msg or {}


def final_year(msg):
    """Year of the print/issue version, or None."""
    pp = msg.get("published-print") or (msg.get("journal-issue") or {}).get("published-print")
    return pp["date-parts"][0][0] if pp else None


entries, keys, used, warnings = [], [], {}, []
for low, doi in sorted(dois.items()):
    try:
        bib = fetch(f"https://doi.org/{doi}", "application/x-bibtex; charset=utf-8").strip()
    except Exception as e:  # a DOI that does not resolve is reported, not silently dropped
        print(f"  could not fetch {doi}: {e}")
        continue
    bib = bib.replace("&amp;", r"\&").replace("‐", "-")
    bib = re.sub(r"(?<=\S) {2,}(?=\S)", " ", bib)
    m = re.search(r"@\w+\{([^,]*),", bib)
    tmp_key = m.group(1)
    cr = crossref(doi)
    fy = final_year(cr)
    if cr.get("article-number"):
        bib = set_field(bib, tmp_key, "pages", f"Article {cr['article-number']}")
    y = re.search(r"year\s*=\s*\{?(\d{4})", bib)
    if fy and y and int(y.group(1)) != fy:  # online-first year -> year of the issue
        bib = set_field(bib, tmp_key, "year", str(fy))
        bib = set_field(bib, tmp_key, "month", None)
    for field, value in FIELD_PATCHES.get(low, {}).items():
        bib = set_field(bib, tmp_key, field, value)
    title = get_field(bib, "title")
    for word in PROTECT.get(low, []):
        title = re.sub(re.escape(word), "{" + PROTECT_AS.get(word, word) + "}", title, count=0)
    if title:
        bib = set_field(bib, tmp_key, "title", title)
    bib = set_field(bib, tmp_key, "options", "useprefix=true")

    a = re.search(r"author\s*=\s*\{([^,}]+)", bib)
    y = re.search(r"year\s*=\s*\{?(\d{4})", bib)
    t = re.search(r"title\s*=\s*\{+([^}]+)", bib)
    first = re.sub(r"[^a-z]", "", ascii_lower(a.group(1).split()[-1] if a else "anon"))
    word = next((w for w in re.findall(r"[a-z]+", ascii_lower(t.group(1) if t else "")) if len(w) > 3), "work")
    key = KEY_OVERRIDES.get(low) or f"{first}{y.group(1) if y else ''}{word}"
    n = used.get(key, 0); used[key] = n + 1
    if n: key += chr(ord("a") + n)
    bib = re.sub(r"^@(\w+)\{[^,]*,", lambda mm: f"@{mm.group(1)}{{{key},", bib, count=1)

    names = re.split(r"\s+and\s+", get_field(bib, "author"))
    if any(re.fullmatch(r"[A-Z][A-Z‐\- ']+", n.split(",")[0].strip()) for n in names if "," in n) \
            or re.fullmatch(r"[^a-z]+", get_field(bib, "title") or "a"):
        warnings.append(f"  {key}: capitals in author or title; add a FIELD_PATCHES entry")
    if not re.search(r"\b(author)\s*=\s*\{\s*[^\s}]", bib) or re.search(r"author\s*=\s*\{\s*and\b", bib):
        warnings.append(f"  {key}: empty or missing author")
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
print("\n".join(warnings) or "no capitalization or author warnings")
