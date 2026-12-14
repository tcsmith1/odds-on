from pick import pick, sgF, order
from testgen import P, Q
import tf3, tf4, tf5
names={"f-factors":("24","Factors & primes"),"f-fracsimp":("25","Simplifying fractions"),"f-perim":("26","Perimeter"),"f-coords":("27","Coordinates"),"f-pctchange":("28","% change"),
       "f-fracarith":("30","Fraction operations"),"f-sequences":("30","Sequences"),"f-scale":("31","Scale drawings"),"f-bidmas":("32","Order of operations"),"f-lines":("33","Straight lines"),
       "f-counting":("34","Listing outcomes"),"f-algreason":("36","Show that"),"f-charts":("39","Charts & tables"),"f-shapes":("40","2D shapes"),"f-volume":("42","Volume"),"f-freqtree":("46","Frequency trees"),"f-functions":("48","Function machines")}
full={"f-factors":"Factors, multiples & primes","f-fracsimp":"Equivalent & simplifying fractions","f-perim":"Perimeter","f-coords":"Coordinates & midpoints","f-pctchange":"Percentage change",
      "f-fracarith":"Fraction operations","f-sequences":"Sequences","f-scale":"Scale drawings & maps","f-bidmas":"Order of operations","f-lines":"Straight-line graphs","f-counting":"Listing outcomes",
      "f-algreason":"Algebraic reasoning: show that","f-charts":"Charts, tables & pie charts","f-shapes":"2D shapes, circles & symmetry","f-volume":"Volume","f-freqtree":"Frequency trees","f-functions":"Function machines"}
assert 45*1.2==54 and 7+9*4==43 and 3*4-2==10 and 4**3==64
def add(q,*ps): q['parts']+=list(ps); return q
qs=[add(pick("tf3",4),P("Write down the first three multiples of 7.",1,"7, 14, 21",ans="")),pick("tf3",5),pick("tf3",6),
    add(pick("tf3",7),P("Write down the coordinates of the point 3 units to the right of (−1, 2).",1,"(2, 2)")),
    add(pick("tf3",8),P("Increase £45 by 20%",1,"£54",ans="£")),pick("tf4",3),
    add(pick("tf4",2),P("Work out the 10th term of the sequence 7, 11, 15, 19, …",1,"43")),
    pick("tf4",4),pick("tf4",5),add(pick("tf5",0),P("Work out the value of y on the line y = 3x − 2 when x = 4",1,"10",ans="y =")),
    add(pick("tf4",6),P("How many different outcomes are there?",1,"8")),pick("tf4",8),pick("tf4",10),pick("tf5",2),
    add(pick("tf5",4),P("Work out the volume of a cube with edges of 4 cm.",1,"64 cm³",unit="cm³")),pick("tf5",8),pick("tf5",10),
    pick("tf3",14),pick("tf3",15),pick("tf4",14),pick("tf4",15),pick("tf4",16),pick("tf4",21,refs={"Q11":"Q13"}),pick("tf5",14),pick("tf5",20,refs={"Q9":"Q16"}),pick("tf5",22),
    pick("tf3",23),pick("tf3",24),pick("tf4",27),pick("tf4",32),pick("tf5",26),pick("tf5",34)]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Foundation",no=3,grade="Grade 3 tests",gnum=3,title="Grade 3 check: test 3",range="24 to 48",why="It tells you where to start on worksheets 24 to 48 if you are aiming for a 3.",names=names,full=full,qs=qs,sg=sgF(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']),"qs",len(qs))
