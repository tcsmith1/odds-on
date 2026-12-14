from pick import pick, sgF, order
from testgen import P, Q
import tf2, tf3, tf4
from fractions import Fraction as Fr
from fh import frac
F=lambda n,d:frac(Fr(n,d))
names={"f-units":("10","Metric units"),"f-pctamt":("11","% of amounts"),"f-fracamt":("12","Fractions of amounts"),"f-ratiosimp":("13","Writing ratios"),"f-negatives":("14","Negatives"),
       "f-place":("15","Place value"),"f-forming":("16","Forming expressions"),"f-area":("17","Area"),"f-angles":("18","Angles"),"f-fdp":("19","FDP"),"f-rounding":("20","Rounding"),
       "f-proportion":("21","Proportion"),"f-averages":("22","Averages"),"f-ratioshare":("23","Sharing ratios")}
full={"f-units":"Metric units","f-pctamt":"Percentages of amounts","f-fracamt":"Fractions of amounts","f-ratiosimp":"Writing & simplifying ratios","f-negatives":"Negative numbers","f-place":"Place value & ordering",
      "f-forming":"Forming expressions & equations","f-area":"Area","f-angles":"Angles","f-fdp":"Fractions, decimals & percentages","f-rounding":"Rounding, estimating & error intervals",
      "f-proportion":"Proportion, recipes & exchange rates","f-averages":"Averages & range","f-ratioshare":"Sharing in a ratio"}
NK=pick("tf2",22); NK["parts"]=NK["parts"][:2]
qs=[pick("tf2",0),pick("tf2",1),pick("tf2",2),pick("tf2",3),pick("tf2",4),pick("tf2",5),pick("tf4",0),pick("tf2",6),pick("tf2",7),pick("tf2",8),pick("tf3",0),pick("tf3",1),pick("tf3",2),pick("tf3",3),
    pick("tf2",9),pick("tf2",10),pick("tf2",11),pick("tf2",12),pick("tf2",13),pick("tf2",14),pick("tf2",15),pick("tf2",17),pick("tf3",9),pick("tf3",10),pick("tf3",12),
    pick("tf2",18),pick("tf2",20),NK,pick("tf2",23),pick("tf3",18)]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Foundation",no=2,grade="Grade 3 tests",gnum=3,title="Grade 3 check: test 2",range="10 to 23",why="It tells you where to start on worksheets 10 to 23 if you are aiming for a 3.",names=names,full=full,qs=qs,sg=sgF(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']),"qs",len(qs))
