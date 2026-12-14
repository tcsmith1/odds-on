import math, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
INK="#16181D"; FS=17
def P(a,r=1): return (r*math.cos(math.radians(a)), r*math.sin(math.radians(a)))
def new(w=2.7,h=1.25):
    f,ax=plt.subplots(figsize=(w,h)); ax.set_aspect("equal"); ax.axis("off"); return f,ax
def seg(ax,a,b,lw=2.3): ax.plot([a[0],b[0]],[a[1],b[1]],color=INK,lw=lw,solid_capstyle="round")
def ang(ax,v,d1,d2,lab,r=0.28,lr=None,fs=FS):
    # arc counter-clockwise from direction d1 to d2 (degrees)
    if d2<d1: d2+=360
    ax.add_patch(Arc(v,2*r,2*r,theta1=d1,theta2=d2,color=INK,lw=1.2))
    m=(d1+d2)/2; c,sn=math.cos(math.radians(m)),math.sin(math.radians(m)); d=r+0.07
    ha="left" if c>0.35 else "right" if c<-0.35 else "center"; va="bottom" if sn>0.35 else "top" if sn<-0.35 else "center"
    ax.text(v[0]+d*c,v[1]+d*sn,lab,ha=ha,va=va,fontsize=fs,color=INK)
def arrow(ax,p,d=0,n=1):
    for i in range(n):
        q=(p[0]+i*0.09,p[1]); ax.annotate("",xy=(q[0]+0.06*math.cos(math.radians(d)),q[1]),xytext=(q[0]-0.06,q[1]),arrowprops=dict(arrowstyle="-|>",color=INK,lw=1.2,mutation_scale=9))
def tick(ax,a,b,n=1,f=0.5):
    m=(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f); dx,dy=b[0]-a[0],b[1]-a[1]; L=math.hypot(dx,dy); px,py=-dy/L*0.07,dx/L*0.07; ux,uy=dx/L*0.04,dy/L*0.04
    for i in range(n):
        o=(i-(n-1)/2); c=(m[0]+ux*o,m[1]+uy*o); seg(ax,(c[0]-px,c[1]-py),(c[0]+px,c[1]+py),lw=1.3)
def lab(ax,p,t,dx=0,dy=0,fs=16): ax.text(p[0]+dx,p[1]+dy,t,ha="center",va="center",fontsize=fs,color=INK,fontweight="bold")
def save(f,name):
    f.savefig(f"img/{name}.png",dpi=260,bbox_inches="tight",pad_inches=0.03,transparent=True); plt.close(f)
def parallel(theta,labs,L=1.8):
    """labs: list of (which 'P' or 'Q', quadrant in 'ar','al','br','bl', text)"""
    f,ax=new(2.9,1.5)
    Q=(0,0); Pp=(L/math.tan(math.radians(theta)),L)
    for y in (0,L): seg(ax,(-1.3,y),(1.7,y))
    arrow(ax,(-0.95,0)); arrow(ax,(-0.95,L))
    t=0.55; d=(math.cos(math.radians(theta)),math.sin(math.radians(theta)))
    seg(ax,(Q[0]-d[0]*t,Q[1]-d[1]*t),(Pp[0]+d[0]*t,Pp[1]+d[1]*t))
    Q2={"ar":(0,theta),"al":(theta,180),"bl":(180,180+theta),"br":(180+theta,360)}
    for w,quad,text in labs:
        v=Q if w=="Q" else Pp; d1,d2=Q2[quad]; ang(ax,v,d1,d2,text,r=0.2,lr=0.5 if len(text)>3 else 0.4)
    ax.set_xlim(-1.35,1.95); ax.set_ylim(-0.55,L+0.55); return f
import os; os.makedirs("img",exist_ok=True)
save(parallel(62,[("Q","ar","62°"),("P","bl","x")]),"g1")
save(parallel(65,[("P","br","115°"),("Q","ar","x")],L=2.0),"r2")
save(parallel(70,[("Q","ar","3x + 10"),("P","ar","2x + 30")]),"r4")
save(parallel(80,[("P","br","3x + 10"),("Q","ar","2x + 20")],L=2.2),"k2")
# g2 triangle 48, 71, x
def tri(A,B,C):  # angles at A,B from base; returns apex
    a=math.radians(A); b=math.radians(B); base=2.0
    # apex from A at angle A, from B at angle 180-B
    t=base*math.sin(b)/math.sin(a+b); X=(t*math.cos(a),t*math.sin(a)); return (0,0),(base,0),X
