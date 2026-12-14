import math
from fractions import Fraction as Fr
from testgen import P, Q
import sk as _sk
from draw import side
from fh import frac
from geo import tri, numline
from diag import venn
from n_ft import ftree
from sympy import symbols, solve
x=symbols('x'); F=lambda a,b:frac(Fr(a,b)); ok=lambda a,b:abs(a-b)<1e-9
names={"f-lines":("33","Straight lines"),"f-speed":("37","Speed, density"),"f-shapes":("40","2D shapes"),"f-relfreq":("41","Relative frequency"),"f-volume":("42","Volume"),
       "f-stdform":("43","Standard form"),"f-rearr":("44","Rearranging"),"f-venn":("45","Venn diagrams"),"f-freqtree":("46","Frequency trees"),"f-trig":("47","Trigonometry"),
       "f-functions":("48","Function machines"),"f-ineq":("49","Inequalities")}
full={"f-lines":"Straight-line graphs","f-speed":"Speed, density & pressure","f-shapes":"2D shapes, circles & symmetry","f-relfreq":"Relative frequency","f-volume":"Volume","f-stdform":"Standard form",
      "f-rearr":"Rearranging formulae","f-venn":"Venn diagrams","f-freqtree":"Frequency trees","f-trig":"Trigonometry: SOH CAH TOA","f-functions":"Function machines","f-ineq":"Inequalities"}
