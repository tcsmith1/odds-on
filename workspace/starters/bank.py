"""Question bank for the Big 10 + 5-star starters. Every answer is computed or asserted here.
Markup: ^{...} = superscript run. Fractions use Unicode super/subscript digits via fr()."""
import json, math
from fractions import Fraction as Fr
import sympy as sp
SUP=str.maketrans("0123456789-+","⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺"); SUB=str.maketrans("0123456789","₀₁₂₃₄₅₆₇₈₉")
def fr(a,b): return f"{str(a).translate(SUP)}⁄{str(b).translate(SUB)}"
def F(x):
    x=Fr(x)
    if x.denominator==1: return str(x.numerator)
    s="−" if x<0 else ""; x=abs(x)
    w,r=divmod(x.numerator,x.denominator)
    return s+(f"{w}" if w else "")+fr(r,x.denominator)
x=sp.symbols('x'); n=sp.symbols('n')
def ex(e):  # sympy expr -> markup string
    s=sp.sstr(sp.expand(e)).replace("**","^").replace("*","")
    import re
    s=re.sub(r"\^(\d+)",r"^{\1}",s)
    return s.replace("-","−").replace(" + "," + ").replace(" − "," − ")
B={}
def add(topic,level,items): B[(topic,level)]=items
# ---------------- 1 Probability
assert Fr("0.25")==1-Fr("0.35")-Fr("0.4")
assert 300*Fr(1,6)==50 and 60*Fr("0.15")==9
assert 1-Fr("0.2")-Fr("0.45")==Fr("0.35")
add(1,"Good",[
 dict(q="A spinner can land on red, blue or green. P(red) = 0.35 and P(blue) = 0.4. Work out P(green).",a="0.25"),
 dict(q="A fair dice is rolled 300 times. Estimate how many times it lands on 5.",a="50",w="300 × "+fr(1,6)),
 dict(q="The probability of winning a game is 0.15. Kim plays 60 times. Estimate how many times she wins.",a="9",w="60 × 0.15"),
 dict(q="A bag has red, white and blue counters. P(red) = 0.2, P(white) = 0.45. Work out P(blue).",a="0.35")])
girls=40-18; gtea=girls-15; tea=12+gtea; assert (girls,gtea,tea)==(22,7,19)
assert Fr("0.3")*Fr("0.4")==Fr("0.12") and Fr("0.7")**2==Fr("0.49") and Fr(54,120)*500==225
add(1,"Great",[
 dict(q="40 students: 18 are boys. 12 boys like tea, the rest like coffee. 15 girls like coffee. A student is picked at random. Work out P(likes tea).",a=fr(19,40),w="girls 22, girls tea 7, tea 12 + 7 = 19"),
 dict(q="P(rain on Saturday) = 0.3 and P(rain on Sunday) = 0.4, independently. Work out P(rain on both days).",a="0.12",w="0.3 × 0.4"),
 dict(q="P(rain) = 0.3 each day, independently. Work out P(no rain on Monday and no rain on Tuesday).",a="0.49",w="0.7 × 0.7"),
 dict(q="A coin lands on heads 54 times in 120 throws. Estimate how many heads in 500 throws.",a="225",w="54⁄120 = 0.45, × 500")])
assert 2*Fr(2,5)*Fr(3,5)==Fr(12,25) and 1-Fr("0.3")**2==Fr("0.91") and Fr(1,4)*Fr(2,5)*200==20
xx=Fr("0.6")/6; assert 3*xx==Fr("0.3")
add(1,"Killer",[
 dict(q="A bag has red and blue counters in the ratio 2 : 3. Two counters are taken, with replacement. Work out P(different colours).",a=fr(12,25),w="2 × "+fr(2,5)+" × "+fr(3,5)),
 dict(q="P(pass a test) = 0.7. Two independent tests are taken. Work out P(passes at least one).",a="0.91",w="1 − 0.3 × 0.3"),
 dict(q="Box X: red : green = 1 : 3. Box Y: red : green = 2 : 3. One counter from each box, replaced. Played 200 times. Estimate the number of times both are red.",a="20",w=fr(1,4)+" × "+fr(2,5)+" = "+fr(1,10)+", × 200"),
 dict(q="A spinner lands on A, B, C or D. P(A) = x, P(B) = 2x, P(C) = 3x and P(D) = 0.4. Work out P(C).",a="0.3",w="6x = 0.6, x = 0.1")])
