import math
from helpers import f as Fr, R
from geo import numline, cylinder, cone, sphere, triprism, sketch, motion, cuboid, pyramid, fig, cyl_hemi
def cq(text,svg): return f'<div style="display: flex; flex-direction: column; gap: 3px"><span>{text}</span>{svg}</div>'
def stack(*p): return '<div style="display: flex; flex-direction: column; gap: 8px; align-items: center">'+"".join(f'<p style="margin: 0; font-size: 12px; font-weight: 600">{p[i]}</p>' if i%2==0 else p[i] for i in range(len(p)))+'</div>'
def tbl(head,rows):
    th="".join(f'<th style="border: 1px solid #16181D; padding: 2px 8px; font-weight: 600; background: #F2F0EA">{h}</th>' for h in head)
    tr="".join("<tr>"+"".join(f'<td style="border: 1px solid #16181D; padding: 1px 8px; text-align: center">{c}</td>' for c in r)+"</tr>" for r in rows)
    return f'<table style="border-collapse: collapse; font-size: 12.5px; margin: 0 auto">'+f"<tr>{th}</tr>{tr}</table>"
S={}; CHK=[]
# ================= Expanding brackets
S["h-expand"]=dict(title="Expanding brackets",cols=(4,3,3),fs=14,acols=(3,3,2),codes=("U179 U768","U768","U606 U768"),
 ins=("Expand, and simplify where you can.","Expand and simplify.","Triple brackets, identities and proof."),
 G=["3(x + 4)","5(2x − 3)","x(x + 6)","−2(3x − 5)","4x(2x + 1)","2(x + 3) + 5(x − 1)","3(2x + 1) − 2(x − 4)","(x + 3)(x + 5)","(x + 2)(x − 7)","(x − 4)(x − 6)","(x + 5)²","(x − 3)(x + 3)"],
 GA=["3x + 12","10x − 15","x² + 6x","−6x + 10","8x² + 4x","7x + 1","4x + 11","x² + 8x + 15","x² − 5x − 14","x² − 10x + 24","x² + 10x + 25","x² − 9"],
 R=["(2x + 3)(x + 4)","(3x − 2)(x + 5)","(2x − 1)(3x − 4)","(4x + 1)²","(3 − x)(5 + 2x)","(2x + 5y)(x − 3y)","(x + 4)² − (x − 2)²","2(x + 3)(x − 1)","(x² + 2)(x − 3)","(5 − 2x)²",
    "Show that (x + 7)(x − 3) − (x + 2)² is always −25.","A rectangle is (x + 6) cm by (2x − 1) cm. Write an expression for its area."],
 RA=["2x² + 11x + 12","3x² + 13x − 10","6x² − 11x + 4","16x² + 8x + 1","15 + x − 2x²","2x² − xy − 15y²","12x + 12","2x² + 4x − 6","x³ − 3x² + 2x − 6","25 − 20x + 4x²","x² + 4x − 21 − (x² + 4x + 4) = −25","2x² + 11x − 6 cm²"],
 K=["(x + 1)(x + 2)(x + 3)","(x − 2)(x + 4)(x − 5)","(2x + 1)(x − 3)(x + 2)","(x + 3)³","(x − 1)²(x + 4)","(2x − 1)³",
    "Show that (n + 3)² − (n − 3)² is a multiple of 12.","Show that (2n + 1)² − (2n − 1)² is a multiple of 8.","(x + a)(x + 5) ≡ x² + bx + 15. Find a and b.","(ax + 2)(3x − b) ≡ 6x² + 4x − 2. Find a and b.",
    "A cuboid is (x + 1) by (x + 2) by (x − 3). Find its volume as an expanded expression.","A square of side (3x − 2) has an x by (x + 4) rectangle cut out. Find the area left, expanded."],
 KA=["x³ + 6x² + 11x + 6","x³ − 3x² − 18x + 40","2x³ − x² − 13x − 6","x³ + 9x² + 27x + 27","x³ + 2x² − 7x + 4","8x³ − 12x² + 6x − 1","= 12n","= 8n","a = 3, b = 8","a = 2, b = 1","x³ − 7x − 6","8x² − 16x + 4"])
