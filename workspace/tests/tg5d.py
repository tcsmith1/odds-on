import re
from pick import pick, sgH, order
from testgen import P, Q
import th3, th4, th5, th6, th7
from fractions import Fraction as Fr
from fh import frac
from diagt import lgraph
from s_new8 import vec
from draw import side
F=lambda n,d:frac(Fr(n,d))
names={"h-fdp":("38","FDP"),"h-simul":("39","Simultaneous eqns"),"h-trees":("40","Tree diagrams"),"h-circlearea":("41","Circles, sectors"),"reverse":("47","Reverse %"),"polygons":("48","Polygons"),
       "rearrange":("49","Rearranging"),"h-reallife":("50","Real-life graphs"),"h-vectors":("51","Vectors"),"h-similar":("52","Similar shapes"),"h-shapes":("53","Shape properties"),"h-exacttrig":("54","Exact trig")}
full={"h-fdp":"FDP & recurring decimals","h-simul":"Simultaneous equations","h-trees":"Tree diagrams","h-circlearea":"Circles, arcs & sectors","reverse":"Reverse percentages","polygons":"Angles in polygons",
      "rearrange":"Rearranging formulae","h-reallife":"Real-life & motion graphs","h-vectors":"Vectors","h-similar":"Similar shapes: length, area & volume","h-shapes":"Properties of shapes","h-exacttrig":"Exact trig values"}
DT=lgraph([(0,0),(40,12),(60,12),(90,0)],(0,90,30,10),(0,15,5,1),"Time (minutes)","Distance from home (km)",W=270,H=175,label="Distance-time graph of Mia's journey")
assert 12/(40/60)==18 and 12/(30/60)==24 and 360==36*10 and 15*4==60 and 235/1.175==200 and round(113.40-113.40/1.2,2)==18.90
assert (5,2)==((19*4-13*2)//10,(19-3*5)//2) and 2*3-1==5
FG=pick("th4",7); FG['parts'].append(P("Write "+F(2,3)+" as a recurring decimal using dot notation.",1,"0.6̇",ans=""))
TG=pick("th4",9); TG['parts'].append(P("Work out the probability that it does not rain on either day.",1,"0.36","ft (1 − 0.4)²"))
CG=pick("th5",4)
VG=pick("th6",7); VG['parts'][1]=P("Work out a − b as a column vector.",1,vec(5,-5)); VG['parts'].append(P("Write down a vector that is parallel to a.",1,"Any multiple of "+vec(3,-1)+", e.g. "+vec(6,-2),ans=""))
SG=Q("h-similar","Good",[th7.qs[0]['parts'][0],P("Two similar rectangles measure 4 cm by 6 cm and 10 cm by x cm. Work out x.",1,"15",ans="x =")])
SIM=pick("th4",18); SIM['parts'].append(P("2 adult tickets and 3 child tickets cost £41. 1 adult ticket and 4 child tickets cost £38. Work out the cost of an adult ticket and of a child ticket.",3,"Adult £10, child £7","M1 2a + 3c = 41 and a + 4c = 38, M1 eliminates (5c = 35), A1 both",ans="Adult £______ child £"))
assert round(230000/0.92)==250000 and 4*36+36==180 and 360/36==10
ET=Q("h-exacttrig","Good",[P("Write down the value of cos 60°.",1,"½"),P("Write down the value of tan 45°.",1,"1"),P("Write down the exact value of sin 60°.",1,"√3/2")],calc=False)
ETG=pick("th7",9); ETG['parts'][0]['text']=re.sub(r'<text[^>]*>y</text>','',ETG['parts'][0]['text']); assert '>y<' not in ETG['parts'][0]['text']; ETG['parts'][1]=P("In a different right-angled triangle, the side opposite angle θ is 6 cm and the hypotenuse is 12 cm. Without a calculator, work out the size of angle θ.",2,"30°","M1 sin θ = 6 ÷ 12 = ½",ans="θ =",unit="°")
PK=pick("th3",23); PK['parts'].append(P("The interior angle of a regular polygon is 4 times its exterior angle. How many sides does the polygon have?",3,"10","M1 x + 4x = 180, M1 exterior angle 36°, A1 360 ÷ 36"))
qs=[FG,pick("th4",8),TG,CG,
    Q("reverse","Good",[P("10% of a number is 36. Work out the number.",1,"360"),P("25% of a number is 15. Work out the number.",1,"60"),P("5% of a number is 9. Work out 20% of the number.",1,"36")],calc=False),
    pick("th3",7),pick("th6",5),
    Q("h-reallife","Good",[P("The graph shows Mia's journey from home and back.<br>"+DT+"How far from home was Mia after 30 minutes?",1,"9 km",unit="km"),P("Work out Mia's speed for the first 40 minutes, in km/h.",2,"18 km/h","M1 12 ÷ (40/60)",unit="km/h"),P("Work out her speed on the way home, in km/h.",1,"24 km/h",unit="km/h")]),
    VG,SG,pick("th7",1),ET,
    SIM,pick("th5",13),pick("th5",17),pick("th3",15),
    Q("rearrange","Great",[P("Make x the subject of &nbsp;<span style=\"font-size: 1.3em\">y = "+__import__('fh').Fr("3x − 4","5")+"</span>",2,"x = "+__import__('fh').Fr("5y + 4","3"),"M1 5y = 3x − 4",ans="x ="),P("Make x the subject of y = 3x² − 5",2,"x = ±√"+__import__('fh').Fr("y + 5","3"),"M1 x² = (y + 5) ÷ 3",ans="x =")]),
    pick("th7",8),ETG,
    Q("reverse","Killer",[P("A house fell in value by 8%. It is now worth £230 000. Work out its value before the fall.",2,"£250 000","M1 230 000 ÷ 0.92",ans="£"),P("After a 17.5% increase, a price is £235. Work out the original price.",2,"£200","M1 235 ÷ 1.175",ans="£"),P("A price including 20% VAT is £113.40. How much of this is VAT?",2,"£18.90","M1 113.40 ÷ 1.2 = 94.50",ans="£")]),
    PK,pick("th7",15)]
RK={k:(int(v[0]),k) for k,v in names.items()}
qs=order(qs,lambda t:RK[t])
T=dict(tier="Higher",no=4,grade="Grade 5 tests",gnum=5,title="Grade 5 check: test 4",range="38 to 54",why="It tells you where to start on worksheets 38 to 54 if you are aiming for a 5.",names=names,full=full,qs=qs,sg=sgH(names))
print("marks",sum(p['marks'] for q in qs for p in q['parts']))
