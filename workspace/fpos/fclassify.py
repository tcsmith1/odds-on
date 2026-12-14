"""Map each recorded Foundation question (one-line topic) to the worksheet(s) covering it. Fixed keyword rules.
Includes the proposed new sheets (marked NEW) so coverage can be measured with and without them."""
import re, glob, json, os
NEW={"f-algreason","f-venn","f-freqtree","f-trig","f-ineq","f-functions","f-errint","f-density"}
R=[
("f-money", r"money|cost|pay|bank|price|wage|profit|fines|offers|savings|notes|coins|bill|tax|insurance|ticket|trip|charity|fees|commission|best buy|best value|bestbuy|cheapest|unit price|unit cost|bulk|unitary|hire", r"coin algebra|ratio of coin|coins value ratio|pay rates|graph"),
("f-decimals", r"decimal (arithmetic|multiplication|division|subtraction)|decimals by powers|multiplying decimals|fraction and decimal arithmetic|decimal division|powers and decimal arithmetic|indices with decimals|calculator", r"compar|order|fraction to|to fraction"),
("f-written", r"number cards? calculation|placing numbers|number placement|multiplying to target|pairs and totals|number grid|comparing calculation|number properties and calculation|integer box|set totals|coaches|packs and weekly|long multiplication|written|two-digit|multiplication and division|division with remainders|multiplication table|addition calculation|integer arithmetic|multiplication of", None),
("f-notation", r"algebraic expressions|simplifying and solving algebra|simplif\w* (algebra|linear)|algebraic (products|terms|notation|expression interp)|algebra terminology|algebraic terms|simplifying algebra|equivalent algebra|matching algebra|algebraic expression equiv|expressions and multiples|algebraic expressions with fractions|simplifying and equivalent", r"fraction"),
("f-powers", r"square|cube|root|powers of|evaluating indices|powers and roots|power", r"powers of ten|standard form|index|pythag|cube numbers and primes|cubes from|square base|magic square"),
("f-solve", r"simplifying and solving algebra|solving (linear|equations)|linear equation|solve|inverse operations|finding x|equations with", r"simultaneous|inequal|quadratic"),
("f-prob", r"probab|spinner|\bdice\b|sample space|outcomes", r"relative|frequency tree|venn|tree diagram|estimat"),
("f-time", r"\btime\b|hours|minutes|timetabl|calendar|duration|dates|days", r"distance-time|time series|time-series|speed|average speed|rate and time"),
("f-subst", r"substitut|formula|points formula", r"rearrang|chang|writing formula|writing linear formula|from words|inverse proportion"),
("f-units", r"unit conversion|\bunits\b|\bmetric\b|mm and cm|millimetres|centimetres|metres|imperial|gallons|capacity|convert|units of length|length unit|ordering distances", r"map|scale|area unit|currency|pressure|units digit|fraction"),
("f-pctamt", r"percentage from two scores|percentage comparison|percentage ratio|checking percentage|percentage of|percentages$|^percentages|percentage and fraction of grid|percentages and|percent of|percentage remainder|shaded grid|shaded area", r"change|increase|decrease|reverse|compound|reduction"),
("f-fracamt", r"finding half|fractions? of (a |an )?(amount|quantit|number|pounds|area|heights|total|seat|average|kilometres|time|pints)|fraction of|fractions of", r"compar|operation|arithmetic"),
("f-ratiosimp", r"simplif\w* ratio|ratio simplification|ratio (form|equivalence|comparison|interpretation|reasoning|to fraction|in simplest|expressions|equations|and fractions?|and squaring|and integers|chains|change|of counters|on lines|of discs|of wins|and percentages|of paint)|equivalent ratios|area ratio|perimeter ratio|ratio and bar charts|ratios and fractions", None),
("f-negatives", r"negative", None),
("f-place", r"number line reading|reading decimals on number line|powers of ten|place value|ordering (decimals|distances|negative)|comparing decimal|units digit|digits, multiples", None),
("f-forming", r"forming|writing (an? )?(expression|equation|formula|linear formula)|formula from words|equations from words|word problem|algebra with|ages word|mean of ages|consecutive integers expression|expressions and multiples|perimeter with algebra|algebraic perimeter", None),
("f-area", r"\barea\b|triangle area|area on grids|trapezium", r"surface|circle|sector|scale factor|ratio|net area|pressure|semicircle|angles|square base"),
("f-angles", r"exterior angles of triangles|\bangles?\b|parallel lines and angles|alternate|corresponding|bearings and angles", r"exterior angles of polygons|polygon exterior|interior|polygon|trigonom|bisector|construct|special angles|coordinates and right|types|area"),
("f-fdp", r"fraction to decimal|decimal to fraction|fractions, decimals|fraction decimal|percentage fraction decimal|equivalent fractions and percentages|fraction percentage|fractions and percentages|decimals to fractions|comparing decimals and fractions|ordering fractions|comparing fractions and percentages|equivalent values|fractions, decimals, percentages", None),
("f-rounding", r"\bround(ing)?\b|estimat|significant|approximat", r"bounds|error|probabilit|scatter|series|graph|data interpretation"),
("f-proportion", r"rate per minute|work rate|proportion|recipe|exchange|currency|scaling", r"inverse|ratio and proportion"),
("f-averages", r"mean|median|mode|range|averages|average(?! speed)|statistics|comparing (data|grouped)|outlier|effects of changing data|frequency table|grouped", r"average speed|line of best"),
("f-ratioshare", r"ratio and paint|distance and ratio|ratio with fractions|ratio and equations|ratio and area|shar|ratio and (money|sum|milk|fraction money|teacher|mixtures|sharing|probability|fridge)|dividing in ratio|ratio division|ratio with total|ratio word|mortar|ratio of coin|coins value ratio|ratio and linear|ratio and straight|ratio and proportion|ratios and probability|fractions and ratio", None),
("f-factors", r"factor|multiple|prime|hcf|lcm|common", r"scale factor|factoris"),
("f-fracsimp", r"simplifying fractions|equivalent fractions|fraction simplification|comparing fractions|fraction on number line|fraction values|fraction midpoint|fraction and decimal inequal", None),
("f-perim", r"perimeter", r"area"),
("f-coords", r"coordinates|midpoint|vertex coordinates", r"line|graph"),
("f-pctchange", r"percentage (increase|decrease|change|reduction)|percentage cost reduction|percent change|reverse percent|compound (interest|percentage)|interest|successive percentage|percentages and reverse|percentage compound|wage increase", None),
("f-indices", r"index laws|indices|powers and indices", r"fractional|negative"),
("f-sequences", r"sequence|term-to-term|nth term|progression|pattern|triangular numbers|fibonacci", None),
("f-fracarith", r"adding fractions|fraction (addition|arithmetic|calculation|subtraction|and division)|mixed number|dividing mixed|subtracting fractions|fraction operations|fractions and unit conversion|multiplication and fraction", None),
("f-scale", r"scale (drawing|plans|maps)|map scale|map|scale drawings", None),
("f-bidmas", r"order of operations|bidmas|inserting operations|operations to balance|ordering calculations", None),
("f-lines", r"linear graph|straight line|line equation|equation of (a )?(straight )?line|gradient|y-intercept|parallel line|drawing linear|plotting linear|linear relationships|graph intercepts|coordinates on (a )?(straight )?lines?|lines$", r"parallel lines and angles|angles|number line"),
("f-counting", r"combination|listing|systematic|possible orders|permutation|team", None),
("f-expand", r"expand|factoris|brackets|binomial|quadratic (solutions|roots)|solving quadratic", r"prime|order of operations"),
("f-speed", r"speed|distance, time|distance time|rate and time|rates and time", r"graph"),
("f-density", r"density|pressure", None),
("f-realgraph", r"distance-speed|conversion graph|distance-time|real-life|graphs of volume|reading graph|line graph|graph reading|time series|time-series|linear cost graph|cost graphs|pay graph|graphs and (unit|rates)|linear graphs and (rates|pay)|direct proportion graph|reading and completing line", None),
("f-charts", r"bar chart|pictogram|pie chart|two-way table|reading tables|data tables|tally|chart", r"frequency table"),
("f-shapes", r"symmetry|circle (parts|terminology|properties|radius|vocab|constant)|parts of circle|circle region|chord|properties of (shapes|quadrilaterals|polygons|cube|3d)|quadrilateral|rhombus|polygon number of sides|dotty|triangle and circle terminology|circle vocabulary|angle types|types of angles", r"angles in|area|volume"),
("f-relfreq", r"relative frequency|estimating probability|bias|experiments|trials", None),
("f-volume", r"volume|cuboid|prism|cylinder|sphere|hemisphere|cone|pyramid|cubes", r"surface|faces|edges|nets|elevation|area"),
("f-stdform", r"standard form", None),
("f-rearr", r"rearrang|changing the subject", None),
("f-transform", r"reflect|rotat|translat|transformation|enlargement|vector", r"symmetry"),
# proposed new sheets
("f-algreason", r"^(?!.*(triangle proof|pythagoras|unit conversion and proof|quadrilateral proof)).*(show that|proof|proving|parity|odd and even|odd, prime|algebraic (reasoning|statements|identity)|identities|evaluating statements|properties of positive|sign of expressions|comparing algebraic|possible values|consecutive integers|integer problem|number sums reasoning|algebraic expression interp)", None),
("f-venn", r"venn|set notation", None),
("f-freqtree", r"frequency tree", None),
("f-trig", r"trigonom|sine|cosine|soh", None),
("f-ineq", r"inequalit", r"triangle"),
("f-functions", r"function machine|number machine|function", None),
("f-errint", r"error interval|bounds", None),
]
def classify(t):
    t=t.lower(); return [s for s,inc,exc in R if re.search(inc,t) and not (exc and re.search(exc,t))]
def load():
    Q=[]
    for f in sorted(glob.glob("/home/claude/fpos/P?_*.txt")):
        paper,sit=os.path.basename(f)[:-4].split("_"); L=[l.strip().split("|") for l in open(f) if l.strip()]
        for i,(q,mk,top) in enumerate(L):
            Q.append(dict(paper=paper,sit=sit,q=int(q),n=len(L),pos=(i+0.5)/len(L),marks=int(mk),topic=top,sheets=classify(top)))
    return Q
if __name__=="__main__":
    Q=load(); json.dump(Q,open("/home/claude/fpos/fquestions.json","w"),indent=0)
    un=[x for x in Q if not x["sheets"]]; print(len(Q),"questions;",len(un),"unmapped,",sum(x['marks'] for x in un),"marks")
    for x in un: print(f'{x["paper"]} {x["sit"]} Q{x["q"]} [{x["marks"]}] {x["topic"]}')