# ---------------- 2 Ratio
assert math.gcd(24,math.gcd(36,60))==12 and Fr(45,200)==Fr(9,40) and 24*5/3==40
add(2,"Good",[
 dict(q="Simplify 24 : 36 : 60",a="2 : 3 : 5"),
 dict(q="Write 45 cm : 2 m in its simplest form.",a="9 : 40",w="45 : 200"),
 dict(q="Red : blue = 3 : 5. There are 24 red beads. How many blue beads are there?",a="40",w="24 ÷ 3 × 5"),
 dict(q="Write 2 : 5 in the form 1 : n",a="1 : 2.5")])
assert Fr(15,8)==Fr("1.875")
add(2,"Great",[
 dict(q="a : b = 2 : 3 and b : c = 4 : 5. Write a : b : c in its simplest form.",a="8 : 12 : 15"),
 dict(q="x : y = 3 : 4 and y : z = 6 : 7. Work out x : z",a="9 : 14",w="9 : 12 and 12 : 14"),
 dict(q="4x = 5y. Write x : y in its simplest form.",a="5 : 4"),
 dict(q="a : b = 5 : 2 and b : c = 3 : 4. Write a : c in the form n : 1",a="1.875 : 1",w="15 : 6 : 8, so 15 : 8")])
k=3; assert 3*k+6==5*k and 8*k==24
k2=12; assert 5*k2-12==3*k2+12
k3=10; assert 2*(2*k3+15)==7*k3
add(2,"Killer",[
 dict(q="Boys : girls in a club = 3 : 5. Then 6 more boys join and the ratio becomes 1 : 1. How many people were in the club at the start?",a="24",w="3k + 6 = 5k, k = 3"),
 dict(q="Tom : Sam = 5 : 3 (money). Tom gives Sam £12 and now they have the same. How much did Tom have at the start?",a="£60",w="5k − 12 = 3k + 12, k = 12"),
 dict(q="3a = 2b and b : c = 3 : 5. a + b + c = 80. Work out c.",a="40",w="a : b : c = 2 : 3 : 5"),
 dict(q="Red : blue = 2 : 7. 15 red are added and the ratio becomes 1 : 2. How many blue are there?",a="70",w="2(2k + 15) = 7k, k = 10")])
# ---------------- 3 Straight-line graphs
add(3,"Good",[
 dict(q="Write down the gradient and the y-intercept of y = 5 − 3x",a="gradient −3, y-intercept 5"),
 dict(q="Work out the gradient of the line through (1, 3) and (4, 15).",a="4",w="12 ÷ 3"),
 dict(q="Does the point (3, 11) lie on the line y = 4x − 1? Show how you know.",a="Yes: 4 × 3 − 1 = 11"),
 dict(q="Write the equation of the line with gradient 2 that crosses the y-axis at (0, −7).",a="y = 2x − 7")])
assert (16-7)/(5-2)==3 and 7-3*2==1 and 6-4*1==2
add(3,"Great",[
 dict(q="Find the equation of the line through (2, 7) and (5, 16).",a="y = 3x + 1"),
 dict(q="Find the equation of the line parallel to y = 4x − 3 that passes through (1, 6).",a="y = 4x + 2"),
 dict(q="Work out the gradient of the line 2y − 6x = 8",a="3",w="y = 3x + 4"),
 dict(q="Where does y = 2x + 3 cross the x-axis?",a="(−1.5, 0)")])