f,ax=new(); A,Bv,X=tri(48,71,61); seg(ax,A,Bv); seg(ax,Bv,X); seg(ax,X,A)
ang(ax,A,0,48,"48°",r=0.25,lr=0.55); ang(ax,Bv,180-71,180,"71°",r=0.22,lr=0.5); ang(ax,X,180+48,360-71,"x",r=0.18,lr=0.36); save(f,"g2")
# g3 around a point 140, 95, x
f,ax=new(2.4,1.35); O=(0,0)
for a in (10,150,245): seg(ax,O,P(a,1))
ang(ax,O,10,150,"140°",r=0.22,lr=0.5); ang(ax,O,150,245,"95°",r=0.26,lr=0.55); ang(ax,O,245,370,"x",r=0.2,lr=0.42)
ax.set_xlim(-1.05,1.05); ax.set_ylim(-0.95,0.75); save(f,"g3")
# g4 straight line 134 and x
f,ax=new(2.6,1.05); O=(0,0); seg(ax,(-1.3,0),(1.3,0)); seg(ax,O,P(46,1.1))
ang(ax,O,46,180,"134°",r=0.22,lr=0.55); ang(ax,O,0,46,"x",r=0.32,lr=0.5); ax.set_ylim(-0.15,0.9); save(f,"g4")
# r1 isosceles apex 40
f,ax=new(2.4,1.4); base=1.2; h=(base/2)/math.tan(math.radians(20)); A=(0,0); Bv=(base,0); X=(base/2,h)
s=2.4/h; A=(0,0); Bv=(base*s,0); X=(base/2*s,h*s)
seg(ax,A,Bv); seg(ax,Bv,X); seg(ax,X,A); tick(ax,A,X,f=0.38); tick(ax,Bv,X,f=0.38)
ang(ax,X,250,290,"40°",r=0.8); ang(ax,A,0,70,"x",r=0.22); save(f,"r1")
# r3 exterior angle: 52 at left, 67 at top, exterior at right
f,ax=new(2.8,1.25); A,Bv,X=tri(52,61,67); seg(ax,A,(Bv[0]+0.8,0)); seg(ax,Bv,X); seg(ax,X,A)
ang(ax,A,0,52,"52°",r=0.25,lr=0.55); ang(ax,X,180+52,360-61,"67°",r=0.32); ang(ax,Bv,0,180-61,"x",r=0.2,lr=0.42); save(f,"r3")
# k1 AB = AC, BC extended to D, ACD = 112
f,ax=new(2.9,1.35); A,Bv,X=tri(68,68,44); Dp=(Bv[0]+0.9,0)
seg(ax,A,Dp); seg(ax,Bv,X); seg(ax,X,A); tick(ax,A,X); tick(ax,Bv,X)
ang(ax,Bv,0,180-68,"112°",r=0.2,lr=0.48,fs=18)
lab(ax,X,"A",dy=0.2); lab(ax,A,"B",dx=-0.12,dy=-0.08); lab(ax,Bv,"C",dx=0.0,dy=-0.16); lab(ax,Dp,"D",dx=0.1,dy=-0.1); save(f,"k1")
# k4 arrowhead between parallel lines: AB top, CD bottom, E to the right
f,ax=new(2.9,1.6); GAP=1.6; Bt=(0,GAP); Db=(0,0)
a1,a2=math.radians(38),math.radians(47)
# solve B + t(cos a1, -sin a1) = D + u(cos a2, sin a2)
import numpy as np
M=np.array([[math.cos(a1),-math.cos(a2)],[-math.sin(a1),-math.sin(a2)]]); rhs=np.array([0,-GAP]); t,u=np.linalg.solve(M,rhs)
E=(t*math.cos(a1),GAP-t*math.sin(a1))
seg(ax,(-0.6,GAP),(2.4,GAP)); seg(ax,(-0.6,0),(2.4,0)); arrow(ax,(-0.35,GAP)); arrow(ax,(-0.35,0))
seg(ax,Bt,E); seg(ax,Db,E)
ang(ax,Bt,-38,0,"38°",r=0.45,fs=17); ang(ax,Db,0,47,"47°",r=0.45,fs=17)
dEB=math.degrees(math.atan2(Bt[1]-E[1],Bt[0]-E[0])); dED=math.degrees(math.atan2(Db[1]-E[1],Db[0]-E[0]))%360
ax.add_patch(Arc(E,0.3,0.3,theta1=dEB,theta2=dED,color=INK,lw=1.2))
lab(ax,(2.4,GAP),"A",dx=0.14); lab(ax,Bt,"B",dy=0.15); lab(ax,(2.4,0),"C",dx=0.14); lab(ax,Db,"D",dy=-0.15); lab(ax,E,"E",dx=0.2)
ang_check=(dED-dEB)%360; assert abs(ang_check-85)<0.01, ang_check
save(f,"k4")
print("ok")
# Foundation timetable
f,ax=plt.subplots(figsize=(2.9,1.3)); ax.axis("off")
rows=[["Ashby","08:50","09:35","10:20"],["Kingsford","09:05","09:50","10:35"],["Moreton","09:28","10:13","10:58"]]
tb=ax.table(cellText=rows,loc="center",cellLoc="center",colWidths=[0.34,0.22,0.22,0.22])
tb.auto_set_font_size(False); tb.set_fontsize(14); tb.scale(1,1.6)
for (r,c),cell in tb.get_celld().items():
    cell.set_edgecolor(INK); cell.set_linewidth(1.2)
    if c==0: cell.set_text_props(fontweight="bold",ha="left")
save(f,"tt")
