import math
from fractions import Fraction as Fr
from testgen import P, Q
from fh import frac, Fr as FD
from geo import histogram, cfgraph, cf_func
from sympy import symbols, solve, expand, simplify, sqrt, nsimplify, radsimp, Rational as Rr
x=symbols('x'); F=lambda p,q:frac(Fr(p,q)); ok=lambda p,q:abs(p-q)<1e-9
names={"h-functions":("20","Functions"),"h-proportion":("23","Proportion"),"h-surds":("29","Surds"),"h-algfrac":("32","Algebraic fractions"),"h-circlearea":("41","Circles, arcs & sectors"),
       "h-counting":("42","Counting"),"h-histograms":("45","Histograms"),"h-cumfreq":("46","Cumulative frequency"),"reverse":("47","Reverse %")}
full={"h-functions":"Functions","h-proportion":"Direct & inverse proportion","h-surds":"Surds","h-algfrac":"Algebraic fractions","h-circlearea":"Circles, arcs & sectors",
      "h-counting":"Counting outcomes (the product rule)","h-histograms":"Histograms","h-cumfreq":"Cumulative frequency & box plots","reverse":"Reverse percentages"}
cls=[(0,10,1.5),(10,15,3.0),(15,20,4.0),(20,30,2.0),(30,50,0.5)]
HG=histogram(cls,0,50,10,5,4,1,0.5,"Time, t (minutes)",W=300,H=200)
freqs=[round((c-a)*fd) for a,c,fd in cls]; assert freqs==[15,15,20,20,10] and sum(freqs)==80 and 15+5*(40-30)/20==17.5 and all((fd*2)%1==0 for _,_,fd in cls)
pts=[(0,0),(10,8),(20,26),(30,52),(40,70),(50,80)]; CG=cfgraph(pts,0,50,10,5,80,10,2,"Time, t (minutes)",W=300,H=220)
f,inv=cf_func(pts); med=inv(40); lq=inv(20); uq=inv(60); over35=80-f(35)
assert 24<med<27 and 15<uq-lq<20
fx=lambda v:3*v-4; gx=lambda v:v*v+1
assert fx(5)==11 and solve(3*x-4-20)==[8] and fx(gx(2))==11 and sorted(solve(2*x**2+1-(2*x+1)**2))==[-2,0]
assert 12/3*7==28 and 20/25==0.8 and min(n for n in range(1,20) if 24/n<5)==5
assert sqrt(50)==5*sqrt(2) and sqrt(3)*sqrt(12)==6 and expand((3+sqrt(2))*(3-sqrt(2)))==7 and sqrt(8)+sqrt(18)==5*sqrt(2) and radsimp(6/sqrt(3))==2*sqrt(3) and simplify(radsimp(4/(3-sqrt(5)))-(3+sqrt(5)))==0
assert simplify((x**2-4)/(x**2+2*x)-(x-2)/x)==0 and sorted(solve(3*(x+1)-2*(x-1)-(x**2-1)))==[-2,3]
assert Rr(80,360)*2*9==4 and Rr(80,360)*81==18 and solve(Rr(2,3)*x-10)==[15] and Rr(1,3)*225==75
assert 3*4*2==24 and 10*9*8*7==5040 and 9*8*7==504 and 26*26*9*10*10==608400
assert 77/1.1==70 and round(68/0.85,6)==80 and round(275625/1.05**2,6)==250000
qs=[
 Q("h-functions","Good",[P("f(x) = 3x − 4. Work out f(5).",1,"11"),P("Solve f(x) = 20",1,"x = 8",ans="x =")],calc=False),
 Q("h-proportion","Good",[P("y is directly proportional to x. When x = 3, y = 12. Work out y when x = 7.",2,"28","M1 y = 4x")]),
 Q("h-surds","Good",[P("Simplify √50",1,"5√2"),P("Work out √3 × √12",1,"6")],calc=False),
 Q("h-algfrac","Good",[P("Simplify "+FD("6x²","3x"),1,"2x"),P("Write "+FD("1","x")+" + "+FD("1","2x")+" as a single fraction.",1,FD("3","2x"))],calc=False),
 Q("h-circlearea","Good",[P("Work out the area of a circle with radius 6 cm. Give your answer in terms of π.",1,"36π cm²",unit="cm²"),P("Work out the circumference of a circle with diameter 10 cm, in terms of π.",1,"10π cm",unit="cm")],calc=False),
 Q("h-counting","Good",[P("Sam has 3 shirts, 4 pairs of trousers and 2 pairs of shoes. How many different outfits (one of each) can he make?",2,"24","M1 3 × 4 × 2")]),
 Q("h-histograms","Good",[P("The histogram shows how long 70 people waited. How many people waited between 10 and 15 minutes?<br>"+HG,2,"15","M1 3 × 5")]),
 Q("h-cumfreq","Good",[P("The graph shows the times taken by 80 people to finish a puzzle. Use the graph to estimate the median time.<br>"+CG,2,f"About {med:.0f} minutes (accept 24 to 27)","M1 reading from 40 on the cumulative frequency axis",unit="minutes")]),
 Q("reverse","Good",[P("After a 10% increase, the price of a ticket is £77. What was the price before the increase?",2,"£70","M1 77 ÷ 1.1",ans="£")],calc=False),
 Q("h-functions","Great",[P("g(x) = x² + 1. Work out fg(2), where f(x) = 3x − 4.",1,"11"),P("Find f⁻¹(x).",2,FD("x + 4","3"),"M1 x = 3y − 4 rearranged",ans="f⁻¹(x) =")],calc=False),
 Q("h-proportion","Great",[P("y is inversely proportional to x². When x = 2, y = 5. Work out y when x = 5.",3,"0.8","M1 y = k ÷ x², A1 k = 20, A1 0.8")]),
 Q("h-surds","Great",[P("Expand and simplify (3 + √2)(3 − √2)",2,"7","M1 9 − 3√2 + 3√2 − 2"),P("Simplify √8 + √18",1,"5√2")],calc=False),
 Q("h-algfrac","Great",[P("Simplify fully "+FD("x² − 4","x² + 2x"),3,FD("x − 2","x"),"M1 (x + 2)(x − 2), M1 x(x + 2), A1")],calc=False),
 Q("h-circlearea","Great",[P("A sector has radius 9 cm and angle 80°. Work out its arc length in terms of π.",2,"4π cm","M1 80/360 × 2 × π × 9",unit="cm"),P("Work out the area of the sector in terms of π.",1,"18π cm²",unit="cm²")],calc=False),
 Q("h-counting","Great",[P("A PIN uses 4 different digits from 0 to 9. How many different PINs are possible?",2,"5040","M1 10 × 9 × 8 × 7"),P("How many of these PINs start with 0?",1,"504")]),
 Q("h-histograms","Great",[P("Use the histogram in Q7. Show that 80 people were asked.",2,"15 + 15 + 20 + 20 + 10 = 80","M1 at least three frequencies correct",line=False),P("Estimate how many people waited between 20 and 25 minutes.",1,"10")]),
 Q("h-cumfreq","Great",[P("Use the graph in Q8 to estimate the interquartile range.",3,f"About {uq-lq:.0f} minutes (accept 16 to 20)","M1 reads at 20 (LQ ≈ "+f"{lq:.0f}"+"), M1 reads at 60 (UQ ≈ "+f"{uq:.0f}"+"), A1",unit="minutes")]),
 Q("reverse","Great",[P("In a sale, a coat is reduced by 15%. It now costs £68. Work out the price before the sale.",3,"£80","M1 0.85 (or 85%), M1 68 ÷ 0.85, A1",ans="£")]),
 Q("h-functions","Killer",[P("f(x) = 2x + 1 and g(x) = x². Solve fg(x) = gf(x).",4,"x = 0 or x = −2","M1 fg(x) = 2x² + 1, M1 gf(x) = (2x + 1)², M1 2x² + 4x = 0, A1 both",ans="x =")],calc=False),
 Q("h-proportion","Killer",[P("The time to fill a pool is inversely proportional to the number of pumps used. 3 pumps fill the pool in 8 hours. How many extra pumps are needed to fill it in less than 5 hours?",4,"2 extra pumps (5 in total)","M1 t = k ÷ n, A1 k = 24, M1 24 ÷ n &lt; 5 so n &gt; 4.8, A1 2 extra",unit="extra pumps")]),
 Q("h-surds","Killer",[P("Rationalise the denominator of "+FD("6","√3"),1,"2√3"),P("Rationalise the denominator of "+FD("4","3 − √5")+". Simplify your answer.",3,"3 + √5","M1 multiply by (3 + √5)/(3 + √5), M1 denominator 9 − 5 = 4, A1 3 + √5")],calc=False),
 Q("h-algfrac","Killer",[P("Solve "+FD("3","x − 1")+" − "+FD("2","x + 1")+" = 1",4,"x = 3 or x = −2","M1 3(x + 1) − 2(x − 1) = (x − 1)(x + 1), M1 x² − x − 6 = 0, M1 (x − 3)(x + 2), A1",ans="x =")],calc=False),
 Q("h-circlearea","Killer",[P("A sector has an angle of 120°. Its perimeter is (30 + 10π) cm. Work out the area of the sector in terms of π.",4,"75π cm²","M1 arc = ⅓ × 2πr, M1 ⅔πr = 10π so r = 15, M1 ⅓ × π × 15², A1",unit="cm²")],calc=False),
 Q("h-counting","Killer",[P("A number plate has 2 letters (A to Z, repeats allowed) followed by 3 digits (0 to 9). The first digit cannot be 0. How many different number plates are possible?",3,"608 400","M1 26 × 26, M1 × 9 × 10 × 10, A1")]),
 Q("h-histograms","Killer",[P("Use the histogram in Q7 to estimate the median waiting time.",4,"17.5 minutes","M1 40th value, M1 15 + 15 = 30 before 15 minutes, M1 15 + 10/20 × 5, A1 17.5 (accept 17 to 18)",unit="minutes")]),
 Q("h-cumfreq","Killer",[P("Another group of people has a median of 31 minutes and an interquartile range of 10 minutes. Compare the two groups.",2,"The first group were faster on average (lower median); the second group's times were more consistent (smaller IQR)","B1 median comparison in context, B1 IQR comparison in context",ans=""),P("Use the graph in Q8 to estimate how many people took more than 35 minutes.",2,f"About {over35:.0f} (accept 17 to 22)","M1 reads cumulative frequency at 35")]),
 Q("reverse","Killer",[P("A house increased in value by 5% each year for 2 years. It is now worth £275 625. What was it worth 2 years ago?",4,"£250 000","M1 1.05, M1 1.05² = 1.1025, M1 275 625 ÷ 1.1025, A1",ans="£")])]
T=dict(tier="Higher",no=5,grade="Grade 7 topics",title="Grade 7 check",range="20 to 47",names=names,full=full,qs=qs)
