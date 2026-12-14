from helpers import *
from diag import grid_lines, bearing
Fr=f
S={}
S["h-compound"]=dict(title="Compound interest, growth & decay",cols=(4,3,2),fs=13,acols=(3,3,2),
 ins=("Multipliers. Calculator allowed throughout.","Repeated percentage change: amount × multiplier<sup>n</sup>.","Working backwards and finding n."),
 G=["Multiplier for a 4% increase?","Multiplier for a 12% decrease?","Multiplier for a 2.5% increase?","Multiplier for a 0.5% decrease?",
    "Multiplier for a 120% increase?","What % change is × 1.15?","What % change is × 0.92?","What % change is × 1.007?",
    "£500 at 3% compound interest. Value after 2 years?","£1200 at 2% compound interest. Value after 3 years?","A £20 000 car loses 10% a year. Value after 2 years?","£800 at 5% compound interest. Value after 4 years?"],
 GA=["1.04","0.88","1.025","0.995","2.2","15% increase","8% decrease","0.7% increase","£530.45","£1273.45","£16 200","£972.41"],
 R=["£2500 is invested at 3.5% compound interest for 5 years. Find its value.","A population of 45 000 grows by 1.8% a year. Find it after 6 years.","A £14 500 car depreciates by 18% a year. Find its value after 4 years.",
    "A forest of 84 000 trees shrinks by 6% a year. How many trees after 3 years?","£6000 for 3 years at 4%: how much more does compound interest give than simple interest?","An 80 g sample loses 15% of its mass each day. Find its mass after 7 days.",
    "£3000 earns 4% in year 1, then 2.5% a year for 2 years. Find its final value.","A £240 000 house rises 5% in value, then falls 5%. Find its final value.","Find the interest earned on £8000 at 2.75% compound interest for 4 years.",
    "300 bacteria double every hour. How many are there after 5 hours?","A £950 phone loses 30% of its value in year 1, then 20% a year. Find its value after 3 years.","Rob says ×1.3 for 3 years is a 90% increase. Show he is wrong."],
 RA=["£2969.22","50 084","£6555.77","69 769","£6749.18 − £6720 = £29.18","25.6 g","£3277.95","£239 400","£916.97","9600","£425.60","1.3³ = 2.197: a 119.7% increase"],
 K=["£5000 is invested at 4% compound interest. After how many years is it first worth over £6000?","An £18 000 car loses 15% a year. After how many years is it first worth less than £9000?",
    "£2000 grows to £2247.20 in 2 years of compound interest. Find the interest rate.","After 3 years at 5% compound interest, an investment is worth £4630.50. Find the amount invested.",
    "A car loses 20% of its value each year. After 2 years it is worth £9600. Find its original value.","A population falls by 3% a year. Find the overall percentage decrease after 4 years.",
    "£1000 for 10 years: A pays 3% compound interest, B pays 3.5% simple interest. Which pays more, and by how much?","P<sub>n+1</sub> = 1.05 × P<sub>n</sub> and P<sub>0</sub> = 2000. Find P<sub>3</sub>.",
    "V = 12 000 × 0.88<sup>t</sup> gives a car's value after t years. Explain 12 000 and 0.88, then find V after 4 years.","A 640 mg sample halves every 6 hours. Find its mass after 1 day.",
    "Interest is 2% per month, compounded. Find the equivalent percentage rate per year.","£x is invested at 5% compound interest. After 2 years it has earned £205 interest. Find x."],
 KA=["5 years (£6083.26)","5 years (£7986.70)","1.1236 = 1.06², so 6%","£4000","£15 000","1 − 0.97⁴ = 11.5%","B, by £6.08 (A £1343.92, B £1350)","£2315.25","Starts at £12 000, falls 12% a year; £7196.34","40 mg","1.02¹² = 1.268: 26.8%","£2000"])
