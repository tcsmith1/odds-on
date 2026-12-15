"""Student index: every question on the 90 papers (15 series, 2017-2025) -> the pack resource that revises it.

Inputs : tags_H.txt, tags_F.txt  (paper_series|q|marks|topic phrase|codes), made by auto.py + hand review (fix_H.txt, fix_F.txt, apply.py)
Output : project/<Tier>-exam-question-index.html  (one landscape A4 page per series, one table per paper)
         pdf/<Tier>-exam-question-index.pdf        (python3 build.py pdf; needs Chrome)
Codes  : T9 = worksheet No. 9 in that tier's pack (numbers match the worksheets, the contents page and the tracker)
         B.O.R H2 = Best of the rest sheet H2;  "-" = not covered by the pack.
Only question numbers, marks and topics are printed: no paper wording.
"""
import re, sys, base64, pathlib, subprocess, html as H

HERE = pathlib.Path(__file__).resolve().parent
(HERE / "project").mkdir(exist_ok=True); (HERE / "pdf").mkdir(exist_ok=True)

# ---------------------------------------------------------------- names
HT = {1:"Probability",2:"Combining ratios",3:"y = mx + c",4:"Percentages",5:"Expanding brackets",6:"Units & conversions",
 7:"Linear equations",8:"Angle facts",9:"Area & perimeter",10:"Laws of indices",11:"Fraction arithmetic",12:"Sharing in a ratio",
 13:"Graph shapes",14:"Bounds",15:"Venn diagrams",16:"Negative & fractional indices",17:"Linear inequalities",18:"Pythagoras",
 19:"Circle theorems",20:"Functions",21:"SOH CAH TOA",22:"Volume & surface area",23:"Direct & inverse proportion",24:"Algebraic proof",
 25:"Transformations",26:"Compound interest",27:"Speed, density & pressure",28:"Quadratics",29:"Surds",30:"Standard form",
 31:"Sequences",32:"Algebraic fractions",33:"Estimation",34:"Identities",35:"Primes, HCF & LCM",36:"Averages",37:"Graph transformations",
 38:"FDP & recurring decimals",39:"Simultaneous equations",40:"Tree diagrams",41:"Circles, arcs & sectors",42:"Counting outcomes",
 43:"Parallel & perpendicular lines",44:"Completing the square",45:"Histograms",46:"Cumulative frequency & box plots",
 47:"Reverse percentages",48:"Angles in polygons",49:"Rearranging formulae",50:"Real-life & motion graphs",51:"Vectors",
 52:"Similar shapes",53:"Properties of shapes",54:"Exact trig values",55:"Congruent triangles",56:"Sine rule",57:"Cosine rule",58:"Area = ½ab sin C"}
HFULL = {4:"Percentages of amounts + Percentage change", 28:"Solving quadratics + Factorising quadratics"}  # two sheets share these numbers
FT = {1:"Money & best buys",2:"Calculating with decimals",3:"Written methods",4:"Algebraic notation",5:"Squares, cubes & roots",
 6:"Solving equations",7:"Probability",8:"Time & timetables",9:"Substitution",10:"Metric units",11:"Percentages of amounts",
 12:"Fractions of amounts",13:"Writing & simplifying ratios",14:"Negative numbers",15:"Place value & ordering",16:"Forming expressions",
 17:"Area",18:"Angles",19:"Fractions, decimals & %",20:"Rounding & estimating",21:"Proportion & recipes",22:"Averages & range",
 23:"Sharing in a ratio",24:"Factors, multiples & primes",25:"Equivalent fractions",26:"Perimeter",27:"Coordinates & midpoints",
 28:"Percentage change","30s":"Sequences","30f":"Fraction operations",29:"Index laws",31:"Scale drawings & maps",32:"Order of operations",
 33:"Straight-line graphs",34:"Listing outcomes",35:"Expanding & factorising",36:"Show that (reasoning)",37:"Speed, density & pressure",
 38:"Real-life graphs",39:"Charts & pie charts",40:"2D shapes & circles",41:"Relative frequency",42:"Volume",43:"Standard form",
 44:"Rearranging formulae",45:"Venn diagrams",46:"Frequency trees",47:"SOH CAH TOA",48:"Function machines",49:"Inequalities"}
