import math
from fractions import Fraction as Fr
from testgen import P, Q
from fh import frac, Fr as FD
from diagt import lgraph
from geo import fig
from s_new8 import vec
from sympy import symbols, solve, expand, simplify, sqrt, Rational as Rr
x,y,n=symbols('x y n'); F=lambda p,q:frac(Fr(p,q)); ok=lambda p,q:abs(p-q)<1e-9
names={"h-algproof":("24","Algebraic proof"),"h-factorise":("28","Factorising"),"h-graphtrans":("37","Graph transformations"),"h-perp":("43","Perpendicular lines"),"h-cts":("44","Completing the square"),
       "rearrange":("49","Rearranging"),"h-reallife":("50","Motion graphs"),"h-vectors":("51","Vectors")}
full={"h-algproof":"Algebraic proof","h-factorise":"Factorising quadratics","h-graphtrans":"Graph transformations","h-perp":"Parallel & perpendicular lines","h-cts":"Completing the square",
      "rearrange":"Rearranging formulae","h-reallife":"Real-life & motion graphs","h-vectors":"Vectors"}
VT=lgraph([(0,0),(10,20),(40,20),(50,0)],(0,50,10,5),(0,25,5,5),"Time (seconds)","Velocity (m/s)",W=260,H=165,label="Velocity-time graph")
VD=fig({"O":(0,0),"A":(4,0.4),"B":(1.6,3)},segs=[("O","A"),("O","B"),("A","B")],lengths=[("O","A","a",(0,13)),("O","B","b",(-12,0))],W=180,H=130,label="Triangle OAB with OA = a and OB = b")

def _arrow(p,q,f=0.55,size=7):
    x=p[0]+(q[0]-p[0])*f; y=p[1]+(q[1]-p[1])*f; dx,dy=q[0]-p[0],q[1]-p[1]; L=(dx*dx+dy*dy)**0.5; ux,uy=dx/L,dy/L; px,py=-uy,ux
    a=(x+ux*size,y+uy*size); b=(x-ux*size*0.3+px*size*0.6,y-uy*size*0.3+py*size*0.6); c=(x-ux*size*0.3-px*size*0.6,y-uy*size*0.3-py*size*0.6)
    return f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f}" fill="#16181D"/>'
VD=VD.replace('font-weight="400" text-anchor="middle" fill="#16181D">a<','font-weight="700" text-anchor="middle" fill="#16181D">a<').replace('font-weight="400" text-anchor="middle" fill="#16181D">b<','font-weight="700" text-anchor="middle" fill="#16181D">b<')
VD=VD.replace('</svg>',_arrow((40.0,102.5),(140.0,92.5))+_arrow((40.0,102.5),(80.0,27.5))+'</svg>')
assert VD.count('<polygon')==2 and '>a<' in VD
def V(t): return f'<span style="display: inline-block; position: relative; padding-top: 0.35em; line-height: 1">{t}<span style="position: absolute; left: 0; right: 0; top: -0.42em; text-align: center; font-size: 0.75em; line-height: 1; transform: scaleX(1.7)">→</span></span>'
B=lambda t:f'<b>{t}</b>'
assert expand((2*n+1)+(2*n+3))==4*n+4 and expand((n+5)**2-(n+3)**2)==4*n+16 and expand((2*n+3)**2-(2*n+1)**2)==8*n+8
assert expand(-(x**2-4*x)+3)==-x**2+4*x+3