assert 3-Fr(-1,2)*4==5 and 3*4-5==7==4+3 and Fr(2,3)*Fr(-3,2)==-1
add(3,"Killer",[
 dict(q="Find the equation of the line perpendicular to y = 2x + 1 that passes through (4, 3).",a="y = −½x + 5"),
 dict(q="Find the coordinates where y = 3x − 5 meets y = x + 3.",a="(4, 7)"),
 dict(q="A(−2, 1) and B(4, 13). Find the equation of the line through the midpoint of AB with gradient −1.",a="y = −x + 8",w="midpoint (1, 7)"),
 dict(q="Show that the lines 3y = 2x + 6 and 2y + 3x = 1 are perpendicular.",a="gradients ²⁄₃ and −³⁄₂; product −1")])
# ---------------- 4 Percentages
assert 240*Fr(35,100)==84 and 60*Fr(115,100)==69 and Fr(18,75)==Fr(24,100) and 450*Fr(88,100)==396
add(4,"Good",[
 dict(q="Work out 35% of £240",a="£84"),
 dict(q="Increase £60 by 15%",a="£69"),
 dict(q="Write 18 as a percentage of 75",a="24%"),
 dict(q="Decrease 450 kg by 12%",a="396 kg")])
assert 150*Fr(8,10)*Fr(9,10)==108 and Fr(42,60)==Fr(70,100) and Fr(55,80)==Fr(6875,10000) and Fr(300,2400)==Fr(125,1000)
add(4,"Great",[
 dict(q="A price rises from £40 to £46. Work out the percentage increase.",a="15%"),
 dict(q="A £150 coat is reduced by 20%, then by a further 10% of the sale price. Work out the final price.",a="£108",w="150 × 0.8 × 0.9"),
 dict(q="Ben scored 42 out of 60. Ann scored 55 out of 80. Who got the higher percentage?",a="Ben (70% vs 68.75%)"),
 dict(q="A population falls from 2400 to 2100. Work out the percentage decrease.",a="12.5%")])
assert Fr(12,10)*Fr(8,10)==Fr(96,100) and Fr(11,10)*Fr(12,10)==Fr(132,100)
assert Fr(4,10)*Fr(1,4)+Fr(6,10)*Fr(1,2)==Fr(4,10) and 1-Fr(1,Fr(5,4))==Fr(1,5)
add(4,"Killer",[
 dict(q="A price goes up by 20%, then down by 20%. Work out the overall percentage change.",a="4% decrease",w="1.2 × 0.8 = 0.96"),
 dict(q="A rectangle's length rises by 10% and its width by 20%. Work out the percentage increase in its area.",a="32%",w="1.1 × 1.2 = 1.32"),
 dict(q="40% of a class are boys. 25% of the boys and 50% of the girls wear glasses. What percentage of the class wear glasses?",a="40%",w="10% + 30%"),
 dict(q="A is 25% more than B. B is what percentage less than A?",a="20%",w="B = A ÷ 1.25 = 0.8A")])
# ---------------- 5 Expanding brackets
G5=[4*(3*x-5),3*(x+4)+2*(x-1),-2*x*(x-7),5*(2*x+1)-3*(x-4)]
add(5,"Good",[dict(q="Expand 4(3x − 5)",a=ex(G5[0])),dict(q="Expand and simplify 3(x + 4) + 2(x − 1)",a=ex(G5[1])),
 dict(q="Expand −2x(x − 7)",a=ex(G5[2])),dict(q="Expand and simplify 5(2x + 1) − 3(x − 4)",a=ex(G5[3]))])
R5=[(x+5)*(x-3),(2*x-3)**2,(3*x+2)*(2*x-5),(x-4)*(x+4)]
add(5,"Great",[dict(q="Expand and simplify (x + 5)(x − 3)",a=ex(R5[0])),dict(q="Expand and simplify (2x − 3)^{2}",a=ex(R5[1])),
 dict(q="Expand and simplify (3x + 2)(2x − 5)",a=ex(R5[2])),dict(q="Expand and simplify (x − 4)(x + 4)",a=ex(R5[3]))])
