from fh import *
from decimal import Decimal as D
import math
S={}
cx,cy,r=95,78,56
def P(a): return (cx+r*math.cos(math.radians(a)),cy-r*math.sin(math.radians(a)))
A=P(50); C1,C2=P(205),P(325); T=P(130); td=(math.sin(math.radians(130)),math.cos(math.radians(130)))
t1=(T[0]-34*td[0],T[1]-34*td[1]); t2=(T[0]+34*td[0],T[1]+34*td[1])
def L(p,q,w=1.6): return f'<line x1="{p[0]:.1f}" y1="{p[1]:.1f}" x2="{q[0]:.1f}" y2="{q[1]:.1f}" stroke="#16181D" stroke-width="{w}"/>'
def tx(x,y,s): return f'<text x="{x:.1f}" y="{y:.1f}" font-family="Inter, sans-serif" font-size="14" font-weight="700" text-anchor="middle" fill="#16181D">{s}</text>'
CIRC=(f'<svg viewBox="0 0 190 150" width="100%" style="display: block; max-width: 160px; margin: 0 auto" role="img" aria-label="Circle with parts labelled A to D">'
      f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#16181D" stroke-width="1.6"/><circle cx="{cx}" cy="{cy}" r="2.2" fill="#16181D"/>'
      +L((cx,cy),A)+L((cx-r,cy),(cx+r,cy))+L(C1,C2)+L(t1,t2)
      +tx((cx+A[0])/2+10,(cy+A[1])/2+2,"A")+tx(cx-30,cy-6,"B")+tx((C1[0]+C2[0])/2,(C1[1]+C2[1])/2+16,"C")+tx(t1[0]-6,t1[1]+4,"D")+"</svg>")
G=["Name part A.","Name part B.","Name part C.","Name the line D.","Pentagon: how many sides?","Name a 6-sided shape.","Name an 8-sided shape.","Name the shape: 4 equal sides, all angles 90°.",
   "Lines of symmetry: square","Lines of symmetry: rectangle","Lines of symmetry: equilateral triangle","Lines of symmetry: isosceles triangle",
   "Lines of symmetry: regular hexagon","Order of rotational symmetry: square","Order of rotational symmetry: rectangle","Right angles in a rectangle?",
   "Name a triangle with 3 equal sides.","Name a triangle with exactly 2 equal sides.","Pairs of parallel sides in a rectangle?","Radius 5 cm. What is the diameter?"]
GA=["Radius","Diameter","Chord","Tangent","5","Hexagon","Octagon","Square","4","2","3","1","6","4","2","4","Equilateral","Isosceles","2","10 cm"]
R=["Which quadrilateral has exactly one pair of parallel sides?","Which quadrilateral has two pairs of equal sides next to each other, and no parallel sides?","Which quadrilateral has four equal sides but no right angles?",
   "A circle has diameter 12 cm. What is its radius?","A circle has radius 4.5 cm. What is its diameter?","What is the order of rotational symmetry of a regular pentagon?","How many lines of symmetry does a kite have?",
   "How many lines of symmetry does a parallelogram have?","Name a quadrilateral with rotational symmetry of order 2 and no lines of symmetry.","What is a triangle with no equal sides called?",
   "What is the region between two radii and an arc called?","What is part of the circumference called?"]
RA=["Trapezium","Kite","Rhombus","6 cm","9 cm","5","1","0","Parallelogram","Scalene","Sector","Arc"]
K=["Sam says every rectangle is a square. Is he right? Explain.","I am a quadrilateral. My diagonals cross at right angles and I have exactly one line of symmetry. What am I?","Name two different quadrilaterals that have 2 lines of symmetry and rotational symmetry of order 2.",
   "A shape has 5 lines of symmetry. What could it be?","A circle has radius 3.5 cm. What is the length of its longest chord?","Which has more lines of symmetry: a regular octagon or a circle? Explain."]
