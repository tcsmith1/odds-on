import math
from fractions import Fraction as Fr
from sympy import sqrt as S_, nsimplify, simplify, pi as PI, Rational as Q, sin, cos, tan, rad, Symbol
from helpers import f, m, R
from geo import tri, svgwrap, _t, INK
S={}
# ================= EXACT TRIG VALUES =================
def rt(ang,known,kl,unk,ul="x",W=200,H=120,angle_lab=None):
    """right triangle, right angle at C. angle at A = ang. sides: 'opp','adj','hyp'."""
    a=math.radians(ang); A=(0,0); C=(math.cos(a)*math.cos(a)*1.0,0)
    # place A at origin, C on x-axis, B above C
    adj=1.0; opp=math.tan(a)
    P=[(0,0),(adj,0),(adj,opp)]   # A, C, B
    # sides: P0-P1 adj, P1-P2 opp, P2-P0 hyp
    idx={"adj":0,"opp":1,"hyp":2}; sides={idx[known]:kl}
    if unk: sides[idx[unk]]=ul
    return tri(P,sides=sides,angles={0:angle_lab or f"{ang}°"},right=1,W=W,H=H,label="Right-angled triangle")
TAB=('<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><table style="border-collapse: collapse; font-size: 13px">'
     '<tr>'+"".join(f'<td style="border: 1px solid #16181D; padding: 3px 9px; font-weight: 700; background: #F2F0EA; text-align: center">{h}</td>' for h in ["","0°","30°","45°","60°","90°"])+'</tr>'
     +"".join('<tr><td style="border: 1px solid #16181D; padding: 3px 9px; font-weight: 700; background: #F2F0EA">'+r+'</td>'+'<td style="border: 1px solid #16181D; width: 44px; height: 26px"></td>'*5+'</tr>' for r in ["sin","cos","tan"])
     +'</table><p style="margin: 0; font-size: 11.5px; color: #4A4E57">tan 90° is not defined: write a dash.</p></div>')
def r3(): return R(3)
def r2(): return R(2)
G=[("Complete the table of exact values (left).",f"sin: 0, {f(1,2)}, {f(R(2),2)}, {f(R(3),2)}, 1. cos: 1, {f(R(3),2)}, {f(R(2),2)}, {f(1,2)}, 0. tan: 0, {f(R(3),3)}, 1, {R(3)}, –"),
 ("sin 30° + cos 60°","1"),("4 cos 60°","2"),("tan 45° + sin 90°","2"),("6 sin 30°","3"),("2 sin 60°",R(3)),("cos 0° − sin 30°",f(1,2)),("10 tan 45°","10"),("2 cos 45°",R(2)),("3 tan 30°",R(3)),("tan 60° × tan 30°","1"),("8 sin 30° × cos 60°","2")]
v={"s0":0,"s30":Q(1,2),"s45":S_(2)/2,"s60":S_(3)/2,"s90":1,"c0":1,"c30":S_(3)/2,"c45":S_(2)/2,"c60":Q(1,2),"c90":0,"t0":0,"t30":S_(3)/3,"t45":1,"t60":S_(3)}
for k,val in v.items():
    fn={"s":sin,"c":cos,"t":tan}[k[0]]; assert simplify(fn(rad(int(k[1:])))-val)==0,k
assert v["s30"]+v["c60"]==1 and 4*v["c60"]==2 and simplify(2*v["c45"]-S_(2))==0 and simplify(3*v["t30"]-S_(3))==0 and simplify(v["t60"]*v["t30"]-1)==0 and 8*v["s30"]*v["c60"]==2
# Great: triangles, find x exactly (no calculator)
RT=[(30,"hyp","12 cm","opp","6 cm"),(60,"hyp","10 cm","adj","5 cm"),(45,"adj","7 cm","opp","7 cm"),(60,"adj","5 cm","opp",f"5{R(3)} cm"),
    (30,"hyp","20 cm","adj",f"10{R(3)} cm"),(45,"hyp","8 cm","opp",f"4{R(2)} cm"),(30,"adj","9 cm","opp",f"3{R(3)} cm"),(60,"opp","6 cm","hyp",f"4{R(3)} cm")]
