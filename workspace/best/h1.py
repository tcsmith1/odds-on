import math
from fractions import Fraction as Fr
from bgen import T
from fh import tbl, frac, plane
from draw import side, svgwrap
from geo import axes, _t, INK
from sympy import symbols, solve, solve_univariate_inequality, S as SS, Interval, Union
x=symbols('x',real=True); TIER="H"; S={}
def trig(f,name,W=250,H=130):
    b,X,Y=axes(0,360,90,30,-1,1,1,0.5,W=W,H=H,xlabel="x (degrees)",ylabel="y")
    pts=" ".join(f"{X(d):.1f},{Y(f(math.radians(d))):.1f}" for d in range(0,361,3))
    b+=f'<polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="1.9"/>'
    return svgwrap(W,H,f"Graph of {name} for 0 to 360 degrees",b)
SIN=trig(math.sin,"y = sin x")
sols=lambda f,v:[d for d in range(0,361) if abs(f(math.radians(d))-v)<1e-9]
assert sols(math.sin,0)==[0,180,360] and sols(math.sin,0.5)==[30,150] and sols(math.cos,0.5)==[60,300] and sols(math.sin,-0.5)==[210,330] and sols(math.tan,1)==[45,225]
tg=T("Trig graphs","A12, G21",["trig_graphs"],"U450 U156",
 G=[("The graph of y = sin x is drawn. Write down the coordinates of the maximum point.<br>"+SIN,"(90°, 1)"),
    ("Use the graph in Q1 to solve sin x = 0 for 0° ≤ x ≤ 360°.","x = 0°, 180°, 360°")],
 R=[("sin 30° = 0.5. Find the other value of x between 0° and 360° where sin x = 0.5.","180 − 30 = 150°"),
    ("Solve cos x = 0.5 for 0° ≤ x ≤ 360°.","x = 60° and 300°")],
 K=[("Solve sin x = −0.5 for 0° ≤ x ≤ 360°.","x = 210° and 330°"),
    ("Solve tan x = 1 for 0° ≤ x ≤ 360°. Explain why there are exactly two answers.","x = 45° and 225°: tan repeats every 180°")],grow=(1.6,0.8,0.9))
a,b,k,t=symbols('a b k t',positive=True)
assert [2**v for v in range(-2,4)]==[0.25,0.5,1,2,4,8] and 200*1.5**4==1012.5 and math.log(10)/math.log(1.5)<6<math.log(10)/math.log(1.5)+1
assert solve([a*b**2-12,a*b**4-48],[a,b])==[(3,2)]
ex=T("Exponential graphs","A12, A14, R16",[],"U229",
 G=[("Complete the table of values for y = 2<sup>x</sup><br>"+tbl(["x","−2","−1","0","1","2","3"],[["y"]+[""]*6],fs=12),"0.25, 0.5, 1, 2, 4, 8"),
    ("Where does the graph of y = 3<sup>x</sup> cross the y-axis?","(0, 1)")],
 R=[("The graph of y = k × a<sup>x</sup> passes through (0, 5) and (1, 15). Find k and a.","k = 5, a = 3"),
    ("Does the graph of y = 2<sup>x</sup> ever cross the x-axis? Explain.","No: 2<sup>x</sup> is always positive")],
 K=[("A population of bacteria is P = 200 × 1.5<sup>t</sup> after t hours. Find P after 4 hours. After how many whole hours does P first go above 2000?","1012.5 (about 1013); after 6 hours"),
    ("The curve y = ab<sup>x</sup> (b &gt; 0) passes through (2, 12) and (4, 48). Find a and b.","b² = 4 so b = 2; a = 3")],grow=(1.2,1,1),note="spec topic, rarely tested on its own")
G13=plane(-1,5,-1,5,u=17,polys=[([(2,-1),(5,-1),(5,5),(2,5)],"","rgba(150,140,110,0.28)")],lines=[(2,-1,2,5,"")],label="Shaded region to the right of x = 2",fs=8.5)
R=plane(-1,5,-1,5,u=17,polys=[([(1,1),(1,4),(4,4)],"R","rgba(150,140,110,0.28)")],lines=[(1,-1,1,5,""),(-1,4,5,4,""),(-1,-1,5,5,"")],label="Region R bounded by x = 1, y = 4 and y = x",fs=8.5)
pts=[(i,j) for i in range(-1,6) for j in range(-1,6) if i>=1 and j<=4 and j>=i]
assert len(pts)==10 and max(i+2*j for i,j in pts)==12 and not (1>2*3-4)
gi=T("Graphical inequalities","A22",["graph_ineq"],"U747",
 G=[(side("Write the inequality shown by the shaded region. The line is solid.",G13,w=135),"x ≥ 2"),
    ("Is the point (3, 1) in the region y &gt; 2x − 4? Show how you decide.","2 × 3 − 4 = 2, and 1 is not &gt; 2: No")],
 R=[(side("Write the three inequalities that define region R (boundaries included).",R,w=135),"x ≥ 1, y ≤ 4, y ≥ x"),
    ("How many points with integer coordinates lie in region R, including its boundary?","10")],
 K=[("On a grid, shade the region where y &lt; 2x, x + y ≤ 6 and y ≥ 1. Label it S.","Triangle with corners (0.5, 1), (5, 1) and (2, 4); y = 2x drawn dashed"),
    ("Find the greatest value of x + 2y for the integer points in region R.","12, at (4, 4)")],grow=(1.2,1.1,1))
sol=lambda e:solve_univariate_inequality(e,x,relational=False)
assert sol(x**2<9)==Interval.open(-3,3) and sol(x**2>=16)==Union(Interval(-SS.Infinity,-4),Interval(4,SS.Infinity))
assert sol(x**2-5*x+6<0)==Interval.open(2,3) and sol(x**2+2*x-15>=0)==Union(Interval(-SS.Infinity,-5),Interval(3,SS.Infinity))
assert sol(2*x**2-7*x-4>0)==Union(Interval.open(-SS.Infinity,-SS.Half),Interval.open(4,SS.Infinity)) and [i for i in range(-5,6) if i*i-2*i-8<0 and 2*i+1>3]==[2,3]
qi=T("Quadratic inequalities","A22",["quad_ineq"],"U133",
 G=[("Solve x² &lt; 9","−3 &lt; x &lt; 3"),("Solve x² ≥ 16","x ≤ −4 or x ≥ 4")],
 R=[("Solve x² − 5x + 6 &lt; 0","(x − 2)(x − 3) &lt; 0: 2 &lt; x &lt; 3"),("Solve x² + 2x − 15 ≥ 0","(x + 5)(x − 3) ≥ 0: x ≤ −5 or x ≥ 3")],
 K=[("Solve 2x² − 7x − 4 &gt; 0","(2x + 1)(x − 4) &gt; 0: x &lt; −½ or x &gt; 4"),
    ("Find the integers that satisfy both x² − 2x − 8 &lt; 0 and 2x + 1 &gt; 3","−2 &lt; x &lt; 4 and x &gt; 1: x = 2, 3")],grow=(1,1,1),weight=0.85)
S["H1"]=dict(title="Graphs & inequalities",pages=[[tg,ex],[gi,qi]])