KA=["No: a square is a special rectangle, but most rectangles do not have 4 equal sides","Kite","Rectangle and rhombus","A regular pentagon","7 cm (the diameter)","The circle: it has infinitely many (the octagon has 8)"]
S["f-shapes"]=dict(title="2D shapes, circles & symmetry",cols=(4,3,2),fs=14,acols=(4,4,2),codes=("U121 U767","U121 U849","U849 U121"),pre={"G":CIRC},prew=200,split={"G":4},cols2={"G":4},grow=(1,1.1,1.1),
 ins=("Q1–4 use the circle. Then shapes and symmetry.","Quadrilaterals, circles and symmetry.","Reasoning."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# re-split: Q1–4 beside the circle in 2 columns
S["f-shapes"]["cols"]=(2,3,2); S["f-shapes"]["cols2"]={"G":4}; S["f-shapes"]["prew"]=180; S["f-shapes"]["fs"]=13.5
# ---------- Metric units
gu=[("3 cm","mm","30 mm"),("50 mm","cm","5 cm"),("4 m","cm","400 cm"),("250 cm","m","2.5 m"),("2 km","m","2000 m"),("3500 m","km","3.5 km"),("5 kg","g","5000 g"),("750 g","kg","0.75 kg"),
    ("3 litres","ml","3000 ml"),("1500 ml","litres","1.5 litres"),("6.5 cm","mm","65 mm"),("0.8 m","cm","80 cm"),("1.2 kg","g","1200 g"),("40 mm","cm","4 cm"),("7 m","mm","7000 mm"),("0.5 litres","ml","500 ml"),
    ("4.2 km","m","4200 m"),("600 cm","m","6 m"),("9000 g","kg","9 kg"),("2.5 litres","ml","2500 ml")]
G=[f"Change {a} to {b}" for a,b,_ in gu]; GA=[c for *_,c in gu]
R=["Change 0.35 m to mm","Change 2.04 km to m","Change 85 g to kg","Change 4.5 litres to ml","How many kg are in 1 tonne?","Change 3.2 tonnes to kg","Put in order, smallest first: 1.2 m, 125 cm, 1150 mm",
   "Work out 0.5 km + 350 m. Give your answer in metres.","Work out 2.5 kg − 800 g. Give your answer in grams.","Work out 1.5 litres + 250 ml, in ml.","How many mm² are in 1 cm²?","A 2-litre bottle fills cups of 250 ml. How many cups?"]
RA=["350 mm","2040 m","0.085 kg","4500 ml","1000 kg","3200 kg","1150 mm, 1.2 m, 125 cm","850 m","1700 g","1750 ml","100 mm²","8 cups"]
K=["A recipe needs 350 g of butter. Butter is sold in 250 g blocks. How many blocks must be bought?","A rope 5 m long is cut into 8 equal pieces. How long is each piece, in cm?","Jo walks 1.8 km to school and back each day for 5 days. How far does she walk in total, in km?",
   "A jug holds 1.2 litres. How many 150 ml glasses can it fill?","A box holds 24 tins. Each tin has a mass of 410 g. Find the total mass in kg.","Which is heavier: 3 bags of 750 g, or 2 bags of 1.2 kg? By how much?"]
assert D(500)/8==D("62.5") and D("1.8")*2*5==18 and 1200/150==8 and D(24*410)/1000==D("9.84") and 2*D("1.2")-3*D("0.75")==D("0.15")
KA=["2 blocks","62.5 cm","18 km","8 glasses","9.84 kg","2 bags of 1.2 kg, by 150 g"]
S["f-units"]=dict(title="Metric units",cols=(4,3,2),fs=14,acols=(5,4,2),codes=("U388","U388","U388"),grow=(1,1.1,1.1),
 ins=("1 cm = 10 mm, 1 m = 100 cm, 1 km = 1000 m, 1 kg = 1000 g, 1 litre = 1000 ml.","Harder conversions and calculations.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Time
G=["Write 3:45 pm in 24-hour time.","Write 17:20 in 12-hour time.","Write 09:05 in 12-hour time.","Write 11:30 pm in 24-hour time.","How many minutes are in 2 hours?","How many hours are in 3 days?",
   "How many minutes are in 1½ hours?","Write 150 minutes in hours and minutes.","What time is 40 minutes after 10:35?","What time is 25 minutes before 14:10?","How long is it from 09:15 to 11:45?","How long is it from 14:50 to 16:20?",
   "How many days are in a leap year?","How many seconds are in 3 minutes?","A film starts at 7:40 pm and lasts 1 hour 55 minutes. When does it end?","How many weeks are in a year?"]
GA=["15:45","5:20 pm","9:05 am","23:30","120","72","90","2 hours 30 minutes","11:15","13:45","2 hours 30 minutes","1 hour 30 minutes","366","180","9:35 pm","52"]
TT=tbl(["Leeds","Bradford","Halifax","Hebden"],[["08:15","08:40","09:05","09:30"],["09:45","10:10","10:35","11:00"],["11:20","11:45","12:10","12:35"]],fs=12.5)
TT='<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12.5px; font-weight: 600">Bus timetable (each row is one bus)</p>'+TT+"</div>"
R=["How long does the bus take from Leeds to Hebden?","Sam must be in Halifax by 11:00. What is the latest bus he can catch from Leeds?","Ali gets to Bradford at 10:00. How long does he wait for the next bus?","A bus reaches Hebden at 12:35. When did it leave Bradford?",
   "How long is it from 23:40 to 01:15?","Write 3.5 hours in hours and minutes.","Write 0.25 hours in minutes.","Write 2 hours 45 minutes as a decimal number of hours.",
   "A shift is 08:30 to 17:15 with a 45-minute lunch. How long is the working time?","A train leaves at 22:50 and takes 2 hours 25 minutes. When does it arrive?","School starts at 08:50. There are 4 lessons of 55 minutes and 2 breaks of 15 minutes. When does the last lesson end?","How many minutes are in a week?"]
RA=["1 hour 15 minutes","09:45","10 minutes","11:45","1 hour 35 minutes","3 hours 30 minutes","15 minutes","2.75 hours","8 hours","01:15","13:00","10 080"]
K=["A clock gains 3 minutes every hour. It is set right at 9 am. What time does it show at 5 pm?","Kim runs 400 m in 1 minute 20 seconds. At the same speed, how long does she take to run 3 km?",
   "A plane leaves London at 14:25 UK time. The flight takes 7 hours 50 minutes. New York is 5 hours behind the UK. What is the local time when it lands?","A train leaves at 08:12 and arrives at 10:03. How long is the journey?",
   "Tom works 7 hours 45 minutes a day for 5 days. He is paid £12 an hour. How much does he earn?","Is 1000 minutes more or less than 16 hours? By how much?"]
assert 3000/400*80==600 and D("7.75")*5*12==465 and 16*60-1000==-40
KA=["5:24 pm","10 minutes","17:15","1 hour 51 minutes","£465","More, by 40 minutes"]
S["f-time"]=dict(title="Time & timetables",cols=(4,2,2),fs=13.5,acols=(4,3,2),codes=("U902","U902","U902"),pre={"R":TT},prew=280,split={"R":4},cols2={"R":3},grow=(1,1.3,1.1),
 ins=("12- and 24-hour clock, converting units of time, and durations.","Q17–20 use the timetable. Then harder time problems.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
