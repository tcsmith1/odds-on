import math
from geo import tri, fig, cuboid, pyramid
from s_trig import GD, GDA, rot, rtA, r1
import s_trig as T0
sd=lambda d:math.sin(math.radians(d)); cd=lambda d:math.cos(math.radians(d)); td=lambda d:math.tan(math.radians(d)); atd=lambda v:math.degrees(math.atan(v))
def cq(text,svg): return f'<div style="display: flex; flex-direction: column; gap: 3px"><span>{text}</span>{svg}</div>'
S={}; CHK=[]
# ================= Pythagoras
uD=12/13; uP=(12/13,5/13)
D1=(5+9.6*12/13,9.6*5/13)
P_R=[cq("Find x.",fig({"A":(0,12),"B":(0,0),"C":(5,0),"D":D1},segs=[("A","B"),("B","C"),("A","C"),("C","D"),("A","D")],rights=[("B","A","C"),("C","A","D")],lengths=[("A","B","12 cm","out"),("B","C","5 cm","out"),("C","D","9.6 cm","out"),("A","D","x","out")],W=190,H=140,label="Two right-angled triangles")),
     cq("Find the area.",fig({"A":(0,0),"B":(10,0),"C":(5,12),"M":(5,0)},segs=[("A","B"),("B","C"),("C","A")],dashed=[("C","M")],rights=[("M","B","C")],lengths=[("A","C","13 cm","out"),("B","C","13 cm","out"),("A","B","10 cm","out")],names=[],W=170,H=140,label="Isosceles triangle")),
     cq("Find x.",fig({"A":(0,8),"B":(10,8),"C":(16,0),"D":(0,0)},segs=[("A","B"),("B","C"),("C","D"),("D","A")],rights=[("D","C","A"),("A","D","B")],lengths=[("A","B","10 cm","out"),("D","C","16 cm","out"),("A","D","8 cm","out"),("B","C","x","out")],names=[],W=190,H=130,label="Right-angled trapezium")),
     cq("Find the perimeter.",fig({"A":(0,10),"B":(24,10),"C":(24,0),"D":(0,0)},segs=[("A","B"),("B","C"),("C","D"),("D","A")],thin=[("A","C")],lengths=[("A","D","10 cm","out"),("A","C","26 cm",(-8,-9))],rights=[("D","C","A")],names=[],W=190,H=120,label="Rectangle with diagonal")),
     cq("The diagonals are 16 cm and 12 cm. Find x.",fig({"A":(0,6),"B":(8,0),"C":(0,-6),"D":(-8,0),"M":(0,0)},segs=[("A","B"),("B","C"),("C","D"),("D","A")],dashed=[("A","C"),("B","D")],lengths=[("A","B","x","out")],names=[],W=170,H=130,label="Rhombus with diagonals 16 cm and 12 cm")),
     cq("Find AC.",fig({"A":(0,0),"C":(21,0),"B":(15,8),"D":(15,0)},segs=[("A","B"),("B","C"),("C","A")],dashed=[("B","D")],rights=[("D","C","B")],lengths=[("A","B","17 cm","out"),("B","C","10 cm","out"),("B","D","8 cm",(17,3))],W=190,H=120,label="Triangle with its height drawn"))]