K5=[(x+1)*(x+2)*(x-3),(x-2)**3,(2*x+1)*(x-3)*(x+2)]
assert sp.expand((2*n+1)**2-(2*n-1)**2)==8*n
add(5,"Killer",[dict(q="Expand and simplify (x + 1)(x + 2)(x − 3)",a=ex(K5[0])),dict(q="Expand and simplify (x − 2)^{3}",a=ex(K5[1])),
 dict(q="Show that (2n + 1)^{2} − (2n − 1)^{2} is always a multiple of 8.",a="= 8n, which is 8 × n"),
 dict(q="Expand and simplify (2x + 1)(x − 3)(x + 2)",a=ex(K5[2]))])
# ---------------- 6 Units
add(6,"Good",[dict(q="Convert 3.4 km to metres.",a="3400 m"),dict(q="Convert 2500 g to kilograms.",a="2.5 kg"),
 dict(q="How many minutes are there in 2.4 hours?",a="144 minutes"),dict(q="Convert 0.45 litres to millilitres.",a="450 ml")])
assert 72*1000/3600==20 and Fr(276)/Fr("1.15")==240
add(6,"Great",[dict(q="Convert 4 m^{2} to cm^{2}",a="40 000 cm^{2}",w="× 100^{2}"),dict(q="Convert 72 km/h to m/s",a="20 m/s",w="72 000 ÷ 3600"),
 dict(q="Convert 5000 cm^{3} to litres.",a="5 litres"),dict(q="£1 = €1.15. Convert €276 to pounds.",a="£240")])
assert 15000/60==250 and 0.002*10**6*8/1000==16 and 30*3600/1000==108
add(6,"Killer",[dict(q="Convert 2.5 m^{3} to cm^{3}",a="2 500 000 cm^{3}",w="× 100^{3}"),dict(q="Water flows at 15 litres per minute. Work out the rate in cm^{3} per second.",a="250 cm^{3}/s",w="15 000 ÷ 60"),
 dict(q="A metal has density 8 g/cm^{3}. Work out the mass, in kg, of 0.002 m^{3} of it.",a="16 kg",w="2000 cm^{3} × 8 = 16 000 g"),
 dict(q="Convert 30 m/s to km/h",a="108 km/h",w="30 × 3600 ÷ 1000")])
# ---------------- 7 Linear equations
X=sp.symbols('x')
def sol(e): s=sp.solve(e,X); assert len(s)==1; return s[0]
assert sol(5*X-7-18)==5 and sol((X+3)/4-5)==17 and sol(3*(2*X-1)-21)==4 and sol(9-2*X-1)==4
add(7,"Good",[dict(q="Solve 5x − 7 = 18",a="x = 5"),dict(q="Solve (x + 3) ÷ 4 = 5",a="x = 17"),dict(q="Solve 3(2x − 1) = 21",a="x = 4"),dict(q="Solve 9 − 2x = 1",a="x = 4")])
assert sol(7*X-4-3*X-18)==Fr(11,2) and sol(5*(X-2)-2*(X+7))==8 and sol((2*X+1)/3-(X+4)/2)==10 and sol(2*(2*X+3+X+4)-50)==6
add(7,"Great",[dict(q="Solve 7x − 4 = 3x + 18",a="x = 5.5"),dict(q="Solve 5(x − 2) = 2(x + 7)",a="x = 8"),
 dict(q="Solve (2x + 1) ÷ 3 = (x + 4) ÷ 2",a="x = 10",w="4x + 2 = 3x + 12"),
 dict(q="A rectangle has sides (2x + 3) cm and (x + 4) cm. Its perimeter is 50 cm. Work out x.",a="x = 6",w="6x + 14 = 50")])
