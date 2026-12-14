from fractions import Fraction as Fr
from testgen import P, Q
import sk as _sk
from draw import side
from fh import frac, shp
from sympy import symbols, solve
x=symbols('x'); F=lambda n,d:frac(Fr(n,d))
names={"f-units":("10","Metric units"),"f-pctamt":("11","% of amounts"),"f-fracamt":("12","Fractions of amounts"),"f-ratiosimp":("13","Ratios"),"f-negatives":("14","Negatives"),
       "f-place":("15","Place value"),"f-area":("17","Area"),"f-angles":("18","Angles"),"f-fdp":("19","FDP")}
full={"f-units":"Metric units","f-pctamt":"Percentages of amounts","f-fracamt":"Fractions of amounts","f-ratiosimp":"Writing & simplifying ratios","f-negatives":"Negative numbers",
      "f-place":"Place value & ordering","f-area":"Area","f-angles":"Angles","f-fdp":"Fractions, decimals & percentages"}
L=shp([(0,0),(10,0),(10,5),(6,5),(6,8),(0,8)],["10 m","5 m","4 m","3 m","6 m","8 m"],W=230,H=160,label="L-shaped floor")
assert 1500/250==6 and -(-3500//1500)==3 and 4500-3500==1000
assert 0.35*120==42 and 18/40==0.45 and 1800-720-0.15*1080==918
assert Fr(3,8)*56==21 and Fr(15,40)==Fr(3,8) and 30-12-10==8 and Fr(8,30)==Fr(4,15)
assert -4+9==5 and -3-5==-8 and 15-7+3==11 and 5-7==-2 and 5-6*3==-13 and (-24)//(-3)*(-2)==-16
assert sorted([0.35,0.305,0.53,0.3])==[0.3,0.305,0.35,0.53] and round(2.3*4.7,2)==10.81 and round(230*0.47,1)==108.1 and round(1081/4.7)==230
assert 0.5*(5+9)*4==28 and 10*5+6*3==68 and 68*15==1020
assert 180-125==55 and 180-50-70==60 and solve(5*x+210-360)==[30]
assert sorted([Fr(2,5),Fr(38,100),Fr(41,100)])==[Fr(38,100),Fr(2,5),Fr(41,100)] and Fr(6,100)==Fr(3,50) and 100-37.5-40==22.5 and 200*0.225==45
qs=[
 Q("f-units","Good",[P("Convert 4 m into centimetres.",1,"400",unit="cm"),P("Convert 2500 g into kilograms.",1,"2.5",unit="kg")]),
 Q("f-pctamt","Good",[P("Work out 10% of 450",1,"45"),P("Work out 25% of 80",1,"20")],calc=False),
 Q("f-fracamt","Good",[P("Work out "+F(1,4)+" of 36",1,"9"),P("Work out "+F(2,5)+" of 30",1,"12")],calc=False),
 Q("f-ratiosimp","Good",[P("Write 12 : 18 in its simplest form.",1,"2 : 3"),P("A club has 4 boys and 7 girls. Write down the ratio of girls to boys.",1,"7 : 4")],calc=False),
 Q("f-negatives","Good",[P("The temperature is −4 °C. It rises by 9 degrees. What is the new temperature?",1,"5 °C",unit="°C"),P("Work out −3 − 5",1,"−8")],calc=False),
 Q("f-place","Good",[P("Write down the value of the 7 in 4.073",1,"7 hundredths (0.07)"),P("Work out 3.6 × 100",1,"360")],calc=False),
 Q("f-area","Good",[P(side("Work out the area of a rectangle 8 cm long and 5 cm wide.",_sk.rect("8 cm","5 cm"),w=170),1,"40 cm²",unit="cm²"),P(side("Work out the area of a triangle with base 6 cm and height 4 cm.",_sk.tri_bh("6 cm","4 cm"),w=150),1,"12 cm²",unit="cm²")]),
 Q("f-angles","Good",[P(side("Two angles on a straight line are 125° and x. Work out x.",_sk.straight("125°","x"),w=170),1,"55°",ans="x =",unit="°"),P(side("Two angles in a triangle are 50° and 70°. Work out the third angle.",_sk.triangle3("50°","70°","?","Triangle with angles 50° and 70°"),w=190),1,"60°",unit="°")],calc=False),
 Q("f-fdp","Good",[P("Write 0.7 as a percentage.",1,"70%",unit="%"),P("Write "+F(3,4)+" as a decimal.",1,"0.75")],calc=False),
 Q("f-units","Great",[P("A jug holds 1.5 litres. How many 250 ml glasses can be filled from the jug?",2,"6","M1 1.5 litres = 1500 ml"),P("Convert 3.2 km into metres.",1,"3200",unit="m")]),
 Q("f-pctamt","Great",[P("Work out 35% of 120",2,"42","M1 10% = 12 and 5% = 6, or 30% = 36"),P("Write 18 out of 40 as a percentage.",1,"45%",unit="%")],calc=False),
 Q("f-fracamt","Great",[P("Work out "+F(3,8)+" of £56",2,"£21","M1 56 ÷ 8 = 7",ans="£"),P("Write 15 as a fraction of 40. Give your answer in its simplest form.",1,F(3,8))],calc=False),
 Q("f-ratiosimp","Great",[P("Simplify 45 : 60 : 75",2,"3 : 4 : 5","M1 any correct partial simplification (e.g. 9 : 12 : 15)"),P("Write 2 m : 40 cm in its simplest form.",1,"5 : 1")],calc=False),
 Q("f-negatives","Great",[P("Work out −6 × −4",1,"24"),P("Work out 15 + (−7) − (−3)",2,"11","M1 15 − 7 + 3")],calc=False),
 Q("f-place","Great",[P("Write these numbers in order, smallest first: &nbsp;0.35 &nbsp; 0.305 &nbsp; 0.53 &nbsp; 0.3",2,"0.3, 0.305, 0.35, 0.53","B1 for 3 in the correct order"),P("Work out 47 ÷ 1000",1,"0.047")],calc=False),
 Q("f-area","Great",[P(side("A trapezium has parallel sides of 5 cm and 9 cm. Its height is 4 cm. Work out its area.",_sk.trap("5 cm","9 cm","4 cm"),w=150),2,"28 cm²","M1 ½ × (5 + 9) × 4",unit="cm²"),P(side("A square has an area of 49 cm². How long is each side?",_sk.square("Area = 49 cm²"),w=140),1,"7 cm",unit="cm")]),
 Q("f-angles","Great",[P(side("An isosceles triangle has an angle of 40° between its two equal sides. Work out the size of each of the other two angles.",_sk.isos("40°","Isosceles triangle with 40° between the equal sides"),w=170),2,"70° and 70°","M1 (180 − 40) ÷ 2",unit="°"),P("What type of angle is 135°?",1,"Obtuse")],calc=False),
 Q("f-fdp","Great",[P("Write these in order, smallest first: &nbsp;"+F(2,5)+" &nbsp; 0.38 &nbsp; 41%",2,"0.38, "+F(2,5)+", 41%","M1 converts all to the same form (0.4, 0.38, 0.41)"),P("Write 0.06 as a fraction in its simplest form.",1,F(3,50))],calc=False),
 Q("f-units","Killer",[P("Each cake needs 350 g of flour. Flour is sold in 1.5 kg bags. How many bags are needed to make 10 cakes?",3,"3 bags","M1 10 × 350 = 3500 g, M1 3500 ÷ 1500 = 2.33…, A1 3 (rounded up)",unit="bags"),P("How many grams of flour will be left over?",1,"1000 g","ft 3 × 1500 − 3500",unit="g")]),
 Q("f-pctamt","Killer",[P("Jo earns £1800 a month. She spends 40% of it on rent. She spends 15% of what is left on travel. How much does she have left after rent and travel?",4,"£918","M1 0.4 × 1800 = 720, M1 1800 − 720 = 1080, M1 0.15 × 1080 = 162, A1 £918",ans="£")]),
 Q("f-fracamt","Killer",[P("There are 30 students in a class. "+F(2,5)+" walk to school and "+F(1,3)+" come by bus. The rest come by car. How many come by car?",3,"8","M1 12 walk, M1 10 by bus, A1 8"),P("What fraction of the class come by car? Give your answer in its simplest form.",1,F(4,15),"ft their (a) ÷ 30")],calc=False),
 Q("f-ratiosimp","Killer",[P("Write 15 : 6 in the form n : 1",1,"2.5 : 1"),P("In a bag, red beads : blue beads = 2 : 3. Tom says "+F(2,3)+" of the beads are red. Explain why he is wrong and give the correct fraction.",2,"There are 5 parts, 2 of them red: "+F(2,5),"B1 explanation (5 parts in total), B1 "+F(2,5),line=True,ans="Fraction"),P("Write 1.2 kg : 300 g in its simplest form.",1,"4 : 1")],calc=False),
 Q("f-negatives","Killer",[P("At 6 am the temperature was −7 °C. By noon it was 5 °C. By how many degrees did it rise?",1,"12",unit="degrees"),P("After noon, the temperature falls by 3 degrees every hour. Work out the temperature at 6 pm.",2,"−13 °C","M1 6 × 3 = 18, A1 5 − 18 = −13",unit="°C"),P("Work out (−24) ÷ (−3) × (−2)",1,"−16")],calc=False),
 Q("f-place","Killer",[P("23 × 47 = 1081. Use this fact to write down the value of 2.3 × 4.7",1,"10.81"),P("Write down the value of 230 × 0.47",1,"108.1"),P("Write down the value of 1081 ÷ 4.7",2,"230","B1 for digits 23")],calc=False),
 Q("f-area","Killer",[P("The diagram shows an L-shaped floor. Carpet costs £15 per m². Work out the cost of carpet for the whole floor.<br>"+L,4,"£1020","M1 splits into rectangles (e.g. 10 × 5 and 6 × 3), M1 total area 68 m², M1 68 × 15, A1 £1020",ans="£")]),
 Q("f-angles","Killer",[P(side("Four angles meet at a point. They are 3x, 2x, 100° and 110°. Work out the value of x.",_sk.point4(["100°","110°","3x","2x"],[100,110,90,60]),w=165),3,"x = 30","M1 3x + 2x + 100 + 110 = 360, M1 5x = 150, A1",ans="x =")],calc=False),
 Q("f-fdp","Killer",[P("In a survey, "+F(3,8)+" of people chose tea and 0.4 chose coffee. The rest chose juice. What percentage chose juice?",3,"22.5%","M1 converts to percentages (37.5% and 40%), M1 100 − 77.5, A1",unit="%"),P("200 people took part. How many chose juice?",1,"45","ft their (a) × 200")])]
T=dict(tier="Foundation",no=2,grade="Grade 3 topics",title="Grade 3 check: test 2",range="10 to 19",names=names,full=full,qs=qs)