P_RA=["16.2 cm (AC = 13 cm)","60 cm² (height 12 cm)","10 cm","68 cm (other side 24 cm)","10 cm (half-diagonals 8 and 6)","21 cm (15 + 6)"]
CHK+=[("P R1",math.hypot(13,9.6),16.2),("P R6",math.sqrt(289-64)+math.sqrt(100-64),21),("P R3",math.hypot(6,8),10),("P R4",2*(10+math.sqrt(676-100)),68)]
CUB=cuboid(8,6,5,diag=[("A","C")],dlabels=[("A","G")],edge_labels=[("A","B","8 cm",(0,13)),("B","C","6 cm",(14,6)),("C","G","5 cm",(14,0))],W=230,H=175)
PYR=pyramid(8,7,edge_labels=[("A","B","8 cm",(0,13)),("C","E","9 cm",(14,-2))],dashed_extra=[("E","M")],diag=[("A","C")],W=220,H=190)
def stack(*x): return '<div style="display: flex; flex-direction: column; gap: 10px; align-items: center">'+"".join(f'<p style="margin: 0; font-size: 12px; font-weight: 600">{x[i]}</p>' if i%2==0 else x[i] for i in range(len(x)))+"</div>"
S["h-pythag"]=dict(title="Pythagoras' theorem",cols=(4,3,2),split={"K":5},cols2={"K":2},prew=240,fs=13.5,acols=(4,3,2),pages=[("G","R"),("K",)],grow=(1,1,1),codes=("U385","U828","U541 U828"),
 pre={"K":stack("Cuboid ABCDEFGH",CUB,"Square-based pyramid ABCDE: E is above M, the centre of the base",PYR)},
 ins=("Q1–8: find x. Give answers to 1 decimal place where needed.","Two-step problems. Answers to 1 decimal place.","Q23–25 use the cuboid, Q26–27 the pyramid. Q28 needs solving quadratics."),
 G=GD+["Find the diagonal of an 8 cm by 15 cm rectangle.","A 5 m ladder reaches 4.8 m up a wall. How far is its foot from the wall?","Find the distance between (1, 2) and (7, 10).","Is a triangle with sides 9, 12 and 15 cm right-angled?"],
 GA=GDA+["17 cm","1.4 m","10","Yes: 81 + 144 = 225"],
 R=P_R+["Find the distance between (−2, 5) and (4, −3).","Find the height of an equilateral triangle with sides of 8 cm.","A boat sails 9 km north, then 12 km west. How far is it from the start?","A square has a diagonal of 10 cm. Find its side length."],
 RA=P_RA+["10","6.9 cm","15 km","7.1 cm"],
 K=["Find AC.","Find AG.","Find BG.","Find AC.","Find the vertical height EM.","A right-angled triangle has sides x, x + 7 and x + 8. Find x.","The distance between (a, 1) and (5, 4) is 5. Find both values of a.","A cone has radius 5 cm and slant height 13 cm. Find its vertical height.","A 2.5 m ladder has its foot 0.7 m from a wall. The top slides down 0.4 m. How far does the foot move?","Show that A(1, 1), B(4, 5) and C(8, 2) form a right-angled isosceles triangle."],
 KA=["10 cm","11.2 cm (√125)","7.8 cm (√61)","11.3 cm (√128)","7 cm (√(81 − 32))","x = 5 (x² − 2x − 15 = 0)","a = 1 or a = 9","12 cm","0.8 m (0.7 m to 1.5 m)","AB = BC = 5 and AB² + BC² = 50 = AC²"])
CHK+=[("cub AG",math.sqrt(64+36+25),11.2),("cub BG",math.sqrt(61),7.8),("pyr AC",math.sqrt(128),11.3),("pyr EM",math.sqrt(81-32),7.0)]
# ================= SOH CAH TOA
h1=50*td(32); d2=80/td(25)
T_R=[cq("Find h.",fig({"P":(0,0),"B":(50,0),"T":(50,h1)},segs=[("P","B"),("B","T"),("P","T")],rights=[("B","P","T")],angles=[("P","B","T","32°")],lengths=[("P","B","50 m","out"),("B","T","h","out")],names=[],W=180,H=120,label="Angle of elevation")),
     cq("Find d.",fig({"C":(0,80),"F":(0,0),"S":(d2,0),"H":(d2*0.6,80)},segs=[("C","F"),("F","S"),("C","S")],dashed=[("C","H")],rights=[("F","S","C")],angles=[("C","H","S","25°")],lengths=[("C","F","80 m","out"),("F","S","d","out")],names=[],W=190,H=110,label="Angle of depression")),
     cq("Find θ.",fig({"A":(0,0),"B":(12,0),"C":(6,8),"M":(6,0)},segs=[("A","B"),("B","C"),("C","A")],dashed=[("C","M")],angles=[("A","B","C","θ")],lengths=[("A","C","10 cm","out"),("B","C","10 cm","out"),("A","B","12 cm","out")],names=[],W=170,H=120,label="Isosceles triangle")),
     cq("Find h.",fig({"W":(0,0),"T":(0,6*sd(70)),"F":(6*cd(70),0)},segs=[("W","T"),("W","F"),("F","T")],rights=[("W","T","F")],angles=[("F","W","T","70°")],lengths=[("F","T","6 m","out"),("W","T","h","out")],names=[],W=150,H=130,label="Ladder against a wall")),
     cq("Find x and θ.",fig({"A":(0,0),"B":(8,0),"C":(8,6)},segs=[("A","B"),("B","C"),("C","A")],rights=[("B","A","C")],angles=[("A","B","C","θ")],lengths=[("A","B","8 cm","out"),("B","C","6 cm","out"),("A","C","x","out")],names=[],W=170,H=120,label="Find the hypotenuse and an angle")),
     cq("Find θ.",fig({"A":(0,0),"D":(12,0),"C":(17,0),"B":(12,12*td(35))},segs=[("A","C"),("A","B"),("B","C"),("B","D")],rights=[("D","C","B")],angles=[("A","D","B","35°"),("C","B","D","θ")],lengths=[("A","D","12 cm",(0,13)),("D","C","5 cm",(0,13))],names=[],W=190,H=120,label="Two triangles sharing a side"))]
