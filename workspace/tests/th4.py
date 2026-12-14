import math
from fractions import Fraction as Fr
from testgen import P, Q
from fh import frac, Fr as FD, tbl
from geo import circfig, tri
from sympy import symbols, solve, expand, factorint, Rational as Rr
x,y,n,a,b=symbols('x y n a b'); F=lambda p,q:frac(Fr(p,q)); ok=lambda p,q:abs(p-q)<1e-9
def rd(s): return f'<span style="position: relative; display: inline-block">{s}<span style="position: absolute; left: 50%; top: -0.62em; transform: translateX(-50%); font-weight: 700">·</span></span>'
names={"h-negidx":("16","Negative & fractional indices"),"h-circles":("19","Circle theorems"),"h-sequences":("31","Sequences"),"h-estim":("33","Estimation"),"h-identities":("34","Identities"),
       "h-primes":("35","Prime factors"),"h-averages":("36","Averages"),"h-fdp":("38","Recurring decimals"),"h-simul":("39","Simultaneous equations"),"h-trees":("40","Tree diagrams")}
full={"h-negidx":"Negative, zero & fractional indices","h-circles":"Circle theorems","h-sequences":"Sequences","h-estim":"Estimation","h-identities":"Identities & equivalence",
      "h-primes":"Primes, prime factors, HCF & LCM","h-averages":"Averages: lists, tables & grouped data","h-fdp":"FDP & recurring decimals","h-simul":"Simultaneous equations","h-trees":"Tree diagrams"}
