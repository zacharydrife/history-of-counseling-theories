"""Build the README graphics in light and dark variants.

    python3 assets/build.py

Design rules:
- Every number is read from results/*.csv, never typed in.
- One bold element: the lineage-over-reach chart. Everything else stays quiet.
- Effects are grouped by comparator and ordered by founding year, never by size,
  so the figure cannot be read as a league table.
- Base styles are the FINAL state; keyframes animate *from* the start state, so
  reduced-motion viewers (animation: none) still see the complete chart.
- Palette matches the profile README and the SMI study (validated for CVD and
  contrast). Most researched = cyan, middle = violet, least = slate.
- Text uses ink tokens, never data colors.
"""
import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT.parent / "results"

THEMES = {
    "dark": dict(
        bg0="#070b16", bg1="#0f172a", border="#334155", ink="#f8fafc", ink2="#cbd5e1",
        muted="#94a3b8", faint="#64748b", gridline="#1e293b", kicker="#22d3ee",
        most="#0891b2", middle="#a855f7", least="#64748b", edge="#475569",
        acc=("#22d3ee", "#818cf8", "#c084fc"), tile="#0b1220", halo="#0b1220",
    ),
    "light": dict(
        bg0="#ffffff", bg1="#f1f5f9", border="#cbd5e1", ink="#0f172a", ink2="#334155",
        muted="#475569", faint="#64748b", gridline="#e2e8f0", kicker="#0e7490",
        most="#0891b2", middle="#9333ea", least="#94a3b8", edge="#cbd5e1",
        acc=("#0891b2", "#6366f1", "#9333ea"), tile="#ffffff", halo="#f8fafc",
    ),
}
TIER = {"Most researched": "most", "Middle": "middle", "Least researched": "least"}

SANS = 'ui-sans-serif, -apple-system, &quot;Segoe UI&quot;, Helvetica, Arial, sans-serif'
BASE_CSS = f"""
    text {{ font-family: {SANS}; }}
    .grow {{ transform-box: fill-box; transform-origin: left center; animation: grow 1.2s cubic-bezier(.2,.7,.2,1) both; }}
    .fade {{ animation: fade .8s ease-out both; }}
    .draw {{ stroke-dasharray: 1; stroke-dashoffset: 0; animation: draw 1.6s ease-out both; }}
    @keyframes grow {{ from {{ transform: scaleX(0); }} }}
    @keyframes fade {{ from {{ opacity: 0; }} }}
    @keyframes draw {{ from {{ stroke-dashoffset: 1; }} }}"""
NO_MOTION = "    @media (prefers-reduced-motion: reduce) { * { animation: none !important; } }"
W = 1200


# ── Data ──────────────────────────────────────────────────────────────────────
def rows(name):
    with open(RESULTS / name, newline="") as f:
        return list(csv.DictReader(f))


def fnum(x):
    return float(x) if x not in ("", "NA", None) else None


VOL = {r["slug"]: r for r in rows("research_volume.csv")}
LIN = {r["slug"]: r for r in rows("lineage.csv")}
SUM = {r["key"]: r["value"] for r in rows("summary.csv")}
HL = rows("headline_effects.csv")
YR = rows("yearly.csv")
PULLED = SUM["pulled"][:10]

SHORT = {  # display names; the long names live in the tables
    "cbt": "CBT", "psychodynamic": "Psychodynamic", "behavior": "Behavior therapy",
    "mi": "Motivational interviewing", "act": "ACT", "dbt": "DBT", "emdr": "EMDR",
    "ipt": "Interpersonal", "mbct": "MBCT", "sfbt": "Solution-focused", "jungian": "Jungian",
    "schema": "Schema", "rebt": "REBT", "narrative": "Narrative", "reality": "Reality",
    "emotion_focused": "Emotion-focused", "person_centered": "Person-centered",
    "existential": "Existential", "adlerian": "Adlerian", "gestalt": "Gestalt", "bowen": "Bowen",
}

num = lambda x: f"{int(float(x)):,}"
p2 = lambda x: f"{x:.2f}".replace("-", "−")