T_RA=["31.2 m","171.6 m","53.1°","5.6 m","x = 10 cm, θ = 36.9°","59.2° (height 8.4 cm)"]
CHK+=[("t R6",atd(12*td(35)/5),59.2),("t R5",atd(6/8),36.9)]
TC=cuboid(8,6,5,diag=[("A","C")],dlabels=[("A","G")],edge_labels=[("A","B","8 cm",(0,13)),("B","C","6 cm",(14,6)),("C","G","5 cm",(14,0))],W=230,H=175)
TP=pyramid(10,12,edge_labels=[("A","B","10 cm",(0,13)),("E","M","12 cm",(17,10))],dashed_extra=[("E","M")],diag=[("M","C")],W=220,H=200)
dK=30*td(20)/(td(35)-td(20)); hK=dK*td(35)
AC8=10/cd(30); Dk=(AC8/cd(40)*cd(70),AC8/cd(40)*sd(70))
s1,s2=120/td(30),120/td(20)
T_K=[cq("Find h.",fig({"P":(0,0),"Q":(30,0),"B":(30+dK,0),"T":(30+dK,hK)},segs=[("P","B"),("B","T"),("P","T"),("Q","T")],rights=[("B","Q","T")],angles=[("P","Q","T","20°"),("Q","B","T","35°")],lengths=[("P","Q","30 m",(0,13)),("B","T","h","out")],names=[],W=210,H=120,label="Two angles of elevation")),
     cq("Find x.",fig({"A":(0,0),"B":(10,0),"C":(10,10*td(30)),"D":Dk},segs=[("A","B"),("B","C"),("A","C"),("C","D"),("A","D")],rights=[("B","A","C"),("C","A","D")],angles=[("A","B","C","30°",22),("A","C","D","40°",42)],lengths=[("A","B","10 cm","out"),("A","D","x","out")],names=[],W=180,H=170,label="Two right-angled triangles")),
     cq("Find d.",fig({"C":(0,120),"F":(0,0),"S":(s1,0),"R":(s2,0)},segs=[("C","F"),("F","R"),("C","S"),("C","R")],rights=[("F","S","C")],angles=[("S","C","F","30°"),("R","C","F","20°")],lengths=[("C","F","120 m","out"),("S","R","d",(0,13))],names=[],W=220,H=110,label="Two boats seen from a cliff")),
     cq("Find θ.",fig({"D":(0,0),"C":(10,0),"B":(14,6),"A":(0,6)},segs=[("A","B"),("B","C"),("C","D"),("D","A")],rights=[("D","C","A"),("A","D","B")],angles=[("B","A","C","θ")],lengths=[("A","D","6 cm","out"),("D","C","10 cm","out"),("A","B","14 cm","out")],names=[],W=200,H=110,label="Trapezium"))]
S["h-trig"]=dict(title="Trigonometry: SOH CAH TOA",cols=(4,3,2),split={"K":6},cols2={"K":2},prew=240,fs=13,acols=(4,3,2),pages=[("G","R"),("K",)],grow=(1,1,1),codes=("U605 U283 U545","U967 U283 U545","U170 U967"),
 pre={"K":stack("Cuboid ABCDEFGH",TC,"Square-based pyramid: E is above M, the centre of the base",TP)},
 ins=("Q1–6: find x. Q7–8: find θ. Answers to 1 decimal place.","Answers to 1 decimal place. You may need Pythagoras as well.","Q21–23 use the cuboid, Q24–26 the pyramid. Prerequisite: Pythagoras."),
 G=T0.S["h-trig"]["G"],GA=T0.S["h-trig"]["GA"],
 R=T_R+["A plane climbs at 12° for 2.5 km. How much height does it gain?","Find the angle between the x-axis and the line from (0, 0) to (6, 4)."],
 RA=T_RA+["520 m (519.8 m)","33.7°"],
 K=["Find AC.","Find angle GAC, between AG and the base.","Find angle GBC.","Find MC.","Find angle ECM, between the edge EC and the base.","Find the edge EC."]+T_K,
 KA=["10 cm","26.6°","39.8°","7.1 cm (√50)","59.5°","13.9 cm (√194)","22.7 m","15.1 cm (AC = 11.5 cm)","121.8 m","56.3°"])
CHK+=[("t K2",atd(5/10),26.6),("t K3",atd(5/6),39.8),("t K5",atd(12/math.sqrt(50)),59.5),("t K6",math.sqrt(50+144),13.9),("t K7",hK,22.7),("t K8",math.hypot(*Dk),15.1),("t K9",s2-s1,121.8),("t K10",atd(6/4),56.3),("t R1",h1,31.2),("t R2",d2,171.6),("t R3",math.degrees(math.acos(0.6)),53.1),("t R4",6*sd(70),5.6)]