GL=grid_lines([(2,1,"A",1.3),(-1,3,"B",-3.6)])
S["h-lines"]=dict(title="Straight-line graphs: y = mx + c",cols=(2,3,2),fs=13.5,prew=180,acols=(4,3,2),split={"G":4},cols2={"G":4},
 pre={"G":GL},
 ins=("Q1–4 use the grid. Q5–10: give the gradient and the y-intercept.","Q17–19: give the gradient and y-intercept. Q20–25: find the equation of the line.","Problem solving."),
 G=["Find the gradient of line A.","Find the equation of line A.","Find the gradient of line B.","Find the equation of line B.",
    "y = 3x + 2","y = −2x + 7","y = 5 − x","y = "+Fr(1,2)+"x − 4",
    "2y = 6x + 8","y + 4x = 9","Find the gradient between (1, 3) and (3, 11).","Find the gradient between (−2, 5) and (2, −3).",
    "Find the gradient between (0, 1) and (4, 3).","Write the equation with gradient 5 and y-intercept −1.","Does (2, 9) lie on y = 4x + 1?","Which is steeper: y = 2x + 3 or y = 3x + 2?"],
 GA=["2","y = 2x + 1","−1","y = −x + 3","3, (0, 2)","−2, (0, 7)","−1, (0, 5)",Fr(1,2)+", (0, −4)","3, (0, 4)","−4, (0, 9)","4","−2",Fr(1,2),"y = 5x − 1","Yes: 4 × 2 + 1 = 9","y = 3x + 2"],
 R=["5x + y = 15","3x + 2y = 12","4y − 3x = 8",
    "Gradient 3, through (2, 5)","Gradient −2, through (4, 1)","Through (1, 4) and (3, 10)",
    "Through (−1, 7) and (2, −2)","Through (0, −3) and (6, 0)","Through (2, 3) and (6, 5)",
    "Where does y = 4x − 12 cross the x-axis?","Where does 2x + 5y = 20 cross each axis?","Find the midpoint of (2, 7) and (8, −1)."],
 RA=["−5, (0, 15)","−"+Fr(3,2)+", (0, 6)",Fr(3,4)+", (0, 2)","y = 3x − 1","y = −2x + 9","y = 3x + 1","y = −3x + 4","y = "+Fr(1,2)+"x − 3","y = "+Fr(1,2)+"x + 2","(3, 0)","(10, 0) and (0, 4)","(5, 3)"],
 K=["The line through (k, 10) and (2, 4) has gradient 3. Find k.","The point (a, 2a) lies on y = 5x − 12. Find a.","Line L passes through (1, 2) and (5, 14). Does (−2, −7) lie on L? Show how you know.",
    "Find the area of the triangle formed by y = 2x + 6 and the two axes.","Find where y = 3x − 2 and y = −x + 10 meet.","A line with gradient −"+Fr(3,4)+" passes through (8, 1). Where does it cross the y-axis?",
    "A(2, 1), B(6, 9) and C(10, k) lie on a straight line. Find k.","y = mx + c passes through (2, 9) and (−1, 0). Find m and c.","Write 3x − 4y + 12 = 0 in the form y = mx + c.",
    "A line with gradient −2.5 crosses the x-axis at (4, 0). Where does it cross the y-axis?","A taxi costs C = 2.5d + 3 pounds for d miles. What do 2.5 and 3 mean?","A line through (−2, 5) crosses the y-axis at (0, 11). Find its gradient."],
 KA=["k = 4","a = 4","Yes: L is y = 3x − 1, and 3 × (−2) − 1 = −7","9 units² (intercepts (−3, 0) and (0, 6))","(3, 7)","(0, 7)","k = 17","m = 3, c = 3","y = "+Fr(3,4)+"x + 3","(0, 10)","£2.50 per mile, plus a £3 fixed charge","3"])