chk=[(30,"hyp",12,"opp",6),(60,"hyp",10,"adj",5),(45,"adj",7,"opp",7),(60,"adj",5,"opp",5*S_(3)),(30,"hyp",20,"adj",10*S_(3)),(45,"hyp",8,"opp",4*S_(2)),(30,"adj",9,"opp",3*S_(3)),(60,"opp",6,"hyp",4*S_(3))]
for a,k,kv,u,uv in chk:
    A=rad(a); side={"opp":sin(A),"adj":cos(A),"hyp":1}; assert simplify(kv/side[k]*side[u]-uv)==0,(a,k,u)
Rq=[rt(a,k,kl,u) for a,k,kl,u,_ in RT]; RA=[f"x = {ans}" for *_,ans in RT]
# find the angle
Rq+=[f"Find the angle x.<br>"+tri([(0,0),(1,0),(1,math.tan(math.radians(30)))],sides={1:"4 cm",2:"8 cm"},angles={0:"x"},right=1,W=200,H=110,label="Right-angled triangle"),
     f"Find the angle x.<br>"+tri([(0,0),(1,0),(1,1)],sides={0:"6 cm",1:"6 cm"},angles={0:"x"},right=1,W=200,H=120,label="Right-angled triangle"),
     f"Find the angle x.<br>"+tri([(0,0),(1,0),(1,math.sqrt(3))],sides={0:"3√3",1:"9"},angles={0:"x"},right=1,W=200,H=125,label="Right-angled triangle"),
     f"Find the angle x.<br>"+tri([(0,0),(1,0),(1,math.sqrt(3))],sides={0:"5 cm",2:"10 cm"},angles={0:"x"},right=1,W=200,H=125,label="Right-angled triangle")]
RA+=["x = 30° (sin x = ½)","x = 45° (tan x = 1)",f"x = 60° (tan x = 9 ÷ 3{R(3)} = {R(3)})","x = 60° (cos x = ½)"]
assert simplify(9/(3*S_(3))-S_(3))==0
Rq=[q if q.startswith("Find") else "Find x exactly.<br>"+q for q in Rq]
K=[(f"Show that (sin 60°)² + (cos 60°)² = 1.",f"{f(3,4)} + {f(1,4)} = 1"),
 ("Work out the exact value of tan 30° × cos 30°. Give your answer as a fraction.",f"{f(R(3),3)} × {f(R(3),2)} = {f(3,6)} = {f(1,2)}"),
 ("An equilateral triangle has sides of 6 cm. Use exact trig values to find its exact area.",f"height 6 sin 60° = 3{R(3)}; area ½ × 6 × 3{R(3)} = 9{R(3)} cm²"),
 ("A ladder 8 m long leans against a wall at 60° to the ground. How far up the wall does it reach? Give an exact answer.",f"8 sin 60° = 4{R(3)} m"),
 ("Triangle ABC has a right angle at B. AC = 14 cm and angle BAC = 30°. Find the exact length of AB.",f"14 cos 30° = 7{R(3)} cm"),
 ("sin x = cos 60°, and x is acute. Find x.","x = 30°"),
 ("Write 2 sin 45° × cos 45° as a whole number.",f"2 × {f(R(2),2)} × {f(R(2),2)} = 1"),
 (f"Show that {f('tan 60°','tan 30°')} = 3.",f"{R(3)} ÷ {f(R(3),3)} = 3"),
 ("A ramp rises 5 m and makes an angle of 30° with the ground. Find the exact length of the ramp and the exact horizontal distance it covers.",f"length 5 ÷ sin 30° = 10 m; distance 10 cos 30° = 5{R(3)} m"),
 ("ABCD is a square of side 4 cm. Use exact trig values to show that the diagonal AC is 4√2 cm.",f"AC = 4 ÷ cos 45° = 4 ÷ {f(R(2),2)} = {f(8,R(2))} = 4{R(2)} cm")]
