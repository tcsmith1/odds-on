from fh import *
from fgen import B
import s_p2b as o
from fractions import Fraction as Q
from decimal import Decimal as D
import math
S={}
mn=lambda v: str(v).replace("-","−"); cc=lambda x,y: f"({mn(x)}, {mn(y)})"
def cq_(p): return cc(*[(str(float(v)) if Q(v).denominator!=1 else str(Q(v))) for v in p])
mid=lambda p,q:(Q(str(p[0]))/2+Q(str(q[0]))/2,Q(str(p[1]))/2+Q(str(q[1]))/2)
# ---------- Coordinates
PTS=o.PTS
G=[f"Coordinates of {l}?" for *_,l in PTS]+["Which point is on the x-axis?","Which point is on the y-axis?","Which point is at (−4, −3)?","Two points with positive x and negative y?","Which point is furthest left?","Which two points have the same y-coordinate as (0, 3)?"]
GA=[cc(x,y) for x,y,_ in PTS]+["F","E","C","D and G","C (x = −4)","E only? (B is at y = 4)"]
G[-1]="Which point has x-coordinate equal to its y-coordinate?"; GA[-1]="H (1, 1)"
pairs=[((2,4),(6,8)),((-2,1),(4,5)),((0,-3),(5,2)),((3,2),(-4,-3)),((-6,-2),(2,-8)),((1.5,4),(3.5,-2))]
R=[f"Midpoint of {cc(*p)} and {cc(*q)}" for p,q in pairs]+["A square has corners (1, 1), (4, 1), (4, 4). Fourth corner?","A rectangle has corners (−2, −1), (3, −1), (3, 2). Fourth corner?","How far apart are (2, 3) and (2, 9)?","(1, 2), (3, 4), (5, 6), … Next point?",
   "Length of the line from (−3, 5) to (4, 5)?","A rectangle has corners (−1, 2), (5, 2), (5, −2), (−1, −2). Find its area."]
RA=[cq_(mid(p,q)).replace("-","−") for p,q in pairs]+["(1, 4)","(−2, 2)","6 units","(7, 8)","7 units","24 square units"]
K=["M (3, 5) is the midpoint of PQ. P is (1, 2). Find Q.","ABCD is a parallelogram. A (0, 0), B (4, 0), C (6, 3). Find D.","(a, 4) is the midpoint of (2, b) and (8, 10). Find a and b.","A triangle has corners (0, 0), (6, 0) and (2, 5). Find its area.",
   "The point (k, 7) is on the line through (0, 1) and (2, 4) continued. Find k.","A kite has corners A (0, 4), B (3, 0), C (0, −2) and D. Find D."]
KA=["(5, 8)","(2, 3)","a = 5, b = −2","15 square units","k = 4","(−3, 0)"]
S["f-coords"]=dict(title="Coordinates & midpoints",fs=13.5,pages=[[B("Good",G,GA,"Q1–14 use the grid. Coordinates are (across, up).","U789",cols=2,pre=o.PL,prew=320),B("Great",R,RA,"Midpoints, missing corners and lengths.","U933 U789",cols=3),B("Killer",K,KA,"Exam-style problems.","U933",cols=2,grow=1.1)]])
# ---------- Straight lines
G=["Equation of line a?","Equation of line b?","Equation of line c?","Equation of line d?","y = 2x + 1: find y when x = 0, 1, 2, 3","y = x + 3: find y when x = −1, 0, 1, 2","y = 3x − 1: find y when x = 0, 1, 2","y = 10 − x: find y when x = 0, 1, 2, 3",
   "Does (2, 5) lie on y = 2x + 1?","Does (3, 4) lie on y = x + 3?","Equation of the x-axis?","Is y = 4 horizontal or vertical?","Gradient of y = 5x + 2?","y-intercept of y = 5x + 2?","Gradient of y = −3x + 7?","Where does y = 4x − 3 cross the y-axis?"]