S["h-perp"]=dict(title="Parallel & perpendicular lines",cols=(4,3,2),fs=13.5,acols=(4,3,2),
 ins=("Q1–2: gradient of a parallel line. Q3–8: perpendicular gradient. Perpendicular gradients multiply to −1.","Find the equation of each line.","Perpendicular bisectors, tangents and problem solving."),
 G=["y = 4x − 3","y = 7 − 2x","Gradient 2","Gradient −3","Gradient "+Fr(3,4),"Gradient −"+Fr(2,5),"y = 5x + 1","y = −x + 4",
    "Are y = 3x + 1 and y = 3x − 5 parallel?","Are y = 2x + 1 and y = −"+Fr(1,2)+"x + 3 perpendicular?","Are y = 4x and y = −4x perpendicular?","Find the line parallel to y = 2x + 5 through (0, −3)."],
 GA=["4","−2","−"+Fr(1,2),Fr(1,3),"−"+Fr(4,3),Fr(5,2),"−"+Fr(1,5),"1","Yes","Yes: 2 × −"+Fr(1,2)+" = −1","No: 4 × −4 = −16","y = 2x − 3"],
 R=["Parallel to y = 3x − 2, through (2, 10)","Parallel to y = −2x + 1, through (−1, 6)","Parallel to 2x + y = 7, through (3, 5)",
    "Perpendicular to y = 2x + 1, through (4, 3)","Perpendicular to y = −3x + 4, through (6, 1)","Perpendicular to y = "+Fr(1,2)+"x − 2, through (0, 7)",
    "Perpendicular to y = "+Fr(1,4)+"x + 3, through (2, −1)","Show that 2y = x + 6 and y = −2x + 1 are perpendicular.","Which two are parallel: y = 3x + 2, 2y = 6x − 1, y = 2x + 3?",
    "Is the line through (1, 2) and (3, 8) parallel to y = 3x − 7?","Perpendicular to 3x + 4y = 12, through (0, 0)","Is the line through (0, 1) and (2, 5) perpendicular to y = −"+Fr(1,2)+"x + 3?"],
 RA=["y = 3x + 4","y = −2x + 4","y = −2x + 11","y = −"+Fr(1,2)+"x + 5","y = "+Fr(1,3)+"x − 1","y = −2x + 7","y = −4x + 7",Fr(1,2)+" × −2 = −1","y = 3x + 2 and 2y = 6x − 1","Yes: both have gradient 3","y = "+Fr(4,3)+"x","Yes: 2 × −"+Fr(1,2)+" = −1"],
 K=["Line L passes through (1, 1) and (5, 3). The line perpendicular to L through (5, 3) crosses the y-axis at P. Find P.","Find the perpendicular bisector of A(2, 1) and B(6, 9).",
    "Find the tangent to x² + y² = 25 at the point (3, 4).","Find the tangent to x² + y² = 20 at the point (2, −4).","y = (k + 1)x + 3 is parallel to y = 2x − 1. Find k.",
    "y = kx + 2 is perpendicular to y = 4x − 5. Find k.","A(1, 3), B(5, 5), C(3, 9). Show that angle ABC is a right angle.","The line perpendicular to y = 2x + 1 through (6, 2) meets y = 2x + 1 at P. Find P.",
    "ABCD is a rectangle with A(0, 2) and B(4, 4). Find the equation of line BC.","L₁: 3y = 2x + 9. L₂ is perpendicular to L₁ through (4, −1). Where does L₂ cross the x-axis?",
    "P(−1, 4), Q(5, −2). Find the line through the midpoint of PQ, perpendicular to PQ.","Show that the triangle with vertices (0, 0), (4, 2) and (−1, 2) is right-angled."],
 KA=["(0, 13): the line is y = −2x + 13","y = −"+Fr(1,2)+"x + 7","y = −"+Fr(3,4)+"x + "+Fr(25,4),"y = "+Fr(1,2)+"x − 5","k = 1","k = −"+Fr(1,4),"Gradients "+Fr(1,2)+" and −2 multiply to −1","(1.6, 4.2)","y = −2x + 12","("+Fr(10,3)+", 0)","y = x − 1","Gradients "+Fr(1,2)+" and −2 multiply to −1 (right angle at the origin)"])