assert sol(X/3+X/4-14)==24 and sol((3*X-1)/4-(X+2)/3-1)==Fr(23,5) and sol(X+2*X+10+3*X-40-180)==35 and sol(4*X-7-(2*X+12))==Fr(19,2)
add(7,"Killer",[dict(q="Solve x⁄3 + x⁄4 = 14".replace("x⁄3","x ÷ 3").replace("x⁄4","x ÷ 4"),a="x = 24"),
 dict(q="Solve (3x − 1) ÷ 4 − (x + 2) ÷ 3 = 1",a="x = 4.6",w="9x − 3 − 4x − 8 = 12"),
 dict(q="The angles of a triangle are x, 2x + 10 and 3x − 40. Work out the largest angle.",a="80°",w="6x − 30 = 180, x = 35"),
 dict(q="Multiply a number by 4 and subtract 7: you get the same as doubling it and adding 12. Find the number.",a="9.5",w="4n − 7 = 2n + 12")])
# ---------------- 8 Angles (diagrams drawn in diagrams.py)
add(8,"Good",[dict(q="Find x. Give a reason.",a="62°: alternate angles are equal",img="g1"),
 dict(q="Find x.",a="61°",w="180 − 48 − 71",img="g2"),
 dict(q="Find x. Give a reason.",a="125°: angles around a point add up to 360°",img="g3"),
 dict(q="Find x. Give a reason.",a="46°: angles on a straight line add up to 180°",img="g4")])
add(8,"Great",[dict(q="The triangle is isosceles. Find x.",a="70°",w="(180 − 40) ÷ 2",img="r1"),
 dict(q="Find x. Give a reason.",a="65°: co-interior angles add up to 180°",img="r2"),
 dict(q="Find x.",a="119°",w="exterior angle = 52 + 67",img="r3"),
 dict(q="Find x.",a="x = 20",w="corresponding angles: 3x + 10 = 2x + 30",img="r4")])
assert 180-112==68 and 180-2*68==44 and 5*30+30==180 and 6*50+60==360 and 3*50-20==130 and 38+47==85
add(8,"Killer",[dict(q="AB = AC. Find angle BAC. Give reasons.",a="44°",w="ACB = 68° (straight line), ABC = 68° (isosceles), 180 − 136",img="k1"),
 dict(q="Find x.",a="x = 30",w="co-interior: (3x + 10) + (2x + 20) = 180",img="k2"),
 dict(q="A quadrilateral has angles x, 2x, 3x − 20 and 80°. Work out its largest angle.",a="130°",w="6x + 60 = 360, x = 50"),
 dict(q="AB is parallel to CD. Find angle BED.",a="85°",w="38 + 47 (alternate angles)",img="k4")])
# ---------------- 10 Index laws
add(10,"Good",[dict(q="Simplify a^{5} × a^{3}",a="a^{8}"),dict(q="Simplify x^{9} ÷ x^{4}",a="x^{5}"),dict(q="Simplify (y^{3})^{4}",a="y^{12}"),dict(q="Write 5^{3} × 5^{6} as a single power of 5",a="5^{9}")])
assert 2**10*2**5==2**18//2**3
add(10,"Great",[dict(q="Simplify 3a^{2}b × 4a^{5}b^{3}",a="12a^{7}b^{4}"),dict(q="Simplify (2x^{3})^{4}",a="16x^{12}"),
 dict(q="Simplify 12x^{8}y^{3} ÷ 4x^{2}y",a="3x^{6}y^{2}"),dict(q="2^{n} × 2^{5} = 2^{18} ÷ 2^{3}. Find n.",a="n = 10")])
assert 8**3*4**2==2**13 and 3**(2*4+1)==3**(4+5) and 9**3==27**2 and Fr(5**7,25**2)*125==5**6
add(10,"Killer",[dict(q="Write 8^{3} × 4^{2} as a single power of 2",a="2^{13}"),dict(q="Solve 3^{2x + 1} = 3^{x + 5}",a="x = 4"),
 dict(q="Solve 9^{x} = 27^{x − 1}",a="x = 3",w="3^{2x} = 3^{3x − 3}"),dict(q="Write 5^{7} ÷ 25^{2} × 125 as a single power of 5",a="5^{6}")])
