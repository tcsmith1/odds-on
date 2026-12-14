import math
S='stroke="#16181D" stroke-width="1.5"'; FILL='fill="#F1EFE8"'
def svg(w,h,body,label):
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" style="font-family: Inter, sans-serif; font-size: 12px">{body}</svg>'
def t(x,y,s,a="middle",it=False,sz=None,col=None):
    return f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{a}"{" font-style=\"italic\"" if it else ""}{f" font-size=\"{sz}\"" if sz else ""}{f" fill=\"{col}\"" if col else ""}>{s}</text>'
def poly(pts,fill=True): return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" {FILL if fill else "fill=\"none\""} {S}/>'
def line(a,b,dash=False,w=1.5): return f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#16181D" stroke-width="{w}"{" stroke-dasharray=\"4 3\"" if dash else ""}/>'
def ra(p,u,v,s=8):
    q1=(p[0]+u[0]*s,p[1]+u[1]*s); q2=(q1[0]+v[0]*s,q1[1]+v[1]*s); q3=(p[0]+v[0]*s,p[1]+v[1]*s)
    return f'<polyline points="{q1[0]:.1f},{q1[1]:.1f} {q2[0]:.1f},{q2[1]:.1f} {q3[0]:.1f},{q3[1]:.1f}" fill="none" stroke="#16181D" stroke-width="1"/>'
def ang(p,a1,a2,r=14):
    """arc at p from direction a1 to a2 (degrees, maths convention, counterclockwise)"""
    x1,y1=p[0]+r*math.cos(math.radians(a1)),p[1]-r*math.sin(math.radians(a1)); x2,y2=p[0]+r*math.cos(math.radians(a2)),p[1]-r*math.sin(math.radians(a2))
    big=1 if (a2-a1)%360>180 else 0
    return f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 {big} 0 {x2:.1f} {y2:.1f}" fill="none" stroke="#16181D" stroke-width="1"/>'
def at(p,a,r): return (p[0]+r*math.cos(math.radians(a)),p[1]-r*math.sin(math.radians(a)))
def dirn(p,q): return math.degrees(math.atan2(-(q[1]-p[1]),q[0]-p[0]))
NDA=lambda w,h: t(w-2,h-2,"Not drawn accurately","end",sz=9,col="#6B6F78")
def tri_angles(A,B,C,la,lb,lc,w=170,h=125,label="Triangle"):
    b=poly([A,B,C])
    for p,(q,r),l in ((A,(B,C),la),(B,(C,A),lb),(C,(A,B),lc)):
        d1,d2=dirn(p,q),dirn(p,r); lo,hi=sorted([d1,d2])
        if hi-lo>180: lo,hi=hi,lo+360
        b+=ang(p,lo,hi,13); m=(lo+hi)/2; x,y=at(p,m,33 if len(l)>3 else 27); b+=t(x,y+4,l,it=("x" in l))
    return svg(w,h,b+NDA(w,h),label)
def triangle3(la,lb,lc,label): return tri_angles((15,105),(175,105),(60,15),la,lb,lc,w=190,label=label)
def isos(top,label):
    A=(85,12);B=(30,105);C=(140,105); b=poly([A,B,C])
    b+=ang(A,dirn(A,B),dirn(A,C)+360 if dirn(A,C)<dirn(A,B) else dirn(A,C),14)
    b+=t(85,46,top)
    for P,Q in ((A,B),(A,C)):
        m=((P[0]+Q[0])/2,(P[1]+Q[1])/2); b+=line((m[0]-5,m[1]-3),(m[0]+5,m[1]+3),w=1.2) if P==A and Q==B else line((m[0]-5,m[1]+3),(m[0]+5,m[1]-3),w=1.2)
    return svg(170,125,b+NDA(170,125),label)
def straight(a_lab,b_lab,deg=125):
    P=(85,70); b=line((10,70),(160,70))+line(P,at(P,180-deg+0 if False else 180-deg,70))
    # angle on left side = deg (between ray and left), right = 180-deg
    r=180-deg; b+=ang(P,r,180,14)+ang(P,0,r,20)
    x,y=at(P,(r+180)/2,32); b+=t(x,y+4,a_lab); x,y=at(P,r/2,36); b+=t(x,y+4,b_lab,it=True)
    return svg(170,90,b+NDA(170,90),"Two angles on a straight line")