assert simplify(v["s60"]**2+v["c60"]**2-1)==0 and simplify(v["t30"]*v["c30"]-Q(1,2))==0 and simplify(Q(1,2)*6*6*v["s60"]-9*S_(3))==0 and simplify(14*v["c30"]-7*S_(3))==0 and simplify(2*v["s45"]*v["c45"]-1)==0 and simplify(v["t60"]/v["t30"]-3)==0 and simplify(5/v["s30"]*v["c30"]-5*S_(3))==0 and simplify(4/v["c45"]-4*S_(2))==0
def kite(h,la,ra,labs):
    """two right triangles sharing vertical BD. la, ra = angles at A and C"""
    ad=h/math.tan(math.radians(la)); dc=h/math.tan(math.radians(ra))
    W,H=230,140; sc=min((W-50)/(ad+dc),(H-40)/h); x0=25+((W-50)-sc*(ad+dc))/2; yb=H-22
    A=(x0,yb); D=(x0+ad*sc,yb); C=(x0+(ad+dc)*sc,yb); B=(D[0],yb-h*sc)
    b=f'<polygon points="{A[0]:.1f},{A[1]:.1f} {B[0]:.1f},{B[1]:.1f} {C[0]:.1f},{C[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/><line x1="{B[0]:.1f}" y1="{B[1]:.1f}" x2="{D[0]:.1f}" y2="{D[1]:.1f}" stroke="{INK}" stroke-width="1.5"/>'
    b+=f'<polyline points="{D[0]-9:.1f},{D[1]} {D[0]-9:.1f},{D[1]-9} {D[0]:.1f},{D[1]-9}" fill="none" stroke="{INK}" stroke-width="1.2"/>'
    for P_,n,dx,dy in [(A,"A",-9,4),(B,"B",0,-7),(C,"C",9,4),(D,"D",0,15)]: b+=_t(P_[0]+dx,P_[1]+dy,n,13,w=700)
    b+=_t(A[0]+(19 if la>=60 else 30),A[1]-6,f"{la}°",12)+_t(C[0]-30,C[1]-6,f"{ra}°",12)
    for (P1,P2,t,ox,oy) in labs:
        Pm={"A":A,"B":B,"C":C,"D":D}; p,q=Pm[P1],Pm[P2]; b+=_t((p[0]+q[0])/2+ox,(p[1]+q[1])/2+oy,t,12.5)
    return svgwrap(W,H,"Two right-angled triangles",b)
K+=[("Find the exact length of BC.<br>"+kite(5,30,45,[("A","B","10 cm",-14,-4),("B","C","x",12,-4)]),f"BD = 10 sin 30° = 5; BC = 5 ÷ sin 45° = 5{R(2)} cm"),
    ("Find the exact length of DC.<br>"+kite(6*math.sqrt(3),60,30,[("A","B","12 cm",-16,-2),("D","C","x",0,15)]),f"BD = 12 sin 60° = 6{R(3)}; DC = 6{R(3)} ÷ tan 30° = 18 cm"),
    ("Show that sin 30° + cos 30° × tan 30° = 1.",f"cos 30° × tan 30° = {f(R(3),2)} × {f(R(3),3)} = {f(1,2)}; {f(1,2)} + {f(1,2)} = 1"),
    (f"cos x = {f(R(3),2)} and x is acute. Find the exact value of tan x.",f"x = 30°, so tan x = {f(R(3),3)}")]
assert simplify(5/v["s45"]-5*S_(2))==0 and simplify(12*v["s60"]/v["t30"]-18)==0 and simplify(v["s30"]+v["c30"]*v["t30"]-1)==0
S["h-exacttrig"]=dict(title="Exact trig values",cols=(2,3,2),fs=14,acols=(1,4,2),pre={"G":TAB},prew=330,split={"G":6},cols2={"G":3},pages=[("G","R"),("K",)],grow=(0.55,1.25,1),
 codes=("U627 U319","U319","U319"),
 ins=("No calculator. Learn the table, then work out each value exactly.","No calculator. Q13–20: find x exactly. Q21–24: find the angle x.","No calculator. Give exact answers (surds or fractions)."),
 G=[a for a,_ in G],GA=[b for _,b in G],R=Rq,RA=RA,K=[a for a,_ in K],KA=[b for _,b in K])

# ================= CIRCLES, ARCS & SECTORS =================
def P(c,r,deg): return (c[0]+r*math.cos(math.radians(deg)),c[1]-r*math.sin(math.radians(deg)))
def lab(x,y,s,size=13): return _t(x,y,s,size)
def circ(kind,txt,W=125,H=104):
    c=(W/2,H/2); r=44; b=f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.8"/><circle cx="{c[0]}" cy="{c[1]}" r="2.2" fill="{INK}"/>'
    if kind=="r": e=P(c,r,25); b+=f'<line x1="{c[0]}" y1="{c[1]}" x2="{e[0]:.1f}" y2="{e[1]:.1f}" stroke="{INK}" stroke-width="1.5"/>'+lab((c[0]+e[0])/2-4,(c[1]+e[1])/2-6,txt)
    else: b+=f'<line x1="{c[0]-r}" y1="{c[1]}" x2="{c[0]+r}" y2="{c[1]}" stroke="{INK}" stroke-width="1.5"/>'+lab(c[0],c[1]-7,txt)
    return svgwrap(W,H,"Circle",b)