BD=[bearing(65,"N"),bearing(130,"N"),bearing(320,"A"),bearing(200,"S"),bearing(250,"A"),bearing(15,"N"),bearing(160,"S"),bearing(290,"A")]
S["h-bearings"]=dict(title="Bearings",cols=(4,3,2),fs=12.5,acols=(4,3,2),grow=(1.6,1.2,1.5),
 ins=("Q1–8: find the bearing of B from A. Bearings have three figures.","Q13–17: the bearing of B from A is given. Find the bearing of A from B. Sketch the rest.","Pythagoras and trigonometry. Calculator allowed. Give answers to 1 decimal place."),
 G=BD+["Write the bearing of due east.","Write the bearing of south-west.","B from A is 070°. Find A from B.","B from A is 300°. Find A from B."],
 GA=["065°","130°","320°","200°","250°","015°","160°","290°","090°","225°","250°","120°"],
 R=["125°","048°","260°","195°","330°","Write the bearing of north-west.",
    "A ship sails from P on 060° to Q, then on 150° to R. Find angle PQR.","A ship sails from P on 040° to Q, then on 110° to R. Find angle PQR.","The bearing of B from A is 070° and of C from A is 160°. Find angle BAC.",
    "Q is 5 km due east of P. R is 5 km due north of Q. Find the bearing of R from P.","A walker heads on 080°, then turns 90° clockwise. Find the new bearing.","B is due south of A. C is on a bearing of 120° from A, and due east of B. Find the bearing of A from C."],
 RA=["305°","228°","080°","015°","150°","315°","90°","110°","90°","045°","170°","300°"],
 K=["A plane flies 200 km due north, then 150 km due east. Find its distance and bearing from the start.","A ship sails 12 km due east, then 5 km due south. Find its distance from the start, and the bearing of the start from the ship.",
    "A plane flies 300 km on a bearing of 060°. How far north and how far east of the start is it?","A boat sails 8 km on a bearing of 035°, then 6 km on 125°. Find its distance and bearing from the start.",
    "Buoy E is 7 km due east of port D; buoy F is 3 km due north of D. Find EF and the bearing of E from F.","A lighthouse is on a bearing of 040° from a boat. The boat sails 5 km due east; the lighthouse is now on 320°. How far was the boat from the lighthouse at the start?",
    "Q is 7 km from P on a bearing of 070°. R is 5 km from Q on a bearing of 190°. Find PR.","B is 6 km from A on a bearing of 045°; C is 6 km from A on 135°. Find the bearing of C from B.","The bearing of B from A is x; the bearing of A from B is 3x. Find x.",
    "The bearing of B from A is 2x + 10° and the bearing of A from B is 5x − 20°. Find both bearings."],
 KA=["250 km, 036.9°","13 km, 292.6°","150 km north, 259.8 km east","10 km, 071.9°","7.6 km, 113.2°","3.9 km (isosceles triangle, sine rule)","6.2 km (cosine rule, angle PQR = 60°)","180°","x = 90°","x = 70: 150° and 330°"])