m=(5-3)/(7-1); assert ok(m,1/3) and 4==(1+7)/2 and -3*4+16==4 and -2*2+5==1
assert expand((x+3)**2-7)==x**2+6*x+2 and sorted(solve(x**2-4*x-3))==sorted([2-sqrt(7),2+sqrt(7)]) and expand(2*(x-3)**2-13)==2*x**2-12*x+5
assert 6*180==1080 and 360/10==36 and 180-36==144 and 360/24==15 and 360/(180-162)==20 and 360-120-90==150 and 360%108!=0
assert simplify(solve(y-(2*x+3)/(x-1),x)[0]-(y+3)/(y-2))==0 and simplify(solve(4*(x-y)-(3*x+2),x)[0]-(4*y+2))==0
assert 20/10==2 and 0.5*10*20+30*20+0.5*10*20==800 and 1*(0/2+1+4+9+16/2)==22 and 22>64/3
assert (2*3-2,2*-1+4)==(4,2)
qs=[
 Q("h-algproof","Good",[P("n is an integer. Show that the sum of the consecutive odd numbers 2n + 1 and 2n + 3 is always a multiple of 4.",3,"4n + 4 = 4(n + 1)","M1 adds, A1 4n + 4, A1 4(n + 1) with conclusion",line=False)],calc=False),
 Q("h-factorise","Good",[P("Factorise x² + 7x + 10",2,"(x + 2)(x + 5)","M1 two brackets with 2 and 5"),P("Factorise x² − 81",1,"(x + 9)(x − 9)")],calc=False),
 Q("h-graphtrans","Good",[P("y = f(x) has a turning point at (2, −3). Write down the turning point of y = f(x) + 4",1,"(2, 1)"),P("Write down the turning point of y = f(x − 1)",1,"(3, −3)"),P("Write down the turning point of y = −f(x)",1,"(2, 3)")],calc=False),
 Q("h-perp","Good",[P("Write down the gradient of a line perpendicular to y = 3x + 1",1,"−⅓"),P("Find the equation of the line parallel to y = 2x − 5 that passes through (0, 4).",2,"y = 2x + 4","B1 gradient 2, B1 intercept 4",ans="y =")],calc=False),
 Q("h-cts","Good",[P("Write x² + 6x + 2 in the form (x + a)² + b",2,"(x + 3)² − 7","B1 (x + 3)², B1 − 7"),P("Write down the coordinates of the turning point of y = x² + 6x + 2",1,"(−3, −7)",ans="(",unit=")")],calc=False),
 Q("rearrange","Good",[P("Make t the subject of v = u + at",2,"t = "+FD("v − u","a"),"M1 v − u = at",ans="t ="),P("Make r the subject of A = 4πr² (r &gt; 0)",1,"r = √"+FD("A","4π"),ans="r =")],calc=False),
 Q("h-reallife","Good",[P("The graph shows the velocity of a car. Work out its acceleration in the first 10 seconds.<br>"+VT,2,"2 m/s²","M1 20 ÷ 10",unit="m/s²"),P("Write down the car's greatest velocity.",1,"20 m/s",unit="m/s")]),
 Q("h-vectors","Good",[P("a = "+vec(3,-1)+" and b = "+vec(-2,4)+". Work out 2a + b as a column vector.",2,vec(4,2),"M1 2a = "+vec(6,-2)),P("Work out the magnitude of b. Give your answer as a surd.",1,"√20 = 2√5")],calc=False),
 Q("h-algproof","Great",[P("n is an integer. Prove that (n + 5)² − (n + 3)² is always a multiple of 4.",3,"n² + 10n + 25 − n² − 6n − 9 = 4n + 16 = 4(n + 4)","M1 expands both, A1 4n + 16, A1 4(n + 4) with conclusion",line=False)],calc=False),
 Q("h-factorise","Great",[P("Factorise 2x² + 7x + 3",3,"(2x + 1)(x + 3)","M1 (2x ± a)(x ± b), M1 correct pair of factors of 3, A1")],calc=False),
 Q("h-graphtrans","Great",[P("The graph of y = x² is translated by the vector "+vec(3,-2)+". Write down the equation of the new graph.",2,"y = (x − 3)² − 2","B1 (x − 3)², B1 − 2",ans="y ="),P("Describe the transformation that maps y = f(x) onto y = f(−x).",1,"Reflection in the y-axis",ans="")],calc=False),
 Q("h-perp","Great",[P("Find the equation of the line perpendicular to y = ½x + 3 that passes through (2, 1).",3,"y = −2x + 5","B1 gradient −2, M1 1 = −4 + c, A1",ans="y =")],calc=False),
 Q("h-cts","Great",[P("Solve x² − 4x − 3 = 0 by completing the square. Give your answers in surd form.",3,"x = 2 ± √7","M1 (x − 2)² − 7 = 0, M1 x − 2 = ±√7, A1",ans="x =")],calc=False),
 Q("rearrange","Great",[P("Make x the subject of 4(x − y) = 3x + 2",1,"x = 4y + 2",ans="x ="),P("Make x the subject of y = 3x² − 5",2,"x = ±√"+FD("y + 5","3"),"M1 x² = (y + 5) ÷ 3",ans="x =")],calc=False),
 Q("h-reallife","Great",[P("Use the graph in Q7 to work out the total distance travelled by the car.",3,"800 m","M1 area of one triangle (100), M1 total area 100 + 600 + 100, A1",unit="m")]),
 Q("h-vectors","Great",[P(V("OA")+" = "+B("a")+" and "+V("OB")+" = "+B("b")+". M is the midpoint of AB. Write "+V("OM")+" in terms of "+B("a")+" and "+B("b")+". Simplify your answer.<br>"+VD,3,"½(a + b)","M1 AB = b − a, M1 a + ½(b − a), A1",ans=V("OM")+" =")],calc=False),
 Q("h-algproof","Killer",[P("Prove that the difference between the squares of any two consecutive odd numbers is always a multiple of 8.",4,"(2n + 3)² − (2n + 1)² = 8n + 8 = 8(n + 1)","B1 2n + 1 and 2n + 3, M1 expands both, A1 8n + 8, A1 8(n + 1) with conclusion",line=False)],calc=False),
 Q("h-factorise","Killer",[P("Simplify fully "+FD("x² − 9","x² + 5x + 6"),3,FD("x − 3","x + 2"),"M1 (x + 3)(x − 3), M1 (x + 2)(x + 3), A1"),P("Factorise fully 3x² − 12",1,"3(x + 2)(x − 2)")],calc=False),
 Q("h-graphtrans","Killer",[P("Describe fully the transformation that maps y = sin x onto y = sin(x + 90°).",1,"Translation by "+vec(-90,0),ans=""),P("The point (90°, 1) is on y = sin x. Write down the matching point on y = 2 sin x.",1,"(90°, 2)"),P("y = x² − 4x is reflected in the x-axis, then translated 3 units up. Write down the equation of the new graph.",2,"y = −x² + 4x + 3","M1 y = −(x² − 4x)",ans="y =")],calc=False),
 Q("h-perp","Killer",[P("A is (1, 3) and B is (7, 5). Find the equation of the perpendicular bisector of AB.",4,"y = −3x + 16","B1 midpoint (4, 4), B1 gradient AB = ⅓, M1 perpendicular gradient −3, A1",ans="y =")],calc=False),
 Q("h-cts","Killer",[P("Write 2x² − 12x + 5 in the form a(x + b)² + c",3,"2(x − 3)² − 13","M1 2(x² − 6x), M1 2[(x − 3)² − 9] + 5, A1"),P("Hence write down the minimum value of 2x² − 12x + 5",1,"−13")],calc=False),
 Q("rearrange","Killer",[P("Make x the subject of y = "+FD("2x + 3","x − 1"),4,"x = "+FD("y + 3","y − 2"),"M1 xy − y = 2x + 3, M1 xy − 2x = y + 3, M1 x(y − 2) = y + 3, A1",ans="x =")],calc=False),
 Q("h-reallife","Killer",[P("Another object has velocity v = t² m/s. Use 4 strips of equal width to estimate the distance it travels from t = 0 to t = 4 seconds.",3,"22 m","M1 values 0, 1, 4, 9, 16, M1 trapezium areas, A1 22",unit="m"),P("Is your estimate an overestimate or an underestimate? Explain.",1,"Overestimate: the curve bends below the straight tops of the strips",ans="")]),
 Q("h-vectors","Killer",[P("Use the diagram in Q16. P is on AB with AP : PB = 1 : 2. Write OP in terms of a and b.",2,"⅔a + ⅓b","M1 a + ⅓(b − a)",ans="OP ="),P("OQ = 2a + b. Show that O, P and Q lie on a straight line.",2,"OP = ⅓(2a + b), so OQ = 3OP: parallel with the common point O","M1 OP = ⅓(2a + b), A1 conclusion",line=False)],calc=False)]
T=dict(tier="Higher",no=6,grade="Grade 8 and 9 topics",title="Grade 8–9 check: test 1",range="24 to 51",names=names,full=full,qs=qs)
