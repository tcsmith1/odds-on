"""Map each recorded Higher question (topic phrase) to the worksheet(s) that cover it.
Fixed keyword rules; a question can map to more than one sheet. Re-run unchanged when new papers are added."""
import re, glob, json, os
R=[  # (sheet, include-regex, exclude-regex)
("h-trees", r"tree diagram|tree probab|with(out)? replacement|replacement|conditional prob", r"frequency tree"),
("h-relfreq", r"probab|relative freq|expected freq|frequency tree|\bdice\b|spinner|coin|biased|two sixes|sampling bias", r"tree diagram|with(out)? replacement|venn|set notation"),
("h-venn", r"venn|set notation", None),
("h-ratioshare", r"shar(e|ing)|ratio and money|ratio with total|ratio and sum|ratio and word|ratio and teacher|ratio and pattern|ratio of money|linear savings ratio|^ratio$|ratio and proportion|ratio and fraction|fractions and ratio|fraction sharing|ratio, cost|ratio of pay|ratio and mixtures|ratio and percentages|ratio and percentage", None),
("h-ratiocombine", r"combin\w* ratio|changing ratio|ratio from|ratio equivalence|algebraic ratio|ratio with fractions|percentage ratio|percentage as ratio|ratio as fraction|simplifying ratio|ratio simplification|ratio and angle|perimeter ratio|indices and ratio|index laws and ratios|fraction from ratio|graph ratio|ratio and fractions|fractions and ratios|area ratio|ratio of areas|biased coin probability ratios|probability with ratios|density and mass ratio|fridge capacity ratios|volume ratio|surface area ratio|ratio and profit|ratio and percentage", r"sharing"),
("h-perp", r"circle equation|equation of (a )?circle|perpendicular|parallel line(s)? equation|equation of line parallel|parallel lines and gradient|circle tangent coord|tangent gradient|circle equation and tangent|line intersecting circle|circle and line equation|circle and coordinate|tangent to circle", r"perpendicular bisector|perpendicular distance"),
("h-lines", r"collinear|parallelogram coordinates|straight line|equation of (a )?line|y-intercept|intercept|linear graph|plotting linear|linear formula from|gradient (of|between)|gradients|midpoint|coordinates on (a )?(straight )?line|line intersection|intersection of two lines|lengths of lines|coordinates on line section|line segment|linear and quadratic graph|quadratic line intersection|quadratic and linear intersection|linear versus quadratic", r"perpendicular|parallel lines and gradient|curve|angle|number line|vector"),
("percentages", r"two-way tables and percent|percentage of|percentages of|percentage discount|percentage tax|tax|percentages from|fraction equivalence percentages|percentages in venn|percentages of discs|percentage comparison|percentage profit|best value|value comparison|minimum cost|packs and|best-value", r"reverse"),
("pctchange", r"percentage (increase|decrease|change)|percentage comparison|as a percentage|mean percentages|percentage increase|prime numbers and percentages|percentage profit", r"reverse|compound|repeated|successive"),
("reverse", r"reverse percent|percentages reverse|percentage reverse", None),
("h-compound", r"compound|repeated percentage|successive percentage|exponential (growth|model|functions)|exponential model|indices and exponential", r"compound shape|compound area"),
("h-expand", r"expand|brackets|multiplying algebraic|simplifying algebraic expression|algebraic simplification|simplify\w* expression", r"surd"),
("h-factorise", r"factoris|difference of (two )?squares", r"prime"),
("h-sequences", r"sequence|nth term|progression|fibonacci|triangular number|term rule", r"iterative"),
("h-measures", r"population densit|speed|density|pressure|units of density|work rate|distance, time|distance time", r"speed-time|velocity|distance-time|speed from distance-time|frequency density"),
("h-averages", r"\bmean\b|median|\bmode\b|\brange\b|averages|grouped data|frequency table|interpreting statistical|outlier|data types", r"interquartile|box plot|cumulative|histogram"),
("h-cumfreq", r"cumulative|box plot|quartile", None),
("h-histograms", r"histogram", None),
("h-volume", r"volume|surface area|prism|cylinder|cone|sphere|hemisphere|pyramid|cuboid|3d (shape|solid)|faces of|edges", r"similar solids|similar cones|similar shapes surface"),
("h-units", r"unit conversion|units of area|area unit|volume unit|\bmetric\b|map scale|convert\w* .*units|consistent metric|rates, unit|rate unit|kilometres|scale drawing|units and|capacity comparison units", r"decimal"),
("equations", r"linear equation|forming equations|forming and solving|solve\w* .*equation both|balancing weights|solving equations|solving linear|fraction equations", r"simultaneous|quadratic|algebraic fraction equation|to 2dp|inequal"),
("h-solvequad", r"quadratic (equation|formula|roots|graph roots|graph solutions|from|form)|solving quadratic|roots of quadratic|quadratic using formula|rectangle area quadratic|area, quadratic|quadratic from area|integer solutions of quadratic|quadratic table|quadratic repeated root", r"inequal|sequence|nth term|transform"),
("h-angles", r"\bangles?\b|parallel lines|parallelogram and triangle|triangle and parallelogram propert|quadrilateral propert|rhombus|congruent rectangles", r"polygon|interior|exterior|circle|bearing|trig|sine|cosine|bisector|elevation|enlargement|octagon|equation|gradient|pie chart"),
("polygons", r"polygon|interior angle|exterior angle|octagon", None),
("area", r"\barea\b|perimeter|trapezium|parallelogram geometry|compound shape|composite area|pentagon", r"surface|sector|circle|semicircle|quarter|sine|scale|similar|unit|surds|triangle area with surds|area of triangle|ratio|upper bound triangle area|pressure|trapezium rule"),
("h-circlearea", r"circle area|area of circle|circle and sector|sector|arc length|arcs|circumference|semicircle|quarter circle|circle areas|circle and arc|circle and semicircle", r"theorem"),
("indices", r"index law|indices|powers|power of|cube root|square and cube|cube numbers|cube roots|exponents", r"negative and fractional|fractional ind|negative ind|fractional power|negative powers|standard form"),
("h-negidx", r"negative and fractional|fractional ind|negative ind|fractional power|negative powers|reciprocals?\b(?!.*(graph|proportion|relationship))|zero index|indices and fractions|indices and fractional", None),
("h-proportion", r"proportion", r"ratio and proportion|fractions, ratio, proportion|pie chart"),
("fractions", r"fraction arithmetic|fractions of|fraction of a|fraction of kilometres|mixed number|dividing mixed|fraction addition|fraction division|subtracting fractions|negative fraction|fraction and mixed|fractions and decimals in calc|fraction of decimal|integers and fractions|fractions and rates|fractions and percentages|fractions, ratio|voting fractions", r"algebraic|indices"),
("h-fdp", r"recurring|decimal to fraction|decimals to fraction|fraction to decimal|ordering decimals|comparing decimal|rounding and comparing|fraction midpoint|ordering surds and decimals|reciprocal of fraction|reciprocals of fractions", None),
("h-bounds", r"bound|error interval|truncation|rounding", r"integer bounds exponents|cube numbers bounds|integer bounds from inequality"),
("h-graphs", r"sketch|cubic graph|reciprocal graph|exponential graph|identifying graph|graph equations|point on cubic|coordinates on a curve|plotting cubic|exponents and curves|substituting into curve|quadratic curve equation", r"criticism"),
("h-reallife", r"distance-time|speed-time|velocity|real-life|rate of change|gradient of curve|time series|reading graph|line graph|depth change|tank|ball motion|rate from graph|graphs and rate|graphs and proportion|average rate|average speed from graph", None),
("h-algfrac", r"algebraic fraction|fractions from patterns|algebra with fractions|algebraic fractions", None),
("h-inequalities", r"inequalit|integer solutions to ineq|number line", r"quadratic inequal|region|with squares|midpoint"),
("h-pythag", r"pythagoras|cube diagonal|circle radius pythag|right-angled triangle side|right-angled triangle length|pentagon perimeter", None),
("h-circles", r"circle theorem|cyclic quadrilateral|alternate segment|circle tangent theorem|circle tangent proof|circle tangent radius|tangent and cyclic|circle geometry and angles|circle theorems", None),
("h-vectors", r"vector", r"translation|column vector translation"),
("h-functions", r"function|number machine", r"transformation|translation|periodic|exponential functions|trigonometric|sine function"),
("h-surds", r"surd", None),
("h-trig", r"trigonometry|soh|right-angled trigonometry|trigonometry angle|cuboid trigonometry|trigonometry in|right-angled triangle trigonometry|bearings and trigonometry", r"exact|graph"),
("h-exacttrig", r"exact trig|trigonometric exact|exact value of expression|cosine values of angles|exact trigonometric", None),
("h-primes", r"prime|hcf|lcm|highest common|lowest common|remainders and divisibility", r"prime and parity"),
("h-simul", r"simultaneous", None),
("rearrange", r"rearrang|subject", None),
("h-stdform", r"standard form", None),
("h-identities", r"identit|equating\w* coefficient|coefficients|algebraic truth statements|possible values of expressions", r"trigonometric identities"),
("h-cts", r"completing (the )?square|turning point", None),
("h-sinerule", r"\bsine rule|area and sine", None),
("h-cosrule", r"cosine rule", None),
("h-area", r"area of triangle|triangle area with|area and sine|upper bound triangle area|sail area", None),
("h-bearings", r"bearing", None),
]
def classify(t):
    t=t.lower(); out=[]
    for s,inc,exc in R:
        if re.search(inc,t) and not (exc and re.search(exc,t)): out.append(s)
    return out
def load(folder):
    Q=[]
    for f in sorted(glob.glob(folder+"/P?_*.txt")):
        paper,sit=os.path.basename(f)[:-4].split("_"); L=[l.strip().split("|") for l in open(f) if l.strip()]
        n=len(L)
        for i,(q,mk,top) in enumerate(L):
            Q.append(dict(paper=paper,sit=sit,q=int(q),n=n,pos=(i+0.5)/n,marks=int(mk),topic=top,sheets=classify(top)))
    return Q
if __name__=="__main__":
    Q=load("/home/claude/pos"); json.dump(Q,open("/home/claude/pos/questions.json","w"),indent=0)
    un=[x for x in Q if not x["sheets"]]
    print(len(Q),"questions;",len(un),"unmapped")
    for x in un: print(f'{x["paper"]} {x["sit"]} Q{x["q"]} [{x["marks"]}] {x["topic"]}')