GA=["x = 2","y = −1","y = x","y = −x","1, 3, 5, 7","2, 3, 4, 5","−1, 2, 5","10, 9, 8, 7","Yes","No (it would be 6)","y = 0","Horizontal","5","2","−3","(0, −3)"]
R=["Gradient and intercept of y = −2x + 5","Gradient and intercept of y = 4 − 3x","Gradient through (1, 3) and (3, 7)","Gradient through (0, 5) and (2, 1)","Which two are parallel? y = 3x + 1, y = 2x + 3, y = 3x − 4","Line with gradient 4, intercept −1",
   "Line parallel to y = 5x through (0, 2)","Where does y = 2x − 6 cross the x-axis?","Gradient through (−1, 4) and (3, −4)","Gradient and intercept of 2y = 6x + 8","Where do y = x + 1 and y = 7 − x meet?","Does (−2, −7) lie on y = 3x − 1?"]
RA=["Gradient −2, intercept 5","Gradient −3, intercept 4","2","−2","y = 3x + 1 and y = 3x − 4","y = 4x − 1","y = 5x + 2","(3, 0)","−2","Gradient 3, intercept 4","(3, 4)","Yes: 3 × (−2) − 1 = −7"]
K=["Find the equation of the line through (1, 5) and (3, 9).","Find the equation of the line through (2, 1) and (4, −3).","Find the equation of the line parallel to y = 3x − 2 through (2, 10).","Does y = 4x − 7 pass through (3, 5)? Show how you know.",
   "A line has gradient −2 and passes through (3, 1). Find where it crosses the y-axis.","Line L goes through (0, −2) and (4, 6). Find its equation, and where it crosses the x-axis."]
KA=["y = 2x + 3","y = −2x + 5","y = 3x + 4","Yes: 4 × 3 − 7 = 5","(0, 7)","y = 2x − 2; (1, 0)"]
S["f-lines"]=dict(title="Straight-line graphs",fs=13.5,pages=[[B("Good",G,GA,"Q1–4 use the grid. Then tables of values and y = mx + c.","U741",cols=1,pre=o.LP,prew=230,split=4,cols2=3),B("Great",R,RA,"Gradients and equations.","U315 U669",cols=3),B("Killer",K,KA,"Find the equation. Exam-style.","U669 U377",cols=2,grow=1.1)]])
# ---------- Real-life graphs
G=["10 miles → km","25 miles → km","40 km → miles","72 km → miles","50 miles → km","32 km → miles","How far from home was Kim at 10:30?","How long did Kim stop?","When did Kim get home?","How far did Kim travel altogether?","Faster going out or coming back? How do you know?","How far from home was Kim at 11:30?"]
GA=["16 km","40 km","25 miles","45 miles","80 km","20 miles","15 km","30 minutes","12 noon","30 km","Going out: that line is steeper","7.5 km"]
R=["Kim’s speed going out, in km/h?","Kim’s speed coming back, in km/h?","Change 200 miles to km.","Is 100 km more or less than 60 miles?","Plumber: £30 plus £20 an hour. What does the gradient of the cost graph mean?","What does the point where that graph meets the cost axis mean?",
   "Which is further: 120 km or 70 miles?","A taxi graph goes through (0, 3) and (10, 23), cost in £ against miles. Cost per mile?"]
RA=["30 km/h","15 km/h","320 km","More: 60 miles = 96 km","£20 per hour","The £30 fixed charge","120 km (70 miles = 112 km)","£2"]
K=["Plan A: £10 a month plus 5p a minute. Plan B: 15p a minute. For how many minutes do they cost the same?","Kim leaves home again at 12:00 at 20 km/h. How far from home is she at 12:45?","A 400 litre tank empties at 25 litres a minute. How long does it take? Describe the graph.",
   "Why does the conversion graph go through (0, 0) but the plumber’s graph does not?","A car travels 90 km in 1 h 30 min, stops 30 min, then returns in 1 h. Find its average speed for the whole trip, including the stop.","Sam says the steepest part of a distance–time graph is the slowest. Is he right?"]