def point4(labs,sizes):
    P=(80,62); b=""; a=10
    dirs=[]
    for s in sizes: dirs.append(a); a+=s
    for d in dirs: b+=line(P,at(P,d,55))
    a=10
    for s,l in zip(sizes,labs): b+=ang(P,a,a+s,12); x,y=at(P,a+s/2,28); b+=t(x,y+4,l,it=("x" in l)); a+=s
    return svg(165,125,b+NDA(165,125),"Four angles at a point")
def rect(wl,hl,diag=False,w=150,h=95,inner=""):
    b=poly([(15,15),(125,15),(125,70),(15,70)])
    if diag: b+=line((15,70),(125,15),dash=True)
    b+=t(70,86,wl)+t(130,47,hl,"start")
    if inner: b+=t(70,46,inner,sz=11)
    return svg(200 if len(hl)>5 else 170,h,b,"Rectangle")
def square(inner):
    b=poly([(40,8),(100,8),(100,68),(40,68)])+t(70,86,inner,sz=11)
    return svg(140,92,b,"Square")
def tri_bh(bl,hl,inner=""):
    A=(15,85);B=(135,85);C=(95,12); b=poly([A,B,C])+line(C,(95,85),dash=True)+ra((95,85),(-1,0),(0,-1),7)
    b+=t(75,101,bl)+t(90,58,hl,"end",it=(len(hl)==1))
    return svg(150,106,b,"Triangle with base and perpendicular height")
def trap(a,bb,hh):
    b=poly([(45,15),(105,15),(135,80),(15,80)])+line((60,15),(60,80),dash=True)+ra((60,80),(1,0),(0,-1),7)
    b+=t(75,11,a)+t(75,96,bb)+t(65,52,hh,"start")
    return svg(150,102,b,"Trapezium")
def equi(lab):
    A=(15,95);B=(125,95);C=(70,5); b=poly([A,B,C])+t(70,111,lab)+t(30,48,lab,"end")+t(110,48,lab,"start")
    return svg(155,115,b,"Equilateral triangle")
def hexa(inner):
    c=(70,58); pts=[at(c,90+60*k,48) for k in range(6)]; b=poly(pts)+t(70,122,inner,sz=11)
    return svg(140,128,b,"Regular hexagon")
def cuboid(l,wd,ht):
    o=40; f=[(o,40),(o+90,40),(o+90,95),(o,95)]
    b=poly(f)+poly([(o,40),(o+30,18),(o+120,18),(o+90,40)])+poly([(o+90,40),(o+120,18),(o+120,73),(o+90,95)])
    b+=t(o+45,111,l)+t(o+109,92,wd,"start")+t(o-5,71,ht,"end")
    return svg(215 if len(wd)>4 else 200,116,b,"Cuboid")
def cylinder(r,h):
    return '<svg width="150" height="125" viewBox="0 -12 150 125"'+_cyl(r,h).split('viewBox="0 0 150 115"',1)[1]
def _cyl(r,h):
    b=f'<path d="M20 20 A40 10 0 0 0 100 20 A40 10 0 0 0 20 20" {FILL} {S}/>'+line((20,20),(20,95))+line((100,20),(100,95))
    b+=f'<path d="M20 95 A40 10 0 0 0 100 95" fill="none" {S}/><path d="M20 95 A40 10 0 0 1 100 95" fill="none" stroke="#16181D" stroke-width="1.1" stroke-dasharray="4 3"/>'
    b+=line((60,20),(100,20),w=1.2)+f'<circle cx="60" cy="20" r="1.8" fill="#16181D"/>'+t(80,6,r)+t(106,62,h,"start")
    return svg(150,115,b,"Cylinder")
