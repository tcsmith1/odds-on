from fractions import Fraction as Fr
from testgen import P, Q
import sk as _sk
from draw import side
from fh import frac, shp, tbl, plane, Fr as FD
from sympy import symbols, solve, factorint
x=symbols('x'); F=lambda n,d:frac(Fr(n,d))
names={"f-rounding":("20","Rounding"),"f-proportion":("21","Proportion"),"f-averages":("22","Averages"),"f-ratioshare":("23","Sharing in a ratio"),"f-factors":("24","Factors & primes"),
       "f-fracsimp":("25","Simplifying fractions"),"f-perim":("26","Perimeter"),"f-coords":("27","Coordinates"),"f-pctchange":("28","% change")}
full={"f-rounding":"Rounding, estimating & error intervals","f-proportion":"Proportion, recipes & exchange rates","f-averages":"Averages & range","f-ratioshare":"Sharing in a ratio","f-factors":"Factors, multiples & primes",
      "f-fracsimp":"Equivalent & simplifying fractions","f-perim":"Perimeter","f-coords":"Coordinates & midpoints","f-pctchange":"Percentage change"}
L=shp([(0,0),(12,0),(12,4),(7,4),(7,9),(0,9)],["12 m","4 m",None,None,"7 m","9 m"],W=230,H=160,label="L-shaped garden")
G=plane(-4,4,-3,4,u=17,pts=[(3,2,"A"),(-2,-1,"B")],label="Grid with points A and B",fs=9)
gt=tbl(["Goals","0","1","2","3"],[["Frequency","4","6","7","3"]],fs=12)
assert round(3.476,1)==3.5 and round(2849,-2)==2800 and 40*10/0.5==800 and round(6849503,-4)==6850000
assert round(3.5/5*8,2)==5.6 and 300/4*10==750 and 2/4*10==5 and round(69/1.15,6)==60 and 62-60==2
assert 9-2==7 and sorted([12,5,8,15,10])[2]==10 and sum([12,5,8,15,10])/5==10 and 40-32==8 and (0*4+1*6+2*7+3*3)/20==1.45
assert 40/8*3==15 and 36/4*5==45 and 36+45==81 and 36/3*3==36
assert factorint(60)=={2:2,3:1,5:1} and 60==60 and 72==72
assert Fr(12,18)==Fr(2,3) and Fr(3,5)==Fr(12,20) and sorted([Fr(3,4),Fr(5,6),Fr(7,12),Fr(2,3)])==[Fr(7,12),Fr(2,3),Fr(3,4),Fr(5,6)] and Fr(6,15)==Fr(2,5)
assert 2*(7+4)==22 and 9*9==81 and 42/6==7 and 12+4+5+5+7+9==42 and 42*8.5==357
assert ((2+8)/2,(5-1)/2)==(5,2) and (2*1+3,2*2-4)==(5,0)
ok=lambda a,b:abs(a-b)<1e-9
assert ok(80*1.1,88) and ok(200*0.75,150) and ok(450*0.85,382.5) and ok(300*0.04*3,36) and ok(15000*0.8**2,9600) and ok(96/1.2,80)
qs=[
 Q("f-rounding","Good",[P("Round 3.476 to 1 decimal place.",1,"3.5"),P("Round 2849 to the nearest hundred.",1,"2800")],calc=False),
 Q("f-proportion","Good",[P("5 pens cost £3.50. Work out the cost of 8 pens.",2,"£5.60","M1 3.50 ÷ 5 = 0.70",ans="£")]),
 Q("f-averages","Good",[P("Here are six numbers: &nbsp;4, 7, 2, 7, 9, 3. Write down the mode and work out the range.",2,"Mode 7, range 7","B1 each",ans="Mode ______ Range")]),
 Q("f-ratioshare","Good",[P("Share £40 in the ratio 3 : 5",2,"£15 and £25","M1 40 ÷ 8 = 5",ans="£ ______ and £")]),
 Q("f-factors","Good",[P("Write down all the factors of 18.",1,"1, 2, 3, 6, 9, 18"),P("Which of these numbers is prime? &nbsp;21 &nbsp; 23 &nbsp; 27",1,"23")],calc=False),
 Q("f-fracsimp","Good",[P("Write "+FD("12","18")+" in its simplest form.",1,F(2,3)),P("Fill in the missing number: &nbsp;"+F(3,5)+" = <span style='display: inline-block; border: 1px solid #16181D; width: 28px; height: 18px; vertical-align: middle'></span> ÷ 20",1,"12",line=False)],calc=False),
 Q("f-perim","Good",[P(side("Work out the perimeter of a rectangle 7 cm long and 4 cm wide.",_sk.rect("7 cm","4 cm"),w=170),1,"22 cm",unit="cm"),P(side("An equilateral triangle has sides of 9 cm. Work out its perimeter.",_sk.equi("9 cm"),w=155),1,"27 cm",unit="cm")]),
 Q("f-coords","Good",[P("Write down the coordinates of point A.<br>"+G,1,"(3, 2)",ans="A = (",unit=")"),P("Write down the coordinates of point B.",1,"(−2, −1)",ans="B = (",unit=")")]),
 Q("f-pctchange","Good",[P("Increase £80 by 10%",1,"£88",ans="£"),P("Decrease 200 by 25%",1,"150")],calc=False),
 Q("f-rounding","Great",[P("Round 0.04637 to 2 significant figures.",1,"0.046"),P("Estimate the value of &nbsp;41 × 9.8 ÷ 0.49 &nbsp;by rounding each number to 1 significant figure.",2,"800","M1 40 × 10 ÷ 0.5")],calc=False),
 Q("f-proportion","Great",[P("A recipe for 4 people uses 300 g of flour and 2 eggs. How much flour is needed for 10 people?",2,"750 g","M1 300 ÷ 4 = 75 or 300 × 2.5",unit="g"),P("How many eggs are needed for 10 people?",1,"5")]),
 Q("f-averages","Great",[P("Here are five numbers: &nbsp;12, 5, 8, 15, 10. Work out the median.",1,"10"),P("Work out the mean.",2,"10","M1 50 ÷ 5")]),
 Q("f-ratioshare","Great",[P("The ratio of boys to girls in a club is 4 : 5. There are 36 boys. How many girls are there?",2,"45","M1 36 ÷ 4 = 9"),P("How many people are in the club altogether?",1,"81","ft 36 + their (a)")]),
 Q("f-factors","Great",[P("Write 60 as a product of its prime factors.",2,"2 × 2 × 3 × 5 (2² × 3 × 5)","M1 a correct factor tree or repeated division"),P("Work out the highest common factor (HCF) of 12 and 18.",1,"6")],calc=False),
 Q("f-fracsimp","Great",[P("Write 2"+F(3,4)+" as an improper fraction.",1,F(11,4)),P("Which is bigger, "+F(5,8)+" or "+F(2,3)+"? Show how you decide.",2,F(2,3)+" (16/24 against 15/24)","M1 common denominator (or decimals 0.625 and 0.667)",ans="Bigger:")],calc=False),
 Q("f-perim","Great",[P(side("A square has a perimeter of 36 cm. Work out its area.",_sk.square("Perimeter = 36 cm"),w=140),2,"81 cm²","M1 side 36 ÷ 4 = 9",unit="cm²"),P(side("A regular hexagon has a perimeter of 42 cm. How long is each side?",_sk.hexa("Perimeter = 42 cm"),w=140),1,"7 cm",unit="cm")]),
 Q("f-coords","Great",[P("Work out the midpoint of (2, 5) and (8, −1).",2,"(5, 2)","B1 each coordinate",ans="(",unit=")"),P("A(1, 1), B(5, 1) and C(5, 4) are three corners of the rectangle ABCD. Write down the coordinates of D.",1,"(1, 4)",ans="D = (",unit=")")]),
 Q("f-pctchange","Great",[P("A TV costs £450. In a sale, the price is reduced by 15%. Work out the sale price.",2,"£382.50","M1 450 × 0.85 or 450 − 67.50",ans="£"),P("£300 is invested at 4% simple interest per year. How much interest is earned in 3 years?",1,"£36",ans="£")]),
 Q("f-rounding","Killer",[P("The length of a pencil is 6.4 cm, correct to 1 decimal place. Write down the error interval for the length, l.",2,"6.35 ≤ l &lt; 6.45","B1 each end, with correct signs",ans=""),P("A number, n, is truncated to 1 decimal place. The result is 2.7. Write down the error interval for n.",1,"2.7 ≤ n &lt; 2.8",ans=""),P("Round 6 849 503 to 3 significant figures.",1,"6 850 000")],calc=False),
 Q("f-proportion","Killer",[P("£1 = €1.15. A bag costs €69 in Paris and £62 in London. Where is the bag cheaper, and by how much in pounds?",4,"Paris, by £2","M1 69 ÷ 1.15, A1 £60, M1 compares with £62, A1 Paris by £2 (or 62 × 1.15 = €71.30, cheaper by €2.30 = £2)",ans="Cheaper in ______ by £")]),
 Q("f-averages","Killer",[P("The mean of five numbers is 8. Four of the numbers are 6, 9, 7 and 10. Work out the fifth number.",2,"8","M1 5 × 8 = 40"),P("The table shows the goals a team scored in 20 matches. Work out the mean number of goals per match.<br>"+gt,2,"1.45","M1 0 + 6 + 14 + 9 = 29, then ÷ 20")]),
 Q("f-ratioshare","Killer",[P("Amy, Ben and Cal share some money in the ratio 2 : 3 : 5. Cal gets £36 more than Amy. How much does Ben get?",3,"£36","M1 5 − 2 = 3 parts = £36, M1 1 part = £12, A1 £36",ans="£")]),
 Q("f-factors","Killer",[P("One bus leaves every 12 minutes. Another bus leaves every 20 minutes. Both buses leave at 9 am. When will they next leave together?",3,"10 am","M1 lists multiples of 12 and 20, M1 LCM = 60, A1 10 am"),P("Work out the lowest common multiple (LCM) of 24 and 36.",1,"72")],calc=False),
 Q("f-fracsimp","Killer",[P("Write these fractions in order, smallest first: &nbsp;"+F(3,4)+" &nbsp; "+F(5,6)+" &nbsp; "+F(7,12)+" &nbsp; "+F(2,3),2,F(7,12)+", "+F(2,3)+", "+F(3,4)+", "+F(5,6),"M1 converts to twelfths (9, 10, 7, 8)",ans=""),P("Kai says "+FD("6","15")+" is in its simplest form. Is he right? Explain your answer.",2,"No: 6 and 15 have a common factor of 3, so it simplifies to "+F(2,5),"B1 No with reason, B1 "+F(2,5),ans="")],calc=False),
 Q("f-perim","Killer",[P("The diagram shows an L-shaped garden. Two lengths are missing. Work out the perimeter of the garden.<br>"+L,2,"42 m","M1 finds the missing lengths (5 m and 5 m)",unit="m"),P("Fencing costs £8.50 per metre. Work out the cost of fencing all the way round the garden.",2,"£357","M1 their perimeter × 8.50",ans="£")]),
 Q("f-coords","Killer",[P("M is the midpoint of PQ. P is (−3, 4) and M is (1, 2). Work out the coordinates of Q.",2,"(5, 0)","B1 each coordinate",ans="Q = (",unit=")"),P("(2, 3), (6, 3) and (6, 7) are three corners of a square. Write down the fourth corner and work out the area of the square.",2,"(2, 7); 16","B1 (2, 7), B1 16",ans="(",unit=") Area")]),
 Q("f-pctchange","Killer",[P("A car costs £15 000. It loses 20% of its value each year. Work out its value after 2 years.",2,"£9600","M1 15 000 × 0.8²",ans="£"),P("After a 20% increase, the price of a coat is £96. Work out the price before the increase.",2,"£80","M1 96 ÷ 1.2",ans="£")])]
T=dict(tier="Foundation",no=3,grade="Grade 3 topics",title="Grade 3 check: test 3",range="20 to 28",names=names,full=full,qs=qs)
