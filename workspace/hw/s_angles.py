import math
from geo import fig, tri_aas
def D(a): return math.radians(a)
def P(r,a,o=(0,0)): return (o[0]+r*math.cos(D(a)),o[1]+r*math.sin(D(a)))
def meet(p,a1,q,a2):
    d1=(math.cos(D(a1)),math.sin(D(a1))); d2=(math.cos(D(a2)),math.sin(D(a2)))
    den=d1[0]*d2[1]-d1[1]*d2[0]; t=((q[0]-p[0])*d2[1]-(q[1]-p[1])*d2[0])/den; return (p[0]+t*d1[0],p[1]+t*d1[1])
GEO=[]
def F(name,pts,angles,exp={},W=178,H=132,**kw):
    kw.setdefault("pad",16); kw.setdefault("padx",24)
    for a in angles:
        lab=a[3]; GEO.append((name,pts,a[0],a[1],a[2],float(lab[:-1]) if lab.endswith("°") else exp.get(lab)))
    return fig(pts,angles=angles,names=kw.pop("names",[]),W=W,H=H,**kw)
def cq(t,s): return f'<div style="display: flex; flex-direction: column; gap: 2px"><span>{t}</span>{s}</div>'
FX="Find x. Give a reason."
def par(name,th,angles,exp,extra={},extrasegs=(),**kw):
    Qp=(4/math.tan(D(th)),4)
    pts={"L1":(-3.5,0),"R1":(5.5,0),"L2":(-3.5,4),"R2":(5.5,4),"P":(0,0),"Q":Qp,"S":P(1.6,180+th),"T":P(1.6,th,Qp)}; pts.update(extra)
    return F(name,pts,angles,exp,segs=[("L1","R1"),("L2","R2"),("S","T")]+list(extrasegs),marks=[("L1","R1"),("L2","R2")],**kw)