KA=["100 minutes","15 km","16 minutes; a straight line down to 0 at 16 minutes","0 miles is 0 km; the plumber charges £30 even for 0 hours","60 km/h (180 km in 3 h)","No: steepest means fastest"]
S["f-realgraph"]=dict(title="Real-life graphs",fs=13,pages=[[B("Good",G,GA,"Q1–6 use the conversion graph. Q7–12 use Kim’s bike ride.","U652 U914",cols=2,pre=o.CONV+'<div style="height: 8px"></div>'+o.DT,prew=260),B("Great",R,RA,"Speeds and meaning.","U914 U462",cols=2),B("Killer",K,KA,"Exam-style problems.","U462 U652",cols=2,grow=1.1)]])
# ---------- Transformations
vec=lambda a,b: f"<span style='display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; border-left: 1.4px solid; border-right: 1.4px solid; border-radius: 6px; padding: 0 4px; line-height: 1.1; font-size: 0.9em'><span>{a}</span><span>{b}</span></span>"
G=["Describe the transformation A → B.","Describe A → D.","Describe A → C.","Describe A → E.","What does "+vec(3,"−2")+" mean?","Translate (2, 5) by "+vec(4,"−1")+".","Reflect (3, 2) in the y-axis.","Reflect (3, 2) in the x-axis.","Translate (−1, 3) by "+vec(-2,5).replace("-","−")+".","Reflect (4, −1) in the y-axis.","Rotate (3, 0) 180° about (0, 0).","Vector from (1, 1) to (5, −2)?"]
GA=["Translation by "+vec("−6",2),"Reflection in the y-axis","Reflection in the x-axis","Rotation 180° about (0, 0)","3 right, 2 down","(6, 4)","(−3, 2)","(3, −2)","(−3, 8)","(−4, −1)","(−3, 0)",vec(4,"−3")]
R=["Rotate (2, 1) 90° clockwise about (0, 0).","A 2 cm by 3 cm rectangle is enlarged by scale factor 3. New size?","Scale factor 2: a 5 cm side becomes?","Square P side 4 cm, square Q side 10 cm. Scale factor P to Q?","Describe the single transformation D → C.","Describe the transformation B → A.",
   "Reflect (2, 5) in the line y = x.","Rotate (1, 4) 90° anticlockwise about (0, 0).","Enlarge (2, 3) by scale factor 3, centre (0, 0).","A shape is enlarged by scale factor ½. A 12 cm side becomes?"]
RA=["(1, −2)","6 cm by 9 cm","10 cm","2.5","Rotation 180° about (0, 0)","Translation by "+vec(6,"−2"),"(5, 2)","(−4, 1)","(6, 9)","6 cm"]
K=["Triangle A is reflected in x = 5. Where does the corner (4, 1) go?","(3, 4) is rotated 90° anticlockwise about (0, 0). Where does it go?","Triangle A is enlarged by scale factor 2, centre (0, 0). Write its new corners.","Which transformations keep a shape the same size and shape?",
   "A shape is translated by "+vec(3,"−1")+", then by "+vec("−5",4)+". Describe the single translation.","A triangle of area 6 cm² is enlarged by scale factor 3. Find the new area."]
KA=["(6, 1)","(−4, 3)","(2, 2), (8, 2), (2, 6)","Translation, reflection and rotation","Translation by "+vec("−2",3),"54 cm²"]
S["f-transform"]=dict(title="Transformations",fs=13,pages=[[B("Good",G,GA,"Q1–4 use the grid. Describe fully.","U196 U799",cols=2,pre=o.TP,prew=360),B("Great",R,RA,"Rotations, reflections and enlargements.","U696 U519",cols=3),B("Killer",K,KA,"Exam-style problems.","U519 U696",cols=2,grow=1.1)]])
# ---------- Scale
G=["Map 1 cm : 2 km. 3 cm is?","Same map: 5 cm?","Same map: 7.5 cm?","Same map: 12 km is how many cm?","Drawing 1 cm : 5 m. 4 cm shows?","Same drawing: 30 m is how many cm?","Plan 1 : 100. 3 cm is how many m?","Map 1 : 50 000. 2 cm is how many km?","Model car 1 : 20, real car 4 m. Model in cm?","1 cm shows 500 m. 2 km is how many cm?",
   "Drawing 1 : 25. 8 cm is how many m?","Map 1 cm : 10 km. 4.5 cm is?","Map 1 cm : 4 km. 18 km is how many cm?","Plan 1 : 50. A 3 m wall is how many cm?"]
