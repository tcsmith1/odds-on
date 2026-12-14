from fractions import Fraction as Fr
from testgen import P, Q
from fh import frac, tbl, Fr as FD
from diagt import lgraph
from sympy import symbols, solve, expand, factor
x,n=symbols('x n'); F=lambda a,b:frac(Fr(a,b)); ok=lambda a,b:abs(a-b)<1e-9
names={"f-forming":("16","Forming"),"f-indices":("29","Index laws"),"f-sequences":("30","Sequences"),"f-fracarith":("30","Fraction operations"),"f-scale":("31","Scale & maps"),
       "f-bidmas":("32","Order of operations"),"f-counting":("34","Listing outcomes"),"f-expand":("35","Expanding & factorising"),"f-algreason":("36","Show that"),"f-realgraph":("38","Real-life graphs"),"f-charts":("39","Charts & tables")}
full={"f-forming":"Forming expressions & equations","f-indices":"Index laws","f-sequences":"Sequences","f-fracarith":"Fraction operations","f-scale":"Scale drawings & maps","f-bidmas":"Order of operations",
      "f-counting":"Listing outcomes","f-expand":"Expanding & factorising","f-algreason":"Algebraic reasoning: show that","f-realgraph":"Real-life graphs","f-charts":"Charts, tables & pie charts"}
