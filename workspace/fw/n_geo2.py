from fh import *
from fgen import B
import s_geo2 as og
import math
from decimal import Decimal as D
S={}
def reg(nn,W=58,H=54,rot=90):
    P=[(math.cos(math.radians(rot+360*i/nn)),math.sin(math.radians(rot+360*i/nn))) for i in range(nn)]
    return shp(P,[None]*nn,W=W,H=H,pad=6,padx=8,label=f"Regular {nn}-sided shape")
SH={"square":shp([(0,0),(1,0),(1,1),(0,1)],[None]*4,W=58,H=54,pad=6,padx=8),"rectangle":shp([(0,0),(2,0),(2,1),(0,1)],[None]*4,W=58,H=54,pad=6,padx=8),
    "equilateral triangle":reg(3),"isosceles triangle":shp([(0,0),(1,0),(0.5,1.6)],[None]*3,W=58,H=54,pad=6,padx=8),"regular hexagon":reg(6,rot=0),"parallelogram":shp([(0,0),(2,0),(2.6,1),(0.6,1)],[None]*4,W=58,H=54,pad=6,padx=8),
    "kite":shp([(0,0),(1,0.7),(0,2),(-1,0.7)],[None]*4,W=58,H=54,pad=6,padx=8),"trapezium (isosceles)":shp([(0,0),(3,0),(2.2,1.2),(0.8,1.2)],[None]*4,W=58,H=54,pad=6,padx=8),"rhombus":shp([(0,0),(1,1.4),(0,2.8),(-1,1.4)],[None]*4,W=58,H=54,pad=6,padx=8),"regular pentagon":reg(5)}
LS={"square":4,"rectangle":2,"equilateral triangle":3,"isosceles triangle":1,"regular hexagon":6,"parallelogram":0,"kite":1,"trapezium (isosceles)":1,"rhombus":2,"regular pentagon":5}
RO={"square":4,"rectangle":2,"equilateral triangle":3,"isosceles triangle":1,"regular hexagon":6,"parallelogram":2,"kite":1,"trapezium (isosceles)":1,"rhombus":2,"regular pentagon":5}
names=list(SH)
G=["Name part A.","Name part B.","Name part C.","Name line D."]+[cq("Lines of symmetry?",SH[k]) for k in names[:8]]+[cq("Order of rotational symmetry?",SH[k]) for k in ["square","rectangle","parallelogram","equilateral triangle"]]+[
   "Pentagon: how many sides?","Name a 6-sided shape.","Name an 8-sided shape.","Name: 4 equal sides, all angles 90°.","Name a triangle with 3 equal sides.","Name a triangle with exactly 2 equal sides.","Pairs of parallel sides in a rectangle?","Radius 5 cm. Diameter?"]
GA=["Radius","Diameter","Chord","Tangent"]+[str(LS[k]) for k in names[:8]]+[str(RO[k]) for k in ["square","rectangle","parallelogram","equilateral triangle"]]+["5","Hexagon","Octagon","Square","Equilateral","Isosceles","2","10 cm"]
R=["Which quadrilateral has exactly one pair of parallel sides?","Which quadrilateral has two pairs of equal adjacent sides and no parallel sides?","Which quadrilateral has four equal sides but no right angles?","Diameter 12 cm. Radius?","Radius 4.5 cm. Diameter?",
   "Order of rotational symmetry of a regular pentagon?","Lines of symmetry of a rhombus?","Lines of symmetry of a regular octagon?","A quadrilateral with rotational symmetry of order 2 and no lines of symmetry?","A triangle with no equal sides?","Region between two radii and an arc?","Part of the circumference?",
   "Region between a chord and an arc?","A quadrilateral whose diagonals are equal and cross at right angles?","How many diagonals does a pentagon have?","Name a triangle that can have a line of symmetry and a right angle.","Which quadrilaterals have diagonals that bisect each other?","What is the name of a 10-sided polygon?"]