def sector(ang,txt,start=None,W=135,H=112,shade=True,ang_lab=None,r=64,arc_lab=None):
    st=(90-ang/2) if start is None else start
    # fit: compute bounds
    pts=[(0,0)]+[(r*math.cos(math.radians(st+t*ang/40)),r*math.sin(math.radians(st+t*ang/40))) for t in range(41)]
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    ox=(W-(max(xs)-min(xs)))/2-min(xs); oy=(H-(max(ys)-min(ys)))/2+max(ys)
    T=lambda p:(ox+p[0],oy-p[1]); O=T((0,0)); A=T(pts[1]); B=T(pts[-1])
    large=1 if ang>180 else 0
    b=f'<path d="M{O[0]:.1f} {O[1]:.1f} L{A[0]:.1f} {A[1]:.1f} A{r} {r} 0 {large} 0 {B[0]:.1f} {B[1]:.1f} Z" fill="{"#E8E5DA" if shade else "none"}" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    mid=math.radians(st+ang/2); rr=17 if ang>=60 else 27
    if ang<180: b+=f'<path d="M{O[0]+11*math.cos(math.radians(st)):.1f} {O[1]-11*math.sin(math.radians(st)):.1f} A11 11 0 0 0 {O[0]+11*math.cos(math.radians(st+ang)):.1f} {O[1]-11*math.sin(math.radians(st+ang)):.1f}" fill="none" stroke="{INK}" stroke-width="1.1"/>'
    b+=lab(O[0]+(rr+6)*math.cos(mid),O[1]-(rr+6)*math.sin(mid)+4,ang_lab or f"{ang}°",12)
    # radius label on first edge
    e=math.radians(st); nx,ny=math.sin(e),math.cos(e)
    b+=lab(O[0]+(A[0]-O[0])*0.62+nx*(12+len(txt)*2.2),O[1]+(A[1]-O[1])*0.62+ny*12+4,txt,12.5)
    if arc_lab: b+=lab(O[0]+(r+13)*math.cos(mid),O[1]-(r+13)*math.sin(mid)+4,arc_lab,12.5)
    return svgwrap(W,H,"Sector",b)
def semi(txt,W=150,H=95,quarter=False):
    r=56
    if quarter:
        O=(W/2-r/2,H/2+r/2); b=f'<path d="M{O[0]} {O[1]} L{O[0]+r} {O[1]} A{r} {r} 0 0 0 {O[0]} {O[1]-r} Z" fill="none" stroke="{INK}" stroke-width="1.8"/>'+lab(O[0]+r/2,O[1]+15,txt,12.5)
        b+=f'<polyline points="{O[0]+9},{O[1]} {O[0]+9},{O[1]-9} {O[0]},{O[1]-9}" fill="none" stroke="{INK}" stroke-width="1.2"/>'
        return svgwrap(W,H+10,"Quarter circle",b)
    O=(W/2,H/2+r/2); b=f'<path d="M{O[0]-r} {O[1]} A{r} {r} 0 0 1 {O[0]+r} {O[1]} Z" fill="none" stroke="{INK}" stroke-width="1.8"/>'+lab(O[0],O[1]+15,txt,12.5)
    return svgwrap(W,H,"Semicircle",b)
def rect_semi(w,h,wl,hl,W=210,H=110,mode="add"):
    """rectangle with semicircle on right end (add) or cut out (sub)"""
    s=min((W-80)/(w+h/2),(H-30)/h); x0=46; y0=(H-h*s)/2; X1=x0+w*s; r=h*s/2
    if mode=="add":
        b=f'<path d="M{x0} {y0} L{X1} {y0} A{r} {r} 0 0 1 {X1} {y0+h*s} L{x0} {y0+h*s} Z" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    else:
        b=f'<path d="M{x0} {y0} L{X1} {y0} A{r} {r} 0 0 0 {X1} {y0+h*s} L{x0} {y0+h*s} Z" fill="#E8E5DA" stroke="{INK}" stroke-width="1.8"/>'
    b+=lab((x0+X1)/2,y0-6,wl,12.5)+lab(x0-4,y0+h*s/2+4,hl,12.5).replace('text-anchor="middle"','text-anchor="end"')
    return svgwrap(W,H,"Composite shape",b)