CHK+=[("expand",e,a) for e,a in [("3*(x+4)","3*x+12"),("5*(2*x-3)","10*x-15"),("-2*(3*x-5)","-6*x+10"),("4*x*(2*x+1)","8*x**2+4*x"),("2*(x+3)+5*(x-1)","7*x+1"),("3*(2*x+1)-2*(x-4)","4*x+11"),("(x+2)*(x-7)","x**2-5*x-14"),("(x-4)*(x-6)","x**2-10*x+24"),
 ("(2*x+3)*(x+4)","2*x**2+11*x+12"),("(3*x-2)*(x+5)","3*x**2+13*x-10"),("(2*x-1)*(3*x-4)","6*x**2-11*x+4"),("(4*x+1)**2","16*x**2+8*x+1"),("(3-x)*(5+2*x)","15+x-2*x**2"),("(2*x+5*y)*(x-3*y)","2*x**2-x*y-15*y**2"),("(x+4)**2-(x-2)**2","12*x+12"),("2*(x+3)*(x-1)","2*x**2+4*x-6"),("(x**2+2)*(x-3)","x**3-3*x**2+2*x-6"),("(5-2*x)**2","25-20*x+4*x**2"),("(x+7)*(x-3)-(x+2)**2","-25"),("(x+6)*(2*x-1)","2*x**2+11*x-6"),
 ("(x+1)*(x+2)*(x+3)","x**3+6*x**2+11*x+6"),("(x-2)*(x+4)*(x-5)","x**3-3*x**2-18*x+40"),("(2*x+1)*(x-3)*(x+2)","2*x**3-x**2-13*x-6"),("(x+3)**3","x**3+9*x**2+27*x+27"),("(x-1)**2*(x+4)","x**3+2*x**2-7*x+4"),("(2*x-1)**3","8*x**3-12*x**2+6*x-1"),("(n+3)**2-(n-3)**2","12*n"),("(2*n+1)**2-(2*n-1)**2","8*n"),("(x+3)*(x+5)","x**2+8*x+15"),("(2*x+2)*(3*x-1)","6*x**2+4*x-2"),("(x+1)*(x+2)*(x-3)","x**3-7*x-6"),("(3*x-2)**2-x*(x+4)","8*x**2-16*x+4")]]