GA=["6 km","10 km","15 km","6 cm","20 m","6 cm","3 m","1 km","20 cm","4 cm","2 m","45 km","4.5 cm","6 cm"]
R=["1 cm : 1 km as 1 : n","1 cm : 4 m as 1 : n","1 : 25 000. 6 cm is how many km?","1 : 50 000. 3.6 km is how many cm?","A 5 m by 4 m room on a 1 : 50 plan?","Model plane 1 : 72, wingspan 36 m. Model in cm?","1 : 200 000. 12 km is how many cm?","On a map 4 cm is 1 km. Scale as 1 : n?",
   "A model is 1 : 30. The model is 15 cm tall. Real height in m?","1 : 1 000 000 map. 5.4 cm is how many km?"]
RA=["1 : 100 000","1 : 400","1.5 km","7.2 cm","10 cm by 8 cm","50 cm","6 cm","1 : 25 000","4.5 m","54 km"]
K=["Towns are 7.5 cm apart on a 1 : 200 000 map. How long to drive between them at 50 km/h?","A garden plan is 1 cm : 2 m. The garden is 6 cm by 4 cm on the plan. Turf costs £5 per m². Find the cost for the whole garden.",
   "Which map shows more detail, 1 : 500 or 1 : 5000? Explain.","A 1 : 50 000 map shows a 4 cm walk. Jo walks at 5 km/h. How long does the walk take?","A real field is 120 m by 80 m. It is drawn 6 cm long. What is the scale, and how wide is the drawing?","Two maps show the same 6 km road. On map A it is 12 cm; on map B it is 3 cm. Which map has the larger scale? Write both as 1 : n."]
KA=["18 minutes (15 km)","£480 (12 m by 8 m)","1 : 500: each cm shows less real distance","24 minutes (2 km)","1 : 2000; 4 cm wide","Map A (1 : 50 000); B is 1 : 200 000"]
S["f-scale"]=dict(title="Scale drawings & maps",fs=13.5,pages=[[B("Good",G,GA,"Multiply to go from map to real life; divide to go back.","U257",cols=4),B("Great",R,RA,"Ratio scales.","U257",cols=3),B("Killer",K,KA,"Exam-style problems.","U257",cols=2,grow=1.1)]])
# ---------- Volume
G=[cq("Find the volume.",o.c1),cq("Volume of the cube?",o.c2),cq("Find the volume.",o.c3),"Cuboid 6 cm by 5 cm by 2 cm","Cube of side 10 cm","1 cm cubes in a 4 by 3 by 2 cm box?","Cuboid 8 m by 2 m by 5 m","Cube of volume 125 cm³: side?","Units of volume if lengths are in cm?","Cuboid 3 by 3 by 7 cm","Cuboid 2.5 by 4 by 10 cm","Cube of side 3 cm"]
GA=["30 cm³","64 cm³","60 cm³","60 cm³","1000 cm³","24","80 m³","5 cm","cm³","63 cm³","100 cm³","27 cm³"]
cv=round(math.pi*9*10,1)
R=["Prism: cross-section 12 cm², length 10 cm",cq("Triangular prism (base 6 cm, height 4 cm, length 10 cm)",o.TPR),"Cylinder: radius 3 cm, height 10 cm (1 d.p.)","Prism: cross-section 20 cm², length 6 cm","Cuboid volume 240 cm³, base 8 by 6 cm: height?","A 50 by 40 by 30 cm tank in litres",
   "Cylinder: diameter 10 cm, height 8 cm (1 d.p.)","Cube volume 64 cm³: surface area?","Cuboid 5 × 4 × 3 cm: surface area?"]