def sq_quarter(sl,W=140,H=130):
    s=90; x0=(W-s)/2; y0=(H-s)/2+4
    b=f'<rect x="{x0}" y="{y0}" width="{s}" height="{s}" fill="#E8E5DA" stroke="{INK}" stroke-width="1.8"/><path d="M{x0} {y0+s} L{x0+s} {y0+s} A{s} {s} 0 0 0 {x0} {y0} Z" fill="#FFFFFF" stroke="{INK}" stroke-width="1.8"/>'+lab(x0+s/2,y0+s+15,sl,12.5)
    return svgwrap(W,H+12,"Square with a quarter circle",b)
def ring(r1,r2,W=170,H=150):
    c=(W/2,H/2); b=f'<circle cx="{c[0]}" cy="{c[1]}" r="66" fill="#E8E5DA" stroke="{INK}" stroke-width="1.8"/><circle cx="{c[0]}" cy="{c[1]}" r="36" fill="#FFFFFF" stroke="{INK}" stroke-width="1.8"/><circle cx="{c[0]}" cy="{c[1]}" r="2" fill="{INK}"/>'
    b+=f'<line x1="{c[0]}" y1="{c[1]}" x2="{c[0]+36}" y2="{c[1]}" stroke="{INK}" stroke-width="1.3"/><line x1="{c[0]}" y1="{c[1]}" x2="{c[0]}" y2="{c[1]-66}" stroke="{INK}" stroke-width="1.3"/>'
    b+=lab(c[0]+17,c[1]+14,r1,11.5)+lab(c[0]+20,c[1]-48,r2,12)
    return svgwrap(W,H,"Ring",b)
pi=math.pi
def r1(x): return f"{x:.1f}"
# Good: circles. Q1-6 in terms of π (no calc), Q7-12 to 1 dp (calculator)
G=[("Find the area.<br>"+circ("r","5 cm"),"25π cm²"),("Find the circumference.<br>"+circ("r","4 cm"),"8π cm"),
   ("Find the area.<br>"+circ("d","12 cm"),"36π cm²"),("Find the circumference.<br>"+circ("d","9 cm"),"9π cm"),
   ("Find the area.<br>"+circ("r","3.5 cm"),f"{r1(pi*3.5**2)} cm²"),("Find the circumference.<br>"+circ("d","15 cm"),f"{r1(pi*15)} cm"),
   ("Find the area.<br>"+circ("d","7.4 m"),f"{r1(pi*3.7**2)} m²"),("Find the circumference.<br>"+circ("r","2.8 m"),f"{r1(2*pi*2.8)} m"),
   ("A circle has area 49π cm². Find its radius.","7 cm"),("A circle has circumference 20π cm. Find its diameter.","20 cm"),
   ("Area of the semicircle.<br>"+semi("diameter 10 cm"),f"{f(25,2)}π cm² (12.5π)"),("Area of the quarter circle.<br>"+semi("radius 6 cm",quarter=True),"9π cm²")]
assert r1(pi*3.5**2)=="38.5" and r1(pi*15)=="47.1" and r1(pi*3.7**2)=="43.0" and r1(2*pi*2.8)=="17.6"
# Great: arcs and sectors
SEC=[(90,"8 cm","area",None),(120,"6 cm","arc",None),(60,"9 cm","area",None),(45,"12 cm","arc",None),(150,"4 cm","area",None),(72,"10 cm","arc",None),(40,"9 cm","perim",None),(300,"6 cm","area",None)]
BIG={300:48}
def sec_ans(a,r,k):
    rv=float(r.split()[0])
    if k=="area": return Fr(a,360)*rv*rv
    if k=="arc": return Fr(a,360)*2*rv
    return None
Rq=[];RA=[]
for a,r,k,_ in SEC:
    rv=int(r.split()[0]); word={"area":"Area of the sector","arc":"Arc length","perim":"Perimeter of the sector"}[k]
    Rq.append(f"{word}.<br>"+sector(a,r,r=BIG.get(a,64)))
    if k=="area": c=Fr(a,360)*rv*rv; RA.append(f"{c if c.denominator==1 else f(c.numerator,c.denominator)}π cm²")
    elif k=="arc": c=Fr(a,360)*2*rv; RA.append(f"{c}π cm")
    else: c=Fr(a,360)*2*rv; RA.append(f"{c}π + {2*rv} cm")