S["h-measures"]=dict(title="Speed, density & pressure",cols=(4,3,2),fs=12.5,acols=(4,3,2),
 ins=("Speed = distance ÷ time, density = mass ÷ volume, pressure = force ÷ area.","Convert units first. Calculator allowed.","Problem solving. Give answers to 3 significant figures where needed."),
 G=["A car travels 150 km in 3 hours. Find its speed.","Walk at 4 km/h for 2.5 hours. How far?","90 miles at 60 mph. How long does it take?","Mass 240 g, volume 30 cm³. Find the density.",
    "Density 2.7 g/cm³, volume 10 cm³. Find the mass.","Mass 500 g, density 2 g/cm³. Find the volume.","60 N acts on 3 m². Find the pressure.","15 N/m² acts on 4 m². Find the force.",
    "Force 100 N, pressure 25 N/m². Find the area.","Write 2.5 hours in hours and minutes.","Write 45 minutes in hours.","Walk 1.2 km in 15 minutes. Find the speed in km/h."],
 GA=["50 km/h","10 km","1.5 hours","8 g/cm³","27 g","250 cm³","20 N/m²","60 N","4 m²","2 hours 30 minutes","0.75 hours","4.8 km/h"],
 R=["Convert 20 m/s to km/h.","Convert 90 km/h to m/s.","Convert 3.6 g/cm³ to kg/m³.","Convert 2 m² to cm².",
    "A force of 120 N acts on 40 cm². Find the pressure in N/m².","A car travels 84 miles in 1 hour 45 minutes. Find its average speed.","30 km at 60 km/h, then 30 km at 40 km/h. Find the average speed for the whole journey.",
    "Gold has density 19.3 g/cm³. Find the mass of a gold cube of side 2 cm.","3 m³ of concrete has mass 7200 kg. Find its density in kg/m³.","40 cm³ of metal A (8 g/cm³) is mixed with 60 cm³ of metal B (3 g/cm³). Find the density of the mix.",
    "A cuboid with a 2 m × 0.5 m base has weight 300 N. Find the pressure on its base.","A train leaves at 09:47 and arrives at 11:17, 135 km away. Find its average speed."],
 RA=["72 km/h","25 m/s","3600 kg/m³","20 000 cm²","30 000 N/m²","48 mph","48 km/h","154.4 g","2400 kg/m³","5 g/cm³","300 N/m²","90 km/h"],
 K=["A box with a 0.8 m × 0.5 m base exerts a pressure of 150 N/m². A second box exerts the same force on a square base of side 0.4 m. Find its pressure.","A sprinter runs 100 m in 9.58 s. Find the speed in km/h.",
    "Liquid A has density 1.2 g/cm³ and B has 0.8 g/cm³. How much B must be mixed with 300 cm³ of A to make a density of 1 g/cm³?",
    "UK milk costs £1.65 for 2 pints. French milk costs €2.10 per litre. 1 pint = 0.568 litres, £1 = €1.16. Which is cheaper per litre, and by how much?","A tap fills a 0.6 m³ tank at 12 litres per minute. How long does it take?",
    "A sphere of radius 3 cm has density 7.8 g/cm³. Find its mass.","A runner runs 400 m in 52 s. Find the speed in km/h.","Convert a pressure of 2.5 N/cm² to N/m².",
    "Two cars 210 km apart drive towards each other at 60 km/h and 80 km/h. When do they meet?","A cylinder of radius 5 cm and height 10 cm has mass 2.2 kg. Find its density in g/cm³.",
    "Convert 50 mph to m/s, using 1 mile = 1.6 km.","Water flows at 2 m/s through a pipe with cross-section 30 cm². How many litres flow per minute?"],
 KA=["375 N/m² (force 60 N, area 0.16 m²)","37.6 km/h","300 cm³","UK £1.45 per litre, France £1.81 per litre: UK is about 36p per litre cheaper","50 minutes","882 g","27.7 km/h","25 000 N/m²","1.5 hours","2.80 g/cm³","22.2 m/s","360 litres"])