RA=["120 cm³","120 cm³",f"{cv} cm³","120 cm³","5 cm","60 litres",f"{round(math.pi*25*8,1)} cm³","96 cm²","94 cm²"]
K=["How many 2 cm cubes fit in a 10 by 8 by 6 cm box?","1.5 litres of water is poured into a tank with base 20 cm by 15 cm. How deep is the water?","A cylinder (radius 4 cm) holds 1 litre. Find its height (1 d.p.).","A cuboid box is 30 cm by 20 cm by 10 cm. How many 5 cm cubes fit inside? Fill the box with water: how many litres?",
   "A trough is a prism with a trapezium cross-section (parallel sides 40 cm and 60 cm, depth 25 cm) and length 2 m. How many litres does it hold?","Cube A has side 2 cm. Cube B has side 6 cm. How many times bigger is B’s volume?"]
assert 5*4*3==60 and 1500/300==5 and round(1000/(math.pi*16),1)==19.9 and 6*4*2==48 and (40+60)/2*25*200/1000==250
KA=["60","5 cm","19.9 cm","48 cubes; 6 litres","250 litres","27 times"]
S["f-volume"]=dict(title="Volume",fs=13,pages=[[B("Good",G,GA,"Volume of a cuboid = length × width × height.","U786",cols=3,grow=1.2),B("Great",R,RA,"Prisms and cylinders: area of cross-section × length. Surface area.","U174 U915",cols=3,grow=1.1),B("Killer",K,KA,"Exam-style problems.","U174",cols=2,grow=1.1)]])
# ---------- Speed
G=["100 km in 2 hours: speed?","60 miles in 1.5 hours: speed?","30 km/h for 3 hours: distance?","45 mph for 2 hours: distance?","120 km at 40 km/h: time?","200 miles at 50 mph: time?","6 km in 1 h 30 min: speed?","30 minutes at 60 km/h: distance?","15 minutes as a decimal of an hour","45 minutes as a decimal of an hour","Formula for speed","100 m in 20 s: speed in m/s?",
   "20 minutes at 90 km/h: distance?","24 km in 30 min: speed in km/h?"]
GA=["50 km/h","40 mph","90 km","90 miles","3 hours","4 hours","4 km/h","30 km","0.25","0.75","Speed = distance ÷ time","5 m/s","30 km","48 km/h"]
R=["135 km in 1 h 30 min: speed?","40 minutes at 48 km/h: distance?","25 km at 75 km/h: minutes?","08:15 to 10:45, 200 km: speed?","20 m/s in km/h","72 km/h in m/s","A 2.4 km walk at 4 km/h: minutes?","A snail moves 0.5 m in 2 minutes. Speed in cm/s?","350 miles in 5 h 50 min: speed?","42 km at 12 km/h: time in h and min?"]
RA=["90 km/h","32 km","20 minutes","80 km/h","72 km/h","20 m/s","36 minutes","0.42 cm/s (1 d.p. 0.4)","60 mph","3 h 30 min"]
RA[7]="≈ 0.42 cm/s"
K=["Sam drives 60 km at 30 km/h, then 60 km at 60 km/h. Find his average speed for the whole journey.","Jo runs 5 km in 25 minutes. Sam runs 8 km in 44 minutes. Who is faster?","A car travels at 50 mph for 2 h 15 min. How far does it go?","Two cars 150 km apart drive towards each other at 40 km/h and 35 km/h. When do they meet?",
   "A train averages 120 km/h for 2.5 hours, then 80 km/h for 45 minutes. Find the total distance.","Usain runs 100 m in 9.6 s. Find his speed in km/h (1 d.p.)."]
assert 120/3==40 and 5/25*60==12 and 50*2.25==112.5 and 150/75==2 and 120*2.5+80*0.75==360 and round(100/9.6*3.6,1)==37.5
KA=["40 km/h (not 45)","Jo (12 km/h against about 10.9 km/h)","112.5 miles","After 2 hours","360 km","37.5 km/h"]
S["f-speed"]=dict(title="Speed, distance & time",fs=13.5,pages=[[B("Good",G,GA,"Speed = distance ÷ time. Distance = speed × time. Time = distance ÷ speed.","U151",cols=4),B("Great",R,RA,"Hours and minutes, and changing units.","U151",cols=3),B("Killer",K,KA,"Exam-style problems.","U151",cols=2,grow=1.1)]])