G=[];GA=[]
G.append(cq(FX,F("G1",{"A":(-4,0),"B":(4,0),"O":(0,0),"C":P(4.5,48)},[("O","B","C","48°"),("O","C","A","x")],{"x":132},segs=[("A","B"),("O","C")]))); GA.append("132°, angles on a straight line add to 180°")
G.append(cq(FX,F("G2",{"O":(0,0),"A":P(5,0),"B":P(5,110),"C":P(5,230)},[("O","A","B","110°"),("O","B","C","120°"),("O","C","A","x")],{"x":130},segs=[("O","A"),("O","B"),("O","C")]))); GA.append("130°, angles around a point add to 360°")
G.append(cq(FX,F("G3",{"A":P(5,32),"B":P(5,212),"C":P(5,96),"E":P(5,276),"O":(0,0)},[("O","A","C","64°"),("O","B","E","x")],{"x":64},segs=[("A","B"),("C","E")]))); GA.append("64°, vertically opposite angles are equal")
t=tri_aas(52,71,6); G.append(cq(FX,F("G4",{"A":t[0],"B":t[1],"C":t[2]},[("A","B","C","52°"),("B","A","C","71°"),("C","A","B","x")],{"x":57},segs=[("A","B"),("B","C"),("C","A")]))); GA.append("57°, angles in a triangle add to 180°")
t=tri_aas(70,70,6); G.append(cq("AC = BC. "+FX,F("G5",{"A":t[0],"B":t[1],"C":t[2]},[("C","A","B","40°"),("B","C","A","x")],{"x":70},segs=[("A","B"),("B","C"),("C","A")],names=["A","B","C"]))); GA.append("70°, base angles of an isosceles triangle are equal (180 − 40 = 140, ÷ 2)")
G.append(cq(FX,par("G6",58,[("P","R1","Q","58°"),("Q","L2","P","x")],{"x":58}))); GA.append("58°, alternate angles are equal")
G.append(cq(FX,par("G7",63,[("P","R1","Q","63°"),("Q","R2","T","x")],{"x":63}))); GA.append("63°, corresponding angles are equal")
G.append(cq(FX,par("G8",71,[("P","R1","Q","71°"),("Q","R2","P","x")],{"x":109}))); GA.append("109°, co-interior angles add to 180°")
t=tri_aas(48,65,6); G.append(cq(FX,F("G9",{"A":t[0],"B":t[1],"C":t[2],"E":(8.6,0)},[("A","B","C","48°"),("C","A","B","67°"),("B","E","C","x")],{"x":115},segs=[("A","E"),("B","C"),("C","A")]))); GA.append("115°, an exterior angle equals the sum of the two opposite interior angles")
A=(0,0);B=(6,0);Dq=P(4,95);C=meet(B,100,Dq,25)
G.append(cq(FX,F("G10",{"A":A,"B":B,"C":C,"D":Dq},[("A","B","D","95°"),("B","C","A","80°"),("D","A","C","110°"),("C","D","B","x")],{"x":75},segs=[("A","B"),("B","C"),("C","D"),("D","A")]))); GA.append("75°, angles in a quadrilateral add to 360°")
G.append(cq(FX,F("G11",{"O":(0,0),"A":(5,0),"B":(0,5),"C":P(5,34)},[("O","A","C","34°"),("O","C","B","x")],{"x":56},segs=[("O","A"),("O","B"),("O","C")],rights=[("O","A","B")]))); GA.append("56°, the angles make a right angle, 90°")
G.append(cq("Find x.",F("G12",{"A":(-4,0),"B":(4,0),"O":(0,0),"C":P(4.5,45)},[("O","B","C","x"),("O","C","A","3x")],{"x":45,"3x":135},segs=[("A","B"),("O","C")]))); GA.append("x = 45°, since x + 3x = 180")
# ---------- Great
R=[];RA=[]
t=tri_aas(48,74,7); C=t[2]
R.append(cq("MN is parallel to AB. "+FX.replace("a reason","reasons"),F("R1",{"A":t[0],"B":t[1],"C":C,"M":(C[0]-3,C[1]),"N":(C[0]+3,C[1])},[("C","M","A","48°"),("B","A","C","74°"),("C","A","B","x")],{"x":58},segs=[("A","B"),("B","C"),("C","A"),("M","N")],marks=[("A","B"),("M","N")],names=["A","B","C","M","N"],H=132))); RA.append("58°: angle NCB = 74° (alternate); 180 − 48 − 74 = 58 (straight line)")
t=tri_aas(72,72,6); R.append(cq("AB = AC. "+FX.replace("a reason","reasons"),F("R2",{"B":t[0],"C":t[1],"A":t[2],"D":(9.2,0)},[("A","B","C","36°"),("C","A","D","x")],{"x":108},segs=[("B","D"),("C","A"),("A","B")],names=["A","B","C","D"],H=132))); RA.append("108°: base angles (180 − 36) ÷ 2 = 72°; straight line 180 − 72 = 108")
Pp=P(5.5,250); Qq=meet(Pp,5,(0,0),290)
R.append(cq(FX.replace("a reason","reasons"),F("R3",{"O":(0,0),"U":P(3,70),"V":P(3,110),"P":Pp,"Q":Qq},[("O","U","V","40°"),("P","O","Q","65°"),("Q","P","O","x")],{"x":75},segs=[("U","P"),("V","Q"),("P","Q")],H=132))); RA.append("75°: angle POQ = 40° (vertically opposite); 180 − 40 − 65 = 75 (triangle)")
R.append(cq(FX.replace("a reason","reasons"),par("R4",62,[("Q","R2","P","118°"),("P","L1","S","x")],{"x":62},H=132))); RA.append("62°: co-interior 180 − 118 = 62; then vertically opposite")
A=(0,0);B=(7,0);Dq=P(4,72);C=meet(B,102,Dq,352);E=P(2.6,math.degrees(math.atan2(C[1]-Dq[1],C[0]-Dq[0])),C)
R.append(cq(FX.replace("a reason","reasons"),F("R5",{"A":A,"B":B,"C":C,"D":Dq,"E":E},[("A","B","D","72°"),("B","C","A","78°"),("C","B","E","70°",14),("D","A","C","x")],{"x":100},segs=[("A","B"),("B","C"),("D","E"),("D","A")],names=["A","B","C","D"],H=132))); RA.append("100°: angle BCD = 180 − 70 = 110 (straight line); 360 − 72 − 78 − 110 = 100 (quadrilateral)")
t=tri_aas(50,45,6); R.append(cq("Find x. Then find the largest angle.",F("R6",{"A":t[0],"B":t[1],"C":t[2]},[("A","B","C","2x",14),("B","C","A","x + 20",16,(-44,-7)),("C","A","B","3x + 10",16)],{"2x":50,"3x + 10":85,"x + 20":45},segs=[("A","B"),("B","C"),("C","A")],H=132))); RA.append("6x + 30 = 180, so x = 25; largest angle 85°")
R.append(cq("Find x.",F("R7",{"O":(0,0),"A":(5,0),"B":P(5,42.5),"C":P(5,117.5),"E":(-5,0)},[("O","A","B","x",16),("O","B","C","2x − 10",16,(8,-40)),("O","C","E","x + 20",14,(-42,-11))],{"x":42.5,"2x − 10":75,"x + 20":62.5},segs=[("A","E"),("O","B"),("O","C")],H=132))); RA.append("4x + 10 = 180, so x = 42.5°")
R.append(cq("Find y. Then find the largest angle.",F("R8",{"O":(0,0),"A":P(5,0),"B":P(5,144),"C":P(5,260)},[("O","A","B","3y",16),("O","B","C","2y + 20",14,(-42,6)),("O","C","A","100°",14)],{"3y":144,"2y + 20":116},segs=[("O","A"),("O","B"),("O","C")],H=132))); RA.append("5y + 120 = 360, so y = 48; largest angle 3y = 144°")
# ---------- Killer
K=[];KA=[]
h=3*math.tan(D(65)); pts={"A":(0,0),"B":(6,0),"C":(3,h),"M":(0,h),"N":(6,h)}
K.append(cq("MN is parallel to AB, and CA = CB. Find x, giving reasons.",F("K1",pts,[("C","N","B","65°"),("C","A","B","x")],{"x":50},segs=[("A","B"),("B","C"),("C","A"),("M","N")],marks=[("A","B"),("M","N")],names=["A","B","C","M","N"],W=200,H=130))); KA.append("50°: angle CBA = 65° (alternate); angle CAB = 65° (isosceles); 180 − 130 = 50")
Tp=(1.2,4); Bp=(0.6,0); Pm=meet(Tp,-35,Bp,50)
K.append(cq("The two lines are parallel. Find x. (Hint: draw a third parallel line through P.)",F("K2",{"L1":(-3,0),"R1":(5,0),"L2":(-3,4),"R2":(5,4),"T":Tp,"B":Bp,"P":Pm},[("T","R2","P","35°"),("B","R1","P","50°"),("P","T","B","x")],{"x":85},segs=[("L1","R1"),("L2","R2"),("T","P"),("P","B")],marks=[("L1","R1"),("L2","R2")],names=["P"],W=200,H=130))); KA.append("85°: alternate angles give 35° + 50° at P")
K.append(cq("Find x and y. Give reasons.",par("K3",70,[("P","R1","Q","3x + 10",28),("Q","L2","P","5x − 30",28),("Q","R2","P","y")],{"3x + 10":70,"5x − 30":70,"y":110},W=200,H=130))); KA.append("Alternate angles: 3x + 10 = 5x − 30, so x = 20 (70°); y = 180 − 70 = 110° (straight line)")
B_=(0,0);C_=(8,0);A_=meet(B_,32,C_,180-63);Dd=(math.hypot(*A_)**2/(2*A_[0]),0)
K.append(cq("AD = BD. Find x, giving reasons.",F("K4",{"A":A_,"B":B_,"C":C_,"D":Dd},[("B","C","A","32°"),("C","A","B","63°"),("A","D","C","x")],{"x":53},segs=[("B","C"),("C","A"),("A","B"),("A","D")],names=["A","B","C","D"],W=200,H=130))); KA.append("53°: angle BAD = 32° (isosceles); angle ADC = 64° (exterior angle of ABD); x = 180 − 64 − 63 = 53")
A=(0,0);B=(4.5,0);Dq=P(6,65);C=meet(B,65,Dq,330)
K.append(cq("Find x. Then show that AD is parallel to BC.",F("K5",{"A":A,"B":B,"C":C,"D":Dq},[("A","B","D","x + 15",14,(34,-22)),("B","C","A","2x + 15",14,(-36,-13)),("C","D","B","2x − 5",14,(-36,4)),("D","A","C","x + 35",14,(17,28))],{"x + 15":65,"2x + 15":115,"2x − 5":95,"x + 35":85},segs=[("A","B"),("B","C"),("C","D"),("D","A")],names=["A","B","C","D"],W=220,H=160))); KA.append("6x + 60 = 360, so x = 50. A + B = 65 + 115 = 180: co-interior angles add to 180°, so AD ∥ BC")
t=tri_aas(70,40,6)
K.append(cq("Ali says x = 70° “because base angles are equal”. Explain why he could be wrong.",F("K6",{"A":t[0],"B":t[1],"C":t[2]},[("A","B","C","70°"),("B","C","A","x")],{"x":40},segs=[("A","B"),("B","C"),("C","A")],W=200,H=130))); KA.append("The triangle is not marked isosceles, so the base angles need not be equal. With one angle known, x cannot be found")
t=tri_aas(55,65,6); C=t[2]
K.append(cq("Prove that the angles in a triangle add up to 180°. (Hint: use the line through C parallel to AB.)",F("K7",{"A":t[0],"B":t[1],"C":C,"M":(C[0]-3,C[1]),"N":(C[0]+3,C[1])},[("A","B","C","a"),("B","C","A","b"),("C","A","B","c")],{"a":55,"b":65,"c":60},segs=[("A","B"),("B","C"),("C","A"),("M","N")],marks=[("A","B"),("M","N")],names=["A","B","C","M","N"],W=200,H=130))); KA.append("Angle MCA = a and angle NCB = b (alternate). a + c + b lie on the straight line MN, so a + b + c = 180°")
t=tri_aas(50,62,6)
K.append(cq("Prove that the exterior angle e equals a + b.",F("K8",{"A":t[0],"B":t[1],"C":t[2],"E":(8.6,0)},[("A","B","C","a"),("C","A","B","b"),("B","C","A","c"),("B","E","C","e")],{"a":50,"b":68,"c":62,"e":118},segs=[("A","E"),("B","C"),("C","A")],W=200,H=130))); KA.append("a + b + c = 180 (triangle) and c + e = 180 (straight line), so e = a + b")
S={"h-angles":dict(title="Angle facts with reasons",cols=(4,4,2),fs=13,acols=(2,2,1),afs=12,pages=[("G","R"),("K",)],grow=(1,1,1),codes=("U628 U655 U390 U826","U628 U390 U826","U628 U655 U826"),
 ins=("One rule each. Always give a reason.","Two rules each. Give a reason for every step.","Three or more rules, algebra and proof. Write reasons in full sentences."),
 G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)}