from restore import ins, drop
_p=S["h-perp"]
drop(_p,'K','(k + 1)x + 3'); ins(_p,'K','Line L passes through (1, 1)',"Find the line perpendicular to the line through (0, 4) and (6, 1), passing through (2, 3).","y = 2x − 1")
_b=S["h-bearings"]
drop(_b,'K','B is 6 km from A on a bearing of 045°'); ins(_b,'K','Buoy E',"Tower T is due north of farm F and due west of mast M. TF = 5 km, TM = 8 km. Find the bearing of F from M.","238.0°")
_m=S["h-measures"]
drop(_m,'K','Convert a pressure of 2.5 N/cm²'); drop(_m,'K','A runner runs 400 m')
ins(_m,'K','A box with a 0.8 m',"Block P (0.6 m × 0.5 m base) exerts 90 N. Cube Q exerts 48 N at the same pressure. Find Q's side length.","0.4 m (pressure 300 N/m², area 0.16 m²)")
ins(_m,'K','UK milk',"Diesel: £1.52 per litre (UK), $4.10 per US gallon (US). 1 gallon = 3.8 litres, £1 = $1.25. Compare the cost of 50 litres.","UK £76; US $53.95 = £43.16: US is cheaper")
S["h-compound"]["codes"]=("U332 U988","U332 U988","U988 U286")
S["h-lines"]["codes"]=("U669 U315","U848 U477","U848 U315")
S["h-perp"]["codes"]=("U898 U377","U898","U898 U758")
S["h-bearings"]["codes"]=("U525 U107","U107","U164 U107")
S["h-measures"]["codes"]=("U151 U910 U527","U842 U151","U842 U610")
# ===== revision (Dec 3): accessible Good, speed-weighted measures, prerequisites
_c=S["h-compound"]
_c["G"]=["Increase £200 by 10%.","Decrease £80 by 25%.","Multiplier for a 10% increase?","Multiplier for a 20% decrease?","Multiplier for a 5% increase?","Multiplier for a 15% decrease?",
 "£100 at 10% compound interest. Value after 2 years?","£500 at 3% compound interest. Value after 2 years?","A £20 000 car loses 10% a year. Value after 2 years?","£1000 at 2% compound interest. Value after 3 years?","What % change is × 1.15?","What % change is × 0.92?"]
_c["GA"]=["£220","£60","1.1","0.8","1.05","0.85","£121","£530.45","£16 200","£1061.21","15% increase","8% decrease"]
_c["ins"]=("Multipliers and compound interest. Calculator allowed.",)+_c["ins"][1:]
from restore import ins, drop
drop(_c,'R','300 bacteria double'); drop(_c,'R','Rob says')
_c["R"].append("Write the multipliers for a 2.5% increase and a 0.5% decrease."); _c["RA"].append("1.025 and 0.995")
_c["R"].append("Write the multiplier for a 120% increase."); _c["RA"].append("2.2")
_b=S["h-bearings"]
tags={"A plane flies 200 km":"(Pythagoras + trig)","A ship sails 12 km":"(Pythagoras + trig)","A plane flies 300 km":"(trig)","A boat sails 8 km":"(Pythagoras + trig)","Tower T is due north":"(trig)","Buoy E is 7 km":"(Pythagoras + trig)","A lighthouse is on a bearing":"(sine rule)","Q is 7 km from P":"(cosine rule)"}
for i,q in enumerate(_b["K"]):
    for k,t in tags.items():
        if q.startswith(k): _b["K"][i]=q+f' <b>{t}</b>'