assert RA[0]=="16π cm²" and RA[1]=="4π cm" and RA[2].startswith(f(27,2)) and RA[3]=="3π cm" and RA[4].startswith(f(20,3)) and RA[5]=="4π cm" and RA[6]=="2π + 18 cm" and RA[7]=="30π cm²"
Rq+=["Perimeter of the semicircle.<br>"+semi("diameter 14 cm"),"Arc length.<br>"+sector(130,"7.5 cm"),"Area of the sector.<br>"+sector(35,"11 cm"),"Perimeter of the quarter circle.<br>"+semi("radius 8 cm",quarter=True)]
RA+=[f"7π + 14 = {r1(7*pi+14)} cm",f"{r1(130/360*2*pi*7.5)} cm",f"{r1(35/360*pi*121)} cm²",f"4π + 16 = {r1(4*pi+16)} cm"]
assert RA[-4]=="7π + 14 = 36.0 cm" and RA[-3]=="17.0 cm" and RA[-2]=="37.0 cm²" and RA[-1]=="4π + 16 = 28.6 cm"
# Killer
K=[("Find the shaded area, in terms of π.<br>"+ring("3 cm","8 cm"),"64π − 9π = 55π cm²"),
   ("Find the shaded area. Give your answer to 1 decimal place.<br>"+sq_quarter("10 cm"),f"100 − 25π = {r1(100-25*pi)} cm²"),
   ("Find the area of the shape, in terms of π.<br>"+rect_semi(12,8,"12 cm","8 cm"),"96 + 8π cm²"),
   ("Find the perimeter of the shaded shape. Give your answer to 1 decimal place.<br>"+rect_semi(12,8,"12 cm","8 cm",mode="sub"),f"12 + 12 + 8 + 4π = {r1(32+4*pi)} cm"),
   ("A sector has radius 9 cm and arc length 6π cm. Find the angle of the sector.","x/360 × 18π = 6π, x = 120°"),
   ("A sector of a circle with radius 12 cm has area 24π cm². Find the angle of the sector.","x/360 × 144π = 24π, x = 60°"),
   ("A circle has the same area as a square of side 10 cm. Find the radius of the circle, to 1 decimal place.",f"r = √(100 ÷ π) = {r1(math.sqrt(100/pi))} cm"),
   ("A bicycle wheel has diameter 70 cm. How many complete turns does it make in 1 km?",f"1000 ÷ (0.7π) = {1000/(0.7*pi):.1f}…, so 454 complete turns"),
   ("A sector has angle 80° and area 8π cm². Find its exact perimeter.","r² = 36, r = 6; arc = (80/360) × 12π = 8π/3; perimeter 12 + 8π/3 cm"),
   ("The area of a circle is 36π cm². The circumference of the same circle is kπ cm. Find k.","r = 6, circumference 12π: k = 12"),
   ("A semicircle has a perimeter of 36 cm. Find its radius, to 1 decimal place.",f"πr + 2r = 36, r = 36 ÷ (π + 2) = {r1(36/(pi+2))} cm"),
   ("A pizza of diameter 30 cm is cut into 8 equal slices. Find the length of crust on one slice, in terms of π.",f"30π ÷ 8 = {f('15π',4)} cm")]
assert r1(36/(pi+2))=="7.0" and r1(100-25*pi)=="21.5" and r1(32+4*pi)=="44.6" and r1(math.sqrt(100/pi))=="5.6" and int(1000/(0.7*pi))==454 and Fr(80,360)*36==8 and Fr(80,360)*12==Fr(8,3)
S["h-circlearea"]=dict(title="Circles, arcs & sectors",cols=(4,4,2),fs=13.5,acols=(3,3,2),grow=(1,1,1),pages=[("G","R"),("K",)],
 codes=("U604 U950","U221 U373","U221 U373 U950"),
 ins=("Q1–4 and Q9–12: in terms of π, no calculator. Q5–8: calculator, 1 decimal place.","Q13–20: in terms of π. Q21–24: calculator, 1 decimal place.","Exam-style: compound shapes, shaded areas and working backwards."),
 G=[a for a,_ in G],GA=[b for _,b in G],R=Rq,RA=RA,K=[a for a,_ in K],KA=[b for _,b in K])