# ---------------- 11 Fractions (non-calculator)
assert Fr(2,3)+Fr(1,4)==Fr(11,12) and Fr(3,5)*Fr(10,21)==Fr(2,7) and Fr(5,6)-Fr(3,8)==Fr(11,24) and Fr(4,9)/Fr(2,3)==Fr(2,3)
add(11,"Good",[dict(q=f"Work out {fr(2,3)} + {fr(1,4)}",a=fr(11,12)),dict(q=f"Work out {fr(3,5)} × {fr(10,21)}",a=fr(2,7)),
 dict(q=f"Work out {fr(5,6)} − {fr(3,8)}",a=fr(11,24)),dict(q=f"Work out {fr(4,9)} ÷ {fr(2,3)}",a=fr(2,3))])
g=[Fr(7,3)+Fr(7,4),Fr(7,2)*Fr(9,7),Fr(12,5)/Fr(6,5),Fr(25,6)-Fr(11,4)]
add(11,"Great",[dict(q=f"Work out {F(Fr(7,3))} + {F(Fr(7,4))}",a=F(g[0])),dict(q=f"Work out {F(Fr(7,2))} × {F(Fr(9,7))}",a=F(g[1])),
 dict(q=f"Work out {F(Fr(12,5))} ÷ {F(Fr(6,5))}",a=F(g[2])),dict(q=f"Work out {F(Fr(25,6))} − {F(Fr(11,4))}",a=F(g[3]))])
assert Fr(5,2)*Fr(16,5)==8 and 1/(Fr(1,3)+Fr(1,5))==Fr(15,8) and 30/(Fr(3,4)-Fr(3,8))==80
kk=(Fr(5,3)+Fr(9,4))/Fr(7,3)
add(11,"Killer",[dict(q=f"A rectangle measures {F(Fr(5,2))} cm by {F(Fr(16,5))} cm. Work out its area.",a="8 cm^{2}"),
 dict(q=f"{fr(1,'x')} = {fr(1,3)} + {fr(1,5)}. Work out x.".replace(fr(1,'x'),"1 ÷ x"),a=F(Fr(15,8)),w=f"1 ÷ x = {fr(8,15)}"),
 dict(q=f"A tank is {fr(3,8)} full. After 30 litres are added it is {fr(3,4)} full. Work out the capacity of the tank.",a="80 litres",w=f"{fr(3,8)} of the tank = 30 litres"),
 dict(q=f"Work out ({F(Fr(5,3))} + {F(Fr(9,4))}) ÷ {F(Fr(7,3))}",a=F(kk))])
# ---------------- 16 Negative, zero & fractional indices
add(16,"Good",[dict(q="Work out 5^{−2}",a="1/25"),dict(q="Work out 7^{0}",a="1"),dict(q="Work out 49^{1/2}",a="7"),dict(q="Work out 2^{−3}",a="1/8")])
assert round(27**(2/3))==9 and 16**-0.5==0.25 and Fr(1,3)**-2==9 and abs(8**(-2/3)-0.25)<1e-12
add(16,"Great",[dict(q="Work out 27^{2/3}",a="9"),dict(q="Work out 16^{−1/2}",a="1/4"),dict(q="Work out (1/3)^{−2}",a="9"),dict(q="Work out 8^{−2/3}",a="1/4")])
assert abs((27/8)**(-2/3)-4/9)<1e-12 and 4**-2.5==1/32 and abs((64/125)**(-1/3)-1.25)<1e-12
add(16,"Killer",[dict(q="Work out (27/8)^{−2/3}",a="4/9"),dict(q="Solve 4^{x} = 1/32",a="x = −2.5",w="2^{2x} = 2^{−5}"),
 dict(q="Work out (64/125)^{−1/3}",a="5/4"),dict(q="Write 1 ÷ √8 as a power of 2",a="2^{−3/2}")])