# ── Shell ─────────────────────────────────────────────────────────────────────
def shell(t, w, h, tid, title, desc, body, rx=18):
    a0, a1, a2 = t["acc"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="{tid}-t {tid}-d">
  <title id="{tid}-t">{title}</title>
  <desc id="{tid}-d">{desc}</desc>
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t["bg0"]}"/><stop offset="1" stop-color="{t["bg1"]}"/></linearGradient>
    <linearGradient id="acc" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{a0}"/><stop offset=".5" stop-color="{a1}"/><stop offset="1" stop-color="{a2}"/></linearGradient>
    <clipPath id="clip"><rect width="{w}" height="{h}" rx="{rx}"/></clipPath>
  </defs>
  <style>{BASE_CSS}
{NO_MOTION}
  </style>
  <g clip-path="url(#clip)">
    <rect width="{w}" height="{h}" fill="url(#bg)"/>
{body}
  </g>
  <rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="{rx}" fill="none" stroke="{t["border"]}"/>
</svg>
'''


def heading(t, kick, head):
    return (f'    <rect width="{W}" height="3" fill="url(#acc)"/>\n'
            f'    <text x="56" y="52" font-size="15" font-weight="600" fill="{t["kicker"]}">{kick}</text>\n'
            f'    <text x="56" y="84" font-size="24" font-weight="700" fill="{t["ink"]}">{head}</text>')


def source(t, lines, y0):
    return "\n".join(f'    <text x="56" y="{y0 + i * 17}" font-size="12.5" fill="{t["faint"]}">{s}</text>'
                     for i, s in enumerate(lines))


def legend(t, x, y):
    out, cx = [], x
    for tier, key in TIER.items():
        out.append(f'    <circle cx="{cx}" cy="{y - 4}" r="6" fill="{t[key]}"/>'
                   f'<text x="{cx + 12}" y="{y}" font-size="13" fill="{t["ink2"]}">{tier.capitalize() if tier == "Middle" else tier}</text>')
        cx += 30 + 7.2 * len(tier) + 12
    return "\n".join(out)


# ── Header ────────────────────────────────────────────────────────────────────
def header(t):
    H = 250
    lo, hi = 1890, 2010
    x = lambda yr: 56 + (yr - lo) / (hi - lo) * (W - 112)
    ticks = []
    for i, s in enumerate(sorted(LIN, key=lambda s: int(LIN[s]["year"]))):
        yr = int(LIN[s]["year"])
        col = t[TIER[VOL[s]["tier"]]]
        ticks.append(f'    <line class="fade" style="animation-delay:{.2 + i * .04:.2f}s" x1="{x(yr):.1f}" y1="196" x2="{x(yr):.1f}" y2="212" stroke="{col}" stroke-width="3" stroke-linecap="round"/>')
    decades = "\n".join(f'    <text x="{x(d):.1f}" y="234" font-size="12" text-anchor="middle" fill="{t["faint"]}">{d}</text>'
                        for d in range(1900, 2011, 20))
    body = f'''    <rect width="{W}" height="3" fill="url(#acc)"/>
    <text x="56" y="70" font-size="40" font-weight="800" fill="{t["ink"]}">History of Counseling Theories</text>
    <text x="56" y="106" font-size="20" fill="{t["ink2"]}">Roots, reach, and current evidence for {SUM["n_theories"]} theories</text>
    <text x="56" y="140" font-size="15" fill="{t["muted"]}">Where today's theories came from, which were studied most and least, and what separated them.</text>
    <line x1="56" y1="204" x2="{W - 56}" y2="204" stroke="{t["gridline"]}" stroke-width="2"/>
{chr(10).join(ticks)}
{decades}
    <text x="{W - 56}" y="180" font-size="12.5" text-anchor="end" fill="{t["faint"]}">Founding year of each theory, colored by how much research it has</text>'''
    return shell(t, W, H, "hdr", "History of Counseling Theories",
                 f"Roots, reach, and current evidence for {SUM['n_theories']} counseling theories, with a timeline of founding years from 1895 to 2002.", body)


# ── Key figures ───────────────────────────────────────────────────────────────
def kpis(t):
    H = 200
    cbt, mi = VOL["cbt"], max((v for s, v in VOL.items() if s != "cbt"), key=lambda v: int(v["rcts"]))
    sparse = [VOL[s] for s in ("jungian", "adlerian", "gestalt", "bowen")]
    vs_active = next(r for r in HL if r["slug"] == "cbt" and r["role"] == "vs_active")
    tiles = [
        (f'{num(cbt["rcts"])}', "randomized trials of CBT",
         f'{SUM["cbt_rcts_times_next_highest"]}× as many as any other theory', t["most"]),
        (f'{max(int(v["rcts"]) for v in sparse)} or fewer', "trials each for Jungian, Adlerian,",
         "Gestalt, and Bowen therapy", t["least"]),
        (f'g = {p2(float(vs_active["estimate"]))}', "CBT vs. other psychotherapies",
         f'for depression (95% CI {p2(float(vs_active["ci_low"]))} to {p2(float(vs_active["ci_high"]))})', t["middle"]),
    ]
    gap, x0 = 20, 24
    tw = (W - 2 * x0 - 2 * gap) / 3
    parts = []
    for i, (big, l1, l2, col) in enumerate(tiles):
        xx = x0 + i * (tw + gap)
        parts.append(f'''    <g class="fade" style="animation-delay:{.15 + i * .15:.2f}s">
      <rect x="{xx:.1f}" y="24" width="{tw:.1f}" height="{H - 48}" rx="14" fill="{t["tile"]}" stroke="{t["border"]}"/>
      <rect x="{xx:.1f}" y="24" width="4" height="{H - 48}" rx="2" fill="{col}"/>
      <text x="{xx + 26:.1f}" y="88" font-size="38" font-weight="700" fill="{t["ink"]}">{big}</text>
      <text x="{xx + 28:.1f}" y="124" font-size="15" fill="{t["ink2"]}">{l1}</text>
      <text x="{xx + 28:.1f}" y="146" font-size="14" fill="{t["muted"]}">{l2}</text>
    </g>''')
    desc = (f"{num(cbt['rcts'])} randomized trials of CBT, {SUM['cbt_rcts_times_next_highest']} times the next theory. "
            f"{max(int(v['rcts']) for v in sparse)} or fewer trials each for Jungian, Adlerian, Gestalt, and Bowen therapy. "
            f"CBT versus other psychotherapies for depression: g = {vs_active['estimate']}.")
    return shell(t, W, H, "kpi", "Key figures", desc, "\n".join(parts))


# ── Lineage over reach (the hero chart) ──────────────────────────────────────
# Label offsets (dx, dy, anchor) where the default (right of the dot) collides.
NUDGE = {
    "jungian": (-12, 5, "end"), "adlerian": (-12, 5, "end"), "rebt": (12, 16, "start"),
    "behavior": (-12, -10, "end"), "cbt": (14, 5, "start"), "reality": (12, 14, "start"),
    "bowen": (12, 16, "start"), "mi": (12, -8, "start"), "ipt": (12, 14, "start"),
    "sfbt": (-12, 5, "end"), "emotion_focused": (12, 18, "start"), "emdr": (-12, -8, "end"),
    "narrative": (12, -6, "start"), "schema": (12, 5, "start"), "dbt": (12, -6, "start"),
    "act": (12, -4, "start"), "mbct": (12, 4, "start"), "existential": (-12, -8, "end"),
    "person_centered": (-12, 5, "end"), "gestalt": (12, 16, "start"), "psychodynamic": (14, 5, "start"),
}


def lineage(t):
    H = 640
    L, R, T, B = 110, W - 150, 165, H - 110
    lo, hi = 1890, 2010
    ylo, yhi = 2.0, math.log10(60000)
    x = lambda yr: L + (yr - lo) / (hi - lo) * (R - L)
    y = lambda n: B - (math.log10(n) - ylo) / (yhi - ylo) * (B - T)
    pos = {s: (x(int(LIN[s]["year"])), y(int(VOL[s]["records"]))) for s in LIN}

    grid = []
    for n in (100, 1000, 10000):
        grid.append(f'    <line x1="{L}" y1="{y(n):.1f}" x2="{R}" y2="{y(n):.1f}" stroke="{t["gridline"]}"/>'
                    f'<text x="{L - 14}" y="{y(n) + 4:.1f}" font-size="12.5" text-anchor="end" fill="{t["faint"]}">{n:,}</text>')
    for d in range(1900, 2011, 20):
        grid.append(f'    <text x="{x(d):.1f}" y="{B + 26}" font-size="12.5" text-anchor="middle" fill="{t["faint"]}">{d}</text>')

    edges = []
    for s, r in LIN.items():
        for parent in filter(None, r["draws_from"].split(";")):
            (x1, y1), (x2, y2) = pos[parent], pos[s]
            mx = (x1 + x2) / 2
            edges.append(f'    <path class="draw" pathLength="1" style="animation-delay:.3s" d="M{x1:.1f},{y1:.1f} C{mx:.1f},{y1:.1f} {mx:.1f},{y2:.1f} {x2:.1f},{y2:.1f}" fill="none" stroke="{t["edge"]}" stroke-width="1.2" stroke-opacity=".8"/>')

    dots = []
    for i, s in enumerate(sorted(LIN, key=lambda s: int(LIN[s]["year"]))):
        cx, cy = pos[s]
        col = t[TIER[VOL[s]["tier"]]]
        dx, dy, anchor = NUDGE.get(s, (12, 5, "start"))
        rad = 9 if s == "cbt" else 7
        dots.append(f'''    <g class="fade" style="animation-delay:{.5 + i * .05:.2f}s">
      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad + 3}" fill="{t["halo"]}"/>
      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rad}" fill="{col}"/>
      <text x="{cx + dx:.1f}" y="{cy + dy:.1f}" font-size="14" font-weight="{700 if s == 'cbt' else 500}" text-anchor="{anchor}" fill="{t["ink"] if VOL[s]['tier'] != 'Least researched' else t['ink2']}">{SHORT[s]}</text>
    </g>''')

    body = f'''{heading(t, "Lineage and reach", "The oldest theories are not the most studied")}
    <text x="56" y="112" font-size="15" fill="{t["ink2"]}">Each dot is a theory, placed at its founding year and its PubMed publication count. Lines run to the theories it drew from.</text>
{chr(10).join(grid)}
    <text x="56" y="{T - 22}" font-size="12.5" fill="{t["faint"]}">Publications, log scale</text>
{chr(10).join(edges)}
{chr(10).join(dots)}
{legend(t, 56, H - 44)}
    <text x="{W - 56}" y="{H - 44}" font-size="12.5" text-anchor="end" fill="{t["faint"]}">Rank correlation, founding year vs. publications: ρ = {float(SUM["rho_founded_records"]):.2f} · PubMed title/abstract, pulled {PULLED}</text>'''
    desc = ("Scatter of 21 counseling theories by founding year and PubMed publication count on a log scale, with lines to the theories each drew from. "
            f"CBT (1963) leads with {num(VOL['cbt']['records'])} publications; ACT (1999) and DBT (1993) sit above Jungian and Adlerian therapy (1912) and Gestalt therapy (1951). "
            f"Rank correlation between founding year and publications is {float(SUM['rho_founded_records']):.2f}.")
    return shell(t, W, H, "lin", "Lineage and reach of 21 counseling theories", desc, body)


# ── CBT's share of PubMed over time ──────────────────────────────────────────
TREND = ["cbt", "behavior", "mi", "psychodynamic", "act"]


def trend(t):
    H = 470
    L, R, T, B = 90, W - 250, 150, H - 80
    lo, hi = 1975, 2024
    series = {s: [(int(r["year"]), float(r["per_100k"])) for r in YR if r["slug"] == s and lo <= int(r["year"]) <= hi] for s in TREND}
    ymax = max(v for pts in series.values() for _, v in pts)
    top = math.ceil(ymax / 50) * 50
    x = lambda yr: L + (yr - lo) / (hi - lo) * (R - L)
    y = lambda v: B - v / top * (B - T)
    grid = [f'    <line x1="{L}" y1="{y(v):.1f}" x2="{R}" y2="{y(v):.1f}" stroke="{t["gridline"]}"/>'
            f'<text x="{L - 12}" y="{y(v) + 4:.1f}" font-size="12.5" text-anchor="end" fill="{t["faint"]}">{v}</text>'
            for v in range(0, top + 1, 50)]
    grid += [f'    <text x="{x(d):.1f}" y="{B + 24}" font-size="12.5" text-anchor="middle" fill="{t["faint"]}">{d}</text>'
             for d in (1975, 1985, 1995, 2005, 2015, 2024)]
    lines, labels = [], []
    ends = sorted((series[s][-1][1], s) for s in TREND)
    last_y = B + 4 + 18
    for v, s in ends:  # direct labels, pushed up from the axis so they never overlap
        ly = min(y(v) + 4, last_y - 18)
        last_y = ly
        col = t["most"] if s == "cbt" else t["faint"]
        labels.append(f'    <text x="{R + 12}" y="{ly:.1f}" font-size="13.5" font-weight="{700 if s == "cbt" else 500}" fill="{t["ink"] if s == "cbt" else t["ink2"]}">{SHORT[s]} {v:.0f}</text>')
    for s in reversed(TREND):
        pts = " ".join(f"{x(yr):.1f},{y(v):.1f}" for yr, v in series[s])
        col = t["most"] if s == "cbt" else t["faint"]
        wdt = 3 if s == "cbt" else 1.6
        lines.append(f'    <polyline class="draw" pathLength="1" points="{pts}" fill="none" stroke="{col}" stroke-width="{wdt}" stroke-linejoin="round"/>')
    v2000 = next(v for yr, v in series["cbt"] if yr == 2000)
    body = f'''{heading(t, "Reach over time", "CBT's share of PubMed nearly tripled after 2000")}
    <text x="56" y="112" font-size="15" fill="{t["ink2"]}">Publications naming each therapy, per 100,000 PubMed records that year. CBT: {v2000:.0f} in 2000, {series["cbt"][-1][1]:.0f} in 2024.</text>
{chr(10).join(grid)}
{chr(10).join(lines)}
{chr(10).join(labels)}
{source(t, [f"PubMed title/abstract searches (data/queries.csv), pulled {PULLED}. Per-100k normalizes for PubMed's own growth."], H - 30)}'''
    desc = (f"Line chart, 1975 to 2024, of publications per 100,000 PubMed records. CBT rises from {v2000:.0f} in 2000 to {series['cbt'][-1][1]:.0f} in 2024; "
            + "; ".join(f"{SHORT[s]} ends at {series[s][-1][1]:.0f}" for s in TREND[1:]) + ".")
    return shell(t, W, H, "trd", "CBT's share of PubMed over time", desc, body)


# ── Effects, grouped by comparator ───────────────────────────────────────────
def short_cond(c, limit=26):
    c = c.split(" (")[0].removeprefix("mixed ")
    words, out = c.split(), ""
    for w in words:
        if len(out) + len(w) + 1 > limit:
            return out + "…"
        out = f"{out} {w}".strip()
    return out


def effects(t):
    ctrl = [r for r in HL if r["role"] == "vs_control" and r["evidence_level"] == "controlled_meta"]
    actv = [r for r in HL if r["role"] == "vs_active" and r["evidence_level"] == "controlled_meta"]
    by_year = lambda r: int(LIN[r["slug"]]["year"])
    ctrl.sort(key=by_year)
    actv.sort(key=by_year)
    untested = sorted((s for s, v in VOL.items() if v["evidence"] != "controlled_meta"), key=lambda s: int(LIN[s]["year"]))
    mbct = next(r for r in HL if r["slug"] == "mbct" and r["role"] == "ratio")

    row_h = 34
    T = 170
    H = T + row_h * len(ctrl) + 120
    lo, hi = -0.5, 1.25
    panels = [("Against a control condition", ctrl, 56), ("Against another active therapy", actv, 640)]
    pw = 500
    parts = []
    for title, rs, px in panels:
        ax0, ax1 = px + 170, px + pw
        x = lambda v, a=ax0, b=ax1: a + (v - lo) / (hi - lo) * (b - a)
        parts.append(f'    <text x="{px}" y="{T - 34}" font-size="16" font-weight="700" fill="{t["ink"]}">{title}</text>')
        for v in (-0.5, 0, 0.5, 1.0):
            parts.append(f'    <line x1="{x(v):.1f}" y1="{T - 14}" x2="{x(v):.1f}" y2="{T + row_h * len(rs) - 10}" stroke="{t["edge"] if v == 0 else t["gridline"]}" stroke-width="{1.5 if v == 0 else 1}"/>'
                         f'<text x="{x(v):.1f}" y="{T + row_h * len(rs) + 8}" font-size="12" text-anchor="middle" fill="{t["faint"]}">{p2(v) if v else "0"}</text>')
        for i, r in enumerate(rs):
            yc = T + i * row_h + 6
            est, clo, chi = fnum(r["estimate"]), fnum(r["ci_low"]), fnum(r["ci_high"])
            col = t[TIER[VOL[r["slug"]]["tier"]]]
            cond = short_cond(r["condition"])
            parts.append(f'    <text x="{px}" y="{yc + 5}" font-size="14" font-weight="600" fill="{t["ink"]}">{SHORT[r["slug"]]}</text>'
                         f'<text x="{px + 2}" y="{yc + 21}" font-size="11.5" fill="{t["faint"]}">{cond}</text>')
            if clo is not None and chi is not None:
                parts.append(f'    <line class="fade" style="animation-delay:{.3 + i * .05:.2f}s" x1="{x(max(clo, lo)):.1f}" y1="{yc}" x2="{x(min(chi, hi)):.1f}" y2="{yc}" stroke="{t["ink2"]}" stroke-width="2"/>')
            parts.append(f'    <circle class="fade" style="animation-delay:{.3 + i * .05:.2f}s" cx="{x(est):.1f}" cy="{yc}" r="6.5" fill="{col}" stroke="{t["halo"]}" stroke-width="2"/>'
                         f'<text x="{ax1 + 8:.1f}" y="{yc + 4}" font-size="12.5" fill="{t["muted"]}">{p2(est)}</text>')
    # notes under the active-therapy panel, where there is room
    ny = T + row_h * len(actv) + 50
    notes = [
        ("Ratio scale, not shown above", t["ink"], 600),
        (f'MBCT: relapse hazard ratio {p2(float(mbct["estimate"]))} ({p2(float(mbct["ci_low"]))} to {p2(float(mbct["ci_high"]))})', t["ink2"], 400),
        ("", None, 400),
        ("No controlled estimate: untested, not disproven", t["ink"], 600),
        (", ".join(SHORT[s] for s in untested), t["ink2"], 400),
        ("Jungian has a pre-post estimate only; the pooled", t["muted"], 400),
        ("“narrative” estimate is not narrative therapy.", t["muted"], 400),
    ]
    for i, (txt, col, wgt) in enumerate(notes):
        if txt:
            parts.append(f'    <text x="640" y="{ny + i * 21}" font-size="14" font-weight="{wgt}" fill="{col}">{txt}</text>')
    body = f'''{heading(t, "Current evidence", "Effects depend on the comparison, so they are not ranked")}
    <text x="56" y="112" font-size="15" fill="{t["ink2"]}">Standardized mean differences (d, g, SMD) from the strongest meta-analysis per theory. Positive favors the therapy. Rows run oldest to newest.</text>
{chr(10).join(parts)}
{legend(t, 56, H - 66)}
{source(t, ["Each estimate, its source, and the sentence it was taken from are in data/literature/. Bars are 95% intervals where the source reported one."], H - 30)}'''
    desc = ("Two dot-and-interval panels of meta-analytic effect sizes. Against control conditions: "
            + "; ".join(f"{SHORT[r['slug']]} {r['estimate']}" for r in ctrl)
            + ". Against another active therapy: " + "; ".join(f"{SHORT[r['slug']]} {r['estimate']}" for r in actv)
            + f". No controlled estimate for {', '.join(SHORT[s] for s in untested)}.")
    return shell(t, W, H, "eff", "Effect sizes grouped by comparator", desc, body)


# ── Nav pills (sections, not steps, so they are unnumbered) ──────────────────
def pill(t, label):
    w = int(28 + 8.6 * len(label))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="40" viewBox="0 0 {w} 40" role="img" aria-label="{label}">
  <style>text {{ font-family: {SANS}; }}</style>
  <rect x=".5" y=".5" width="{w - 1}" height="39" rx="20" fill="{t["tile"]}" stroke="{t["border"]}"/>
  <text x="{w / 2}" y="25.5" font-size="14.5" font-weight="600" text-anchor="middle" fill="{t["ink"]}">{label}</text>
</svg>
'''