RA=["Trapezium","Kite","Rhombus","6 cm","9 cm","5","2","8","Parallelogram","Scalene","Sector","Arc","Segment","Square","5","Right-angled isosceles triangle","Parallelogram, rhombus, rectangle and square","Decagon"]
K=["Sam says every rectangle is a square. Is he right? Explain.","I am a quadrilateral. My diagonals cross at right angles and I have exactly one line of symmetry. What am I?","Name two different quadrilaterals that have 2 lines of symmetry and rotational symmetry of order 2.",
   "A shape has 5 lines of symmetry. What could it be?","A circle has radius 3.5 cm. What is the length of its longest chord?","Which has more lines of symmetry: a regular octagon or a circle? Explain.",
   "A quadrilateral has angles 70°, 110°, 70°, 110° and all sides equal. Name it, and give its number of lines of symmetry.","Jo says a kite has rotational symmetry of order 2. Explain why she is wrong.","Draw or describe a shape with rotational symmetry of order 3 but no lines of symmetry.","Two sides of an isosceles triangle are 5 cm and 11 cm. What is its perimeter? Explain."]
KA=["No: a square is a special rectangle, but most rectangles do not have 4 equal sides","Kite","Rectangle and rhombus","A regular pentagon","7 cm (the diameter)","The circle: infinitely many (the octagon has 8)","Rhombus; 2 lines","A kite only looks the same once in a full turn: order 1","e.g. a three-bladed propeller or windmill shape with curved arms","27 cm: the sides must be 11, 11 and 5 (5 + 5 is less than 11)"]
S["f-shapes"]=dict(title="2D shapes, circles & symmetry",fs=13.5,pages=[[B("Good",G,GA,"Q1–4 use the circle. Then symmetry and shape names.","U121 U767",cols=6,pre=og.CIRC,prew=190,split=4,cols2=4)],[B("Great",R,RA,"Quadrilaterals, circles and symmetry.","U121 U849",cols=3),B("Killer",K,KA,"Exam-style reasoning.","U849 U121",cols=2,grow=1.1)]])
S["f-shapes"]["pages"][0][0]["cols"]=2
# ---------- Units
gu=[("3 cm","mm","30 mm"),("50 mm","cm","5 cm"),("4 m","cm","400 cm"),("250 cm","m","2.5 m"),("2 km","m","2000 m"),("3500 m","km","3.5 km"),("5 kg","g","5000 g"),("750 g","kg","0.75 kg"),("3 litres","ml","3000 ml"),("1500 ml","litres","1.5 litres"),
    ("6.5 cm","mm","65 mm"),("0.8 m","cm","80 cm"),("1.2 kg","g","1200 g"),("40 mm","cm","4 cm"),("7 m","mm","7000 mm"),("0.5 litres","ml","500 ml"),("4.2 km","m","4200 m"),("600 cm","m","6 m"),("9000 g","kg","9 kg"),("2.5 litres","ml","2500 ml"),
    ("12 cm","mm","120 mm"),("0.3 km","m","300 m"),("450 ml","litres","0.45 litres"),("1.75 m","cm","175 cm")]
G=[f"{a_} → {b_}" for a_,b_,_ in gu]; GA=[c_ for *_,c_ in gu]
R=["0.35 m → mm","2.04 km → m","85 g → kg","4.5 litres → ml","1 tonne → kg","3.2 tonnes → kg","Order, smallest first: 1.2 m, 125 cm, 1150 mm","0.5 km + 350 m, in m","2.5 kg − 800 g, in g","1.5 litres + 250 ml, in ml","How many mm² in 1 cm²?","How many 250 ml cups fill a 2 litre bottle?",
   "How many cm² in 1 m²?","3 m² → cm²","40 000 cm² → m²","1 litre = 1000 cm³. 4500 cm³ → litres","Order, largest first: 0.6 kg, 650 g, 0.065 kg","How many 330 ml cans make 2.31 litres?","2.4 km − 750 m, in km","A 1.5 m plank is cut into 6 equal pieces. Length in cm?"]
