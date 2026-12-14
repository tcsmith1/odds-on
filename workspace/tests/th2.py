import math
from fractions import Fraction as Fr
from testgen import P, Q
import sk as _sk
from draw import side
from fh import frac, Fr as FD
from geo import tri, sketch
from diag import venn
from draw import row, capt
from sympy import symbols, solve, expand, simplify
x,n=symbols('x n'); F=lambda a,b:frac(Fr(a,b)); ok=lambda a,b:abs(a-b)<1e-9
names={"area":("9","Area"),"indices":("10","Indices"),"fractions":("11","Fractions"),"h-ratioshare":("12","Sharing in a ratio"),"h-graphs":("13","Graph shapes"),
       "h-bounds":("14","Bounds"),"h-venn":("15","Venn diagrams"),"h-inequalities":("17","Inequalities"),"h-pythag":("18","Pythagoras")}
full={"area":"Area & perimeter","indices":"Laws of indices","fractions":"Fraction arithmetic","h-ratioshare":"Sharing in a ratio","h-graphs":"Recognising graph shapes",
      "h-bounds":"Bounds & error intervals","h-venn":"Venn diagrams & set notation","h-inequalities":"Linear inequalities","h-pythag":"Pythagoras' theorem"}
sk=lambda f,l:capt(sketch(f,W=70,H=58,label="Sketch "+l),l)
SK=row(sk(lambda v:v*v-2,"A"),sk(lambda v:-v,"B"),sk(lambda v:(1/v if abs(v)>0.08 else None),"C"),sk(lambda v:v**3/3,"D"),gap=8)
V=venn("","7","5","9","4","A","B")
TR=tri([(0,0),(12,0),(12,5)],sides={0:"12 cm",1:"5 cm",2:"x"},right=1,W=180,H=100,label="Right-angled triangle")
assert 0.5*(6+10)*5==40 and 2*36/9==8 and 3.5*10000==35000 and (4.4/0.4)*(6.4/0.4)==176 and -(-176//10)==18
assert Fr(2,3)+Fr(1,5)==Fr(13,15) and Fr(9,4)*Fr(4,3)==3 and Fr(21)/(Fr(3,5)-Fr(1,4))==60
assert 72/8*5==45 and 72/8*3==27 and 24/4*10==60 and 3+3*Fr(5,2)==Fr(21,2)
assert solve(x**2-6*x+5)==[1,5] and (lambda v:v*v-6*v+5)(3)==-4
assert ok(12.5*5.5,68.75) and round(99.5/12.35,3)==8.057
assert 7+5==12 and Fr(5,25)==Fr(1,5) and 25-14==11 and solve(32+25-x+10-60)==[7]
assert solve(4*x-3-17)==[5] and [i for i in range(-10,10) if -5<2*i+1<=9]==[-2,-1,0,1,2,3,4] and solve(x+1-(3*x-15))==[8] and [i for i in range(-5,10) if 3*i>7 and i+4<=9]==[3,4,5]
assert math.hypot(5,12)==13 and math.sqrt(17**2-8**2)==15 and 7**2+24**2==25**2 and math.hypot(6,8)==10 and round(math.hypot(8,5),1)==9.4
qs=[
 Q("area","Good",[P(side("A trapezium has parallel sides of 6 cm and 10 cm. Its height is 5 cm. Work out its area.",_sk.trap("6 cm","10 cm","5 cm"),w=150),2,"40 cm²","M1 ½ × (6 + 10) × 5",unit="cm²")]),
 Q("indices","Good",[P("Simplify y⁵ × y³",1,"y⁸"),P("Simplify m¹² ÷ m⁴",1,"m⁸")],calc=False),
 Q("fractions","Good",[P("Work out "+F(2,3)+" + "+F(1,5),2,F(13,15),"M1 common denominator 15")],calc=False),
 Q("h-ratioshare","Good",[P("Share £72 in the ratio 5 : 3",2,"£45 and £27","M1 72 ÷ 8 = 9",ans="£ ______ and £")]),
 Q("h-graphs","Good",[P("Which sketch could show y = x² − 2?<br>"+SK,1,"A"),P("Which sketch could show y = "+FD("1","x")+"?",1,"C")]),
 Q("h-bounds","Good",[P("x = 7.3, correct to 1 decimal place. Write down the error interval for x.",2,"7.25 ≤ x &lt; 7.35","B1 each end with correct signs",ans="")]),
 Q("h-venn","Good",[P("Use the Venn diagram. Write down n(A).<br>"+V,1,"12"),P("Write down n((A ∪ B)′).",1,"4")]),
 Q("h-inequalities","Good",[P("Solve 4x − 3 &lt; 17",2,"x &lt; 5","M1 4x &lt; 20")],calc=False),
 Q("h-pythag","Good",[P("Work out the length x.<br>"+TR,2,"13 cm","M1 12² + 5² = 169",ans="x =",unit="cm")]),
 Q("area","Great",[P(side("A triangle has an area of 36 cm² and a base of 9 cm. Work out its height.",_sk.tri_bh("9 cm","h"),w=150),2,"8 cm","M1 ½ × 9 × h = 36",unit="cm"),P("Convert 3.5 m² into cm².",1,"35 000",unit="cm²")]),
 Q("indices","Great",[P("Simplify (3x²y)³",2,"27x⁶y³","B1 for 27, B1 for x⁶y³"),P("Simplify 12a⁵b² ÷ 4a²b",1,"3a³b")],calc=False),
 Q("fractions","Great",[P("Work out 2"+F(1,4)+" × 1"+F(1,3),3,"3","M1 9/4 and 4/3, M1 36/12, A1 3")],calc=False),
 Q("h-ratioshare","Great",[P("a : b = 3 : 7. b is 24 more than a. Work out a + b.",3,"60","M1 4 parts = 24, M1 1 part = 6, A1 60")]),
 Q("h-graphs","Great",[P("For the graph of y = x² − 6x + 5, write down the coordinates where it crosses the y-axis.",1,"(0, 5)",ans="(",unit=")"),P("Work out the roots of x² − 6x + 5 = 0",2,"x = 1 and x = 5","M1 (x − 1)(x − 5)")],calc=False),
 Q("h-bounds","Great",[P("A rectangle is 12 cm long and 5 cm wide, each correct to the nearest cm. Work out the upper bound of its area.",3,"68.75 cm²","B1 12.5 or 5.5 seen, M1 12.5 × 5.5, A1",unit="cm²")]),
 Q("h-venn","Great",[P("Use the Venn diagram in Q7. A member of ξ is chosen at random. Work out P(A ∩ B).",1,F(5,25)+" = "+F(1,5)),P("Work out P(B′).",1,F(11,25)),P("A member of B is chosen at random. Work out the probability that it is also in A.",1,F(5,14))]),
 Q("h-inequalities","Great",[P("Solve −5 &lt; 2x + 1 ≤ 9, then list the integers that satisfy it.",3,"−3 &lt; x ≤ 4: −2, −1, 0, 1, 2, 3, 4","M1 −6 &lt; 2x ≤ 8, A1 −3 &lt; x ≤ 4, B1 integers (ft)",ans="")],calc=False),
 Q("h-pythag","Great",[P(side("A right-angled triangle has a hypotenuse of 17 cm and another side of 8 cm. Work out the third side.",_sk.right_tri("17 cm","8 cm","x"),w=185),2,"15 cm","M1 17² − 8²",unit="cm"),P("Is a triangle with sides 7 cm, 24 cm and 25 cm right-angled? Show how you decide.",1,"Yes: 7² + 24² = 625 = 25²",ans="")]),
 Q("area","Killer",[P("A floor is 6.4 m by 4.4 m. It is covered with square tiles of side 40 cm. Tiles are sold in boxes of 10. How many boxes are needed?",4,"18 boxes","M1 6.4 ÷ 0.4 = 16, M1 4.4 ÷ 0.4 = 11, A1 176 tiles, A1 18 boxes",unit="boxes")]),
 Q("indices","Killer",[P("2ˣ × 2³ = 2¹⁰. Work out x.",1,"7",ans="x ="),P("Write 8⁴ as a power of 2.",1,"2¹²"),P("Solve 4ˣ = 2¹⁰",2,"x = 5","M1 4ˣ = 2²ˣ",ans="x =")],calc=False),
 Q("fractions","Killer",[P("A tank is "+F(3,5)+" full of water. After 21 litres are used, it is "+F(1,4)+" full. How many litres does the tank hold when full?",4,"60 litres","M1 "+F(3,5)+" − "+F(1,4)+", A1 "+F(7,20)+", M1 21 ÷ "+F(7,20)+", A1 60",unit="litres")],calc=False),
 Q("h-ratioshare","Killer",[P("Green paint is made by mixing yellow and blue paint in the ratio 2 : 5. Ali has 3 litres of yellow and 8 litres of blue. What is the greatest amount of green paint he can make?",4,"10.5 litres","M1 tests yellow: 3 litres needs 7.5 litres blue, M1 7.5 ≤ 8 so yellow runs out first, M1 3 + 7.5, A1 10.5",unit="litres")]),
 Q("h-graphs","Killer",[P("Use the symmetry of the graph of y = x² − 6x + 5 to find the coordinates of its turning point.",3,"(3, −4)","M1 x = (1 + 5) ÷ 2 = 3, M1 substitute, A1",ans="(",unit=")")],calc=False),
 Q("h-bounds","Killer",[P("A runner covers 100 m, correct to the nearest metre, in 12.3 seconds, correct to 1 decimal place. Work out the lower bound of her speed. Give your answer to 3 significant figures.",4,"8.06 m/s","B1 99.5, B1 12.35, M1 99.5 ÷ 12.35, A1 8.06",unit="m/s")]),
 Q("h-venn","Killer",[P("60 students: 32 study French, 25 study Spanish and 10 study neither. A student who studies French is chosen at random. Work out the probability that they also study Spanish.",4,F(7,32),"M1 32 + 25 − x + 10 = 60, A1 x = 7, M1 x ÷ 32, A1")]),
 Q("h-inequalities","Killer",[P("Solve "+FD("x + 1","3")+" &gt; x − 5",2,"x &lt; 8","M1 x + 1 &gt; 3x − 15"),P("n is an integer. 3n &gt; 7 and n + 4 ≤ 9. List the possible values of n.",2,"3, 4, 5","M1 n &gt; 2.33… and n ≤ 5")],calc=False),
 Q("h-pythag","Killer",[P("Work out the distance between the points (1, 2) and (7, 10).",2,"10","M1 6² + 8²"),P(side("A rectangle is 8 cm by 5 cm. Work out the length of its diagonal to 1 decimal place.",_sk.rect("8 cm","5 cm",diag=True),w=170),2,"9.4 cm","M1 √(8² + 5²)",unit="cm")])]
T=dict(tier="Higher",no=2,grade="Grade 5 topics",title="Grade 5 check: test 2",range="9 to 18",names=names,full=full,qs=qs)