CG=lgraph([(0,0),(50,80)],(0,50,10,5),(0,80,20,10),"Miles","Kilometres",W=230,H=160,label="Conversion graph: miles to kilometres")
DT=lgraph([(0,0),(1,15),(1.5,15),(2.25,0)],(0,2.5,0.5,0.25),(0,20,5,5),"Time (hours)","Distance from home (km)",W=250,H=160,label="Distance-time graph of Kim's bike ride")
TW=tbl(["","Walk","Bus","Car","Total"],[["Year 7","12","","5","30"],["Year 8","","9","",""],["Total","25","","11","60"]],fs=11.5)
assert solve(4*n-7-29)==[9] and solve(x+x+3+2*x-47)==[11]
assert solve(5+n-11)==[6] and 2**8//2**5==8
assert [5+3*(k-1) for k in range(1,5)]==[5,8,11,14] and min(k for k in range(1,100) if 4*k-3>100)==26 and solve(3*n+2-50)==[16]
assert Fr(2,7)+Fr(3,7)==Fr(5,7) and Fr(1,2)*Fr(3,5)==Fr(3,10) and Fr(3,4)-Fr(1,6)==Fr(7,12) and Fr(2,3)/4==Fr(1,6) and Fr(5,2)*Fr(8,5)==4
assert 3*5==15 and 40/5==8 and 6*50000/100000==3 and 420/40==10.5 and 2.5*40/100==1
assert 3+4*2==11 and (3+4)*2==14 and 20-12/4+1==18 and 5+3**2*2==23 and (2+6)*(5-1)==32 and (8-2)**2/(3+1)==9 and 10-4-2==4
assert 3*5==15 and 3*3*10==90 and 3*2*10==60
assert expand(3*(2*x-1)+2*(x+5))==8*x+7 and factor(8*x**2-12*x)==4*x*(2*x-3) and expand((x+4)*(x+3))==x**2+7*x+12 and factor(x**2+5*x+6)==(x+2)*(x+3)
assert expand(3*(2*n+4))==6*n+12 and expand(n+(n+1)+(n+2))==3*n+3
assert 25*80/50==40 and 80*50/80==50 and 200*1.6==320 and 15/1==15 and 15/0.75==20
assert 8+5+3+4==20 and 8/20*360==144 and 30-12-5==13 and 25-12==13 and 11-5==6 and 13+9+6==28 and 60-30==30
qs=[
 Q("f-forming","Good",[P("Write an expression for 5 more than n.",1,"n + 5"),P("Pens cost p pence each. Write an expression for the cost of 6 pens.",1,"6p",unit="pence")],calc=False),
 Q("f-indices","Good",[P("Write 5 × 5 × 5 × 5 as a power of 5.",1,"5⁴"),P("Simplify a³ × a⁴",1,"a⁷")],calc=False),
 Q("f-sequences","Good",[P("Write down the next two terms: &nbsp;7, 11, 15, 19, …",1,"23, 27"),P("Write down the term-to-term rule for 50, 45, 40, 35, …",1,"Subtract 5")],calc=False),
 Q("f-fracarith","Good",[P("Work out "+F(2,7)+" + "+F(3,7),1,F(5,7)),P("Work out "+F(1,2)+" × "+F(3,5),1,F(3,10))],calc=False),
 Q("f-scale","Good",[P("A map uses a scale of 1 cm to 5 km. Two towns are 3 cm apart on the map. How far apart are they in real life?",1,"15 km",unit="km"),P("Two villages are 40 km apart. How far apart are they on the map?",1,"8 cm",unit="cm")]),
 Q("f-bidmas","Good",[P("Work out 3 + 4 × 2",1,"11"),P("Work out (3 + 4) × 2",1,"14")],calc=False),
 Q("f-counting","Good",[P("A coin is flipped and a spinner numbered 1, 2, 3 and 4 is spun. List all the possible outcomes.",2,"H1, H2, H3, H4, T1, T2, T3, T4","B1 at least 4 correct, B1 all 8 with no extras",ans="")]),
 Q("f-expand","Good",[P("Expand 4(x + 3)",1,"4x + 12"),P("Factorise 6x + 9",1,"3(2x + 3)")],calc=False),
 Q("f-algreason","Good",[P("Is odd × even always odd or always even?",1,"Always even"),P("Give an example to show that 'all multiples of 3 are odd' is wrong.",1,"e.g. 6 (or any even multiple of 3)")],calc=False),
 Q("f-realgraph","Good",[P("Use the conversion graph to change 25 miles into kilometres.<br>"+CG,1,"40 km",unit="km"),P("Use the graph to change 80 km into miles.",1,"50 miles",unit="miles")]),
 Q("f-charts","Good",[P("In a survey of pets: 8 people have a dog, 5 a cat, 3 a fish and 4 another pet. How many people were asked?",1,"20"),P("Which pet was most popular?",1,"Dog")]),
 Q("f-forming","Great",[P("I think of a number. I multiply it by 4, then subtract 7. The answer is 29. Form an equation and solve it to find my number.",3,"9","M1 4n − 7 = 29, M1 4n = 36, A1")],calc=False),
 Q("f-indices","Great",[P("Simplify (x³)⁴",1,"x¹²"),P("Simplify 6y⁵ ÷ 2y²",1,"3y³")],calc=False),
 Q("f-sequences","Great",[P("Find an expression for the nth term of the sequence &nbsp;5, 8, 11, 14, …",2,"3n + 2","B1 for 3n, B1 for + 2")],calc=False),
 Q("f-fracarith","Great",[P("Work out "+F(3,4)+" − "+F(1,6),2,F(7,12),"M1 common denominator 12 (9/12 − 2/12)"),P("Work out "+F(2,3)+" ÷ 4",1,F(1,6))],calc=False),
 Q("f-scale","Great",[P("A map has a scale of 1 : 50 000. A path is 6 cm long on the map. How long is the real path, in km?",2,"3 km","M1 6 × 50 000 = 300 000 cm",unit="km")]),
 Q("f-bidmas","Great",[P("Work out 20 − 12 ÷ 4 + 1",1,"18"),P("Work out 5 + 3² × 2",1,"23")],calc=False),
 Q("f-counting","Great",[P("A café has 3 starters and 5 main courses. How many different two-course meals (one starter and one main) are possible?",2,"15","M1 3 × 5 or a systematic list")]),
 Q("f-expand","Great",[P("Expand and simplify 3(2x − 1) + 2(x + 5)",2,"8x + 7","M1 6x − 3 + 2x + 10"),P("Factorise fully 8y² − 12y",1,"4y(2y − 3)")],calc=False),
 Q("f-algreason","Great",[P("Show that 3(2n + 4) is always a multiple of 6.",2,"6n + 12 = 6(n + 2)","M1 expands to 6n + 12, A1 writes as 6(n + 2) with conclusion",line=False)],calc=False),
 Q("f-realgraph","Great",[P("Use the conversion graph from Q10 to change 200 miles into kilometres.",2,"320 km","M1 uses a value from the graph and scales (e.g. 50 miles = 80 km, × 4)",unit="km")]),
 Q("f-charts","Great",[P("The pet survey in Q11 is shown in a pie chart. Work out the angle for 'dog'.",2,"144°","M1 8 ÷ 20 × 360",unit="°")]),
 Q("f-forming","Killer",[P("Ali is x years old. Ben is 3 years older than Ali. Cat is twice as old as Ali. Their ages add up to 47. Form and solve an equation to find Ali's age.",3,"11","M1 x + (x + 3) + 2x, M1 4x + 3 = 47, A1 11")],calc=False),
 Q("f-indices","Killer",[P("3⁵ × 3ⁿ = 3¹¹. Work out the value of n.",1,"6",ans="n ="),P("Work out 2⁸ ÷ 2⁵ as an ordinary number.",1,"8"),P("(a²)³ × a = aᵏ. Work out k.",1,"7",ans="k =")],calc=False),
 Q("f-sequences","Killer",[P("The nth term of a sequence is 4n − 3. Which is the first term greater than 100? Give its position and its value.",2,"26th term, 101","M1 4n − 3 &gt; 100 or n = 25.75",ans="Term ______, value"),P("Use your answer to Q14. Is 50 a term of the sequence 5, 8, 11, 14, …? Explain.",1,"Yes: 3n + 2 = 50 gives n = 16 (a whole number)",ans="")],calc=False),
 Q("f-fracarith","Killer",[P("Work out 2"+F(1,2)+" × 1"+F(3,5)+". Give your answer in its simplest form.",3,"4","M1 improper fractions 5/2 and 8/5, M1 40/10, A1 4")],calc=False),
 Q("f-scale","Killer",[P("A model car is made to a scale of 1 : 40. The real car is 4.2 m long. How long is the model, in centimetres?",2,"10.5 cm","M1 420 ÷ 40",unit="cm"),P("The model's door is 2.5 cm high. How high is the real door, in metres?",1,"1 m",unit="m")]),
 Q("f-bidmas","Killer",[P("Put brackets in to make this correct: &nbsp;2 + 6 × 5 − 1 = 32",1,"(2 + 6) × (5 − 1) = 32",line=False),P("Work out (8 − 2)² ÷ (3 + 1)",1,"9"),P("Ella says 10 − 4 − 2 = 8. Explain her mistake.",1,"She did 4 − 2 first; work from left to right: 10 − 4 − 2 = 4",ans="")],calc=False),
 Q("f-counting","Killer",[P("A code is two letters chosen from A, B and C (letters can repeat), then one digit from 0 to 9. How many different codes are there?",2,"90","M1 3 × 3 × 10"),P("How many codes are there if the two letters must be different?",1,"60")]),
 Q("f-expand","Killer",[P("Expand and simplify (x + 4)(x + 3)",2,"x² + 7x + 12","M1 four terms with at least 3 correct"),P("Factorise x² + 5x + 6",1,"(x + 2)(x + 3)")],calc=False),
 Q("f-algreason","Killer",[P("Show that the sum of any three consecutive whole numbers is always a multiple of 3.",3,"n + (n + 1) + (n + 2) = 3n + 3 = 3(n + 1)","M1 n, n + 1, n + 2, M1 3n + 3, A1 3(n + 1) with conclusion",line=False)],calc=False),
 Q("f-realgraph","Killer",[P("The graph shows Kim's bike ride. Work out her speed for the first part of the ride.<br>"+DT,1,"15 km/h",unit="km/h"),P("How long did she stop for?",1,"30 minutes",unit="minutes"),P("Work out her speed on the way home.",1,"20 km/h","15 km in 45 minutes",unit="km/h")]),
 Q("f-charts","Killer",[P("Complete the two-way table.<br>"+TW,2,"Year 7 bus 13; Year 8 walk 13, car 6, total 30; bus total 22","B1 at least 3 correct, B1 all correct",line=False),P("A Year 8 student is chosen at random. Work out the probability that they walk.",1,F(13,30),"ft their table")])]
T=dict(tier="Foundation",no=4,grade="Grade 4 topics",title="Grade 4 check",range="16 and 29 to 39",names=names,full=full,qs=qs)
