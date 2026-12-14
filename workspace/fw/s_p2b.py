from fh import *
from geo import motion, cuboid, triprism, cylinder
from fractions import Fraction as Q
from decimal import Decimal as D
import math
S={}
cap=lambda t,s: f'<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">{t}</p>{s}</div>'
mn=lambda v: str(v).replace("-","−")
cc=lambda x,y: f"({mn(x)}, {mn(y)})"
# ---------- Coordinates
PTS=[(3,2,"A"),(-2,4,"B"),(-4,-3,"C"),(2,-1,"D"),(0,3,"E"),(-3,0,"F"),(4,-4,"G"),(1,1,"H")]
PL=plane(-5,5,-5,5,u=27,pts=PTS,label="Grid with points A to H")
G=[f"Write the coordinates of {l}." for *_,l in PTS]+["Which point is on the x-axis?","Which point is on the y-axis?","Which point is at (−4, −3)?","Name the two points with a positive x and a negative y."]
GA=[cc(x,y) for x,y,_ in PTS]+["F","E","C","D and G"]
mid=lambda p,q:(Q(p[0]+q[0],2),Q(p[1]+q[1],2))
def cq_(p): return cc(*[(str(float(v)) if v.denominator!=1 else str(v)) for v in p])
R=["Find the midpoint of (2, 4) and (6, 8).","Find the midpoint of (−2, 1) and (4, 5).","Find the midpoint of (0, −3) and (5, 2).","Find the midpoint of A and C on the grid.",
   "A square has corners at (1, 1), (4, 1) and (4, 4). Find the fourth corner.","A rectangle has corners at (−2, −1), (3, −1) and (3, 2). Find the fourth corner.","How far apart are (2, 3) and (2, 9)?","The points (1, 2), (3, 4), (5, 6) continue the pattern. What is the next point?"]
