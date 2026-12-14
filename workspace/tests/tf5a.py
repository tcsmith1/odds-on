from pick import pick, sgF, order
from testgen import P, Q
import tf3, tf4, tf5
import math
from sympy import symbols, expand, solve
x=symbols('x')
names={"f-coords":("27","Midpoints"),"f-pctchange":("28","% change"),"f-lines":("33","Straight lines"),"f-counting":("34","Counting"),"f-expand-pg2":("35","Double brackets"),
       "f-algreason":("36","Show that"),"f-speed":("37","Speed, density"),"f-stdform":("43","Standard form"),"f-rearr":("44","Rearranging"),"f-venn":("45","Venn diagrams"),"f-trig":("47","Trigonometry")}
full={"f-coords":"Coordinates & midpoints","f-pctchange":"Percentage change","f-lines":"Straight-line graphs","f-counting":"Listing outcomes","f-expand-pg2":"Expanding & factorising (page 2)",
      "f-algreason":"Algebraic reasoning: show that","f-speed":"Speed, density & pressure","f-stdform":"Standard form","f-rearr":"Rearranging formulae","f-venn":"Venn diagrams","f-trig":"Trigonometry: SOH CAH TOA"}
assert expand((x+4)*(x+3))==x**2+7*x+12 and expand((x-5)*(x+2))==x**2-3*x-10 and sorted(solve(x**2-x-12))==[-3,4]
assert expand((x+5)*(x+2)-40)==x**2+7*x-30 and sorted(solve(x**2+7*x-30))==[-10,3] and 20*3.6==72 and f"{math.degrees(math.acos(11/15)):.1f}"=="42.8"
def add(q,*ps): q['parts']+=list(ps); return q
EG=Q("f-expand-pg2","Good",[P("Expand and simplify (x + 4)(x + 3)",2,"x² + 7x + 12","M1 three of the four terms correct"),P("Expand and simplify (x − 5)(x + 2)",1,"x² − 3x − 10")],calc=False)
ER=Q("f-expand-pg2","Great",[P("Factorise x² + 5x + 6",1,"(x + 2)(x + 3)"),P("Solve x² − x − 12 = 0",2,"x = 4 or x = −3","M1 (x − 4)(x + 3)",ans="x =")],calc=False)
EK=Q("f-expand-pg2","Killer",[P("Show that (x + 3)(x − 3) = x² − 9",2,"x² − 3x + 3x − 9 = x² − 9","M1 four terms, A1 shown",line=False),
                             P("A rectangle is (x + 5) cm by (x + 2) cm. Its area is 40 cm². Show that x² + 7x − 30 = 0, then work out x.",3,"x² + 7x + 10 = 40, so x² + 7x − 30 = 0; (x + 10)(x − 3) = 0, x = 3","M1 (x + 5)(x + 2) = 40, M1 (x + 10)(x − 3), A1 x = 3 (reject −10)",ans="x =")],calc=False)
VR=pick("tf5",19,refs={"Use the Venn diagram in Q8.":"The Venn diagram shows which of 20 students study art and music.<br>"+tf5.V})
qs=[add(pick("tf5",1),P("How long does it take to travel 90 miles at 45 mph?",1,"2 hours",unit="hours")),
    add(pick("tf5",5),P("Write 0.0006 in standard form.",1,"6 × 10⁻⁴")),
    add(pick("tf5",9),P("Which trigonometric ratio uses the opposite side and the hypotenuse?",1,"sine (sin)")),EG,
    pick("tf3",16),add(pick("tf5",12),P("Write down the y-intercept of y = 4 − 2x",1,"4 (or (0, 4))")),add(pick("tf4",17),P("The café adds 2 desserts. How many different three-course meals (a starter, a main and a dessert) are there now?",1,"30")),
    ER,add(pick("tf5",13),P("Convert 20 m/s into km/h.",2,"72 km/h","M1 20 × 3600 ÷ 1000",unit="km/h")),
    add(pick("tf5",17),P("Work out (6 × 10⁸) ÷ (3 × 10⁻²). Give your answer in standard form.",2,"2 × 10¹⁰","B1 2, B1 10¹⁰")),
    add(pick("tf5",18),P("P = 2l + 2w. Make l the subject.",2,"l = "+__import__('fh').Fr("P − 2w","2"),"M1 P − 2w = 2l",ans="l =")),VR,
    add(pick("tf5",21),P("A right-angled triangle has an adjacent side of 11 cm and a hypotenuse of 15 cm. Work out the angle between them. Give your answer to 1 decimal place.",2,"42.8°","M1 cos θ = 11 ÷ 15",unit="°")),
    pick("tf3",25),pick("tf3",26),pick("tf5",24),pick("tf4",28),EK,pick("tf4",30),pick("tf5",25),pick("tf5",29),
    add(pick("tf5",30),P("Make a the subject of v = u + at",2,"a = "+__import__('fh').Fr("v − u","t"),"M1 v − u = at",ans="a =")),pick("tf5",31),pick("tf5",33)]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Foundation",no=6,grade="Grade 5 test",gnum=5,title="Grade 5 check",range="27 to 47",why="It checks the grade 5 topics, and the grade 5 parts of earlier topics. It tells you where to start if you are aiming for a 5.",names=names,full=full,qs=qs,sg=sgF(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']),"qs",len(qs))
