from pick import pick, sgH, order
from testgen import P, Q
import th4, th5, th6, th7
import sk as _sk
from draw import side
names={"h-circles":("19","Circle theorems"),"h-surds":("29","Surds"),"h-algfrac":("32","Algebraic fractions"),"h-perp":("43","Perpendicular lines"),"h-cts":("44","Completing the square"),
       "h-histograms":("45","Histograms"),"h-congruence":("55","Congruence"),"h-sinerule":("56","Sine rule"),"h-cosrule":("57","Cosine rule"),"h-area":("58","½ab sin C")}
full={"h-circles":"Circle theorems","h-surds":"Surds","h-algfrac":"Algebraic fractions","h-perp":"Parallel & perpendicular lines","h-cts":"Completing the square","h-histograms":"Histograms",
      "h-congruence":"Congruent triangles","h-sinerule":"The sine rule","h-cosrule":"The cosine rule","h-area":"Area of a triangle: ½ab sin C"}
AF=pick("th5",3)
CR=pick("th7",10); CR['parts'][0]['text']=side(CR['parts'][0]['text'],_sk.para_diag(),w=185)
CK=pick("th7",17); CK['parts'][0]['text']=side(CK['parts'][0]['text'],_sk.kite_diag(),w=170)
COSK=pick("th7",19); COSK['parts']=COSK['parts'][:1]
import re
HG=pick("th5",6); HG['parts'][0]['text']=HG['parts'][0]['text'].replace("how long 70 people waited","how long some people waited at a clinic")
assert "some people" in HG['parts'][0]['text']
HIS=re.search(r'<svg.*?</svg>',HG['parts'][0]['text'],re.S).group(0)
HGR=pick("th5",15); HGR['parts'][0]['text']=HGR['parts'][0]['text'].replace("Use the histogram in Q7.","The histogram from Q6 is shown again.<br>"+HIS)
HK=pick("th5",24); HK['parts'][0]['text']=HK['parts'][0]['text'].replace("Use the histogram in Q7 to estimate","The histogram from Q6 is shown again.<br>"+HIS+"Use it to estimate")
assert HIS in HGR['parts'][0]['text'] and HIS in HK['parts'][0]['text']
import math
from geo import circfig
def _ang(p,q,r):
    u=(q[0]-p[0],q[1]-p[1]); w=(r[0]-p[0],r[1]-p[1]); return math.degrees(math.acos((u[0]*w[0]+u[1]*w[1])/math.hypot(*u)/math.hypot(*w)))
_pt=lambda d:(math.cos(math.radians(d)),math.sin(math.radians(d)))
# Great: angle at centre, then cyclic quadrilateral
gB,gD,gA,gC=_pt(200),_pt(340),_pt(90),_pt(270)
assert round(_ang((0,0),gB,gD))==140 and round(_ang(gA,gB,gD))==70 and round(_ang(gC,gB,gD))==110
CG=circfig({"A":90,"B":200,"C":270,"D":340},segs=[("O","B"),("O","D"),("A","B"),("A","D"),("B","C"),("C","D")],angles=[("O","B","D","140°"),("C","B","D","x")],W=160,H=150,label="Circle centre O with cyclic quadrilateral ABCD")
CIRG=Q("h-circles","Great",[P(side("A, B, C and D are points on the circle, centre O. Angle BOD = 140°. Work out angle x. Give reasons for your answer.",CG,w=175),3,"x = 110°","B1 angle BAD = 70° (the angle at the centre is twice the angle at the circumference), B1 x = 180 − 70 = 110°, B1 opposite angles of a cyclic quadrilateral add up to 180°",ans="x =",unit="°")],calc=False)
# Killer: angle in a semicircle (no right-angle mark), angles in a triangle, angles in the same segment, tangent meets radius at 90 degrees
kA,kC,kB,kD=_pt(180),_pt(0),_pt(70),_pt(260)
assert round(_ang(kA,kC,kB))==35 and round(_ang(kB,kA,kC))==90 and round(_ang(kD,kA,kB))==55 and round(_ang(kC,kB,(1,1.1)))==35
CK2=circfig({"A":180,"B":70,"C":0,"D":260},extra={"T":(1,1.15)},lines=[((1,-0.75),(1,1.15))],segs=[("A","C"),("A","B"),("B","C"),("A","D"),("D","B")],angles=[("A","C","B","35°"),("D","A","B","x"),("C","B","T","y")],W=205,H=190,pad=22,label="Circle centre O, diameter AC, tangent at C")
CIRK=Q("h-circles","Killer",[P(side("A, B, C and D are points on the circle, centre O. AOC is a straight line. Angle CAB = 35°. Work out angle x. Give a reason for each step.",CK2,w=215),4,"x = 55°","B1 angle ABC = 90° (the angle in a semicircle is 90°), M1 angle ACB = 180 − 90 − 35 = 55° (angles in a triangle add up to 180°), A1 x = 55°, B1 angles in the same segment are equal. (Alt: angle ADC = 90° and angle BDC = 35°, so x = 90 − 35 = 55°.) Full reasons needed for B marks",ans="x =",unit="°"),
    P("TC is the tangent to the circle at C. Work out angle y. Give a reason.",1,"y = 35°: the tangent meets the radius OC at 90°, so y = 90 − 55 (or the alternate segment theorem: y = angle CAB)",ans="y =",unit="°")],calc=False)
SR=pick("th7",11); SR['parts']=SR['parts'][:1]
qs=[pick("th4",1),pick("th5",2),AF,pick("th6",3),pick("th6",4),HG,pick("th7",3),pick("th7",4),pick("th7",5),pick("th7",6),
    CIRG,pick("th5",11),pick("th6",11),pick("th6",12),HGR,CR,SR,pick("th7",12),pick("th7",13),
    CIRK,HK,CK,pick("th7",18),COSK,pick("th7",20)]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Higher",no=6,grade="Grade 7 tests",gnum=7,title="Grade 7 check: test 1",range="19 to 58",why="It checks the grade 7 topics. It tells you where to start on them if you are aiming for a 7.",names=names,full=full,qs=qs,sg=sgH(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']))