RA=[cq_(mid((2,4),(6,8))),cq_(mid((-2,1),(4,5))),cq_(mid((0,-3),(5,2))),cq_(mid((3,2),(-4,-3))),"(1, 4)","(−2, 2)","6 units","(7, 8)"]
RA=[r.replace("-","−") for r in RA]
K=["M (3, 5) is the midpoint of PQ. P is (1, 2). Find Q.","ABCD is a parallelogram. A (0, 0), B (4, 0), C (6, 3). Find D.","Where do the lines x = 3 and y = −2 cross?","(a, 4) is the midpoint of (2, b) and (8, 10). Find a and b."]
KA=["(5, 8)","(2, 3)","(3, −2)","a = 5, b = −2"]
S["f-coords"]=dict(title="Coordinates & midpoints",cols=(2,2,2),fs=14,acols=(4,4,2),codes=("U789","U933 U789","U933"),pre={"G":PL},prew=320,grow=(1.6,1,1),
 ins=("Q1–12 use the grid. Write coordinates as (x, y): across, then up.","Midpoints and missing corners.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Straight-line graphs
LP=plane(-4,4,-4,4,u=22,lines=[(2,-4,2,4,"a"),(-4,-1,4,-1,"b"),(-4,-4,4,4,"c"),(-4,4,4,-4,"d")],label="Grid with lines a to d")
G=["Write the equation of line a.","Write the equation of line b.","Write the equation of line c.","Write the equation of line d.",
   "y = 2x + 1. Find y when x = 0, 1, 2 and 3.","y = x + 3. Find y when x = −1, 0, 1 and 2.","y = 3x − 1. Find y when x = 0, 1 and 2.","y = 10 − x. Find y when x = 0, 1, 2 and 3.",
   "Does (2, 5) lie on y = 2x + 1?","Does (3, 4) lie on y = x + 3?","Write the equation of the x-axis.","Is y = 4 a horizontal or a vertical line?","Write the gradient of y = 5x + 2.","Write the y-intercept of y = 5x + 2."]
GA=["x = 2","y = −1","y = x","y = −x","1, 3, 5, 7","2, 3, 4, 5","−1, 2, 5","10, 9, 8, 7","Yes","No (it would be 6)","y = 0","Horizontal","5","2"]
R=["Write the gradient and y-intercept of y = −2x + 5.","Write the gradient and y-intercept of y = 4 − 3x.","Find the gradient of the line through (1, 3) and (3, 7).","Find the gradient of the line through (0, 5) and (2, 1).",
   "Which two lines are parallel? y = 3x + 1, y = 2x + 3, y = 3x − 4","Write the equation of the line with gradient 4 and y-intercept −1.","Write the equation of the line parallel to y = 5x through (0, 2).","Where does y = 2x − 6 cross the x-axis?"]
RA=["Gradient −2, intercept 5","Gradient −3, intercept 4","2","−2","y = 3x + 1 and y = 3x − 4","y = 4x − 1","y = 5x + 2","(3, 0)"]
K=["Find the equation of the line through (1, 5) and (3, 9).","Find the equation of the line through (2, 1) and (4, −3).","Find the equation of the line parallel to y = 3x − 2 that goes through (2, 10).","Does the line y = 4x − 7 pass through (3, 5)? Show how you know."]
assert 2*1+3==5 and 2*3+3==9 and -2*2+5==1 and -2*4+5==-3 and 3*2+4==10 and 4*3-7==5
KA=["y = 2x + 3","y = −2x + 5","y = 3x + 4","Yes: 4 × 3 − 7 = 5"]
S["f-lines"]=dict(title="Straight-line graphs",cols=(2,2,2),fs=14,acols=(4,4,2),codes=("U741","U315 U669","U669 U377"),pre={"G":LP},prew=230,split={"G":4},cols2={"G":3},grow=(1.4,1,1),
 ins=("Q1–4 use the grid. Then tables of values, and y = mx + c.","Gradients and equations.","Find the equation."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
S["f-lines"]["cols"]=(1,2,2)
# ---------- Real-life graphs
CONV=motion([(0,0),(50,80)],50,10,5,80,20,10,"Miles","Kilometres",W=250,H=180,title="Miles and kilometres")
DT=motion([(0,0),(30,15),(60,15),(120,0)],120,30,10,20,5,1,"Time (minutes after 10 am)","Distance from home (km)",W=250,H=180,title="Kim’s bike ride")
G=["Change 10 miles to km.","Change 25 miles to km.","Change 40 km to miles.","Change 72 km to miles.","Change 50 miles to km.",
   "How far from home was Kim at 10:30?","How long did Kim stop for?","What time did Kim get home?","How far did Kim travel altogether?","Was Kim faster going out or coming back? How can you tell?"]
GA=["16 km","40 km","25 miles","45 miles","80 km","15 km","30 minutes","12 noon","30 km","Going out: that line is steeper"]
R=["Find Kim’s speed on the way out, in km/h.","Find Kim’s speed on the way back, in km/h.","Use the conversion graph to change 200 miles to km.","Is 100 km more or less than 60 miles? Show how you know.",
   "A plumber charges £30 plus £20 an hour. On a graph of cost against hours, what does the gradient mean?","On that graph, what does the point where the line meets the cost axis mean?"]
RA=["30 km/h","15 km/h","320 km","More: 60 miles = 96 km","£20 per hour (the hourly rate)","The £30 fixed (call-out) charge"]
K=["Phone plan A costs £10 a month plus 5p a minute. Plan B costs 15p a minute. For how many minutes do they cost the same?","Kim sets off again at 12:00 at 20 km/h. How far from home is she at 12:45?",
   "A tank holds 400 litres. It empties at a steady 25 litres a minute. How long until it is empty? What would the graph look like?","Why does the conversion graph go through (0, 0), but the plumber’s graph does not?"]
KA=["100 minutes","15 km","16 minutes; a straight line sloping down to 0 at 16 minutes","0 miles is 0 km; the plumber charges £30 even for 0 hours"]
S["f-realgraph"]=dict(title="Real-life graphs",cols=(2,2,2),fs=13.5,acols=(4,3,2),codes=("U652 U914","U914 U462","U462 U652"),pre={"G":CONV+'<div style="height: 8px"></div>'+DT},prew=260,grow=(1.8,1,1),
 ins=("Q1–5 use the conversion graph. Q6–10 use the bike ride.","Speeds and meaning.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Transformations
TA=[(1,1),(4,1),(1,3)]
tr=lambda f:[f(*p) for p in TA]
TP=plane(-6,6,-5,5,u=25,polys=[(TA,"A","#C9D8EE"),(tr(lambda x,y:(x-6,y+2)),"B","#FFFFFF"),(tr(lambda x,y:(x,-y)),"C","#FFFFFF"),(tr(lambda x,y:(-x,y)),"D","#FFFFFF"),(tr(lambda x,y:(-x,-y)),"E","#FFFFFF")],label="Triangles A to E on a grid")
G=["Describe the transformation that maps A onto B.","Describe the transformation that maps A onto D.","Describe the transformation that maps A onto C.","Describe the transformation that maps A onto E.",
   "What does the vector "+Fr("3","−2")+" mean?","Translate the point (2, 5) by "+Fr("4","−1")+".","Reflect (3, 2) in the y-axis.","Reflect (3, 2) in the x-axis."]
GA=["Translation by "+Fr("−6","2"),"Reflection in the y-axis","Reflection in the x-axis","Rotation 180° about (0, 0)","3 right, 2 down","(6, 4)","(−3, 2)","(3, −2)"]
G[4]="What does the vector <span style='display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; border-left: 1.4px solid; border-right: 1.4px solid; border-radius: 6px; padding: 0 4px; line-height: 1.1; font-size: 0.9em'><span>3</span><span>−2</span></span> mean?"
vec=lambda a,b: f"<span style='display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; border-left: 1.4px solid; border-right: 1.4px solid; border-radius: 6px; padding: 0 4px; line-height: 1.1; font-size: 0.9em'><span>{a}</span><span>{b}</span></span>"
G[5]="Translate the point (2, 5) by "+vec(4,"−1")+"."; GA[0]="Translation by "+vec("−6",2)
R=["Rotate (2, 1) 90° clockwise about (0, 0). Where does it go?","A 2 cm by 3 cm rectangle is enlarged by scale factor 3. What size is it now?","A shape is enlarged by scale factor 2. A side of 5 cm becomes what?",
   "Square P has side 4 cm. Square Q has side 10 cm. What is the scale factor from P to Q?","Describe the single transformation that maps D onto C.","Describe the transformation that maps B onto A."]
RA=["(1, −2)","6 cm by 9 cm","10 cm","2.5","Rotation 180° about (0, 0)","Translation by "+vec(6,"−2")]
K=["Triangle A is reflected in the line x = 5. Where does the corner (4, 1) go?","The point (3, 4) is rotated 90° anticlockwise about (0, 0). Where does it go?","Triangle A is enlarged by scale factor 2, centre (0, 0). Write the new corners.","Which transformations keep a shape the same size?"]
KA=["(6, 1)","(−4, 3)","(2, 2), (8, 2), (2, 6)","Translation, reflection and rotation (not enlargement)"]
S["f-transform"]=dict(title="Transformations",cols=(2,2,2),fs=13.5,acols=(3,2,2),codes=("U196 U799","U696 U519","U519 U696"),pre={"G":TP},prew=360,grow=(1.6,1,1),
 ins=("Q1–4 use the grid. Describe fully.","Rotations and enlargements.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Pie charts
def pie(parts,R_=88,W=230,H=190):
    cx,cy=W/2,H/2; a0=-90; b=""; cols=["#9FB7D9","#F2D7A0","#BFE0C3","#F0B8B0","#D9CBEA"]
    for i,(lab,ang) in enumerate(parts):
        a1=a0+ang; r0,r1=math.radians(a0),math.radians(a1); lg=1 if ang>180 else 0
        b+=f'<path d="M{cx} {cy} L{cx+R_*math.cos(r0):.1f} {cy+R_*math.sin(r0):.1f} A{R_} {R_} 0 {lg} 1 {cx+R_*math.cos(r1):.1f} {cy+R_*math.sin(r1):.1f} Z" fill="{cols[i]}" stroke="#16181D" stroke-width="1.2"/>'
        m=math.radians((a0+a1)/2); b+=f'<text x="{cx+R_*0.6*math.cos(m):.1f}" y="{cy+R_*0.6*math.sin(m)+4:.1f}" font-family="Inter, sans-serif" font-size="11" text-anchor="middle" fill="#16181D">{lab}</text>'
        b+=f'<text x="{cx+R_*0.6*math.cos(m):.1f}" y="{cy+R_*0.6*math.sin(m)+16:.1f}" font-family="Inter, sans-serif" font-size="10" text-anchor="middle" fill="#16181D">{ang}°</text>'
        a0=a1
    return f'<svg viewBox="0 0 {W} {H}" width="100%" style="display: block; max-width: {W}px; margin: 0 auto" role="img" aria-label="Pie chart">{b}</svg>'
PIE=cap("Favourite sport of 24 students",pie([("Football",180),("Rugby",90),("Tennis",60),("Golf",30)]))
G=["What fraction chose football?","How many chose football?","How many chose rugby?","How many chose tennis?","How many chose golf?","What angle stands for one student?",
   "A pie chart shows 36 people. What angle is one person?","A pie chart shows 60 people. What angle is one person?","A pie chart shows 90 people. What angle is one person?","A pie chart shows 120 people. What angle is one person?"]
GA=[Fr(1,2),"12","6","4","2","15°","10°","6°","4°","3°"]
PT=tbl(["Pet","Dog","Cat","Fish","None"],[["Frequency","15","10","5","6"]],fs=12)
R=["36 people were asked about pets: "+PT+" Find the angle for dog.","Find the angle for cat.","Find the angle for fish.","Find the angle for none.","A sector of 72° stands for what fraction of the pie?","A pie chart shows 200 people. A sector is 90°. How many people is that?"]
RA=["150°","100°","50°","60°",Fr(72,360)+" = "+Fr(1,5),"50"]
K=["School A has 300 students: football is 120°. School B has 600 students: football is 72°. Which school has more football fans?","A sector of 135° stands for 45 people. How many people are in the whole pie chart?",
   "Sam says the 90° sectors in two different pie charts must stand for the same number of people. Explain why he could be wrong.","In a pie chart, walking is 3 times the bus sector, and car is 80°. Bus and walking make the rest. Find the bus angle."]
KA=["School B (120 against 100)","120","It depends on the total in each pie chart","70° (4 parts = 280°)"]
S["f-pie"]=dict(title="Pie charts",cols=(2,2,2),fs=14,acols=(4,3,2),codes=("U508","U172 U508","U172"),pre={"G":PIE},prew=250,grow=(1.4,1.1,1),
 ins=("Q1–6 use the pie chart. A full turn is 360°.","Working out angles.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Scale drawings & maps
G=["A map scale is 1 cm : 2 km. What is 3 cm on the map in real life?","Same map: 5 cm on the map is how far?","Same map: 7.5 cm on the map is how far?","Same map: how many cm is 12 km?","A drawing is 1 cm : 5 m. What does 4 cm show?","Same drawing: how many cm for 30 m?",
   "A plan has scale 1 : 100. 3 cm on the plan is how many metres?","A map is 1 : 50 000. 2 cm on the map is how many km?","A model car is 1 : 20. The real car is 4 m long. How long is the model, in cm?","1 cm shows 500 m. How many cm show 2 km?",
   "A drawing is 1 : 25. A line is 8 cm. How long is it in real life, in metres?","A map is 1 cm : 10 km. Two towns are 4.5 cm apart. How far is that?"]
GA=["6 km","10 km","15 km","6 cm","20 m","6 cm","3 m","1 km","20 cm","4 cm","2 m","45 km"]
R=["Write 1 cm : 1 km as a ratio 1 : n.","Write 1 cm : 4 m as a ratio 1 : n.","A map is 1 : 25 000. 6 cm on the map is how many km?","A map is 1 : 50 000. A real distance is 3.6 km. How many cm on the map?",
   "A room is 5 m by 4 m. Draw it on a plan of 1 : 50. What size is it on the plan?","A model plane is 1 : 72. The real wingspan is 36 m. Find the model wingspan in cm."]
RA=["1 : 100 000","1 : 400","1.5 km","7.2 cm","10 cm by 8 cm","50 cm"]
K=["Two towns are 7.5 cm apart on a 1 : 200 000 map. How long does it take to drive between them at 50 km/h?","A garden plan is 1 cm : 2 m. On the plan the garden is 6 cm by 4 cm. Turf costs £5 per m². Find the cost of turf for the whole garden.",
   "Which map shows more detail, 1 : 500 or 1 : 5000? Explain.","On a map 4 cm stands for 1 km. Write the scale as 1 : n."]
assert D("7.5")*200000/100000==15 and 15/50*60==18 and 12*8*5==480
KA=["18 minutes (15 km)","£480 (12 m by 8 m = 96 m²)","1 : 500: each cm shows less real distance","1 : 25 000"]
S["f-scale"]=dict(title="Scale drawings & maps",cols=(3,2,2),fs=14,acols=(4,3,2),codes=("U257","U257","U257"),grow=(1,1,1),
 ins=("Multiply to go from map to real life; divide to go back.","Ratio scales.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Volume
c1=cuboid(5,3,2,edge_labels=[("A","B","5 cm","out"),("B","C","3 cm","out"),("B","F","2 cm","out")],W=170,H=120,names=False)
c2=cuboid(4,4,4,edge_labels=[("A","B","4 cm","out")],W=150,H=120,names=False)
c3=cuboid(10,2,3,edge_labels=[("A","B","10 cm","out"),("B","C","2 cm","out"),("B","F","3 cm","out")],W=190,H=110,names=False)
G=[cq("Find the volume.",c1),cq("Find the volume of the cube.",c2),cq("Find the volume.",c3),"A cuboid is 6 cm by 5 cm by 2 cm. Find its volume.","A cube has sides of 10 cm. Find its volume.",
   "How many 1 cm cubes fit in a box 4 cm by 3 cm by 2 cm?","A cuboid is 8 m by 2 m by 5 m. Find its volume.","A cube has a volume of 125 cm³. How long is each side?","What are the units of volume if lengths are in cm?","A cuboid is 3 cm by 3 cm by 7 cm. Find its volume."]
GA=["30 cm³","64 cm³","60 cm³","60 cm³","1000 cm³","24","80 m³","5 cm","cm³","63 cm³"]
TPR=triprism("6 cm","4 cm","10 cm")
cv=round(math.pi*9*10,1)
R=["A prism has cross-section area 12 cm² and length 10 cm. Find its volume.",cq("Find the volume of the triangular prism (base 6 cm, height 4 cm, length 10 cm).",TPR),"A cylinder has radius 3 cm and height 10 cm. Find its volume to 1 decimal place.",
   "A prism has an L-shaped cross-section of area 20 cm² and length 6 cm. Find its volume.","A cuboid is 2.5 cm by 4 cm by 6 cm. Find its volume.","A cuboid has volume 240 cm³. Its base is 8 cm by 6 cm. Find its height."]
RA=["120 cm³","120 cm³",f"{cv} cm³","120 cm³","60 cm³","5 cm"]
K=["How many 2 cm cubes fit in a box 10 cm by 8 cm by 6 cm?","A tank is 50 cm by 40 cm by 30 cm. How many litres does it hold? (1 litre = 1000 cm³)","1.5 litres of water is poured into a tank with base 20 cm by 15 cm. How deep is the water?","A cube has volume 64 cm³. Find its surface area."]
assert 5*4*3==60 and 50*40*30==60000 and 1500/(20*15)==5 and 6*16==96
KA=["60","60 litres","5 cm","96 cm²"]
S["f-volume"]=dict(title="Volume",cols=(3,2,2),fs=14,acols=(5,3,2),codes=("U786","U174 U915","U174"),grow=(1.6,1.2,1),
 ins=("Volume of a cuboid = length × width × height.","Prisms and cylinders: area of cross-section × length.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Speed
G=["A car travels 100 km in 2 hours. Find its speed.","A cyclist goes 60 miles in 1.5 hours. Find the speed.","Travel at 30 km/h for 3 hours. How far?","Travel at 45 mph for 2 hours. How far?","How long does 120 km take at 40 km/h?","How long does 200 miles take at 50 mph?",
   "Jo walks 6 km in 1 hour 30 minutes. Find her speed.","How far do you go in 30 minutes at 60 km/h?","Write 15 minutes as a decimal of an hour.","Write 45 minutes as a decimal of an hour.","Write the formula for speed.","A runner covers 100 m in 20 seconds. Find the speed in m/s."]
GA=["50 km/h","40 mph","90 km","90 miles","3 hours","4 hours","4 km/h","30 km","0.25","0.75","Speed = distance ÷ time","5 m/s"]
R=["A train goes 135 km in 1 hour 30 minutes. Find its speed.","How far do you travel in 40 minutes at 48 km/h?","How many minutes does 25 km take at 75 km/h?","A train leaves at 08:15 and arrives at 10:45. It travels 200 km. Find its speed.","Change 20 m/s to km/h.","Change 72 km/h to m/s."]
RA=["90 km/h","32 km","20 minutes","80 km/h","72 km/h","20 m/s"]
K=["Sam drives 60 km at 30 km/h, then 60 km at 60 km/h. Find his average speed for the whole journey.","Jo runs 5 km in 25 minutes. Sam runs 8 km in 44 minutes. Who is faster?","A car travels at 50 mph for 2 hours 15 minutes. How far does it go?","Two cars are 150 km apart. They drive towards each other at 40 km/h and 35 km/h. How long until they meet?"]
assert 120/3==40 and 5/25*60==12 and 8/44*60<12 and 50*2.25==112.5 and 150/75==2
KA=["40 km/h (not 45)","Jo (12 km/h against about 10.9 km/h)","112.5 miles","2 hours"]
S["f-speed"]=dict(title="Speed, distance & time",cols=(3,2,2),fs=14,acols=(4,3,2),codes=("U151","U151","U151"),grow=(1,1,1),
 ins=("Speed = distance ÷ time. Distance = speed × time. Time = distance ÷ speed.","Hours and minutes, and changing units.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