# ================= Averages
T1=tbl(["Goals","0","1","2","3","4"],[["Frequency","3","7","5","4","1"]])
T2=tbl(["Time, t (min)","Frequency"],[["0 < t ≤ 10","5"],["10 < t ≤ 20","12"],["20 < t ≤ 30","18"],["30 < t ≤ 40","10"],["40 < t ≤ 50","5"]])
T3=tbl(["Mass, w (kg)","Frequency"],[["0 < w ≤ 20","8"],["20 < w ≤ 30","15"],["30 < w ≤ 50","12"],["50 < w ≤ 100","5"]])
S["h-averages"]=dict(title="Averages: lists, tables & grouped data",cols=(2,2,2),split={"G":6,"R":6,"K":4},cols2={"G":3,"R":3,"K":2},prew=250,fs=13,acols=(4,3,2),codes=("U291 U456 U569","U877 U717","U717 U877 U569"),
 pre={"G":stack("Table A: goals scored in 20 matches",T1),"R":stack("Table B: 50 people's journey times",T2),"K":stack("Table C: masses of 40 parcels",T3)},
 ins=("Q1–6: lists of numbers. Q7–11 use Table A.","Q13–17 use Table B. Then missing values and combined means.","Problem solving. Q25–28 use Table C."),
 G=["Find the mean of 4, 7, 9, 10, 15.","Find the median of 3, 8, 2, 9, 5, 7, 4.","Find the mode of 6, 3, 6, 8, 2, 6, 3.","Find the range of 12, 5, 19, 8, 3.","Find the median of 4, 9, 2, 7, 10, 6.","Find the mean of 2.5, 3.1, 4.2, 1.8.",
    "Write down the mode.","How many goals were scored in total?","Find the mean number of goals.","Find the median number of goals.","Find the range.","Five numbers have a mean of 8. What is their total?"],
 GA=["9","5","6","16","6.5","2.9","1","33","1.65","1.5","4","40"],
 R=["Write down the modal class.","Which class contains the median?","Estimate the mean journey time.","Why is your answer to Q15 only an estimate?","What percentage took over 30 minutes?","Find the median of 3.2, 1.8, 4.5, 2.9.",
    "Five numbers have mean 12. Four are 10, 15, 8 and 14. Find the fifth.","The mean of 6, 9, x and 11 is 10. Find x.","Class A: 20 students, mean 64. Class B: 30 students, mean 70. Find the overall mean.","8 numbers have mean 15. The 22 is removed. Find the new mean.",
    "Write five numbers with median 6, mode 4 and range 7.","One house costs far more than the rest. Which average best describes the prices? Why?"],
 RA=["20 < t ≤ 30","20 < t ≤ 30","24.6 minutes (1230 ÷ 50)","It uses midpoints; the actual times are unknown","30%","3.05","13","14","67.6","14","For example 4, 4, 6, 9, 11","The median: it is not affected by the extreme value"],
 K=["Estimate the mean mass.","Sam says the median is in 30 < w ≤ 50 because it is the widest class. Is he right?","Estimate how many parcels weigh over 40 kg.","Why can’t you find the exact range from Table C?",
    "Goals 0, 1, 2, 3 have frequencies 4, x, 6, 2. Mean 1.4. Find x.","Classes 0–10, 10–20, 20–30 have frequencies 4, k, 6. Estimated mean 16. Find k.","The mean of a, b, c is 9. The mean of a, b, c, d, e is 11. Find the mean of d and e.",
    "Three whole numbers have mean 10, median 9 and range 9. Find them.","Four whole numbers have mode 5, median 6 and mean 7. Find them.","20 boys: mean height 165 cm. 15 girls: mean 158 cm. Find the mean for all 35.",
    "5 marks are added to every score. What happens to the mean and the range?","Set A: mean 12, range 8. Set B: mean 14, range 3. Compare them."],
 KA=["32.75 kg (1310 ÷ 40)","No: the 20th and 21st values are in 20 < w ≤ 30","about 11 (half of 12, plus 5)","Only the class limits are known, not the actual masses","x = 3","k = 10","14","6, 9, 15","5, 5, 7, 11","162 cm","The mean goes up by 5; the range stays the same","B is higher on average and more consistent (smaller range)"])
CHK+=[("avg",v,e) for v,e in [((4+7+9+10+15)/5,9),((0*3+7+10+12+4)/20,1.65),((25+180+450+350+225)/50,24.6),(15/50*100,30),((3.2+2.9)/2,3.05),(60-47,13),(40-26,14),((1280+2100)/50,67.6),((120-22)/7,14),
 ((80+375+480+375)/40,32.75),(6+5,11),((55-27)/2,14),((3300+2370)/35,162),((20+15*10+150)/20,16),((0+3+12+6)/15,1.4),((6+9+15)/3,10),((5+5+7+11)/4,7)]]