def triprism(area,length):
    F=[(15,95),(65,95),(15,40)]; d=(70,-40)
    b=poly([(65,95),(65+d[0],95+d[1]),(15+d[0],40+d[1]),(15,40)])+poly([(15,40),(15+d[0],40+d[1]),(15+d[0],95+d[1]),(15,95)],fill=False).replace('stroke-width="1.5"','stroke-width="1.1" stroke-dasharray="4 3"')
    b+=poly(F)+t(15,112,"Cross-section: "+area,"start",sz=10.5)+t(108,86,length,"start")
    return svg(175,118,b,"Triangular prism")
def right_tri(hyp,side,x):
    A=(15,90);B=(140,90);C=(140,20); b=poly([A,B,C])+ra(B,(-1,0),(0,-1),8)
    b+=t(68,48,hyp,"end")+t(146,58,side,"start")+t(78,106,x,it=True)
    return svg(185,110,b+NDA(185,110),"Right-angled triangle")
def ladder():
    W=(115,10);G=(115,100);F=(45,100); b=line((115,5),G,w=2.5)+line((10,100),(155,100),w=2.5)+line(F,(115,22),w=1.8)
    b+=ang(F,0,dirn(F,(115,22)),16)+t(73,93,"72°","start",sz=11)+t(70,55,"5 m","end")+t(121,62,"h","start",it=True)+ra(G,(-1,0),(0,-1),7)
    return svg(165,110,b+NDA(165,110),"Ladder against a wall")
def path_rect(outer_l,outer_w,inner_l,inner_w,path):
    b=f'<rect x="15" y="12" width="150" height="100" fill="#D9E8D2" stroke="#16181D" stroke-width="1.5"/><rect x="30" y="27" width="120" height="70" fill="#F1EFE8" stroke="#16181D" stroke-width="1.5"/>'
    b+=t(90,66,"Lawn",sz=11,col="#4A4E57")+t(90,90,inner_l,sz=11)+t(144,66,inner_w,"end",sz=11)+t(90,23,path,sz=10)
    return svg(180,122,b,"Rectangular lawn with a path all round it")
def ptable(heads,vals,lab0=("Colour","Probability")):
    td='style="border: 1.3px solid #16181D; padding: 3px 12px; text-align: center"'
    return ('<table style="border-collapse: collapse; font-size: 14px; margin: 4px 0">'
            f'<tr><td {td[:-1]}; font-weight: 700; background: #F2F0EA">{lab0[0]}</td>'+"".join(f'<td {td}>{h}</td>' for h in heads)+'</tr>'
            f'<tr><td {td[:-1]}; font-weight: 700; background: #F2F0EA">{lab0[1]}</td>'+"".join(f'<td {td}>{v}</td>' for v in vals)+'</tr></table>')
def para_diag():
    A=(20,95);B=(130,95);C=(165,20);D=(55,20)
    b=poly([A,B,C,D])+line(A,C,dash=True)
    for p,l,dx,dy in ((A,"A",-10,6),(B,"B",4,12),(C,"C",6,0),(D,"D",-12,0)): b+=t(p[0]+dx,p[1]+dy,l,"start" if dx>0 else "end",it=True)
    return svg(185,110,b,"Parallelogram ABCD with diagonal AC")
def _ticks(a,c,n):
    import math
    m=((a[0]+c[0])/2,(a[1]+c[1])/2); dx,dy=c[0]-a[0],c[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L; px,py=-uy,ux
    out=""
    for k in range(n):
        o=(k-(n-1)/2)*4
        cx,cy=m[0]+ux*o,m[1]+uy*o
        out+=line((cx-px*5,cy-py*5),(cx+px*5,cy+py*5),w=1.3)
    return out
def kite_diag():
    P=(85,18);Q=(40,63);R=(85,128);S=(130,63)
    b=poly([P,Q,R,S])+line(P,R,dash=True)
    b+=_ticks(P,Q,1)+_ticks(P,S,1)+_ticks(Q,R,2)+_ticks(S,R,2)
    for p,l,dx,dy in ((P,"P",0,-4),(Q,"Q",-9,4),(R,"R",0,14),(S,"S",9,4)): b+=t(p[0]+dx,p[1]+dy,l,it=True)
    return svg(170,148,b,"Kite PQRS with PQ = PS, QR = SR and diagonal PR")
