from pick import pick, sgH, order
from testgen import P, Q
import th1, th3, th4, th5
from fractions import Fraction as Fr
from fh import frac
from draw import side
F=lambda n,d:frac(Fr(n,d))
names={"h-ratiocombine":("2","Changing ratios"),"h-lines":("3","y = mx + c"),"pctchange":("4","% change"),"h-expand":("5","Expanding"),"h-negidx":("16","Negative indices"),"h-functions":("20","Functions"),
       "h-volume":("22","Volume"),"h-transform":("25","Transformations"),"h-compound":("26","Compound interest"),"h-identities":("34","Identities"),"h-trees":("40","Tree diagrams"),"h-circlearea":("41","Sectors"),
       "h-counting":("42","Counting"),"h-cumfreq":("46","Cumulative frequency")}
full={"h-ratiocombine":"Combining & changing ratios","h-lines":"Straight-line graphs: y = mx + c","pctchange":"Expressing as a percentage & percentage change","h-expand":"Expanding brackets",
      "h-negidx":"Negative, zero & fractional indices","h-functions":"Functions","h-volume":"Volume & surface area","h-transform":"Transformations","h-compound":"Compound interest, growth & decay",
      "h-identities":"Identities & equivalence","h-trees":"Tree diagrams","h-circlearea":"Circles, arcs & sectors","h-counting":"Counting outcomes (the product rule)","h-cumfreq":"Cumulative frequency & box plots"}
assert abs(1.2*0.8-0.96)<1e-12 and abs(1.1*1.2-1.32)<1e-12 and abs(0.75*0.9-0.675)<1e-12 and 5*4-6*0==20 and Fr(1,5)==Fr(1,5)
from sympy import Rational as R_
assert R_(25)**R_(-1,2)==R_(1,5) and R_(8,27)**R_(-2,3)==R_(9,4) and Fr(5,8)*Fr(3,7)*2==Fr(15,28)
FN=pick("th5",0); FN['parts']+=[P("g(x) = x² + 1. Work out g(−3).",1,"10"),P("A function machine multiplies by 4, then subtracts 1. The output is 27. Work out the input.",1,"7")]
NG=pick("th4",10); NG['parts'].append(P("Work out 25<sup>−½</sup>. Give your answer as a fraction.",1,F(1,5)))
NK=pick("th4",20); NK['parts'].append(P("Work out ("+F(8,27)+")<sup>−⅔</sup>. Give your answer as a fraction.",2,F(9,4),"M1 flips to ("+F(27,8)+")<sup>⅔</sup>"))
TR=pick("th4",19); TR['parts'].append(P("Work out the probability that the two counters are different colours.",2,F(15,28),"M1 "+F(5,8)+" × "+F(3,7)+" × 2"))
CTG=pick("th5",5); CTG['parts'].append(P("How many different ways can the letters A, B, C and D be arranged in a line?",1,"24"))
CTR=pick("th5",14); CTR['parts'][1]['marks']=2; CTR['parts'][1]['guide']="M1 1 × 9 × 8 × 7"
CFG=pick("th5",7); CFG['parts'].append(P("Use the graph to estimate how many people took less than 15 minutes.",1,"About 17 (accept 15 to 19)"))
PCK=Q("pctchange","Killer",[P("A shop increases its prices by 20%. Later, it has a sale with 20% off. Ali says the prices are now back to what they were. Explain why Ali is wrong, and work out the overall percentage change.",3,"1.2 × 0.8 = 0.96, so prices are 4% lower than at the start","M1 1.2 × 0.8, A1 0.96, A1 explanation and 4% decrease",ans="Overall change"),
                            P("A rectangle's width increases by 10% and its length increases by 20%. Work out the percentage increase in its area.",2,"32%","M1 1.1 × 1.2",unit="%"),
                            P("A shop takes 25% off a price, then a further 10% off the sale price. Jo says that is 35% off altogether. Is she right? Explain.",2,"No: 0.75 × 0.9 = 0.675, which is 32.5% off","M1 0.75 × 0.9, A1 No with 32.5%",ans="")],calc=False)
IDR=Q("h-identities","Great",[P("a(4x − 6) ≡ 20x + 2b. Work out the values of a and b.",2,"a = 5, b = −15","B1 each",ans="a = ______ b ="),P("3(ax + 2) + 2(x + b) ≡ 14x + 16. Work out the values of a and b.",2,"a = 4, b = 5","M1 3a + 2 = 14 or 6 + 2b = 16, A1 both",ans="a = ______ b =")],calc=False)
NGo=pick("th4",0); NGo["parts"].append(P("Work out 10⁻² as a decimal.",1,"0.01"))
from fh import plane as _plane
from s_new8 import enl as _enl
_A=[(2,2),(6,2),(6,6)]; _B=[(int(a),int(b)) for a,b in _enl(_A,Fr(-1,2))]
assert _B==[(-1,-1),(-3,-1),(-3,-3)] and 8*9==72
TK=Q("h-transform","Killer",[P(side("Describe fully the single transformation that maps A onto B.",_plane(-6,6,-6,6,u=17,polys=[(_A,"A","#E8E5DA"),(_B,"B","#FFFFFF")],label="Shapes A and B on a grid",fs=9),w=235),3,"Enlargement, scale factor −½, centre (0, 0)","B1 enlargement, B1 scale factor −½, B1 centre (0, 0)",ans=""),
    P("The area of A is 8 cm². Shape A is enlarged by scale factor −3 to give shape C. Work out the area of C.",1,"72 cm²","(−3)² × 8",unit="cm²")])
qs=[NGo,FN,CTG,CFG,
    NG,IDR,TR,CTR,pick("th5",16,refs={"Q8":"Q4"}),
    pick("th1",19),pick("th1",20),PCK,pick("th1",23),NK,pick("th3",17),TK,pick("th3",19),pick("th5",22),pick("th5",23),pick("th5",25,refs={"Q8":"Q4"})]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Higher",no=5,grade="Grade 6 test",gnum=6,title="Grade 6 check",range="2 to 46",why="It checks the grade 6 topics, and the grade 6 parts of earlier topics. It tells you where to start if you are aiming for a 6.",names=names,full=full,qs=qs,sg=sgH(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']))
