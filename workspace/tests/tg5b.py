from pick import pick, sgH, order
from testgen import P, Q
import th2, th3
from fractions import Fraction as Fr
from fh import frac
import re
F=lambda n,d:frac(Fr(n,d)); FD=th2.FD
names={"indices":("10","Indices"),"fractions":("11","Fractions"),"h-ratioshare":("12","Sharing ratios"),"h-graphs":("13","Graph shapes"),"h-bounds":("14","Error intervals"),
       "h-venn":("15","Venn"),"h-inequalities":("17","Inequalities"),"h-pythag":("18","Pythagoras"),"h-trig":("21","Trigonometry"),"h-volume":("22","Volume"),"h-proportion":("23","Proportion")}
full={"indices":"Laws of indices","fractions":"Fraction arithmetic","h-ratioshare":"Sharing in a ratio","h-graphs":"Recognising graph shapes","h-bounds":"Bounds & error intervals",
      "h-venn":"Venn diagrams & set notation","h-inequalities":"Linear inequalities","h-pythag":"Pythagoras' theorem","h-trig":"Trigonometry: SOH CAH TOA","h-volume":"Volume & surface area","h-proportion":"Direct & inverse proportion"}
assert 6**2+8**2==100 and Fr(3,4)*Fr(2,9)==Fr(1,6) and Fr(5,2)/Fr(5,4)==2 and 9+4==13 and 2**3*4**2*8==2**10 and 9**4*27==3**11 and 360/8*15==675 and 8*15/10==12
IND=pick("th2",1); IND['parts'].append(P("Simplify (k³)⁴",1,"k¹²"))
FRG=pick("th2",2); FRG['parts'].append(P("Work out "+F(3,4)+" × "+F(2,9)+". Give your answer in its simplest form.",1,F(1,6)))
GRG=pick("th2",4); GRG['parts'].append(P("Which sketch could show y = x³?",1,"D"))
VEN=re.search(r'<svg.*?</svg>',th2.qs[6]['parts'][0]['text'],re.S).group(0)
assert Fr(12,25)+Fr(9,25)+Fr(4,25)==1 and 7+5+9+4==25
VG=Q("h-venn","Good",[P("The Venn diagram shows the number of members in each region. A member of ξ is chosen at random.<br>"+VEN+"Work out P(A).",1,F(12,25)),P("Work out P((A ∪ B)′).",1,F(4,25)),P("Work out P(A ∩ B).",1,F(5,25)+" = "+F(1,5))],calc=False)
ING=pick("th2",7); ING['parts'].append(P("List the integers n such that −2 &lt; n ≤ 3",1,"−1, 0, 1, 2, 3",ans=""))
PYG=pick("th2",8); PYG['parts'].append(P("Work out the distance between the points (1, 2) and (7, 10).",2,"10","M1 6² + 8²"))
FRR=pick("th2",11); FRR['parts'].append(P("Work out 2"+F(1,2)+" ÷ 1"+F(1,4),2,"2","M1 "+F(5,2)+" × "+F(4,5)))
qs=[IND,FRG,pick("th2",3),
    GRG,
    Q("h-bounds","Good",[th2.qs[5]['parts'][0],P("y = 4.8, truncated to 1 decimal place. Write down the error interval for y.",1,"4.8 ≤ y &lt; 4.9","B1",ans="")],calc=False),
    VG,ING,PYG,pick("th3",0),pick("th3",1),
    Q("h-proportion","Good",[P("A machine fills 360 bottles in 8 minutes. How many bottles does it fill in 15 minutes?",2,"675","M1 360 ÷ 8 = 45 per minute"),
                            P("8 painters take 15 hours to paint a hall. How long would 10 painters take, working at the same rate?",2,"12 hours","M1 8 × 15 = 120 painter-hours",unit="hours")],calc=False),
    pick("th2",10),FRR,pick("th2",12),pick("th2",13),
    Q("h-venn","Great",[P("The Venn diagram from Q6 is shown again. A member of ξ is chosen at random.<br>"+VEN+"Work out P(A ∪ B).",1,F(21,25)),P("Work out P(B′).",1,F(11,25)),P("Work out P(A′ ∩ B).",1,F(9,25)),P("Work out P(A ∩ B′).",1,F(7,25))],calc=False),
    pick("th2",16),pick("th2",17),pick("th3",8),pick("th3",9),
    Q("indices","Killer",[P("Write 2³ × 4² × 8 as a single power of 2.",2,"2¹⁰","M1 writes 4² = 2⁴ and 8 = 2³"),P("Write 9⁴ × 27 as a single power of 3.",2,"3¹¹","M1 writes 9⁴ = 3⁸ and 27 = 3³")],calc=False),
    pick("th2",20),pick("th2",21),pick("th2",25)]
RK={k:int(v[0]) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Higher",no=2,grade="Grade 5 tests",gnum=5,title="Grade 5 check: test 2",range="10 to 23",why="It tells you where to start on worksheets 10 to 23 if you are aiming for a 5.",names=names,full=full,qs=qs,sg=sgH(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']))