BOR = {  # sheet: (sheet title, [(topic, regex on the question's topic phrase)])
 "H1":("Graphs & inequalities",[("Trig graphs",r"sin|cos|tan|trig|periodic"),("Graphical inequalities",r"region"),("Quadratic inequalities",r"quadratic|squares"),("Exponential graphs",r"exponential")]),
 "H2":("Loci, bearings, scale & elevations",[("Bearings",r"bearing"),("Plans & elevations",r"plan|elevation|isometric"),("Scale drawings & maps",r"scale|map"),("Loci & constructions",r"loci|locus|construct|compass|bisector|perpendicular")]),
 "H3":("Iteration, best buys & circles",[("Iteration",r"iterat"),("Best buys & money",r"best|value|packs|cost"),("Point dividing a line in a ratio",r"ratio"),("Parts of a circle",r"circle|diameter")]),
 "H4":("Pie charts, scatter graphs & sampling",[("Pie charts",r"pie"),("Scatter graphs",r"scatter"),("Time series",r"time series"),("Sampling",r"sampl|bias|hypothesis")]),
 "F1":("Pythagoras, circles & surface area",[("Surface area",r"surface|net"),("Pythagoras",r"pythag|right-angled"),("Circumference & arc length",r"circumference|arc|perimeter|constant|semicircle"),("Area of circles & sectors",r"area|sector")]),
 "F2":("Bearings, constructions & 3D shapes",[("Bearings",r"bearing|compass direction"),("Plans & elevations",r"plan|elevation|isometric|views"),("Constructions & loci",r"loci|construct|compass|bisector"),("3D shapes & nets",r"net|face|edge|vert|solid|cube|prism|3d")]),
 "F3":("Transformations & similar shapes",[("Reflections & rotations",r"reflect|rotat|transformation"),("Translations & enlargements",r"translat|enlarg|vector|transformation"),("Similar shapes",r"similar|scale factor|ratios"),("Congruence",r"congru")]),
 "F4":("Graphs & simultaneous equations",[("Simultaneous equations",r"simultaneous"),("Inverse proportion",r"inverse|proportion"),("Cubic & reciprocal graphs",r"cubic|reciprocal"),("Quadratic graphs",r"quadratic|turning")]),
 "F5":("Probability trees & statistics",[("Tree diagrams",r"tree"),("Scatter graphs",r"scatter|correlation|best fit"),("Time series",r"time.series"),("Sampling & types of data",r"sampl|discrete|data collection|bias")]),
 "F6":("Measures, angles, vectors & exact trig",[("Reading scales & measuring",r"measur|number line|scale"),("Angles in polygons & angle words",r"polygon|angle"),("Column vectors",r"vector"),("Exact trig values",r"trig|sin|cos")]),
 "F7":("Identities, sequences & grouped data",[("Expressions, equations & identities",r"identit|expression|equation"),("Special sequences",r"sequence"),("Grouped data & freq. polygons",r"grouped|polygon"),("Area & volume units",r"unit")]),
}
SERIES = ["J17","N17","J18","N18","J19","N19","J20","J21","J22","N22","J23","N23","J24","N24","J25"]
def series_name(s):
    y = "20" + s[1:]
    if s in ("J20", "J21"): return f"November {y}"   # no June exams in 2020/21: the data stores those Novembers as J20/J21
    return ("June " if s[0] == "J" else "November ") + y

def bor_topic(sheet, phrase):
    hits = [t for t, rx in BOR[sheet][1] if re.search(rx, phrase.lower())]
    if sheet != "F3": hits = hits[:1]   # first match wins; F3 keeps both for "describe the transformation"
    return " / ".join(hits) if hits else BOR[sheet][0]

def describe(tier, code, phrase):
    """-> (code label, topic name)"""
    if code == "-": return "—", "Not in the pack: ask your teacher"
    if code.startswith("B:"):
        sh = code[2:]; return f"B.O.R {sh}", bor_topic(sh, phrase)
    k = code[1:]
    if tier == "H": return f"T{k}", HT[int(k)]
    if k in ("30s", "30f"): return "T30", FT[k]
    return f"T{k}", FT[int(k)]

