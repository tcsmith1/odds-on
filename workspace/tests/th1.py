from fractions import Fraction as Fr
from testgen import P, Q
import sk as _sk
from draw import side
from diagt import parallel, isos
from fh import frac, Fr as _FD
FD=lambda a,b:"<span style=\"font-size: 1.3em\">"+_FD(a,b)+"</span>"
from sympy import symbols, expand, solve, Rational as R_
x=symbols('x')
F=lambda n,d:frac(Fr(n,d))
names={"h-relfreq":("1","Probability"),"h-ratiocombine":("2","Ratios"),"h-lines":("3","y = mx + c"),"percentages":("4","% of amounts"),"pctchange":("4","% change"),
       "h-expand":("5","Expanding"),"h-units":("6","Units"),"equations":("7","Equations"),"h-angles":("8","Angle facts")}
full={"h-relfreq":"Probability essentials","h-ratiocombine":"Combining & changing ratios","h-lines":"Straight-line graphs: y = mx + c","percentages":"Percentages of amounts","pctchange":"Expressing as a percentage & percentage change",
      "h-expand":"Expanding brackets","h-units":"Units & conversions","equations":"Solving linear equations","h-angles":"Angle facts with reasons"}
# checks
assert abs((1-0.35-0.25)-0.4)<1e-12 and 200*0.25==50
assert sum(1 for a in range(1,7) for b in range(1,7) if a+b==8)==5
xs=solve(2*x+0.3+x+0.1-1,x)[0]; assert abs(xs-0.2)<1e-12 and 40*2*0.2==16
k=symbols('k'); kk=solve((3*k+12)*10-9*5*k,k)[0]; assert kk==8 and 8*8==64
assert solve(1-(-2*4)-symbols('c'),symbols('c'))==[9] and Fr(9,2)==4.5
assert 260*35/100==91 and round(640*1.15*0.85,2)==625.6 and abs(0.45*0.3+0.55*0.4-0.355)<1e-12
assert 18/75==0.24 and 2750/12500==0.22 and abs(1.2*0.8-0.96)<1e-12
assert expand(3*(x+4)-2*(x-5))==x+22 and expand((2*x-3)*(x+5))==2*x**2+7*x-15 and expand((x+2)*(x-3)*(x+1))==x**3-7*x-6
assert 1.2*100*80==9600 and 80*50*60/1000==240 and 240/9*60==1600
assert solve(5*x-7-18)==[5] and solve(4*(2*x-3)-(3*x+13))==[5] and solve((x+3)/4-(x-1)/3-1)==[1] and solve(3*x+10+5*x-30-180)==[25]
qs=[
 Q("h-relfreq","Good",[P("A spinner can land on red, blue or green. P(red) = 0.35 and P(blue) = 0.25. Work out P(green).",1,"0.4"),
                      P("The spinner is spun 200 times. How many times would you expect it to land on blue?",1,"50")],calc=False),
 Q("h-ratiocombine","Good",[P("a : b = 2 : 3 and b : c = 3 : 5. Write a : b : c, then write a : c.",2,"2 : 3 : 5; a : c = 2 : 5","B1 for 2 : 3 : 5, B1 for 2 : 5",ans="a : c =")],calc=False),
 Q("h-lines","Good",[P("Write down the gradient and the coordinates of the y-intercept of the line y = 4x − 7",2,"Gradient 4; (0, −7)","B1 each",ans="Gradient ______ y-intercept")]),
 Q("percentages","Good",[P("Work out 35% of 260",2,"91","M1 for 10% = 26 and 5% = 13 (or 260 × 0.35)")],calc=False),
 Q("pctchange","Good",[P("Write 18 as a percentage of 75",2,"24%","M1 for 18 ÷ 75 × 100",unit="%")]),
 Q("h-expand","Good",[P("Expand and simplify 3(x + 4) − 2(x − 5)",2,"x + 22","M1 for 3x + 12 − 2x + 10 (allow one sign error)")],calc=False),
 Q("h-units","Good",[P("Convert 3.5 km into centimetres.",1,"350 000",unit="cm"),P("Convert 4500 g into kilograms.",1,"4.5",unit="kg")]),
 Q("equations","Good",[P("Solve 5x − 7 = 18",2,"x = 5","M1 for 5x = 25",ans="x =")]),
 Q("h-angles","Good",[P("AB is parallel to CD. Work out the size of angle x. Give a reason for your answer.<br>"+parallel("65°","x","ll","ur"),2,"65°; alternate angles are equal","B1 for 65, B1 for 'alternate angles' (not 'Z angles')",ans="x =",unit="°")]),
 Q("h-relfreq","Great",[P("Two fair six-sided dice are rolled and their scores are added. Work out the probability that the total is 8",2,F(5,36),"M1 for a sample space or listing 5 ways (2,6) (3,5) (4,4) (5,3) (6,2)"),
                       P("Work out the probability that the total is not 8",1,F(31,36),"ft 1 − their (a)")],calc=False),
 Q("h-ratiocombine","Great",[P("a : b = 3 : 4 and b : c = 6 : 5. Write a : b : c in its simplest form.",3,"9 : 12 : 10","M1 for making b the same (12), M1 for 9 : 12 and 12 : 10, A1",ans="a : b : c =")],calc=False),
 Q("h-lines","Great",[P("Find the equation of the straight line through (1, 5) and (3, 11).",3,"y = 3x + 2","M1 gradient = 6 ÷ 2 = 3, M1 substituting a point to find c, A1",ans="y =")]),
 Q("percentages","Great",[P("A laptop costs £640. Its price goes up by 15%. Later, the new price goes down by 15%. Work out the final price.",3,"£625.60","M1 640 × 1.15 (= 736), M1 × 0.85, A1",ans="£")]),
 Q("pctchange","Great",[P("Sam buys a car for £12 500. He sells it for £9 750. Work out his percentage loss.",3,"22%","M1 12 500 − 9750 (= 2750), M1 ÷ 12 500 × 100, A1",unit="%")]),
 Q("h-expand","Great",[P("Expand and simplify (2x − 3)(x + 5)",3,"2x² + 7x − 15","M1 for 4 terms with 3 correct, M1 all 4 correct (2x² + 10x − 3x − 15), A1")],calc=False),
 Q("h-units","Great",[P("A rectangle measures 1.2 m by 80 cm. Work out its area in cm².",2,"9600 cm²","M1 120 × 80",unit="cm²"),P("Write the area in m².",1,"0.96 m²","ft their (a) ÷ 10 000",unit="m²")]),
 Q("equations","Great",[P("Solve 4(2x − 3) = 3x + 13",3,"x = 5","M1 8x − 12, M1 5x = 25 (collecting terms), A1",ans="x =")]),
 Q("h-angles","Great",[P("AB = AC. BC is extended to D. Angle BAC = 40°. Work out angle y. Give a reason for each step.<br>"+isos(),3,"y = 110°","M1 (180 − 40) ÷ 2 = 70 (base angles of an isosceles triangle are equal), M1 180 − 70 (angles on a straight line add to 180°), A1 with both reasons",ans="y =",unit="°")]),
 Q("h-relfreq","Killer",[P("A bag has red, blue and green counters only. P(red) = 2x, P(blue) = 0.3 and P(green) = x + 0.1. There are 40 counters in the bag. How many are red?",4,"16","M1 2x + 0.3 + x + 0.1 = 1, M1 x = 0.2, M1 P(red) = 0.4, A1 16")],calc=False),
 Q("h-ratiocombine","Killer",[P("A bag has red and blue sweets in the ratio 3 : 5. Jo adds 12 red sweets. The ratio of red to blue is now 9 : 10. How many sweets were in the bag to begin with?",4,"64","M1 (3k + 12) : 5k, M1 10(3k + 12) = 45k, A1 k = 8, A1 64")],calc=False),
 Q("h-lines","Killer",[P("Line L is parallel to the line y = 5 − 2x and passes through the point (4, 1). L crosses the x-axis at P. Work out the coordinates of P.",4,"(4.5, 0)","M1 gradient −2, M1 1 = −8 + c so c = 9, M1 −2x + 9 = 0, A1 (4.5, 0)",ans="P = (",unit=")")]),
 Q("percentages","Killer",[P("In a school, 45% of the students are boys. 30% of the boys and 40% of the girls walk to school. What percentage of all the students walk to school?",4,"35.5%","M1 0.45 × 0.3 (= 0.135), M1 0.55 (girls), M1 0.55 × 0.4 (= 0.22), A1 35.5 (or use 100 students: 13.5 + 22)",unit="%")]),
 Q("pctchange","Killer",[P("A shop increases its prices by 20%. Later, it has a sale with 20% off. Ali says the prices are now back to what they were. Is he right? Work out the overall percentage change.",3,"No: a 4% decrease","M1 1.2 × 0.8, A1 0.96, A1 'No' and 4% decrease",ans="Overall change")]),
 Q("h-expand","Killer",[P("Expand (x + 2)(x − 3).",1,"x² − x − 6"),P("Hence show that (x + 2)(x − 3)(x + 1) ≡ x³ − 7x − 6",3,"x³ + x² − x² − x − 6x − 6 = x³ − 7x − 6","M1 6 terms, M1 5 correct, A1 fully shown",line=False)],calc=False),
 Q("h-units","Killer",[P(side("A tank is a cuboid 80 cm by 50 cm by 60 cm. Water flows in at 9 litres per minute. How long does it take to fill the empty tank? Give your answer in minutes and seconds. (1 litre = 1000 cm³)",_sk.cuboid("80 cm","50 cm","60 cm"),w=215),4,"26 minutes 40 seconds","M1 80 × 50 × 60 = 240 000 cm³, M1 = 240 litres, M1 240 ÷ 9 = 26.66…, A1 26 min 40 s",ans="Answer ______ minutes and",unit="seconds")]),
 Q("equations","Killer",[P("Solve &nbsp;<span style=\"font-size: 1.3em\">"+_FD("x + 3","4")+" − "+_FD("x − 1","3")+" = 1</span>",4,"x = 1","M1 multiply by 12, M1 3(x + 3) − 4(x − 1) = 12, M1 −x + 13 = 12, A1",ans="x =")],calc=False),
 Q("h-angles","Killer",[P("AB is parallel to CD. Work out the value of x. Give reasons for your working.<br>"+parallel("3x + 10","5x − 30","ll","ul",W=260,H=150,gap=3),4,"x = 25","M1 3x + 10 + 5x − 30 = 180, B1 co-interior (allied) angles add to 180°, M1 8x = 200, A1 25",ans="x =")])]
T=dict(tier="Higher",no=1,grade="Grade 5 topics",title="Grade 5 check: test 1",range="1 to 8",names=names,full=full,qs=qs)