# ================= Volume
S["h-volume"]=dict(title="Volume & surface area",cols=(4,4,2),fs=13,acols=(4,3,2),pages=[("G","R"),("K",)],grow=(1,1,1),codes=("U786 U174 U915","U116 U617 U484 U464","U543 U350 U426"),
 ins=("Q1–5: find the volume. Leave answers to 1 d.p. unless asked for π.","Cones, spheres and pyramids. Formulae: cone ⅓πr²h, sphere ⁴⁄₃πr³, sphere surface 4πr², pyramid ⅓ × base × height.","Composite solids and problem solving. Formulae as in Great."),
 G=[cq("Find the volume.",cuboid(5,4,3,edge_labels=[("A","B","5 cm",(0,13)),("B","C","4 cm",(14,6)),("C","G","3 cm",(14,0))],W=150,H=120,names=False)),cq("Find the volume.",triprism("6 cm","4 cm","10 cm",W=150,H=110)),
    cq("Find the volume.",cylinder("3 cm","10 cm",W=140,H=120)),cq("Cross-section 24 cm². Find the volume.",fig({"a":(0,0),"b":(4,0),"c":(4,3),"d":(0,3),"a2":(3,2),"b2":(7,2),"c2":(7,5),"d2":(3,5)},segs=[("a","b"),("b","c"),("c","d"),("d","a"),("b","b2"),("c","c2"),("d","d2"),("b2","c2"),("c2","d2")],dashed=[("a","a2"),("a2","b2"),("a2","d2")],lengths=[("b","b2","7 cm",(14,6))],names=[],W=150,H=110,label="Prism")),
    cq("Diameter 8 cm. Find the volume.",cylinder("","5 cm",W=140,H=120)),"Find the volume of a cube with side 6 cm.","A cuboid has volume 120 cm³ and a 6 cm by 5 cm base. Find its height.","Give the volume of a cylinder with radius 5 cm and height 4 cm in terms of π.",
    "Convert 3500 cm³ to litres.","Find the surface area of a 5 cm × 4 cm × 3 cm cuboid.","A prism's cross-section is a trapezium with parallel sides 4 cm and 8 cm and height 5 cm. It is 10 cm long. Find its volume.","A tank is 50 cm × 40 cm × 30 cm. How many litres does it hold?"],
 GA=["60 cm³","120 cm³","282.7 cm³ (90π)","168 cm³","251.3 cm³ (80π)","216 cm³","4 cm","100π cm³","3.5 litres","94 cm²","300 cm³","60 litres"],
 R=[cq("Find the volume.",cone("4 cm","9 cm",W=130,H=125)),cq("Find the volume.",sphere("6 cm",W=130,H=110)),cq("Hemisphere. Find the volume.",sphere("3 cm",hemi=True,W=130)),cq("Find the volume.",pyramid(6,10,edge_labels=[("A","B","6 cm",(0,13)),("E","M","10 cm",(17,8))],dashed_extra=[("E","M")],W=140,H=130,names=False)),
    "A cone has radius 5 cm and slant height 13 cm. Find its volume. (Needs Pythagoras.)","A cylinder has volume 500 cm³ and radius 4 cm. Find its height.","A sphere has volume 1000 cm³. Find its radius.","Find the curved surface area of a cylinder with radius 3 cm and height 10 cm.",
    "Find the surface area of a sphere of radius 5 cm.","Give the volume of a cone with radius 3 cm and height 7 cm in terms of π.","A steel ball has radius 2 cm and density 7.8 g/cm³. Find its mass. (Needs density.)","A cylinder of radius 5 cm holds water 12 cm deep. How many litres is this?"],
 RA=["150.8 cm³ (48π)","904.8 cm³ (288π)","56.5 cm³ (18π)","120 cm³","314.2 cm³ (100π; height 12 cm)","9.9 cm","6.2 cm","188.5 cm² (60π)","314.2 cm² (100π)","21π cm³","261.4 g","0.94 litres (300π cm³)"],
 K=[cq("A frustum: a cone of radius 6 cm and height 12 cm with the top cone (radius 2 cm, height 4 cm) removed. Find its volume.",fig({"L":(-6,0),"Rr":(6,0),"l":(-2,8),"r":(2,8),"A":(0,12)},segs=[("L","l"),("Rr","r"),("l","r"),("L","Rr")],dashed=[("l","A"),("r","A")],names=[],W=170,H=120,label="Frustum")),
    cq("A cylinder (radius 3 cm, height 8 cm) with a hemisphere on top. Find the total volume.",cyl_hemi("3 cm","8 cm")),
    "A sphere of radius 3 cm is melted and recast as a cylinder of radius 2 cm. Find the cylinder’s height.","A cylinder of radius r has the same volume as a hemisphere of radius r. Find the cylinder’s height in terms of r.",
    "A cylinder’s height is twice its radius. Its volume is 2000 cm³. Find its radius.","An 80 cm × 50 cm × 60 cm tank fills at 4 litres per minute. How long does it take to fill?",
    "A cylinder (radius 4 cm, height 10 cm) is full of water. It is poured into an empty cone (radius 6 cm, height 15 cm). Does it overflow?","Show that the volume of a hemisphere of radius 3x is 18πx³.",
    "A solid cone has radius 4 cm and slant height 5 cm. Find its total surface area. (Curved surface = πrl.)","Two spheres have radii 2 cm and 6 cm. Find the ratio of their volumes.",
    "Water flows at 20 cm/s through a pipe of radius 0.5 cm. How many litres flow per minute?","A hemispherical bowl of radius 10 cm is full of soup. How many cylindrical cups (radius 3 cm, height 6 cm) can be filled completely?"],
 KA=["435.6 cm³ ("+Fr("416π",3)+")","282.7 cm³ (72π + 18π = 90π)","9 cm","h = "+Fr("2r",3),"6.83 cm","60 minutes (240 litres)","No: 160π cm³ < 180π cm³","⅔ × π × (3x)³ = 18πx³","113.1 cm² (36π)","1 : 27","0.94 litres per minute","12 cups (2094 cm³ ÷ 169.6 cm³ = 12.3)"])