NOTES = {}  # (series, paper, q) -> footnote text
def load(tier):
    D = {}
    for l in open(HERE / f"notes_{tier}.txt"):
        l = l.strip()
        if l and not l.startswith("#"):
            k, v = l.split("=", 1); ps, q = k.split("|"); p, s = ps.split("_"); NOTES[(s, p, int(q))] = v
    for l in open(HERE / f"tags_{tier}.txt"):
        ps, q, mk, phrase, codes = l.rstrip("\n").split("|")
        p, s = ps.split("_")
        D.setdefault(s, {}).setdefault(p, []).append((int(q), int(mk), [describe(tier, c, phrase) for c in codes.split()]))
    return D

# ---------------------------------------------------------------- page bits
INK, MUTE, RULE, ACC = "#16181D", "#4A4E57", "#E4E2DA", "#C2410C"
def fontcss():
    cands = [HERE.parent / "kt/pdf/node_modules/@fontsource", pathlib.Path("/tmp/fonts/node_modules/@fontsource")]
    css = ""
    for fam, wt, f in (("Space Grotesk", 700, "space-grotesk/files/space-grotesk-latin-700-normal.woff2"),
                       ("Inter", 400, "inter/files/inter-latin-400-normal.woff2"), ("Inter", 600, "inter/files/inter-latin-600-normal.woff2"),
                       ("Inter", 700, "inter/files/inter-latin-700-normal.woff2")):
        for c in cands:
            if (c / f).exists():
                b = base64.b64encode((c / f).read_bytes()).decode()
                css += f"@font-face{{font-family:'{fam}';font-weight:{wt};src:url(data:font/woff2;base64,{b}) format('woff2')}}"; break
    return css

CSS = f"""
@page {{ size: A4 landscape; margin: 0 }}
* {{ box-sizing: border-box }}
body {{ margin: 0; background: #EDEBE4; font-family: Inter, Arial, sans-serif; color: {INK} }}
.pg {{ width: 297mm; height: 210mm; padding: 10mm 12mm 8mm; background: #fff; margin: 0 auto 8mm; display: flex; flex-direction: column; gap: 4mm; overflow: hidden; page-break-after: always }}
@media print {{ body {{ background: #fff }} .pg {{ margin: 0 }} }}
header {{ display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid {INK}; padding-bottom: 2.5mm; gap: 16px }}
.kick {{ margin: 0; font-size: 11px; font-weight: 600; letter-spacing: .1em; text-transform: uppercase; color: {MUTE} }}
h1 {{ margin: 0; font-family: 'Space Grotesk', sans-serif; font-size: 27px; line-height: 1.05 }}
h2 {{ margin: 0 0 1.5mm; font-family: 'Space Grotesk', sans-serif; font-size: 17px }}
.right {{ margin: 0; font-size: 11.5px; color: {MUTE}; text-align: right }}
footer {{ margin-top: auto; display: flex; justify-content: space-between; font-size: 10px; color: {MUTE}; border-top: 1px solid #D5D2C6; padding-top: 1.5mm }}
.cols {{ display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 7mm; flex: 1; min-height: 0 }}
table {{ border-collapse: collapse; width: 100% }}
th {{ font-size: 9.5px; text-transform: uppercase; letter-spacing: .06em; color: {MUTE}; text-align: left; padding: 0 3px 2px; border-bottom: 2px solid {INK} }}
td {{ padding: 0 3px; border-bottom: 1px solid {RULE}; vertical-align: top; line-height: 1.25 }}
td.q {{ font-weight: 700; text-align: right; width: 24px }}
td.m {{ color: {MUTE}; text-align: center; width: 22px }}
td.c {{ font-weight: 700; white-space: nowrap; width: 62px }}
td.c.b {{ color: #6D28D9 }} td.c.n {{ color: {MUTE} }}
td.t {{ overflow: hidden }}
.fn {{ color: {ACC}; font-weight: 700; font-size: .8em; margin-left: 2px }}
.notes {{ font-size: 10px; color: {MUTE}; line-height: 1.35 }} .notes p {{ margin: 0 }}
td.t.n {{ color: {MUTE}; font-style: italic }}
.box {{ border: 2px solid {INK}; border-radius: 8px; padding: 3mm 4mm }}
.box p {{ margin: 0 0 1.2mm; font-size: 11px; line-height: 1.4 }}
.key td {{ font-size: 10px; height: 14.5px; border-bottom: 1px solid {RULE} }}
"""