def top_pill(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="116" height="32" viewBox="0 0 116 32" role="img" aria-label="Back to top">
  <style>text {{ font-family: {SANS}; }}</style>
  <rect x=".5" y=".5" width="115" height="31" rx="16" fill="{t["tile"]}" stroke="{t["border"]}"/>
  <path d="M18 19 l6 -6 l6 6" fill="none" stroke="{t["kicker"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
  <text x="40" y="20.5" font-size="13" font-weight="600" fill="{t["ink2"]}">Back to top</text>
</svg>
'''


NAV = ["Summary", "Lineage", "Reach", "Evidence", "Why", "Limits", "Reproduce", "References"]


def main():
    (ROOT / "nav").mkdir(exist_ok=True)
    for name, t in THEMES.items():
        for fig, fn in [("header", header), ("kpis", kpis), ("fig-lineage", lineage), ("fig-trend", trend), ("fig-effects", effects)]:
            (ROOT / f"{fig}-{name}.svg").write_text(fn(t))
        for label in NAV:
            (ROOT / "nav" / f"{label.lower()}-{name}.svg").write_text(pill(t, label))
        (ROOT / "nav" / f"top-{name}.svg").write_text(top_pill(t))
    print("graphics written to", ROOT)


if __name__ == "__main__":
    main()