V=venn("ξ = 20 students","8","3","5","4","Art","Music")
FT=ftree((100,60,40,45,15,30,10),("adults","children",("tea","no tea"),("juice","no juice")),{0,1,3})
T1=tri([(0,0),(1,0),(1,math.tan(math.radians(35)))],sides={1:"x",2:"12 cm"},angles={0:"35°"},right=1,W=190,H=120,label="Right-angled triangle")
T2=tri([(0,0),(8,0),(8,5)],sides={0:"8 cm",1:"5 cm"},angles={0:"θ"},right=1,W=190,H=120,label="Right-angled triangle")
NL=numline(-2,6,marks=[(2,False)],ray=(2,1),W=220,H=48)
bx=lambda o:'<span style="display: inline-block; border: 1.5px solid #16181D; border-radius: 3px; padding: 0 6px; margin: 0 2px">'+o+'</span>'
M=lambda a,ops,b:f'{a} → '+' → '.join(bx(o) for o in ops)+f' → {b}'
assert (9-3)/(4-1)==2 and -2*6+5==-7 and 150/3==50 and 240/30==8 and 6/(40/60)==9 and 600/0.25==2400
assert 18/50==0.36 and ok(0.3*30,9) and 600/6==100 and 5*4*3==60 and round(64**(1/3))==4 and round(math.pi*9*10,1)==282.7 and int(math.pi*90/50)==5
assert 4.5e4==45000 and 3e-2==0.03 and 2e3*4e5==8e8 and sorted([3.2e4,4.1e3,2.9e4,0.5e5])==[4.1e3,2.9e4,3.2e4,0.5e5]
assert 8+3==11 and 20-16==4 and Fr(3,20)==Fr(3,20) and Fr(12,20)==Fr(3,5)
A={1,2,3,4,6,12}; B={1,3,5,7,9,11}; assert sorted(A&B)==[1,3] and len(A|B)==10 and Fr(12-len(A),12)==Fr(1,2)
assert 100-60==40 and 60-45==15 and 40*3//4==30 and Fr(45,100)==Fr(9,20) and Fr(30,75)==Fr(2,5) and Fr(10,40)==Fr(1,4)
assert round(12*math.sin(math.radians(35)),1)==6.9 and round(math.degrees(math.atan(5/8)),1)==32.0
assert 6*3-4==14 and (17-5)/2==6 and solve(5*x-2-x)==[Fr(1,2)]
assert [i for i in range(-5,10) if -2<i<=3]==[-1,0,1,2,3] and solve(3*x+4-19)==[5] and solve(5*x-2-(2*x+13))==[5]
qs=[
 Q("f-lines","Good",[P("Write down the gradient and the y-intercept of the line y = 3x − 2",2,"Gradient 3, y-intercept −2 (0, −2)","B1 each",ans="Gradient ______ y-intercept")]),
 Q("f-speed","Good",[P("A car travels 150 miles in 3 hours. Work out its average speed.",2,"50 mph","M1 150 ÷ 3",unit="mph")]),
 Q("f-shapes","Good",[P("How many lines of symmetry does a regular hexagon have?",1,"6"),P("Name a quadrilateral that has exactly one pair of parallel sides.",1,"Trapezium")],calc=False),
 Q("f-relfreq","Good",[P("A spinner is spun 50 times. It lands on red 18 times. Work out the relative frequency of red.",2,"0.36 ("+F(18,50)+")","M1 18 ÷ 50")]),
 Q("f-volume","Good",[P(side("Work out the volume of a cuboid 5 cm long, 4 cm wide and 3 cm high.",_sk.cuboid("5 cm","4 cm","3 cm"),w=200),2,"60 cm³","M1 5 × 4 × 3",unit="cm³")]),
 Q("f-stdform","Good",[P("Write 45 000 in standard form.",1,"4.5 × 10⁴"),P("Write 3 × 10⁻² as an ordinary number.",1,"0.03")],calc=False),
 Q("f-rearr","Good",[P("Make x the subject of y = x + 7",1,"x = y − 7",ans="x ="),P("Make x the subject of y = 4x",1,"x = y ÷ 4",ans="x =")],calc=False),
 Q("f-venn","Good",[P("The Venn diagram shows which of 20 students study art and music. How many study art?<br>"+V,1,"11"),P("How many study neither subject?",1,"4")]),
 Q("f-freqtree","Good",[P("The frequency tree shows 100 people. How many children are there?<br>"+FT,1,"40"),P("How many adults do not like tea?",1,"15")]),
 Q("f-trig","Good",[P("Write down the value of sin 30° (no calculator).",1,"0.5 ("+F(1,2)+")"),P("In a right-angled triangle, what is the name of the longest side?",1,"The hypotenuse")]),
 Q("f-functions","Good",[P("Work out the output: &nbsp;"+M("6",["× 3","− 4"],"?"),1,"14"),P("Work out the input: &nbsp;"+M("?",["× 2","+ 5"],"17"),1,"6")],calc=False),
 Q("f-ineq","Good",[P("Write down the inequality shown.<br>"+NL,1,"x &gt; 2"),P("List the integers that satisfy −2 &lt; x ≤ 3",1,"−1, 0, 1, 2, 3")],calc=False),
 Q("f-lines","Great",[P("Work out the gradient of the line through (1, 3) and (4, 9).",2,"2","M1 6 ÷ 3")]),
 Q("f-speed","Great",[P("A block has a mass of 240 g and a volume of 30 cm³. Work out its density.",2,"8 g/cm³","M1 240 ÷ 30",unit="g/cm³")]),
 Q("f-shapes","Great",[P("A circle has a radius of 7 cm. Write down its diameter.",1,"14 cm",unit="cm"),P("What is the order of rotational symmetry of a rectangle?",1,"2")],calc=False),
 Q("f-relfreq","Great",[P("The probability that it rains on any day in April is 0.3. April has 30 days. How many days would you expect it to rain?",2,"9","M1 0.3 × 30",unit="days")]),
 Q("f-volume","Great",[P("A cube has a volume of 64 cm³. How long is each edge?",2,"4 cm","M1 ∛64 or 4 × 4 × 4 = 64",unit="cm")]),
 Q("f-stdform","Great",[P("Work out (2 × 10³) × (4 × 10⁵). Give your answer in standard form.",2,"8 × 10⁸","M1 2 × 4 and 10³⁺⁵")],calc=False),
 Q("f-rearr","Great",[P("Make x the subject of y = 3x − 5",2,"x = (y + 5) ÷ 3","M1 y + 5 = 3x",ans="x =")],calc=False),
 Q("f-venn","Great",[P("Use the Venn diagram in Q8. A student is chosen at random. Work out P(studies art and music).",1,F(3,20)),P("Work out P(does not study music).",1,F(12,20)+" = "+F(3,5))]),
 Q("f-freqtree","Great",[P("Use the frequency tree in Q9. "+F(3,4)+" of the children like juice. How many children like juice?",1,"30"),P("A person is chosen at random. Work out P(adult who likes tea).",1,F(45,100)+" = "+F(9,20))]),
 Q("f-trig","Great",[P("Work out x. Give your answer to 1 decimal place.<br>"+T1,2,"6.9 cm","M1 12 × sin 35°",ans="x =",unit="cm")]),
 Q("f-functions","Great",[P("Write down the output in terms of n: &nbsp;"+M("n",["+ 3","× 4"],"?"),2,"4(n + 3) = 4n + 12","B1 for n + 3 seen, B1 4n + 12 oe")],calc=False),
 Q("f-ineq","Great",[P("Solve 3x + 4 &gt; 19",2,"x &gt; 5","M1 3x &gt; 15")],calc=False),
 Q("f-lines","Killer",[P("A straight line passes through (0, 5) and (2, 1). Find its equation.",2,"y = −2x + 5","M1 gradient −4 ÷ 2 = −2",ans="y ="),P("Does the point (6, −7) lie on the line? Show how you decide.",1,"Yes: −2 × 6 + 5 = −7",ans="")]),
 Q("f-speed","Killer",[P("Jo runs 6 km in 40 minutes. Work out her average speed in km/h.",2,"9 km/h","M1 40 minutes = ⅔ hour, or 6 km in 40 min = 1.5 km per 10 min",unit="km/h"),P("A force of 600 N acts on an area of 0.25 m². Work out the pressure.",1,"2400 N/m²",unit="N/m²")]),
 Q("f-shapes","Killer",[P("Write down two facts about the diagonals of a kite.",2,"They cross at right angles; one diagonal bisects the other (and a line of symmetry)","B1 each",ans="")],calc=False),
 Q("f-relfreq","Killer",[P("A dice is rolled 600 times. It lands on six 150 times. Is the dice fair? Explain your answer.",2,"Probably not fair: you would expect about 100 sixes, and 150 is a lot more","M1 600 ÷ 6 = 100, A1 conclusion with reason",ans="")]),
 Q("f-volume","Killer",[P(side("A cylinder has a radius of 3 cm and a height of 10 cm. Work out its volume to 1 decimal place.",_sk.cylinder("3 cm","10 cm"),w=150),2,"282.7 cm³","M1 π × 3² × 10",unit="cm³"),P("How many 50 cm³ cups can be completely filled from the full cylinder?",1,"5","ft their (a)")]),
 Q("f-stdform","Killer",[P("Write these in order, smallest first: &nbsp;3.2 × 10⁴ &nbsp; 4.1 × 10³ &nbsp; 2.9 × 10⁴ &nbsp; 0.5 × 10⁵",2,"4.1 × 10³, 2.9 × 10⁴, 3.2 × 10⁴, 0.5 × 10⁵","M1 converts to ordinary numbers or the same power",ans=""),P("0.5 × 10⁵ is not in standard form. Write it in standard form.",1,"5 × 10⁴")],calc=False),
 Q("f-rearr","Killer",[P("Make u the subject of v = u + at",2,"u = v − at","M1 subtract at from both sides",ans="u =")],calc=False),
 Q("f-venn","Killer",[P("ξ = {1, 2, 3, …, 12}. A = factors of 12. B = odd numbers. List the numbers in A ∩ B.",1,"1, 3"),P("How many numbers are in A ∪ B?",1,"10"),P("A number is chosen at random from ξ. Work out P(A′).",1,F(6,12)+" = "+F(1,2))],calc=False),
 Q("f-freqtree","Killer",[P("Use the frequency tree in Q9. What fraction of the people who like tea or juice are children?",2,F(30,75)+" = "+F(2,5),"M1 45 + 30 = 75"),P("A child is chosen at random. Work out P(does not like juice).",1,F(10,40)+" = "+F(1,4))]),
 Q("f-trig","Killer",[P("Work out the angle θ. Give your answer to 1 decimal place.<br>"+T2,3,"32.0°","M1 tan θ = 5 ÷ 8, M1 tan⁻¹(0.625), A1",ans="θ =",unit="°")]),
 Q("f-functions","Killer",[P("A function machine multiplies by 5 then subtracts 2. Which input gives an output equal to the input?",2,"0.5","M1 5x − 2 = x")],calc=False),
 Q("f-ineq","Killer",[P("Solve 5x − 2 ≤ 2x + 13",2,"x ≤ 5","M1 3x ≤ 15"),P("Write down the largest integer that satisfies the inequality.",1,"5")],calc=False)]
T=dict(tier="Foundation",no=5,grade="Grade 5 topics",title="Grade 5 check",range="33 to 49",names=names,full=full,qs=qs)