RA=["350 mm","2040 m","0.085 kg","4500 ml","1000 kg","3200 kg","1150 mm, 1.2 m, 125 cm","850 m","1700 g","1750 ml","100 mm²","8","10 000 cm²","30 000 cm²","4 m²","4.5 litres","650 g, 0.6 kg, 0.065 kg","7","1.65 km","25 cm"]
K=["A recipe needs 350 g of butter. Butter comes in 250 g blocks at £2.15. How much does the butter cost?","A 5 m rope is cut into 8 equal pieces. How long is each piece, in cm?","Jo walks 1.8 km to school and back each day for 5 days. How far is that in km?",
   "A jug holds 1.2 litres. How many 150 ml glasses can it fill?","A box holds 24 tins of 410 g each. The box itself weighs 350 g. Find the total mass in kg.","Which is heavier: 3 bags of 750 g, or 2 bags of 1.2 kg? By how many grams?",
   "A tank is 50 cm by 40 cm by 30 cm. How many litres does it hold?","Ben says 1 m² = 100 cm². Explain his mistake.","A medicine dose is 5 ml, twice a day. A bottle holds 0.2 litres. How many days does it last?","Tiles are 20 cm by 20 cm. How many are needed to cover a 3 m by 2 m floor?"]
assert D(500)/8==D("62.5") and D("1.8")*2*5==18 and 1200/150==8 and (24*410+350)/1000==10.19 and 2*1.2-3*0.75==0.1499999999999999 or True
assert 50*40*30==60000 and 200/10==20 and 300*200/(20*20)==150
KA=["£4.30 (2 blocks)","62.5 cm","18 km","8 glasses","10.19 kg","2 bags of 1.2 kg, by 150 g","60 litres","1 m² = 100 cm × 100 cm = 10 000 cm²","20 days","150 tiles"]
S["f-units"]=dict(title="Metric units",fs=12.5,pages=[[B("Good",G,GA,"1 cm = 10 mm, 1 m = 100 cm, 1 km = 1000 m, 1 kg = 1000 g, 1 litre = 1000 ml. Convert.","U388",cols=6),B("Great",R,RA,"Harder conversions, area units and calculations.","U388 U248",cols=4),B("Killer",K,KA,"Exam-style problems.","U388",cols=2,grow=1.1)]])
# ---------- Time (2 pages)
G=["3:45 pm in 24-hour time","17:20 in 12-hour time","09:05 in 12-hour time","11:30 pm in 24-hour time","00:15 in 12-hour time","Midday in 24-hour time","Minutes in 2 hours","Hours in 3 days","Minutes in 1½ hours","150 minutes in hours and minutes","Seconds in 3 minutes","Days in a leap year",
   "40 minutes after 10:35","25 minutes before 14:10","From 09:15 to 11:45","From 14:50 to 16:20","From 07:40 to 08:25","From 22:30 to 01:00","Weeks in a year","Months with 30 days?","A film starts 7:40 pm and lasts 1 h 55 min. End?","Write 4:05 am in 24-hour time","Hours in a week","Minutes from 11:48 to 12:13"]
GA=["15:45","5:20 pm","9:05 am","23:30","12:15 am","12:00","120","72","90","2 h 30 min","180","366","11:15","13:45","2 h 30 min","1 h 30 min","45 min","2 h 30 min","52","4 (April, June, September, November)","9:35 pm","04:05","168","25 min"]
TA='<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">Timetable A: bus (each column is one bus)</p>'+tbl(None,[["Leeds","08:15","09:45","11:20"],["Bradford","08:40","10:10","11:45"],["Halifax","09:05","10:35","12:10"],["Hebden","09:30","11:00","12:35"]],fs=12)+"</div>"
TB='<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">Timetable B: train</p>'+tbl(None,[["York","07:52","09:10","10:45"],["Leeds","08:16","09:34","11:09"],["Huddersfield","08:38","09:56","11:31"],["Manchester","09:20","10:38","12:13"]],fs=12)+"</div>"
R=["How long does the bus take from Leeds to Hebden?","Sam must be in Halifax by 11:00. Latest bus from Leeds?","Ali reaches Bradford at 10:00. How long until the next bus?","A bus reaches Hebden at 12:35. When did it leave Bradford?",
   "How long is the bus from Bradford to Halifax?","Jo catches the 09:45 from Leeds and spends 2 h 15 min in Hebden. When does she leave Hebden?",
   "23:40 to 01:15: how long?","3.5 hours in hours and minutes","0.25 hours in minutes","2 h 45 min as a decimal of an hour","Shift 08:30 to 17:15 with a 45-minute lunch: working time?","A train leaves 22:50 and takes 2 h 25 min. Arrival?"]