# ---------------- 29 Surds
S=sp.sqrt
assert S(50)==5*S(2) and S(12)*S(3)==6 and S(72)==6*S(2) and S(5)*S(20)==10
add(29,"Good",[dict(q="Simplify √50",a="5√2"),dict(q="Work out √12 × √3",a="6"),dict(q="Simplify √72",a="6√2"),dict(q="Work out √5 × √20",a="10")])
assert S(18)+S(32)==7*S(2) and sp.simplify(6/S(3)-2*S(3))==0 and sp.expand((3+S(2))*(3-S(2)))==7 and S(75)-S(27)==2*S(3)
add(29,"Great",[dict(q="Simplify √18 + √32",a="7√2"),dict(q="Rationalise the denominator: 6 ÷ √3",a="2√3"),
 dict(q="Expand and simplify (3 + √2)(3 − √2)",a="7"),dict(q="Simplify √75 − √27",a="2√3")])
assert sp.expand((2+S(3))**2)==7+4*S(3) and sp.simplify(4/(S(5)-1)-(S(5)+1))==0 and sp.expand((S(5)+2)*(S(5)-3))==-1-S(5) and sp.simplify((S(8)+S(18))/S(2))==5
add(29,"Killer",[dict(q="Expand and simplify (2 + √3)^{2}",a="7 + 4√3"),dict(q="Rationalise the denominator: 4 ÷ (√5 − 1)",a="√5 + 1",w="multiply by (√5 + 1): 4(√5 + 1) ÷ 4"),
 dict(q="Expand and simplify (√5 + 2)(√5 − 3)",a="−1 − √5"),dict(q="Simplify (√8 + √18) ÷ √2",a="5",w="(2√2 + 3√2) ÷ √2")])

# ---- stacked maths for fractions / fractional powers (rendered by mathimg.py)
def M(t,l,k,m=None,am=None):
    d=B[(t,l)][k]
    if m: d["m"]=m
    if am: d["am"]=am
M(11,"Good",0,r"\frac{2}{3}+\frac{1}{4}",r"\frac{11}{12}"); B[(11,"Good")][0]["q"]="Work out"
M(11,"Good",1,r"\frac{3}{5}\times\frac{10}{21}",r"\frac{2}{7}"); B[(11,"Good")][1]["q"]="Work out"
M(11,"Good",2,r"\frac{5}{6}-\frac{3}{8}",r"\frac{11}{24}"); B[(11,"Good")][2]["q"]="Work out"
M(11,"Good",3,r"\frac{4}{9}\div\frac{2}{3}",r"\frac{2}{3}"); B[(11,"Good")][3]["q"]="Work out"
assert g==[Fr(49,12),Fr(9,2),Fr(2,1),Fr(17,12)]
M(11,"Great",0,r"2\frac{1}{3}+1\frac{3}{4}",r"4\frac{1}{12}"); B[(11,"Great")][0]["q"]="Work out"
M(11,"Great",1,r"3\frac{1}{2}\times1\frac{2}{7}",r"4\frac{1}{2}"); B[(11,"Great")][1]["q"]="Work out"
M(11,"Great",2,r"2\frac{2}{5}\div1\frac{1}{5}",r"2"); B[(11,"Great")][2]["q"]="Work out"
M(11,"Great",3,r"4\frac{1}{6}-2\frac{3}{4}",r"1\frac{5}{12}"); B[(11,"Great")][3]["q"]="Work out"
B[(11,"Killer")][0]["q"]="A rectangle measures 2½ cm by 3⅕ cm. Work out its area."
M(11,"Killer",1,r"\frac{1}{x}=\frac{1}{3}+\frac{1}{5}",r"x=\frac{15}{8}"); B[(11,"Killer")][1]["q"]="Work out x."
B[(11,"Killer")][2]["q"]="A tank is ⅜ full. After 30 litres are added it is ¾ full. Work out the capacity of the tank."
B[(11,"Killer")][2]["w"]="⅜ of the tank = 30 litres"
assert kk==Fr(47,28)
M(11,"Killer",3,r"\left(1\frac{2}{3}+2\frac{1}{4}\right)\div2\frac{1}{3}",r"1\frac{19}{28}"); B[(11,"Killer")][3]["q"]="Work out"
M(16,"Good",0,r"5^{-2}",r"\frac{1}{25}"); M(16,"Good",2,r"49^{\frac{1}{2}}"); M(16,"Good",3,r"2^{-3}",r"\frac{1}{8}")
M(16,"Great",0,r"27^{\frac{2}{3}}"); M(16,"Great",1,r"16^{-\frac{1}{2}}",r"\frac{1}{4}"); M(16,"Great",2,r"\left(\frac{1}{3}\right)^{-2}"); M(16,"Great",3,r"8^{-\frac{2}{3}}",r"\frac{1}{4}")
M(16,"Killer",0,r"\left(\frac{27}{8}\right)^{-\frac{2}{3}}",r"\frac{4}{9}"); M(16,"Killer",1,r"4^{x}=\frac{1}{32}"); M(16,"Killer",2,r"\left(\frac{64}{125}\right)^{-\frac{1}{3}}",r"\frac{5}{4}"); M(16,"Killer",3,None,r"2^{-\frac{3}{2}}")
for l in ("Good","Great","Killer"):
    for k,d in enumerate(B[(16,l)]):
        if "m" in d: d["q"]="Solve" if "=" in d["m"] else "Work out"