pi=math.pi
CHK+=[("vol",v,e) for v,e in [(90*pi,282.7),(80*pi,251.3),(48*pi,150.8),(288*pi,904.8),(18*pi,56.5),(100*pi,314.2),(500/(16*pi),9.9),((750/pi)**(1/3),6.2),(60*pi,188.5),(32/3*pi*7.8,261.4),(300*pi/1000,0.94),
 (pi/3*(36*12-4*4),435.6),(90*pi,282.7),(36*pi/(4*pi),9),((1000/pi)**(1/3),6.83),(80*50*60/1000/4,60),(20*pi+16*pi,113.1),(pi*0.25*20*60/1000,0.94),(2000*pi/3/(54*pi),12.3),(0.5*12*5*10,300),(2*(20+15+12),94)]]
# ================= Recognising graph shapes
sk=lambda f,**k: sketch(f,**k)
PAN=[("A",sk(lambda x:2*x+1)),("B",sk(lambda x:x*x-2)),("C",sk(lambda x:x**3/2)),("D",sk(lambda x:1/x,asym=True)),("E",sk(lambda x:2**x,yr=(-1,7))),("F",sk(lambda x:3-x*x)),("G",sk(lambda x:-x**3/2)),("H",sk(lambda x:0.5**x,yr=(-1,7)))]
panel='<div style="display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 4px 12px">'+"".join(f'<div style="display: flex; flex-direction: column; align-items: center"><span style="font-weight: 700; font-size: 13px">{n}</span>{s}</div>' for n,s in PAN)+'</div>'
S["h-graphs"]=dict(title="Recognising graph shapes",cols=(2,2,2),split={"G":8},cols2={"G":2},prew=270,fs=13.5,acols=(4,3,2),pages=[("G","R"),("K",)],grow=(1,1,1),codes=("U980 U593 U229 U310","U667 U310 U980","U229 U593 U980"),
 pre={"G":panel},
 ins=("Q1–8: which sketch, A to H, shows each graph?","Features of graphs: roots, intercepts and turning points.","Finding equations and sketching."),
 G=["y = x² − 2","y = "+Fr(1,"x"),"y = ½x³","y = 2<sup>x</sup>","y = 2x + 1","y = 3 − x²","y = −½x³","y = (½)<sup>x</sup>","What type of graph is y = "+Fr(5,"x")+"?","Describe the shape of y = x² − 3x + 2.","Describe the shape of y = 7 − x³.","Which sketches pass through (0, 1)?"],
 GA=["B","D","C","E","A","F","G","H","Reciprocal","A U-shaped quadratic (parabola)","A cubic, falling from left to right","A, E and H"],
 R=["Where does y = (x − 2)(x + 5) cross the x-axis?","Where does y = (x − 2)(x + 5) cross the y-axis?","Sketch y = (x − 1)(x − 4). Label where it crosses the axes.","Write down the turning point of y = (x − 3)² + 2.",
    "Where does y = x³ − 4x cross the x-axis?","Does y = "+Fr(3,"x")+" ever cross an axis? Explain.","For y = 2<sup>x</sup>, find y when x = 0, 3 and −1.","Which grows faster for x > 0: y = 2<sup>x</sup> or y = 3<sup>x</sup>?",
    "A U-shaped graph crosses the x-axis at −2 and 3 and the y-axis at −6. Find its equation.","Compare the graphs of y = x² − 4 and y = 4 − x².","Where does y = sin x cross the x-axis for 0° ≤ x ≤ 360°?","State the maximum value of y = cos x, and where it occurs for 0° ≤ x ≤ 360°."],
 RA=["(2, 0) and (−5, 0)","(0, −10)","U shape through (1, 0), (4, 0), (0, 4)","(3, 2)","x = 0, 2 and −2","No: it gets close to both axes but never meets them","1, 8 and ½","y = 3<sup>x</sup>","y = x² − x − 6","Both cross at ±2; the first is U-shaped (y-intercept −4), the second ∩-shaped (y-intercept 4)","0°, 180°, 360°","1, at 0° and 360°"],
 K=["y = ab<sup>x</sup> passes through (0, 3) and (2, 48). Find a and b.","y = "+Fr("k","x")+" passes through (2, 6). Find k, and y when x = 3.","Sketch y = x² − 6x + 5. Label the roots, y-intercept and turning point. (Needs completing the square.)","Sketch y = (x + 1)(x − 2)(x − 4). Label where it crosses the axes.",
    "A cubic crosses the x-axis at −3, 0 and 2, and passes through (1, −8). Find its equation.","A car's value is V = 5000 × 0.8<sup>t</sup> after t years. Describe the graph and what 5000 and 0.8 mean.","Which of y = x², y = x³, y = "+Fr(1,"x")+" and y = 2<sup>x</sup> are never negative?","Where do y = x² and y = 2x + 3 meet?",
    "Explain why y = "+Fr(1,"x²")+" is never negative.","y = x² + bx + c has roots 2 and 6. Find b and c.","How is the graph of y = 2<sup>−x</sup> related to y = 2<sup>x</sup>?","A reciprocal graph y = "+Fr("k","x")+" passes through (−2, −3). Find k."],
 KA=["a = 3, b = 4","k = 12; y = 4","Roots 1 and 5, y-intercept 5, turning point (3, −4)","Crosses at x = −1, 2, 4 and y = 8","y = 2x(x + 3)(x − 2)","Exponential decay from £5000; 0.8 means it loses 20% a year","y = x² and y = 2<sup>x</sup>","(3, 9) and (−1, 1)","x² is always positive, so 1 ÷ x² is too","b = −8, c = 12","A reflection in the y-axis","k = 6"])
