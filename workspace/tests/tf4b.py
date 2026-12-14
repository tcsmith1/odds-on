from pick import pick, sgF, order
from testgen import P, Q
import tf2, tf3, tf4, tf5
from fractions import Fraction as Fr
from fh import frac
from n_ft import ftree
import sk as _sk
F=lambda n,d:frac(Fr(n,d))
names={"f-ratiosimp":("13","Writing ratios"),"f-forming":("16","Forming equations"),"f-area":("17","Area"),"f-angles":("18","Angles"),"f-proportion":("21","Proportion"),"f-averages":("22","Averages"),
       "f-ratioshare":("23","Sharing ratios"),"f-factors":("24","Factors & primes"),"f-pctchange":("28","% change"),"f-fracarith":("30","Fraction operations"),"f-sequences":("30","Sequences"),
       "f-scale":("31","Scale drawings"),"f-algreason":("36","Show that"),"f-volume":("42","Volume"),"f-freqtree":("46","Frequency trees")}
full={"f-ratiosimp":"Writing & simplifying ratios","f-forming":"Forming expressions & equations","f-area":"Area","f-angles":"Angles","f-proportion":"Proportion, recipes & exchange rates","f-averages":"Averages & range",
      "f-ratioshare":"Sharing in a ratio","f-factors":"Factors, multiples & primes","f-pctchange":"Percentage change","f-fracarith":"Fraction operations","f-sequences":"Sequences","f-scale":"Scale drawings & maps",
      "f-algreason":"Algebraic reasoning: show that","f-volume":"Volume","f-freqtree":"Frequency trees"}
assert (0*3+1*7+2*5+3*4+4*1)/20==1.65 and 23-3*1==20 and 15*8==120 and Fr(10,3)-Fr(7,4)==Fr(19,12) and 180-60==120 and (180-20)/4==40 and 12/80==0.15
FT=ftree((80,50,30,30,20,6,24),("passed","failed",("revised","did not revise"),("revised","did not revise")),{0})
AVK=__import__('pick').pick('tf3',20); AVK['parts']=AVK['parts'][:1]
def fsq(q,f): q['fs']=f; return q
def add(q,*ps): q['parts']+=list(ps); return q
AVR=Q("f-averages","Great",[P("The table shows the goals a team scored in 20 matches."+_sk.ptable(["0","1","2","3","4"],["3","7","5","4","1"],("Goals","Frequency"))+"Write down the mode.",1,"1 goal"),
                           P("Work out the mean number of goals.",3,"1.65","M1 0 × 3 + 1 × 7 + 2 × 5 + 3 × 4 + 4 × 1 (= 33), M1 ÷ 20, A1")])
FTK=Q("f-freqtree","Killer",[P("80 pupils sat a test. 50 passed. 30 of the pupils who passed had revised. 6 of the pupils who failed had revised. Complete the frequency tree.<br>"+FT,2,"Passed 50: revised 30, did not revise 20. Failed 30: revised 6, did not revise 24","B1 50 and 30, B1 20, 6 and 24",line=False),
                            P("A pupil who revised is chosen at random. Work out the probability that they passed.",2,F(30,36)+" = "+F(5,6),"M1 30 ÷ (30 + 6)")])
qs=[add(pick("tf4",11),P("The angles in a triangle are x, x + 20 and 2x. Form and solve an equation to find x.",2,"x = 40","M1 4x + 20 = 180",ans="x =")),
    add(pick("tf2",16),P("Work out the size of each interior angle of a regular hexagon.",2,"120°","M1 360 ÷ 6 = 60, then 180 − 60",unit="°")),
    AVR,add(pick("tf3",13),P("Work out the lowest common multiple (LCM) of 6 and 8.",1,"24")),
    add(pick("tf3",17),P("A price falls from £80 to £68. Work out the percentage decrease.",2,"15%","M1 12 ÷ 80 × 100",unit="%")),
    add(pick("tf4",13),P("Find an expression for the nth term of the sequence &nbsp;20, 17, 14, 11, …",2,"23 − 3n","B1 −3n, B1 23")),
    add(pick("tf4",19),P("Show that 2(x + 5) + 3(x − 1) simplifies to 5x + 7",2,"2x + 10 + 3x − 3 = 5x + 7","M1 expands both, A1 shown",line=False)),
    fsq(add(pick("tf5",16),P("A prism has a cross-section of area 15 cm² and a length of 8 cm. Work out its volume.",2,"120 cm³","M1 15 × 8",unit="cm³")),"Prism volume"),
    pick("tf2",21),pick("tf4",22),pick("tf2",24),pick("tf2",25),pick("tf3",19),AVK,pick("tf3",21),pick("tf3",22),
    add(pick("tf4",25),P("Work out 3"+F(1,3)+" − 1"+F(3,4),2,"1"+F(7,12),"M1 "+F(40,12)+" − "+F(21,12))),
    pick("tf4",24,refs={"Q14":"Q6(a)"}),pick("tf4",26),pick("tf5",28),FTK]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Foundation",no=5,grade="Grade 4 tests",gnum=4,title="Grade 4 check: test 2",range="13 to 46",why="It checks the grade 4 parts of topics you met in the grade 3 tests. It tells you where to start on them if you are aiming for a 4.",names=names,full=full,qs=qs,sg=sgF(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']),"qs",len(qs))
