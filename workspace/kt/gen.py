T = {
5: ("Most likely to appear", "#9A3412", "#FDEDE7", [
 ("Laws of indices","negative & fractional powers"),("Exact trig & trig graphs","exact values, sin/cos/tan curves"),
 ("Surds","simplify, rationalise, show integer"),("Ratio","sharing, combining ratios"),
 ("Straight-line graphs","gradient, y = mx + c, perpendicular"),("Probability","tree, Venn or frequency tree"),
 ("Averages & spread","median, IQR, comparing")]),
4: ("More likely than not", "#92400E", "#FEF3C7", [
 ("Standard form","calculate without a calculator"),("Sequences","geometric, quadratic, nth term"),
 ("Recurring decimals","convert & prove algebraically"),("Venn diagrams","set notation ∩ ∪ ′"),
 ("Simultaneous equations","linear, often in context"),("Quadratics","factorise & solve"),
 ("Expanding brackets","double & triple"),("Circles & sectors","arc, area, in terms of π"),
 ("Circle theorems","tangents, cyclic quads, proof"),("Cumulative freq & box plots","quartiles, IQR, compare"),
 ("Transformations","describe fully, vectors"),("Fractions","mixed numbers, × ÷ + −"),
 ("Algebraic fractions","simplify, add, solve"),("Inequalities","solve, number lines"),
 ("Percentages","multipliers, reverse %"),("Estimation","round to 1 s.f."),
 ("Volume & surface area","cylinders, spheres, prisms")]),
3: ("Roughly 50/50", "#1E4E7C", "#E6EFF8", [
 ("Tree diagrams","incl. without replacement"),("Completing the square","& turning points"),
 ("Equation of a circle","x² + y² = r², tangents"),("Similar shapes","area & volume scale factors"),
 ("Proportion & work rate","inverse proportion"),("Graph transformations","f(x) + a, f(x + a), −f(x)"),
 ("Graph shapes","quadratic, cubic, reciprocal"),("Compound measures","speed, density"),
 ("Bounds","upper/lower, error intervals"),("Identities","equate coefficients")]),
2: ("Less likely", "#1E6B41", "#E5F3EA", [
 ("Rearranging formulae","subject appears twice"),("Fraction of an amount","one quantity of another"),
 ("Prime factors","HCF & LCM, index form"),("Algebraic proof","consecutive, odd & even"),
 ("Velocity-time graphs","gradient & area"),("Vectors","in terms of a and b"),
 ("Functions","composite & inverse"),("SOHCAHTOA & Pythagoras","non-calculator angles"),
 ("Sine & cosine rule","spot the error, ½ab sin C"),("Angles & polygons","interior/exterior, equations"),
 ("Congruence","SSS, SAS, ASA, RHS"),("Quadratic inequalities","solve & show on a line"),
 ("Relative frequency","expected outcomes")]),
1: ("Least likely to appear", "#374151", "#EEEEE8", [
 ("Loci & constructions","bisectors, regions"),("Histograms","frequency density"),
 ("Scatter & time series","correlation, trends"),("Counting","product rule"),
 ("Iteration","iterative formulae"),("Graphical inequalities","shade a region"),
 ("Unit conversions","area & volume units"),("Dividing a line","in a ratio")]),
}
HEAD = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Space+Grotesk:wght@600;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#16213A}}a:hover{{color:#C2410C}}
</style>
</helmet>
<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 40px 40px 32px; background: #FFFFFF; color: #16213A; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 18px">
'''
FOOT = '''<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 12px; color: #4B5563; border-top: 1px solid #D5D2C6; padding-top: 10px">
<span>AQA GCSE Maths Higher · Paper 1 (non-calculator) · based on 15 June & November papers, 2017–2025</span>
<span>Page {n} of 2</span>
</footer>
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":794,"height":1123}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
from codes import P1NAME
def tier(n):
    label, ink, bg, items = T[n]
    stars = "★"*n + "☆"*(5-n)
    out = [f'<section style="display: flex; flex-direction: column; gap: 8px">',
           f'<div style="display: flex; align-items: baseline; gap: 12px; border-bottom: 2px solid {ink}; padding-bottom: 4px">',
           f'<h2 style="margin: 0; font-size: 24px; letter-spacing: 2px; color: {ink}; font-weight: 700" aria-label="{n} stars">{stars}</h2>',
           f'<p style="margin: 0; font-size: 14px; font-weight: 600; color: {ink}">{label}</p></div>',
           '<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px">']
    for name, sub in items:
        out.append(f'<div style="background: {bg}; border-radius: 8px; padding: 6px 10px; height: 44px; box-sizing: border-box; display: flex; flex-direction: column; justify-content: center">'
                   f'<p style="margin: 0; font-size: 14px; line-height: 17px; font-weight: 600; color: #16213A">{name}</p>'
                   + (f'<p style="margin: 0; font-size: 12px; line-height: 15px; font-weight: 700; letter-spacing: 0.02em; color: {ink}">{" · ".join(P1NAME[name].split())}</p></div>' if P1NAME.get(name) else f'<p style="margin: 0; font-size: 12px; line-height: 15px; font-style: italic; color: #374151">{sub} (no Sparx code)</p></div>'))
    out.append('</div></section>')
    return "\n".join(out)

