from pick import pick, sgH, order
from testgen import P, Q
import th2, th4, th5, th6, th7
import sk as _sk
from draw import side
from fractions import Fraction as Fr
from fh import frac
import math
from sympy import symbols, solve, expand, sqrt as ssqrt
x=symbols('x'); F=lambda n,d:frac(Fr(n,d))
names={"h-graphs":("13","Graph shapes"),"h-bounds":("14","Bounds"),"h-venn":("15","Venn"),"h-pythag":("18","3D Pythagoras"),"h-functions":("20","Functions"),"h-trig":("21","3D trig"),
       "h-proportion":("23","Proportion"),"h-factorise":("28","Factorising a > 1"),"h-solvequad":("28","Quadratic formula"),"h-sequences":("31","Quadratic sequences"),"h-identities":("34","Identities"),
       "h-fdp":("38","Recurring decimals"),"h-trees":("40","Tree diagrams"),"rearrange":("49","Rearranging"),"h-vectors":("51","Vectors"),"h-similar":("52","Similar shapes"),"h-exacttrig":("54","Exact trig")}
full={"h-graphs":"Recognising graph shapes","h-bounds":"Bounds & error intervals","h-venn":"Venn diagrams & set notation","h-pythag":"Pythagoras' theorem","h-functions":"Functions","h-trig":"Trigonometry: SOH CAH TOA",
      "h-proportion":"Direct & inverse proportion","h-factorise":"Factorising quadratics","h-solvequad":"Solving quadratic equations","h-sequences":"Sequences","h-identities":"Identities & equivalence",
      "h-fdp":"FDP & recurring decimals","h-trees":"Tree diagrams","rearrange":"Rearranging formulae","h-vectors":"Vectors","h-similar":"Similar shapes: length, area & volume","h-exacttrig":"Exact trig values"}
d3=math.sqrt(8**2+6**2+5**2); ang=math.degrees(math.atan(5/10))
assert f"{d3:.1f}"=="11.2" and f"{ang:.1f}"=="26.6"
assert expand((2*x+1)*(x+3)-30)==2*x**2+7*x-27
r=max(solve(2*x**2+7*x-27,x)); assert f"{float(r):.2f}"=="2.32"
assert expand((3*x-2)*(x+4))==3*x**2+10*x-8 and Fr(5,8)*Fr(4,7)*Fr(3,6)+Fr(3,8)*Fr(2,7)*Fr(1,6)==Fr(11,56) and 3*4**3==192
G=Q("h-graphs","Killer",[P("The curve y = abˣ passes through the points (0, 3) and (2, 48). b is positive. Work out the values of a and b.",3,"a = 3, b = 4","M1 a = 3 from (0, 3), M1 3b² = 48, A1 b = 4",ans="a = ______ b ="),P("Work out the value of y when x = 3.",1,"192")],calc=False)
CUB=_sk.cuboid("8 cm","6 cm","5 cm")
PY=Q("h-pythag","Killer",[P(side("A cuboid measures 8 cm by 6 cm by 5 cm. Work out the length of the longest diagonal of the cuboid. Give your answer to 1 decimal place.",CUB,w=200),3,"11.2 cm","M1 8² + 6² = 100 (base diagonal 10), M1 √(100 + 25), A1",unit="cm")])
TR=Q("h-trig","Killer",[P("For the cuboid in Q11, work out the angle between the longest diagonal and the base. Give your answer to 1 decimal place.",4,"26.6°","M1 base diagonal 10 cm, M1 right-angled triangle with sides 10 and 5, M1 tan θ = 5 ÷ 10, A1",unit="°")])
FK=pick("th6",9,level="Killer"); FK['parts'].append(P("Factorise 3x² + 10x − 8",2,"(3x − 2)(x + 4)","M1 correct pairs with one correct bracket"))
SQR=Q("h-solvequad","Great",[P("Solve x² + 4x − 7 = 0. Give your answers to 2 decimal places.",3,"x = 1.32 or x = −5.32","M1 correct substitution into the quadratic formula, M1 (−4 ± √44) ÷ 2, A1 both",ans="x =")],fs="Quadratic formula")
SQK=Q("h-solvequad","Killer",[P("A triangle has base (2x + 1) cm and height (x + 3) cm. Its area is 15 cm². Show that 2x² + 7x − 27 = 0",2,"½(2x + 1)(x + 3) = 15, so 2x² + 7x + 3 = 30","M1 ½(2x + 1)(x + 3) = 15, A1 shown",line=False),
                         P("Solve 2x² + 7x − 27 = 0 to find the height of the triangle. Give your answer to 2 decimal places.",2,"x = 2.32, so the height is 5.32 cm","M1 formula, A1 (reject the negative root)",unit="cm")],fs="Quadratic formula")
TRK=Q("h-trees","Killer",[P("A bag has 5 red counters and 3 blue counters. Three counters are taken at random, without replacement. Work out the probability that all three are the same colour.",3,F(11,56),"M1 "+F(5,8)+" × "+F(4,7)+" × "+F(3,6)+", M1 + "+F(3,8)+" × "+F(2,7)+" × "+F(1,6)+", A1 "+F(66,336)+" = "+F(11,56))])
VG=pick("th6",15,level="Great"); VG['parts'].append(P("Write MB in terms of a and b.",1,"½(b − a)"))
assert math.isclose(-2+math.sqrt(11),1.3166,abs_tol=1e-3)
G['parts']=G['parts'][:1]; VG['parts']=VG['parts'][:1]
FN=pick("th5",9); FN['parts']=FN['parts'][1:]
FDP=pick("th4",17); FDP['parts']=FDP['parts'][1:]
from sympy import sin, cos, tan, pi, Rational as Rr, simplify as _simp
assert _simp(sin(pi/3)*cos(pi/6)-tan(pi/4)*sin(pi/6)-Rr(1,4))==0 and _simp(8*sin(pi/3)-4*ssqrt(3))==0
ETK=Q("h-exacttrig","Killer",[P("Show that sin 60° × cos 30° − tan 45° × sin 30° = ¼",2,"√3/2 × √3/2 − 1 × ½ = ¾ − ½ = ¼","M1 correct exact values substituted, A1 shown",line=False),
    P("A ladder 8 m long leans against a vertical wall. It makes an angle of 60° with the horizontal ground. Work out exactly how far up the wall the ladder reaches. Give your answer in the form a√3",2,"4√3 m","M1 8 × sin 60° (= 8 × √3/2), A1",unit="m")],calc=False)
qs=[pick("th2",14),FN,pick("th5",10),SQR,FDP,VG,pick("th7",7),
    G,pick("th2",23),pick("th2",24),PY,pick("th5",18),TR,pick("th5",19),FK,SQK,pick("th4",22),pick("th4",14,level="Killer"),pick("th4",27),TRK,pick("th6",21),pick("th7",14),ETK]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Higher",no=7,grade="Grade 7 tests",gnum=7,title="Grade 7 check: test 2",range="13 to 54",why="It checks the grade 7 parts of topics you met in the grade 5 and 6 tests. It tells you where to start on them if you are aiming for a 7.",names=names,full=full,qs=qs,sg=sgH(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']))