def paper_table(rows, fs, rh, s, p, fn):
    out = [f'<table style="font-size:{fs}px"><tr><th style="text-align:right">Q</th><th>Mk</th><th>Code</th><th>Revise</th></tr>']
    for q, mk, items in rows:
        codes = "<br>".join(f'<span style="color:#6D28D9">{c}</span>' if c.startswith("B.O.R") else c for c, _ in items); names = "<br>".join(H.escape(n) for _, n in items)
        if (s, p, q) in NOTES:
            fn.append(NOTES[(s, p, q)]); names = names.replace("<br>", f'<sup class="fn">{len(fn)}</sup><br>', 1) if "<br>" in names else names + f'<sup class="fn">{len(fn)}</sup>'
        cls = " b" if items[0][0].startswith("B.O.R") else (" n" if items[0][0] == "—" else "")
        out.append(f'<tr style="height:{rh * len(items)}px"><td class="q">{q}</td><td class="m">{mk}</td>'
                   f'<td class="c{cls}">{codes}</td><td class="t{" n" if cls == " n" else ""}">{names}</td></tr>')
    return "".join(out) + "</table>"

def header(kick, title, right):
    return f'<header><div><p class="kick">{kick}</p><h1>{title}</h1></div><p class="right">{right}</p></header>'

def series_page(tier, TN, s, P):
    lines = max(sum(len(i) for _, _, i in P[p]) for p in P)
    rh = min(18, int(560 / (lines + 1))); fs = 11 if rh >= 17 else (10.5 if rh >= 16 else 10)
    fn = []
    cols = "".join(f'<div><h2>Paper {p[1]} <span style="font-family:Inter;font-size:11px;font-weight:600;color:{MUTE}">'
                   f'{"non-calculator" if p == "P1" else "calculator"} · {sum(m for _, m, _ in P[p])} marks</span></h2>{paper_table(P[p], fs, rh, s, p, fn)}</div>'
                   for p in ("P1", "P2", "P3"))
    return (f'<section class="pg" id="{s}">' + header(f"AQA 8300 {TN} · exam question index", series_name(s),
            "Got a question wrong? Find its code, go to that resource.<br>T = worksheet number · B.O.R = Best of the rest")
            + f'<div class="cols">{cols}</div>'
            + ('<div class="notes">' + "".join(f"<p><sup class='fn'>{i}</sup> {H.escape(t)}</p>" for i, t in enumerate(fn, 1)) + "</div>" if fn else "")
            + f'<footer><span>Odds On · {TN} exam question index · {series_name(s)}</span><span>The odds are on your side.</span></footer></section>')