# ================= Real-life graphs
DT=motion([(0,0),(40,12),(60,12),(90,20),(120,0)],120,20,5,24,4,1,"Time (minutes)","Distance from home (km)",title="Graph A: Mia's bike ride",H=210)
VT=motion([(0,0),(10,20),(40,20),(50,0)],50,10,2,24,4,2,"Time (seconds)","Velocity (m/s)",title="Graph B: a tram",H=200)
C1=motion(None,8,2,1,16,4,1,"Time (seconds)","Velocity (m/s)",title="Graph C: v = t² ÷ 4",H=205,curve=(lambda t:t*t/4,0,8))
C2=motion(None,8,2,1,32,4,2,"Time (seconds)","Distance (m)",title="Graph D: d = ½t²",H=205,curve=(lambda t:t*t/2,0,8))
S["h-reallife"]=dict(title="Real-life & motion graphs",cols=(1,1,1),split={"G":6,"R":6,"K":8},cols2={"G":3,"R":3,"K":2},prew=330,fs=13,acols=(3,3,2),pages=[("G","R"),("K",)],grow=(1,1,1),codes=("U914 U462","U562 U611 U862","U800 U882 U611"),
 pre={"G":DT,"R":VT,"K":stack("",C1,"",C2)},
 ins=("Q1–6 use Graph A.","Q13–18 use Graph B.","Q25–28 use Graph C; Q29–32 use Graph D. Draw tangents and strips on the graphs."),
 G=["How far from home was Mia after 40 minutes?","How long did she stop for?","Find her speed for the first 40 minutes, in km/h.","Find her speed between 60 and 90 minutes, in km/h.","Find her speed on the way home, in km/h.","When was she travelling fastest? How can you tell?",
    "What does a horizontal line on a distance–time graph mean?","What does the gradient of a distance–time graph show?","What does the gradient of a velocity–time graph show?","What does the area under a velocity–time graph show?","A line goes from (0, 0) to (3, 180) on a distance–time graph (hours, km). Find the speed.","5 miles = 8 km. Use this to convert 45 miles to km."],
 GA=["12 km","20 minutes","18 km/h","16 km/h","40 km/h","On the way home: the steepest line","Not moving","Speed","Acceleration","Distance travelled","60 km/h","72 km"],
 R=["Find the acceleration in the first 10 seconds.","Find the deceleration in the last 10 seconds.","Find the total distance travelled.","Find the average speed over the 50 seconds.","How far did it travel in the first 10 seconds?","At what times was it moving at 10 m/s?",
    "A car speeds up steadily from 0 to 30 m/s in 12 seconds. Find its acceleration.","A car travels at 15 m/s for 20 s, then slows steadily to rest in 6 s. Find the total distance.","A taxi charges £3 plus £2 per km. What do the gradient and y-intercept of its graph mean?","On a distance–time graph, which shows constant speed: a straight line or a curve?",
    "A car travels 90 km in 2 hours, then stops for 1 hour. Find its average speed for the 3 hours.","A velocity–time graph goes in a straight line from (0, 8) to (10, 20). Find the distance travelled."],
 RA=["2 m/s²","2 m/s²","800 m","16 m/s","100 m","5 s and 45 s","2.5 m/s²","345 m","£2 per km, and a £3 fixed charge","A straight line","30 km/h","140 m"],
 K=["Estimate the acceleration at t = 6 s by drawing a tangent.","Use 4 strips of equal width to estimate the distance in the first 8 seconds.","Is your answer to Q26 an overestimate or an underestimate? Explain.","Find the average acceleration from t = 0 to t = 8.",
    "Estimate the speed at t = 4 s by drawing a tangent.","Find the average speed over the first 6 seconds.","Explain the difference between your answers to Q29 and Q30.","Estimate the speed at t = 7 s.",
    "A runner speeds up from 0 to 12 m/s in 4 s, runs at 12 m/s for T seconds, then slows to rest in 6 s. She covers 300 m. Find T.","Car A leaves at 09:00 at 60 km/h. Car B leaves the same place at 09:30 at 80 km/h on the same road. When does B catch A?",
    "Water flows at 2 litres per minute into a cylindrical tank of radius 30 cm. How fast does the depth rise? (Needs volume of a cylinder.)","A graph shows the temperature of a cooling cup of tea. What does the gradient of a tangent show?"],
 KA=["about 3 m/s²","44 m (strips at t = 0, 2, 4, 6, 8)","An overestimate: the trapezium tops lie above the curve","2 m/s²","about 4 m/s","3 m/s","Q29 is the speed at one instant (a tangent); Q30 is an average (a chord)","about 7 m/s","T = 20 s","11:00","about 0.71 cm per minute","The rate of cooling (°C per minute) at that time"])
