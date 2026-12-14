from pick import pick, sgH, order
from testgen import P, Q
import th4, th5, th6
from s_new8 import vec
from sympy import symbols, solve, expand, factor, sqrt as ss, simplify, Rational as R_
x,y,n=symbols('x y n')
names={"h-algproof":("24","Algebraic proof"),"h-surds":("29","Surds"),"h-algfrac":("32","Algebraic fractions"),"h-graphtrans":("37","Graph transformations"),"h-simul":("39","Simultaneous equations"),
       "h-perp":("43","Perpendicular lines"),"h-cts":("44","Completing the square"),"h-reallife":("50","Velocity-time graphs"),"h-vectors":("51","Vector proof")}
full={"h-algproof":"Algebraic proof","h-surds":"Surds","h-algfrac":"Algebraic fractions","h-graphtrans":"Graph transformations","h-simul":"Simultaneous equations","h-perp":"Parallel & perpendicular lines",
      "h-cts":"Completing the square","h-reallife":"Real-life & motion graphs","h-vectors":"Vectors"}
assert expand((n+3)**2-n**2)==6*n+9 and expand(n+(n+1)+(n+2))==3*n+3 and expand((2*n+1)*(2*n+3))==4*n**2+8*n+3
assert simplify((2+ss(3))/(2-ss(3))-(7+4*ss(3)))==0
assert sorted(solve([x+2*y-10,x**2+y**2-25],[x,y]))==[(0,5),(4,3)]
assert simplify(factor(2*x**2+7*x+3)/factor(x**2-9)-(2*x+1)/(x-3))==0 and expand((x-2)**2+3)==x**2-4*x+7
assert 800/50==16
AG=pick("th6",0); AG['parts']+=[P("Show that (n + 3)² − n² = 6n + 9",2,"n² + 6n + 9 − n² = 6n + 9","M1 expands (n + 3)², A1 shown",line=False),P("Write an expression for the sum of three consecutive integers, starting with n. Simplify your answer, then show that the sum is always a multiple of 3.",2,"n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)","M1 3n + 3, A1 3(n + 1) with conclusion",line=False)]
AR=pick("th6",8); AR['parts'].append(P("Prove that the product of two odd numbers is always odd.",3,"(2m + 1)(2n + 1) = 4mn + 2m + 2n + 1 = 2(2mn + m + n) + 1, which is odd","B1 2m + 1 and 2n + 1, M1 expands, A1 2(…) + 1 with conclusion",line=False))
AK=pick("th6",16); AK['parts'].append(P("Prove that n³ − n is a multiple of 6 for every positive integer n.",3,"n³ − n = (n − 1)n(n + 1): three consecutive integers, so one is a multiple of 3 and at least one is even","M1 factorises fully, A1 three consecutive integers, A1 reasons for both 2 and 3",line=False))
GR=pick("th6",10); GR['parts']+=[P("Write x² − 4x + 7 in the form (x − a)² + b. Hence describe the transformation that maps y = x² onto y = x² − 4x + 7",2,"(x − 2)² + 3: translation by "+vec(2,3),"M1 (x − 2)² + 3, A1 translation with vector",ans="")]
SK=pick("th5",20); SK['parts'].append(P("Rationalise the denominator and simplify &nbsp;<span style=\"font-size: 1.3em\">"+__import__('fh').Fr("2 + √3","2 − √3")+"</span>",2,"7 + 4√3","M1 multiplies top and bottom by 2 + √3"))
AFG=pick("th5",12); AFG['parts'].append(P("Simplify fully &nbsp;<span style=\"font-size: 1.3em\">"+__import__('fh').Fr("2x² + 7x + 3","x² − 9")+"</span>",2,__import__('fh').Fr("2x + 1","x − 3"),"M1 factorises top or bottom"))
SM=pick("th4",28); SM['parts'].append(P("Solve the simultaneous equations &nbsp;x + 2y = 10 &nbsp;and&nbsp; x² + y² = 25",4,"x = 0, y = 5 or x = 4, y = 3","M1 x = 10 − 2y, M1 (10 − 2y)² + y² = 25, M1 y² − 8y + 15 = 0, A1 both pairs",ans=""))
PK=pick("th6",19); PK['parts'].append(P("Find the equation of the tangent to the circle x² + y² = 25 at the point (3, 4).",3,"y = −¾x + "+__import__('fh').Fr("25","4")+" (or 3x + 4y = 25)","M1 radius gradient 4/3, M1 tangent gradient −3/4, A1",ans="y ="))
RL=Q("h-reallife","Great",[P("The graph shows the velocity of a car.<br>"+th6.VT+"Work out the acceleration of the car in the first 10 seconds.",2,"2 m/s²","M1 20 ÷ 10",unit="m/s²"),P("Work out the total distance travelled by the car.",3,"800 m","M1 area of one triangle, M1 total area 100 + 600 + 100, A1",unit="m"),P("Work out the average speed of the car over the 50 seconds.",1,"16 m/s",unit="m/s")])
VK=Q("h-vectors","Killer",[P(th6.V("OA")+" = "+th6.B("a")+" and "+th6.V("OB")+" = "+th6.B("b")+". P is on AB with AP : PB = 1 : 2. Write "+th6.V("OP")+" in terms of "+th6.B("a")+" and "+th6.B("b")+".<br>"+th6.VD,2,"⅔a + ⅓b","M1 a + ⅓(b − a)",ans=th6.V("OP")+" ="),P(th6.V("OQ")+" = 2"+th6.B("a")+" + "+th6.B("b")+". Show that O, P and Q lie on a straight line.",2,"OP = ⅓(2a + b), so OQ = 3 OP: parallel, with the common point O","M1 OP = ⅓(2a + b), A1 conclusion",line=False)],calc=False)
GG=pick("th6",2); GG["parts"].append(P("Write down the turning point of y = f(−x)",1,"(−2, −3)"))
qs=[AG,GG,AR,GR,AFG,RL,AK,pick("th6",18),SK,pick("th5",21),SM,PK,pick("th6",20),pick("th6",22),VK]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Higher",no=8,grade="Grade 8 and 9 test",gnum=8,title="Grade 8–9 check",range="24 to 51",why="It checks the grade 8 and 9 topics, and the hardest parts of earlier topics. It tells you where to start if you are aiming for an 8 or a 9.",names=names,full=full,qs=qs,sg=sgH(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']))