def key_page(tier, TN, D):
    nT = 58 if tier == "H" else 49
    if tier == "H":
        items = [(f"T{k}", HFULL.get(k, HT[k])) for k in range(1, nT + 1)]
    else:
        items = [(f"T{k}", FT[k]) for k in range(1, 30)] + [("T30", "Sequences"), ("T30", "Fraction operations")] + [(f"T{k}", FT[k]) for k in range(31, nT + 1)]
    sheets = [s for s in BOR if s[0] == tier]
    bor = [(f"B.O.R {s}", BOR[s][0] + ": " + ", ".join(t for t, _ in BOR[s][1])) for s in sheets]
    def ktab(xs, bcls=""):
        return '<table class="key">' + "".join(f'<tr><td class="c{bcls}" style="width:48px">{c}</td><td>{H.escape(n)}</td></tr>' for c, n in xs) + "</table>"
    half = -(-len(items) // 2)
    n_q = sum(len(D[s][p]) for s in D for p in D[s]); n_b = sum(1 for s in D for p in D[s] for r in D[s][p] if any(c.startswith("B.O.R") for c, _ in r[2]))
    n_fn = sum(1 for k in NOTES if k[0] in D)
    prob = {"H": "Probability came up on every paper, but often as a tree diagram (T40) or a Venn diagram (T15). This index sends each question to the worksheet that fits it best, so probability is spread across T1, T40 and T15. Revise all three.",
            "F": "Probability questions come in many forms. This index sends each one to the worksheet that fits it best, so probability is spread across T7 Probability, T41 Relative frequency, T45 Venn diagrams, T46 Frequency trees and B.O.R F5 (tree diagrams). Revise them all."}[tier]
    contents = " · ".join(f'<a href="#{s}" style="color:{INK}">{series_name(s).replace("November", "Nov")}</a>' for s in SERIES)
    how = (f'<div class="box" style="display:flex;flex-direction:column;gap:0">'
           f'<p style="font-family:\'Space Grotesk\';font-size:15px;font-weight:700;margin-bottom:2mm">How to use it</p>'
           f'<p><b>1. Find your paper.</b> One page per exam series, with Paper 1, 2 and 3 side by side.</p>'
           f'<p><b>2. Mark what you dropped.</b> Go through your marked paper and circle every question where you lost marks.</p>'
           f'<p><b>3. Go to the code.</b> <b>T9</b> means worksheet No. 9 in your revision pack. Do its exam-style check first: 36+ out of 40 and you can move on. <b style="color:#6D28D9">B.O.R</b> means the Best of the rest pack, sheet H1–H4 or F1–F7.</p>'
           f'<p><b>4. Two codes?</b> The question mixes two topics. Revise both.</p>'
           f'<p><b>5. Track it.</b> Colour the topic on your revision tracker, then try the question again a few days later.</p>'
           f'<p style="margin-top:2mm;color:{MUTE};font-size:10.5px">{n_q:,} questions from all {len(SERIES)} series (June 2017 to June 2025). '
           f'{n_b} go to Best of the rest. {n_fn} have no perfect match: they get the closest worksheet and a little number <sup class="fn">1</sup> with a note at the bottom of the page. '
           f'Whole questions are tagged, not parts (a), (b), so a long question can touch more than its main topic.</p>'
           f'<p style="margin-top:1.5mm;font-size:10.5px"><b>Why isn\'t {"T1" if tier == "H" else "T7"} on every paper?</b> {prob}</p>'
           f'<p style="margin-top:1mm;font-size:10.5px"><b>Jump to:</b> {contents}</p></div>')
    return (f'<section class="pg">' + header(f"AQA 8300 {TN} revision pack", "Exam question index",
            "Every question on every past paper,<br>matched to the worksheet that revises it")
            + f'<div style="display:grid;grid-template-columns:1.4fr 1fr 1fr 1.15fr;gap:5mm;flex:1;min-height:0">{how}'
            + f'<div><h2>Worksheets</h2>{ktab(items[:half])}</div><div><h2>&nbsp;</h2>{ktab(items[half:])}</div>'
            + f'<div><h2 style="color:#6D28D9">Best of the rest</h2>{ktab(bor, " b")}</div></div>'
            + f'<footer><span>Odds On · {TN} exam question index</span><span>Revise what you got wrong. You\'ve got this.</span></footer></section>')

def build(tier):
    TN = {"H": "Higher", "F": "Foundation"}[tier]; D = load(tier)
    assert sorted(D) == sorted(SERIES) and all(sorted(D[s]) == ["P1", "P2", "P3"] for s in D)
    body = key_page(tier, TN, D) + "".join(series_page(tier, TN, s, D[s]) for s in SERIES)
    f = HERE / "project" / f"{TN}-exam-question-index.html"
    f.write_text(f'<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><title>{TN} exam question index · Odds On</title>'
                 f'<meta name="viewport" content="width=device-width, initial-scale=1"><style>{fontcss()}{CSS}</style></head><body>{body}</body></html>')
    return f

if __name__ == "__main__":
    for t in ("H", "F"):
        f = build(t); print("built", f.name)
        if "pdf" in sys.argv:
            out = HERE / "pdf" / f.name.replace(".html", ".pdf")
            subprocess.run(["google-chrome", "--headless=new", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                            f"--print-to-pdf={out}", f.as_uri()], check=True, capture_output=True); print("pdf", out.name)