_b["ins"]=_b["ins"][:2]+("Q25–32 use trigonometry (must revise SOH CAH TOA, the sine rule and the cosine rule before attempting). Answers to 1 d.p.",)
_m=S["h-measures"]
_m.update(G=["A car travels 150 km in 3 hours. Find its speed.","Walk at 4 km/h for 2 hours. How far do you go?","90 miles at 45 mph. How long does it take?","A cyclist rides 36 km in 1.5 hours. Find the speed.","Write 2 hours 15 minutes in hours.","A train travels at 80 km/h for 30 minutes. How far does it go?",
 "Mass 240 g, volume 30 cm³. Find the density.","Density 2.7 g/cm³, volume 10 cm³. Find the mass.","Mass 500 g, density 2 g/cm³. Find the volume.","60 N acts on 3 m². Find the pressure.","15 N/m² acts on 4 m². Find the force.","100 N gives a pressure of 25 N/m². Find the area."],
 GA=["50 km/h","8 km","2 hours","24 km/h","2.25 hours","40 km","8 g/cm³","27 g","250 cm³","20 N/m²","60 N","4 m²"],
 R=["Convert 20 m/s to km/h.","Convert 90 km/h to m/s.","A car travels 84 miles in 1 hour 45 minutes. Find its average speed.","Walk 1.2 km in 15 minutes. Find the speed in km/h.","A train leaves at 09:47 and arrives at 11:17, 135 km away. Find its average speed.","A runner runs 400 m in 52 s. Find the speed in km/h.","How long does 210 km take at 56 km/h? Give hours and minutes.",
    "Convert 3.6 g/cm³ to kg/m³.","A gold cube of side 2 cm has density 19.3 g/cm³. Find its mass.","40 cm³ of metal A (8 g/cm³) is mixed with 60 cm³ of metal B (3 g/cm³). Find the density of the mix.","120 N acts on 40 cm². Find the pressure in N/m².","A cuboid with a 2 m × 0.5 m base weighs 300 N. Find the pressure on its base."],
 RA=["72 km/h","25 m/s","48 mph","4.8 km/h","90 km/h","27.7 km/h","3 hours 45 minutes","3600 kg/m³","154.4 g","5 g/cm³","30 000 N/m²","300 N/m²"],
 K=["Ali drives 45 km at 60 km/h, then 30 km at 40 km/h. Find the total time and the average speed.","A cyclist rides 40 minutes at 18 km/h, then 1 hour 20 minutes at 24 km/h. Find the average speed.",
    "A 240 km train journey: 90 km at 120 km/h, then the rest at 100 km/h. It leaves at 08:50. When does it arrive?","A runner averages 10 km/h over a 5 km race. The first 2 km take 10 minutes. Find her speed for the rest.",
    "A walk: 3 km at 5 km/h, a 20-minute rest, then 4 km at 6 km/h. Find the total time and average speed (including the rest).","Two cars 210 km apart drive towards each other at 60 km/h and 80 km/h. When do they meet?",
    "A sprinter runs 100 m in 9.58 s. Find the speed in km/h.","A box on a 0.8 m × 0.5 m base exerts 150 N/m². Another box exerts the same force on a 0.4 m square base. Find its pressure.",
    "How much liquid B (0.8 g/cm³) must be mixed with 300 cm³ of liquid A (1.2 g/cm³) to give a density of 1 g/cm³?","Block P (0.6 m × 0.5 m base) exerts 90 N. Cube Q exerts 48 N at the same pressure. Find Q's side length.",
    "A cylinder of radius 5 cm and height 10 cm has mass 2.2 kg. Find its density in g/cm³. (Needs the volume of a cylinder.)","Diesel: £1.52 per litre (UK), $4.10 per US gallon (US). 1 gallon = 3.8 litres, £1 = $1.25. Compare the cost of 50 litres."],
 KA=["1.5 hours; 50 km/h","22 km/h (44 km in 2 hours)","11:05 (2 hours 15 minutes)","9 km/h (3 km in 20 minutes)","1 hour 36 minutes; 4.4 km/h","1.5 hours","37.6 km/h","375 N/m² (force 60 N, area 0.16 m²)","300 cm³","0.4 m (pressure 300 N/m², area 0.16 m²)","2.80 g/cm³","UK £76; US $53.95 = £43.16: US is cheaper"],
 ins=("Speed = distance ÷ time, density = mass ÷ volume, pressure = force ÷ area.","Convert units first. Calculator allowed.","Journeys with more than one part, and problem solving."))
S["h-lines"]["ins"]=S["h-lines"]["ins"][:2]+("Problem solving. Q33 needs simultaneous equations.",)
S["h-perp"]["ins"]=S["h-perp"]["ins"][:2]+("Perpendicular bisectors, tangents and problem solving. Tangent questions need the equation of a circle.",)
