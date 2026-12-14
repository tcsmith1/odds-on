import math
from fractions import Fraction as Fr
from testgen import P, Q
import sk as _sk
from draw import side
from fh import frac, Fr as FD, plane
from geo import tri
from draw import side
from s_new8 import rot, enl, tr, vec
from sympy import symbols, solve, factor, simplify, sqrt, expand
x=symbols('x'); F=lambda a,b:frac(Fr(a,b)); ok=lambda a,b:abs(a-b)<1e-9; d1=lambda v:f"{v:.1f}"
names={"h-trig":("21","Trigonometry"),"h-volume":("22","Volume & surface area"),"h-transform":("25","Transformations"),"h-compound":("26","Compound interest"),
       "h-measures":("27","Speed, density"),"h-solvequad":("28","Solving quadratics"),"h-stdform":("30","Standard form"),"polygons":("48","Angles in polygons")}
full={"h-trig":"Trigonometry: SOH CAH TOA","h-volume":"Volume & surface area","h-transform":"Transformations","h-compound":"Compound interest, growth & decay",
      "h-measures":"Speed, density & pressure","h-solvequad":"Solving quadratic equations","h-stdform":"Standard form","polygons":"Angles in polygons"}
def grid(A,B): return plane(-5,5,-5,5,u=14,polys=[(A,"A","#E8E5DA"),(B,"B","#FFFFFF")],label="Shapes A and B on a grid",fs=8)
T1=[(1,1),(3,1),(1,2)]; E1=[(2,1),(3,1),(3,3)]; K1=[(2,2),(4,2),(4,4)]
B1=rot(T1,-90); B2=[(int(a),int(b)) for a,b in enl(E1,2,(1,1))]; B3=[(int(a),int(b)) for a,b in enl(K1,Fr(-1,2))]
for Pp in (B1,B2,B3): assert all(-5<=c<=5 for p in Pp for c in p),Pp
TA=tri([(0,0),(1,0),(1,math.tan(math.radians(52)))],sides={0:"x",2:"15 cm"},angles={0:"52°"},right=1,W=170,H=150,label="Right-angled triangle")
TB=tri([(0,0),(math.sqrt(144-49),0),(math.sqrt(144-49),7)],sides={1:"7 cm",2:"12 cm"},angles={0:"θ"},right=1,W=190,H=110,label="Right-angled triangle")
assert d1(15*math.cos(math.radians(52)))=="9.2" and d1(math.degrees(math.asin(7/12)))=="35.7"
h=5*math.sin(math.radians(72)); f=5*math.cos(math.radians(72)); assert d1(h)=="4.8" and d1(math.degrees(math.acos((f+0.5)/5)))=="65.9"
assert 12*8==96 and d1(4/3*math.pi*27)=="113.1" and solve(Fr(1,3)*36*x-96)==[8] and math.hypot(6,8)==10
assert round(2000*1.03**4,2)==2251.02 and round(18000*0.85**3,2)==11054.25 and min(n for n in range(1,40) if 1.04**n>=2)==18
assert 210/2.5==84 and ok(5*4*2*2.7,108) and 75/(45/60+30/40)==50
assert sorted(solve(x**2+x-12))==[-4,3] and sorted(solve(2*x**2-5*x-3))==[-Fr(1,2),3] and solve(x**2+2*x-35)==[-7,5]
assert factor(x**2+7*x+10)==(x+2)*(x+5) and factor(2*x**2+7*x+3)==(x+3)*(2*x+1) and simplify((x**2-9)/(x**2+5*x+6)-(x-3)/(x+2))==0 and expand(factor(3*x**2-12)-3*(x-2)*(x+2))==0 and len(factor(3*x**2-12).args)==3
assert ok(0.00042,4.2e-4) and 3e4*2e-7==6e-3 and 8e6/4e-2==2e8 and 3.2e4+5e3==3.7e4 and round(1.67e-27*6e23,6)==1.002e-3 and 1.5e8/3e5==500
qs=[
 Q("h-trig","Good",[P("Work out x. Give your answer to 1 decimal place.<br>"+TA,3,"9.2 cm","M1 cos 52° = x ÷ 15, M1 15 × cos 52°, A1",ans="x =",unit="cm")]),
 Q("h-volume","Good",[P(side("A prism has a cross-section of area 12 cm² and a length of 8 cm. Work out its volume.",_sk.triprism("12 cm²","8 cm"),w=175),1,"96 cm³",unit="cm³"),P(side("A cylinder has radius 4 cm and height 10 cm. Work out its volume. Give your answer in terms of π.",_sk.cylinder("4 cm","10 cm"),w=150),2,"160π cm³","M1 π × 4² × 10",unit="cm³")]),
 Q("h-transform","Good",[P(side("Describe fully the single transformation that maps A onto B.",grid(T1,B1),w=180),2,"Rotation 90° clockwise about (0, 0)","B1 rotation, B1 90° clockwise and (0, 0)",ans=""),P("Write down the column vector that translates (2, 3) to (−1, 5).",1,vec(-3,2),ans="")]),
 Q("h-compound","Good",[P("£2000 is invested at 3% per year compound interest. Work out its value after 4 years.",3,"£2251.02","M1 1.03, M1 2000 × 1.03⁴, A1",ans="£")]),
 Q("h-measures","Good",[P("A train travels 210 km in 2 hours 30 minutes. Work out its average speed in km/h.",3,"84 km/h","B1 2.5 hours, M1 210 ÷ 2.5, A1",unit="km/h")]),
 Q("h-solvequad","Good",[P("Solve x² + x − 12 = 0",3,"x = 3 or x = −4","M1 (x + 4)(x − 3), A1 A1",ans="x =")],calc=False),
 Q("h-stdform","Good",[P("Write 0.00042 in standard form.",1,"4.2 × 10⁻⁴"),P("Write 6.3 × 10⁵ as an ordinary number.",1,"630 000"),P("Work out (3 × 10⁴) × (2 × 10⁻⁷). Give your answer in standard form.",1,"6 × 10⁻³")],calc=False),
 Q("polygons","Good",[P("Work out the sum of the interior angles of an octagon.",1,"1080°",unit="°"),P("Work out the size of each exterior angle of a regular decagon.",1,"36°",unit="°"),P("Work out the size of each interior angle of a regular decagon.",1,"144°",unit="°")],calc=False),
 Q("h-trig","Great",[P("Work out the angle θ. Give your answer to 1 decimal place.<br>"+TB,3,"35.7°","M1 sin θ = 7 ÷ 12, M1 sin⁻¹(7 ÷ 12), A1",ans="θ =",unit="°")]),
 Q("h-volume","Great",[P("A sphere has a radius of 3 cm. Work out its volume to 1 decimal place. (Volume of a sphere = ⁴⁄₃πr³)",2,"113.1 cm³","M1 ⁴⁄₃ × π × 27",unit="cm³"),P("Work out its surface area in terms of π. (Surface area = 4πr²)",1,"36π cm²",unit="cm²")]),
 Q("h-transform","Great",[P(side("Describe fully the single transformation that maps A onto B.",grid(E1,B2),w=180),3,"Enlargement, scale factor 2, centre (1, 1)","B1 enlargement, B1 scale factor 2, B1 centre (1, 1)",ans="")]),
 Q("h-compound","Great",[P("A car is worth £18 000. Its value falls by 15% each year. Work out its value after 3 years.",3,"£11 054.25","M1 0.85, M1 18 000 × 0.85³, A1",ans="£")]),
 Q("h-measures","Great",[P("A metal cuboid measures 5 cm by 4 cm by 2 cm. The metal has a density of 2.7 g/cm³. Work out the mass of the cuboid.",3,"108 g","M1 volume 40 cm³, M1 40 × 2.7, A1",unit="g")]),
 Q("h-solvequad","Great",[P("Solve x² = 3x + 28",3,"x = 7 or x = −4","M1 x² − 3x − 28 = 0, M1 (x − 7)(x + 4), A1",ans="x =")],calc=False),
 Q("h-stdform","Great",[P("Work out (8 × 10⁶) ÷ (4 × 10⁻²). Give your answer in standard form.",2,"2 × 10⁸","M1 8 ÷ 4 and 10⁶⁻⁽⁻²⁾"),P("Work out 3.2 × 10⁴ + 5 × 10³. Give your answer in standard form.",1,"3.7 × 10⁴")],calc=False),
 Q("polygons","Great",[P("Each exterior angle of a regular polygon is 24°. How many sides does it have?",1,"15"),P("Each interior angle of a regular polygon is 162°. How many sides does it have?",2,"20","M1 exterior angle 18°")],calc=False),
 Q("h-trig","Killer",[P(side("A 5 m ladder rests against a wall at 72° to the ground. How high up the wall does it reach? Give your answer to 1 d.p.",_sk.ladder(),w=165),2,"4.8 m","M1 5 × sin 72°",unit="m"),P("The foot of the ladder slides 0.5 m further from the wall. Work out the new angle between the ladder and the ground.",2,"65.9°","M1 5 cos 72° + 0.5 = 2.045…, M1 cos⁻¹(2.045 ÷ 5)",unit="°")]),
 Q("h-volume","Killer",[P(side("A cone has a radius of 6 cm and a volume of 96π cm³. Work out its height, h, then its slant height, l.<br>(Volume of a cone = ⅓πr²h)",'<svg width="150" height="130" viewBox="0 0 150 130" role="img" aria-label="Cone with radius 6 cm, height h and slant height l" style="font-family: Inter, sans-serif; font-size: 12px"><path d="M30 105 A45 11 0 0 0 120 105" fill="none" stroke="#16181D" stroke-width="1.5"/><path d="M30 105 A45 11 0 0 1 120 105" fill="none" stroke="#16181D" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="75" y1="12" x2="30" y2="105" stroke="#16181D" stroke-width="1.5"/><line x1="75" y1="12" x2="120" y2="105" stroke="#16181D" stroke-width="1.5"/><line x1="75" y1="12" x2="75" y2="105" stroke="#16181D" stroke-width="1.2" stroke-dasharray="4 3"/><line x1="75" y1="105" x2="120" y2="105" stroke="#16181D" stroke-width="1.2"/><polyline points="75,97 83,97 83,105" fill="none" stroke="#16181D" stroke-width="1"/><text x="97" y="122" text-anchor="middle">6 cm</text><text x="66" y="66" text-anchor="middle" font-style="italic">h</text><text x="106" y="56" font-style="italic">l</text></svg>',w=150),4,"Height 8 cm; slant height 10 cm","M1 ⅓ × π × 36 × h = 96π, A1 h = 8, M1 √(6² + 8²), A1 10",ans="Height ______ cm, slant height",unit="cm")]),
 Q("h-transform","Killer",[P(side("Describe fully the single transformation that maps A onto B.",grid(K1,B3),w=180),3,"Enlargement, scale factor −½, centre (0, 0)","B1 enlargement, B1 scale factor −½, B1 centre (0, 0)",ans=""),P("The area of A is 2 cm². Work out the area of B.",1,"0.5 cm²","(½)² × 2",unit="cm²")]),
 Q("h-compound","Killer",[P("A town's population grows by 4% each year. After how many whole years will the population first be at least double what it is now?",4,"18 years","M1 1.04ⁿ ≥ 2, M1 trials (e.g. 1.04¹⁷ = 1.947…), M1 1.04¹⁸ = 2.025…, A1 18",unit="years")]),
 Q("h-measures","Killer",[P("A car travels 45 km at an average speed of 60 km/h, then 30 km at an average speed of 40 km/h. Work out its average speed for the whole journey.",4,"50 km/h","M1 45 ÷ 60 = 0.75 h, M1 30 ÷ 40 = 0.75 h, M1 75 ÷ 1.5, A1",unit="km/h")]),
 Q("h-solvequad","Killer",[P(side("A rectangle has length (x + 3) cm and width (x − 1) cm. Its area is 32 cm². Form and solve an equation to find x.",_sk.rect("(x + 3) cm","(x − 1) cm"),w=200),4,"x = 5","M1 (x + 3)(x − 1) = 32, M1 x² + 2x − 35 = 0, M1 (x + 7)(x − 5), A1 x = 5 (rejects −7)",ans="x =")],calc=False),
 Q("h-stdform","Killer",[P("A hydrogen atom has a mass of 1.67 × 10⁻²⁷ kg. Work out the mass of 6 × 10²³ hydrogen atoms. Give your answer in standard form.",2,"1.002 × 10⁻³ kg","M1 1.67 × 6 and 10⁻²⁷⁺²³",unit="kg"),P("The Sun is 1.5 × 10⁸ km from Earth. Light travels at 3 × 10⁵ km per second. How many minutes does light take to reach Earth?",2,"8⅓ minutes (8 min 20 s)","M1 1.5 × 10⁸ ÷ (3 × 10⁵) = 500 s",unit="minutes")]),
 Q("polygons","Killer",[P(side("A regular hexagon and a square share a side. Work out the size of angle x.",'<svg width="160" height="120" viewBox="0 0 160 120" role="img" aria-label="Regular hexagon and square sharing a side, with angle x at the shared vertex" style="font-family: Inter, sans-serif; font-size: 12px"><polygon points="94.6,40 60,20 25.4,40 25.4,80 60,100 94.6,80" fill="#F1EFE8" stroke="#16181D" stroke-width="1.5"/><polygon points="94.6,40 134.6,40 134.6,80 94.6,80" fill="#F1EFE8" stroke="#16181D" stroke-width="1.5"/><path d="M108.6 40 A14 14 0 0 0 82.5 33" fill="none" stroke="#16181D" stroke-width="1.2"/><text x="99" y="22" text-anchor="middle" font-style="italic">x</text><text x="60" y="64" text-anchor="middle" font-size="10.5" fill="#4A4E57">hexagon</text><text x="114.6" y="64" text-anchor="middle" font-size="10.5" fill="#4A4E57">square</text></svg>',w=160),2,"150°","M1 360 − 120 − 90",unit="°"),P("Explain why regular pentagons cannot fit together around a point without gaps.",2,"Each interior angle is 108°, and 360 is not a multiple of 108","B1 108, B1 explanation",ans="")],calc=False)]
T=dict(tier="Higher",no=3,grade="Grade 5 topics",title="Grade 5 check: test 3",range="21 to 30 and 48",names=names,full=full,qs=qs)
