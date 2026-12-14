import math
from fractions import Fraction as Fr
from bgen import T
TIER="H"; S={}
sub=lambda n:f"x<sub>{n}</sub>"
x2=2+3/1; x3=2+3/x2
u=[2]; [u.append(3*u[-1]-1) for _ in range(3)]
f=lambda v:v**3-5*v-1
it=[2.0]
for _ in range(3): it.append((5*it[-1]+1)**(1/3))
r=2.0
for _ in range(60): r=(5*r+1)**(1/3)
assert x2==5 and x3==2.6 and u==[2,5,14,41] and f(2)==-3 and f(3)==11 and round(r,2)==2.33
it4=f"{it[3]:.4f}"
ite=T("Iteration","A20",["iteration"],"U434 U168",
 G=[(f"{sub('n+1')} = 2 + 3 ÷ {sub('n')} and {sub(1)} = 1. Work out {sub(2)} and {sub(3)}.",f"{sub(2)} = 5, {sub(3)} = 2.6"),
    ("u<sub>n+1</sub> = 3u<sub>n</sub> − 1 and u<sub>1</sub> = 2. Work out u<sub>4</sub>.","5, 14, 41: u<sub>4</sub> = 41")],
 R=[("Show that x³ − 5x − 1 = 0 has a solution between x = 2 and x = 3.","At x = 2: −3. At x = 3: 11. The sign changes, so there is a root between them"),
    ("Show that x³ − 5x − 1 = 0 can be rearranged to x = ∛(5x + 1).","x³ = 5x + 1, so x = ∛(5x + 1)")],
 K=[(f"Use {sub('n+1')} = ∛(5{sub('n')} + 1) with {sub(1)} = 2 to find {sub(4)} to 4 decimal places.",f"{sub(2)} = {it[1]:.4f}…, {sub(3)} = {it[2]:.4f}…, {sub(4)} = {it4}"),
    ("Keep iterating to find the solution of x³ − 5x − 1 = 0 to 2 decimal places. Show how you know your answer is correct to 2 d.p.","x = 2.33: f(2.325) &lt; 0 and f(2.335) &gt; 0")],grow=(1,1,1.1))
assert f(2.325)<0<f(2.335)
assert 1.5/6>2.4/10 and 2.2/5>3.15/7.5 and 40*0.85<36*0.95 and 3*2.7<4*2.7*0.8 and round(370/1.16,2)==318.97 and 0.28*338+13.5<0.32*338 and not 0.28*337+13.5<0.32*337
bb=T("Best buys & money","R5, R11",["bestbuy"],"U659 U256",
 G=[("6 eggs cost £1.50. 10 eggs cost £2.40. Which is better value? Show how you decide.","25p per egg against 24p per egg: the 10 eggs"),
    ("A 500 g bag costs £2.20. A 750 g bag costs £3.15. Which is better value?","44p against 42p per 100 g: the 750 g bag")],
 R=[("Shop A sells a coat for £40 with 15% off. Shop B sells it for £36 with 5% off. Which shop is cheaper?","A: £34. B: £34.20. Shop A"),
    ("Packs cost £2.70 each. Offer 1: buy 3, get 1 free. Offer 2: 20% off every pack. Which offer is cheaper for 4 packs?","Offer 1: £8.10. Offer 2: £8.64. Offer 1")],
 K=[("A phone costs £320 in the UK or €370 in France. £1 = €1.16. Where is it cheaper, and by how much in pounds?","€370 = £318.97: France, by £1.03"),
    ("Tariff A: 28p per unit plus 45p a day. Tariff B: 32p per unit, no daily charge. For a 30-day month, how many units must you use for A to be cheaper?","0.28u + 13.50 &lt; 0.32u: more than 337.5, so 338 units or more")],grow=(1,1,1.1))
add=lambda A,B,k:tuple(A[i]+k*(B[i]-A[i]) for i in range(2))
assert add((0,0),(10,0),Fr(2,5))==(4,0) and add((1,2),(13,8),Fr(1,3))==(5,4) and add((-2,3),(6,-1),Fr(3,4))==(4,0)
assert add((0,1),(9,7),Fr(2,3))==(6,5) and (2+4*2,5+4*2)==(10,13) and -1.5*6+14==5
lr=T("Point dividing a line in a ratio","G11, G25",["line_ratio"],"",
 G=[("A is (0, 0) and B is (10, 0). P divides AB in the ratio 2 : 3. Find the coordinates of P.","(4, 0)"),
    ("Find the midpoint of (2, 5) and (8, 1).","(5, 3)")],
 R=[("A is (1, 2) and B is (13, 8). P is on AB with AP : PB = 1 : 2. Find P.","A + ⅓(12, 6) = (5, 4)"),
    ("A is (−2, 3) and B is (6, −1). P divides AB in the ratio 3 : 1. Find P.","A + ¾(8, −4) = (4, 0)")],
 K=[("A is (2, 5). P is (4, 7). P divides AB in the ratio 1 : 3. Find the coordinates of B.","AP = (2, 2) is ¼ of AB: B = (10, 13)"),
    ("A is (0, 1) and B is (9, 7). P is on AB with AP : AB = 2 : 3. Find the equation of the line through P perpendicular to AB.","P = (6, 5), gradient of AB = ⅔: y = −1.5x + 14")],grow=(1,1,1.1),weight=0.95)
seg=9*math.pi-18; ang=2*math.degrees(math.asin(4/5)); arc=ang/360*10*math.pi
assert math.hypot(4,3)==5 and math.sqrt(13**2-5**2)==12 and round(seg,1)==10.3 and round(arc,1)==9.3
pc=T("Parts of a circle","G9",["circle_vocab"],"U767",
 G=[("Name each: a) a line from the centre to the circle b) a line that touches the circle at one point c) a line joining two points on the circle","a) Radius b) Tangent c) Chord"),
    ("What is the difference between a sector and a segment?","Sector: between two radii and an arc. Segment: between a chord and an arc")],
 R=[("A chord of length 8 cm is 3 cm from the centre of a circle. Find the radius.","√(4² + 3²) = 5 cm"),
    ("P is 13 cm from the centre of a circle with radius 5 cm. Find the length of a tangent from P to the circle.","√(13² − 5²) = 12 cm")],
 K=[("A chord makes an angle of 90° at the centre of a circle with radius 6 cm. Find the area of the minor segment to 1 d.p.","9π − 18 = 10.3 cm²"),
    ("A chord of length 8 cm is in a circle of radius 5 cm. Find the length of the minor arc to 1 d.p.","Angle = 2 sin⁻¹(0.8) = 106.3°: arc = 9.3 cm")],grow=(1,1,1.1),weight=0.95)
S["H3"]=dict(title="Iteration, best buys & circles",pages=[[ite,bb],[lr,pc]])