header = '''<header style="display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid #16213A; padding-bottom: 12px">
<div style="display: flex; flex-direction: column; gap: 4px">
<p style="margin: 0; font-size: 13px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #9A3412">AQA GCSE Maths · Higher tier · January 2027</p>
<h1 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-size: 40px; line-height: 1; font-weight: 700">Paper 1 Key Topics</h1>
</div>
<p style="margin: 0; font-size: 12px; line-height: 1.4; color: #374151; max-width: 290px; text-align: right">Non-calculator. Ratings come from every June and November Paper 1 since 2017. They are a guide, not a guarantee: anything on the specification can appear.</p>
</header>'''
p1 = HEAD.format(title="Paper 1 Key Topics – page 1") + header + "\n" + tier(5) + "\n" + tier(4) + "\n" + tier(3) + "\n" + FOOT.format(n=1)
notes = '''<section style="display: flex; flex-direction: column; gap: 10px; background: #F7F7F2; border-radius: 10px; padding: 18px 20px">
<h2 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-size: 20px; font-weight: 700">How the stars were decided</h2>
<p style="margin: 0; font-size: 13px; line-height: 1.5">Every question on fifteen Paper 1 Higher papers (9 June, 6 November, 2017–2025) was sorted by topic, then counted. November papers count the same as June: same specification, same examiners, same format.</p>
<p style="margin: 0; font-size: 13px; line-height: 1.5"><strong>★★★★★</strong> on 13 or more of the 15. <strong>★★★★</strong> on 8 to 12. <strong>★★★</strong> on 6 or 7, or rising recently. <strong>★★</strong> on 2 to 5. <strong>★</strong> once or twice.</p>
<p style="margin: 0; font-size: 13px; line-height: 1.5">Non-calculator trigonometry (exact values or trig graphs) has been on every paper, usually near the end. Surds and indices often hide inside other questions, so practise them in combination.</p>
<p style="margin: 0; font-size: 13px; line-height: 1.5">The U-codes are Sparx Maths topic codes. Type one into Sparx to practise that topic.</p>
</section>
<section style="display: flex; flex-direction: column; gap: 8px; border: 2px solid #16213A; border-radius: 10px; padding: 18px 20px">
<h2 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-size: 20px; font-weight: 700">How to use this sheet</h2>
<p style="margin: 0; font-size: 13px; line-height: 1.5">1. Tick every 5★ and 4★ topic you can already do. Revise the rest first.</p>
<p style="margin: 0; font-size: 13px; line-height: 1.5">2. Then work through the 3★ topics. They are a coin flip, and together they are worth a lot of marks.</p>
<p style="margin: 0; font-size: 13px; line-height: 1.5">3. Leave the 1★ and 2★ topics until last, but do not ignore them completely.</p>
</section>'''
p2 = HEAD.format(title="Paper 1 Key Topics – page 2") + tier(2) + "\n" + tier(1) + "\n" + notes + "\n" + FOOT.format(n=2)
open("project/Main.dc.html","w").write(p1); open("project/Page2.dc.html","w").write(p2)
import json
json.dump({"v":3,"createdOnFiles":{"v":1,"at":"2026-11-19T15:20:00Z"},"title":"Paper 1 Key Topics – AQA Higher","launch":{"view":"canvas"},"pages":[],
 "boards":{"Main.dc.html":{"x":0,"y":0,"w":794,"h":1123,"title":"Page 1 – 5, 4 and 3 stars"},"Page2.dc.html":{"x":874,"y":0,"w":794,"h":1123,"title":"Page 2 – 2 and 1 stars"}},
 "order":["Main.dc.html","Page2.dc.html"],"notes":{},"designSystems":[]}, open("project/canvas.json","w"))
print("ok")