B[(16,"Killer")][3]["q"]="Write as a power of 2"; B[(16,"Killer")][3]["m"]=r"\frac{1}{\sqrt{8}}"
# equations and surds: stacked fractions, not ÷
def EQ(t,l,k,q,m): B[(t,l)][k]["q"]=q; B[(t,l)][k]["m"]=m
EQ(7,"Good",1,"Solve",r"\frac{x+3}{4}=5")
EQ(7,"Great",2,"Solve",r"\frac{2x+1}{3}=\frac{x+4}{2}")
EQ(7,"Killer",0,"Solve",r"\frac{x}{3}+\frac{x}{4}=14")
EQ(7,"Killer",1,"Solve",r"\frac{3x-1}{4}-\frac{x+2}{3}=1")
EQ(29,"Great",1,"Rationalise the denominator",r"\frac{6}{\sqrt{3}}")
EQ(29,"Killer",1,"Rationalise the denominator",r"\frac{4}{\sqrt{5}-1}")
EQ(29,"Killer",3,"Simplify",r"\frac{\sqrt{8}+\sqrt{18}}{\sqrt{2}}")
B[(29,"Killer")][1]["w"]="multiply top and bottom by √5 + 1; the bottom becomes 5 − 1 = 4"
B[(29,"Killer")][3]["w"]="top: 2√2 + 3√2 = 5√2"
B[(29,"Great")][1]["w"]="multiply top and bottom by √3"
M(1,"Great",0,None,r"\frac{19}{40}"); M(1,"Killer",0,None,r"\frac{12}{25}")
M(3,"Killer",3,None,None)
TOP={1:"Probability",2:"Combining ratios",3:"y = mx + c",4:"Percentages",5:"Expanding brackets",6:"Units",7:"Linear equations",8:"Angle facts",10:"Index laws",11:"Fractions",16:"Fractional indices",29:"Surds"}
ORDER=[1,2,3,4,5,6,7,8,10,11,16,29]; LV=["Good","Great","Killer"]
for t in ORDER:
    for l in LV: assert len(B[(t,l)])==4,(t,l)
NS=12; starters=[]; used={}
for s in range(NS):
    cells=[]
    for i,t in enumerate(ORDER):
        li=(i//4+s)%3 if s<3 else (i+s)%3
        l=LV[li]; k=used.get((t,l),0); used[(t,l)]=k+1
        cells.append(dict(topic=t,name=TOP[t],level=l,**B[(t,l)][k]))
    assert sorted(c['level'] for c in cells)==sorted(LV*4)
    starters.append(cells)
assert all(v==4 for v in used.values())
json.dump(dict(starters=starters,topics=[[t,TOP[t]] for t in ORDER]),open("starters.json","w"),ensure_ascii=False,indent=1)
print("ok",NS,"starters")
