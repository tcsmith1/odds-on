from pick import pick, sgF, order
from testgen import P, Q
import tf1
from fractions import Fraction as Fr
from fh import frac
F=lambda n,d:frac(Fr(n,d))
names={"f-money":("1","Money"),"f-decimals":("2","Decimals"),"f-written":("3","Written methods"),"f-notation":("4","Algebra notation"),"f-powers":("5","Powers & roots"),"f-solve":("6","Equations"),
       "f-prob":("7","Probability"),"f-time":("8","Time"),"f-subst":("9","Substitution")}
full={"f-money":"Money & best buys","f-decimals":"Calculating with decimals","f-written":"Written methods","f-notation":"Algebraic notation & simplifying","f-powers":"Squares, cubes & roots",
      "f-solve":"Solving equations","f-prob":"Probability","f-time":"Time & timetables","f-subst":"Substitution"}
assert 4*4-3==13 and 9*15==135 and 3*5-4==11 and 4*(2+5)==28 and 0.3*7==2.1 and 672//16==42
def add(q,*ps): q['parts']+=list(ps); return q
qs=[add(pick("tf1",0),P("How many 35p stickers can you buy with £2?",1,"5")),
    add(pick("tf1",1),P("Work out 0.3 × 7",1,"2.1")),
    add(pick("tf1",2),P("Work out 135 ÷ 5",1,"27")),
    add(pick("tf1",3),P("Simplify 6p − 2p + p",1,"5p")),
    add(pick("tf1",4),P("Work out 4³",1,"64")),
    add(pick("tf1",5),P("Solve 3x − 4 = 11",1,"x = 5",ans="x =")),
    add(pick("tf1",6),P("A fair dice is rolled. Work out P(an even number).",1,F(3,6)+" or "+F(1,2)),P("Choose a word to describe the chance of rolling a 7 on a normal dice: impossible, unlikely, even chance, likely or certain.",1,"Impossible",ans="")),
    add(pick("tf1",7),P("Write 08:20 using the 12-hour clock.",1,"8.20 am")),
    add(pick("tf1",8),P("Work out a² − b",1,"13")),
    pick("tf1",9),pick("tf1",10),add(pick("tf1",11),P("Use a written method to work out 672 ÷ 16",2,"42","M1 correct method")),pick("tf1",12),pick("tf1",13),
    add(pick("tf1",14),P("Solve 4(x + 2) = 28",2,"x = 5","M1 4x + 8 = 28 or x + 2 = 7",ans="x =")),pick("tf1",16),pick("tf1",17),
    pick("tf1",18),pick("tf1",19),pick("tf1",20),pick("tf1",21),pick("tf1",22),pick("tf1",25)]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Foundation",no=1,grade="Grade 3 tests",gnum=3,title="Grade 3 check: test 1",range="1 to 9",why="It tells you where to start on worksheets 1 to 9 if you are aiming for a 3.",names=names,full=full,qs=qs,sg=sgF(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']))