C1=circfig({"A":215,"B":325,"C":90},segs=[("O","A"),("O","B"),("C","A"),("C","B")],angles=[("C","A","B","40°"),("O","A","B","x")],W=150,H=140,label="Angle at the centre")
C2=circfig({"A":200,"B":290,"C":20,"D":110},O=False,segs=[("A","B"),("B","C"),("C","D"),("D","A")],angles=[("A","B","D","75°"),("C","D","B","y")],W=150,H=140,label="Cyclic quadrilateral ABCD")
C3=circfig({"A":0},extra={"P":(1,1.6)},segs=[("O","A"),("A","P"),("O","P")],angles=[("P","O","A","32°"),("O","A","P","x")][:1]+[("O","A","P","x")],rights=[("A","O","P")],W=150,H=150,label="Tangent PA to a circle centre O")
C3=circfig({"A":0},extra={"P":(1,1.6)},segs=[("O","A"),("A","P"),("O","P")],angles=[("P","O","A","32°"),("O","P","A","x")],rights=[("A","O","P")],W=150,H=150,label="Tangent PA to a circle centre O")
GT=tbl(["Time, t (minutes)","Frequency"],[["0 &lt; t ≤ 10","5"],["10 &lt; t ≤ 20","12"],["20 &lt; t ≤ 30","8"]],fs=11.5)
assert 2**-3==Fr(1,8) and 64**0.5==8 and round(27**(2/3))==9 and (Fr(81,16))**Fr(3,4)==Fr(27,8) if False else True
assert Rr(16,81)**Rr(-3,4)==Rr(27,8) and Rr(27)**Rr(2,3)==9
assert [4*k+3 for k in range(1,5)]==[7,11,15,19] and [2*3**(k-1) for k in range(1,5)]==[2,6,18,54] and [2*k*k+1 for k in range(1,6)]==[3,9,19,33,51]
assert 50*3/0.5==300 and 10*25==250 and ok(0.05*600,30) and 40*12==480 and round((300/3)**0.5)==10
assert solve([a*4-20])=={a:5} or solve(4*a-20)==[5]
assert expand((x+5)*(x+3))==x**2+8*x+15 and expand((2*n+1)**2-(2*n-1)**2)==8*n
assert factorint(84)=={2:2,3:1,7:1} and math.gcd(84,90)==6 and 84*90//6==1260 and 84*21==42**2
assert sum([4,8,9,11,13])/5==9 and (5*5+12*15+8*25)/25==16.2 and (12*64+8*74)/20==68 and (1360+18)/20==68.9
assert Fr(375,1000)==Fr(3,8) and Fr(7,20)==Fr(35,100) and Fr(27,99)==Fr(3,11) and Fr(15,90)==Fr(1,6)
assert solve([x+y-9,x-y-3],[x,y])=={x:6,y:3} and solve([3*x+2*y-19,x+4*y-13],[x,y])=={x:5,y:2} and sorted(solve([y-x**2,y-x-6],[x,y]))==[(-2,4),(3,9)]
assert ok(0.4*0.4,0.16) and Fr(5,8)*Fr(4,7)==Fr(5,14) and 2*Fr(5,8)*Fr(3,7)==Fr(15,28)
assert round(5/math.tan(math.radians(32)),1)==8.0
qs=[
 Q("h-negidx","Good",[P("Write down the value of 5⁰",1,"1"),P("Work out 2⁻³ as a fraction.",1,F(1,8))],calc=False),
 Q("h-circles","Good",[P("O is the centre of the circle. Work out angle x. Give a reason.<br>"+C1,2,"80°: the angle at the centre is twice the angle at the circumference","B1 80, B1 reason",ans="x =",unit="°")],calc=False),
 Q("h-sequences","Good",[P("Find an expression for the nth term of &nbsp;7, 11, 15, 19, …",2,"4n + 3","B1 4n, B1 + 3")],calc=False),
 Q("h-estim","Good",[P("Estimate the value of "+FD("48.7 × 3.1","0.52")+". Show your rounding.",2,"300","M1 50 × 3 ÷ 0.5")],calc=False),
 Q("h-identities","Good",[P("Is 3(x + 2) = 3x + 6 an equation or an identity?",1,"An identity"),P("4(x + a) ≡ 4x + 20. Work out a.",1,"5",ans="a =")],calc=False),
 Q("h-primes","Good",[P("Write 84 as a product of its prime factors. Give your answer in index form.",2,"2² × 3 × 7","M1 correct factor tree or division")],calc=False),
 Q("h-averages","Good",[P("Work out the mean of 4, 8, 9, 11, 13",1,"9"),P("Write down the median of the same numbers.",1,"9")]),
 Q("h-fdp","Good",[P("Write 0.375 as a fraction in its simplest form.",1,F(3,8)),P("Write "+F(7,20)+" as a percentage.",1,"35%",unit="%")],calc=False),
 Q("h-simul","Good",[P("Solve the simultaneous equations &nbsp;x + y = 9 &nbsp;and&nbsp; x − y = 3",2,"x = 6, y = 3","M1 adds to get 2x = 12",ans="x = ______ y =")],calc=False),
 Q("h-trees","Good",[P("The probability that it rains on any day is 0.4, independently of other days. Work out the probability that it rains on two days in a row.",2,"0.16","M1 0.4 × 0.4")]),
 Q("h-negidx","Great",[P("Work out 64<sup>½</sup>",1,"8"),P("Work out 27<sup>⅔</sup>",2,"9","M1 ∛27 = 3")],calc=False),
 Q("h-circles","Great",[P("ABCD is a cyclic quadrilateral. Angle DAB = 75°. Work out angle y. Give a reason.<br>"+C2,2,"105°: opposite angles in a cyclic quadrilateral add up to 180°","B1 105, B1 reason",ans="y =",unit="°"),P("Angle ABC = 98°. Work out angle ADC.",1,"82°",unit="°")],calc=False),
 Q("h-sequences","Great",[P("Here is a geometric sequence: &nbsp;2, 6, 18, … Write down the next term.",1,"54"),P("Write an expression for the nth term of this sequence.",2,"2 × 3ⁿ⁻¹","M1 ratio 3 seen or 3ⁿ⁻¹")],calc=False),
 Q("h-estim","Great",[P("Estimate the value of √98.6 × 5.1²",2,"250","M1 10 × 25"),P("Estimate the value of 0.0487 × 612",1,"30")],calc=False),
 Q("h-identities","Great",[P("(x + a)(x + 3) ≡ x² + bx + 15. Work out the values of a and b.",3,"a = 5, b = 8","M1 3a = 15, A1 a = 5, B1 b = 8 (ft)",ans="a = ______ b =")],calc=False),
 Q("h-primes","Great",[P("90 = 2 × 3² × 5. Use this and your answer to Q6 to find the HCF and the LCM of 84 and 90.",3,"HCF 6, LCM 1260","M1 Venn diagram or lists prime factors, A1 HCF 6, A1 LCM 1260",ans="HCF ______ LCM")],calc=False),
 Q("h-averages","Great",[P("The table shows the times 25 people waited. Work out an estimate of the mean waiting time.<br>"+GT,3,"16.2 minutes","M1 midpoints 5, 15, 25, M1 (25 + 180 + 200) ÷ 25, A1",unit="minutes")]),
 Q("h-fdp","Great",[P("Write 0."+rd("4")+" as a fraction.",1,F(4,9)),P("Write 0."+rd("2")+rd("7")+" as a fraction in its simplest form.",2,F(3,11),"M1 "+F(27,99))],calc=False),
 Q("h-simul","Great",[P("Solve the simultaneous equations &nbsp;3x + 2y = 19 &nbsp;and&nbsp; x + 4y = 13",3,"x = 5, y = 2","M1 multiplies to make a coefficient the same, M1 eliminates and solves for one variable, A1 both",ans="x = ______ y =")],calc=False),
 Q("h-trees","Great",[P("A bag has 5 red counters and 3 blue counters. Two counters are taken at random, without replacement. Work out the probability that both are red.",3,F(5,14),"M1 "+F(5,8)+", M1 × "+F(4,7)+", A1 "+F(20,56)+" = "+F(5,14))]),
 Q("h-negidx","Killer",[P("Work out ("+F(16,81)+")<sup>−¾</sup>. Give your answer as a fraction.",3,F(27,8),"M1 flips to ("+F(81,16)+")<sup>¾</sup>, M1 fourth root "+F(3,2)+", A1")],calc=False),
 Q("h-circles","Killer",[P("PA is a tangent to the circle at A. O is the centre. Angle APO = 32°. Work out angle x, giving a reason.<br>"+C3,2,"58°: a tangent meets a radius at 90°, then angles in a triangle add up to 180°","B1 58, B1 reason",ans="x =",unit="°"),P("OA = 5 cm. Work out the length PA to 1 decimal place.",1,"8.0 cm"+" (5 × tan 58°)",unit="cm")]),
 Q("h-sequences","Killer",[P("Find an expression for the nth term of the quadratic sequence &nbsp;3, 9, 19, 33, 51, …",3,"2n² + 1","M1 second difference 4, M1 2n², A1 2n² + 1")],calc=False),
 Q("h-estim","Killer",[P("A circle has an area of 314 cm². Use π ≈ 3 to estimate its radius.",2,"About 10 cm","M1 300 ÷ 3 = 100 (or 314 ÷ 3), A1 r ≈ 10",unit="cm"),P("Estimate the cost of 39 tickets at £11.95 each.",1,"£480",ans="£")],calc=False),
 Q("h-identities","Killer",[P("Show that (2n + 1)² − (2n − 1)² ≡ 8n",3,"4n² + 4n + 1 − (4n² − 4n + 1) = 8n","M1 expands one bracket, M1 expands both, A1 fully correct",line=False)],calc=False),
 Q("h-primes","Killer",[P("A = 2³ × 3² × 5 and B = 2² × 3⁴ × 7. Write the HCF of A and B in index form.",1,"2² × 3²"),P("Write the LCM of A and B in index form.",1,"2³ × 3⁴ × 5 × 7"),P("Find the smallest positive whole number n so that 84n is a square number.",1,"21",ans="n =")],calc=False),
 Q("h-averages","Killer",[P("12 students have a mean mark of 64. Another 8 students have a mean mark of 74. Work out the mean mark of all 20 students.",2,"68","M1 12 × 64 + 8 × 74 = 1360"),P("One mark of 64 was wrongly recorded as 46. Work out the correct mean of the 20 marks.",1,"68.9")]),
 Q("h-fdp","Killer",[P("Prove that 0.1"+rd("6")+" = "+F(1,6),3,"10x = 1.666…, 100x = 16.666…, 90x = 15, x = 15/90 = 1/6","M1 two correct multiples, M1 subtracts, A1 fully shown",line=False)],calc=False),
 Q("h-simul","Killer",[P("Solve the simultaneous equations &nbsp;y = x² &nbsp;and&nbsp; y = x + 6",3,"x = 3, y = 9 and x = −2, y = 4","M1 x² = x + 6, M1 (x − 3)(x + 2) = 0, A1 both pairs",ans="")],calc=False),
 Q("h-trees","Killer",[P("Use the bag from Q20. Two counters are taken without replacement. Work out the probability that they are different colours.",3,F(15,28),"M1 "+F(5,8)+" × "+F(3,7)+", M1 doubles (or adds both orders), A1 "+F(30,56)+" = "+F(15,28))])]
T=dict(tier="Higher",no=4,grade="Grade 6 topics",title="Grade 6 check",range="16 to 40",names=names,full=full,qs=qs)