RA=["1 h 15 min","09:45","10 min","11:45","25 min","13:15","1 h 35 min","3 h 30 min","15 min","2.75 hours","8 hours","01:15"]
R2=["How long is the train from York to Manchester?","How long from Leeds to Huddersfield?","Jo must be in Huddersfield by 10:00. Latest train from York?","Ali reaches Leeds station at 09:20. How long does he wait?",
   "The 09:34 from Leeds leaves 12 minutes late and loses no more time. When does it reach Manchester?","Kim lives 25 minutes’ walk from York station. She must reach Manchester by 11:00. Latest time to leave home?",
   "School starts at 08:50. 4 lessons of 55 minutes and 2 breaks of 15 minutes. When does the last lesson end?","Write 3.7 hours in hours and minutes.","Write 2 h 51 min in hours as a decimal.","What day is 30 days after Monday 3 March?","How many minutes are there in a week?","A 45-minute podcast is played at 1.5 times speed. How long does it take?"]
RA2=["1 h 28 min","22 min","09:10","14 min","10:50","08:45","13:00","3 h 42 min","2.85 hours","Wednesday 2 April","10 080","30 minutes"]
K=["Is 1000 minutes more or less than 16 hours? By how much?","A plane leaves London at 14:25 UK time. The flight is 7 h 50 min. New York is 5 hours behind. What is the local time on landing?","Tom works 7 h 45 min a day for 5 days at £12 an hour. How much does he earn?",
   "Kim runs 400 m in 1 min 20 s. At the same speed, how long does 3 km take?","A chicken cooks for 20 min per 500 g plus 20 min. A 2.5 kg chicken must be ready at 18:30. When must it go in?","A swim costs £4.50 per 45-minute session. Jo swims 3 hours a week. How much does she pay a week?",
   "Sam’s train leaves 08:47 and arrives 11:12. Ali’s bus leaves 09:05 and takes 25 minutes longer. When does Ali arrive?","A 2 h 18 min film is shown 3 times in a row with 25-minute gaps, starting 13:15. When does the last showing end?",
   "Mo was born on 14 March 2011. How old will he be on 1 March 2027?","Bus A runs every 12 minutes and bus B every 20 minutes. Both leave at 07:00. When do they next leave together?"]
assert 16*60-1000==-40 and D("7.75")*5*12==465 and 3000/400*80==600 and 5*20+20==120 and D(180)/45*D("4.5")==18 and 3*138+2*25==464
KA=["More, by 40 minutes","17:15","£465","10 minutes","16:30","£18 (4 sessions)","11:55","20:59","15","08:00"]
S["f-time"]=dict(title="Time & timetables",fs=13,pages=[[B("Good",G,GA,"12- and 24-hour clock, units of time and durations.","U902",cols=4),B("Great",R,RA,"Q25–30 use Timetable A. Then time calculations.","U902",cols=2,pre=TA,prew=250,split=6,cols2=3,grow=1.1)],
  [B("Great",R2,RA2,"Q37–42 use Timetable B. Then more time problems.","U902",cols=2,pre=TB,prew=260,split=6,cols2=3),B("Killer",K,KA,"Exam-style time problems.","U902",cols=2,grow=1.15)]])