CHK+=[("rl",v,e) for v,e in [(12/(40/60),18),(8/0.5,16),(20/0.5,40),(0.5*10*20+30*20+0.5*10*20,800),(800/50,16),(30/12,2.5),(15*20+0.5*15*6,345),(90/3,30),((8+20)/2*10,140),(2*(0/2+1+4+9+16/2),44),(16/8,2),(18/6,3),(2000/(math.pi*900),0.71)]]
# ================= Linear inequalities
NL=[numline(-3,5,[(2,False)],ray=(2,1)),numline(-4,4,[(-1,True)],ray=(-1,-1)),numline(-4,4,[(-2,False),(3,True)],seg=(-2,3)),numline(-2,6,[(0,True),(4,False)],seg=(0,4))]
S["h-inequalities"]=dict(title="Linear inequalities",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U509 U759","U738 U145","U337 U145"),
 ins=("Q1–4: write the inequality shown. Then solve, and list integers.","Unknowns on both sides, negatives, fractions and double inequalities.","Form and solve. Q34 needs solving quadratics."),
 G=NL+["Solve x + 5 > 9","Solve 3x ≤ 12","Solve 2x − 1 < 7","Solve "+Fr("x",3)+" ≥ 2","List the integers with −3 < x ≤ 1","List the integers with 2 ≤ x < 6","Solve 4x + 3 ≥ 15","Show x ≥ −2 on a number line."],
 GA=["x > 2","x ≤ −1","−2 < x ≤ 3","0 ≤ x < 4","x > 4","x ≤ 4","x < 4","x ≥ 6","−2, −1, 0, 1","2, 3, 4, 5","x ≥ 3","Filled circle at −2, arrow to the right"],
 R=["Solve 5x − 2 > 3x + 6","Solve 3(x − 2) ≤ 9","Solve 7 − 2x < 1","Solve "+Fr("x + 4",2)+" ≥ 5","Solve −5 < 2x + 1 ≤ 9","List the integers with −1 ≤ 3x + 2 < 14",
    "Solve 4 − x ≥ 2x − 8","Solve 2(3x + 1) > 4(x − 2)","Find the smallest integer with 5x − 7 > 20","Find the largest integer with 3(x + 4) < 40","Solve "+Fr("x",4)+" − 1 < 2","n is an integer and −6 < 2n ≤ 4. List the values of n."],
 RA=["x > 4","x ≤ 5","x > 3","x ≥ 6","−3 < x ≤ 4","−1, 0, 1, 2, 3","x ≤ 4","x > −5","6","9","x < 12","−2, −1, 0, 1, 2"],
 K=["A rectangle is (x + 3) cm by 5 cm. Its perimeter is more than 30 cm. Find the possible values of x.","Sam has £20. He buys a £4.25 notebook and some 75p pens. What is the greatest number of pens he can buy?",
    "x satisfies 3x − 1 > 8 and 2x + 5 ≤ 19. List the possible integers.","Solve "+Fr("2x − 1",3)+" > "+Fr("x + 2",4),"Solve 3 − "+Fr("x + 1",2)+" ≤ x","List the integers that satisfy x + 4 > 2x − 3 > 1.",
    "Explain why −2x > 6 gives x < −3.","A taxi costs £3 plus £1.80 per km. How far can you go for at most £21?","The mean of 5, 8 and x is more than 7. Find the possible values of x.",
    "Solve x² < 25","A number is doubled, then 3 is subtracted. The answer is between 5 and 21 inclusive. Find the range of possible numbers.","A triangle has sides x, x + 2 and 2x − 1 cm. Its perimeter is at most 41 cm, and x ≥ 5. Find the possible integer values of x."],
 KA=["x > 7","21 pens","4, 5, 6, 7","x > 2","x ≥ "+Fr(5,3),"3, 4, 5, 6","Dividing by a negative number reverses the inequality","10 km","x > 8","−5 < x < 5","4 ≤ x ≤ 12","5, 6, 7, 8, 9, 10"])
