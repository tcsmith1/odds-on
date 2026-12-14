import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np, os
matplotlib.rcParams.update({"font.family":"Carlito","mathtext.fontset":"custom","mathtext.rm":"Carlito","mathtext.it":"Carlito:italic","font.size":16})
INK="#16181D"; GRID="#C9C6BB"; RUST="#9A3412"
os.makedirs("fig",exist_ok=True)
def save(f,name): f.savefig(f"fig/{name}.png",dpi=200,bbox_inches="tight",pad_inches=0.05,transparent=False,facecolor="white"); plt.close(f)
def axes_grid(lo=-4,hi=4,size=4.6,ylo=None,yhi=None):
    ylo=lo if ylo is None else ylo; yhi=hi if yhi is None else yhi
    f,ax=plt.subplots(figsize=(size,size*(yhi-ylo)/(hi-lo)))
    ax.set_xlim(lo-.4,hi+.6); ax.set_ylim(ylo-.4,yhi+.6); ax.set_aspect("equal")
    for v in range(lo,hi+1): ax.plot([v,v],[ylo,yhi],color=GRID,lw=.7,zorder=0)
    for v in range(ylo,yhi+1): ax.plot([lo,hi],[v,v],color=GRID,lw=.7,zorder=0)
    ax.annotate("",xy=(hi+.5,0),xytext=(lo-.3,0),arrowprops=dict(arrowstyle="->",color=INK,lw=1.3))
    ax.annotate("",xy=(0,yhi+.5),xytext=(0,ylo-.3),arrowprops=dict(arrowstyle="->",color=INK,lw=1.3))
    for v in range(lo,hi+1):
        if v: ax.text(v,-.15,str(v).replace("-","−"),ha="center",va="top",fontsize=13,color=INK)
    for v in range(ylo,yhi+1):
        if v: ax.text(-.15,v,str(v).replace("-","−"),ha="right",va="center",fontsize=13,color=INK)
    ax.text(-.15,-.15,"0",ha="right",va="top",fontsize=13); ax.text(hi+.55,.12,"x",fontsize=16,style="italic"); ax.text(.12,yhi+.5,"y",fontsize=16,style="italic")
    ax.axis("off"); return f,ax
def h03_line():
    f,ax=axes_grid(-4,4)
    xs=np.array([-1,3.2]); ax.plot(xs,2*xs-2,color=RUST,lw=2.4)
    ax.text(3.25,4.15,"L",fontsize=18,color=RUST,fontweight="bold")
    save(f,"h03_line")
FIGS={k:v for k,v in globals().items() if k.startswith(("h0","h1","h2","h3"))}
def make(name): FIGS[name]()

# ---------- geometry helpers
def gfig(w=4.6,h=3.6):
    f,ax=plt.subplots(figsize=(w,h)); ax.set_aspect("equal"); ax.axis("off"); return f,ax
def P(a): return np.array(a,dtype=float)
def seg(ax,a,b,lw=2,c=INK): a,b=P(a),P(b); ax.plot([a[0],b[0]],[a[1],b[1]],color=c,lw=lw,solid_capstyle="round")
def poly(ax,pts,lw=2,fill=None):
    pts=[P(p) for p in pts]+[P(pts[0])]
    if fill: ax.fill([p[0] for p in pts],[p[1] for p in pts],color=fill,zorder=0)
    ax.plot([p[0] for p in pts],[p[1] for p in pts],color=INK,lw=lw,solid_joinstyle="round")
def ang(ax,v,d1,d2,r=0.5,lab=None,lr=None,fs=17,c=INK,right=False):
    """arc at vertex v from direction d1 to d2 (degrees, anticlockwise)"""
    v=P(v); 
    if d2<d1: d2+=360
    if right:
        u1=np.array([np.cos(np.radians(d1)),np.sin(np.radians(d1))])*r*.7; u2=np.array([np.cos(np.radians(d2)),np.sin(np.radians(d2))])*r*.7
        q=[v+u1,v+u1+u2,v+u2]; ax.plot([p[0] for p in q],[p[1] for p in q],color=c,lw=1.4)
    else:
        t=np.radians(np.linspace(d1,d2,60)); ax.plot(v[0]+r*np.cos(t),v[1]+r*np.sin(t),color=c,lw=1.4)
    if lab:
        m=np.radians((d1+d2)/2); lr=lr or r+0.38
        ax.text(v[0]+lr*np.cos(m),v[1]+lr*np.sin(m),lab,ha="center",va="center",fontsize=fs,color=c)
def dirn(a,b): a,b=P(a),P(b); d=b-a; return np.degrees(np.arctan2(d[1],d[0]))%360
def arrow_mark(ax,a,b,t=0.5,n=1,s=0.16):
    a,b=P(a),P(b); d=(b-a)/np.linalg.norm(b-a); nrm=np.array([-d[1],d[0]])
    for k in range(n):
        c=a+(b-a)*t+d*(k*0.18)
        q=[c-d*s+nrm*s*.75,c,c-d*s-nrm*s*.75]; ax.plot([p[0] for p in q],[p[1] for p in q],color=INK,lw=1.6)
def tick(ax,a,b,n=1,s=0.13,t=0.5):
    a,b=P(a),P(b); d=(b-a)/np.linalg.norm(b-a); nrm=np.array([-d[1],d[0]])
    for k in range(n):
        c=a+(b-a)*t+d*((k-(n-1)/2)*0.1); ax.plot([c[0]-nrm[0]*s,c[0]+nrm[0]*s],[c[1]-nrm[1]*s,c[1]+nrm[1]*s],color=INK,lw=1.6)
def lab(ax,p,s,dx=0,dy=0,fs=17,**k): p=P(p); ax.text(p[0]+dx,p[1]+dy,s,ha="center",va="center",fontsize=fs,color=INK,**k)
def side(ax,a,b,s,off=0.32,fs=16):
    a,b=P(a),P(b); m=(a+b)/2; d=(b-a)/np.linalg.norm(b-a); nrm=np.array([d[1],-d[0]])  # right-hand normal (outside for anticlockwise polygons)
    ax.text(m[0]+nrm[0]*off,m[1]+nrm[1]*off,s,ha="center",va="center",fontsize=fs,color=INK)

def h08_point():
    f,ax=gfig(4.2,4.0); O=P((0,0))
    for d in (20,160,255): e=O+2.2*np.array([np.cos(np.radians(d)),np.sin(np.radians(d))]); seg(ax,O,e)
    ang(ax,O,20,160,0.42,"140°",0.85); ang(ax,O,160,255,0.42,"95°",0.85); ang(ax,O,255,20,0.42,"x",0.8,fs=20)
    ax.plot(0,0,"o",color=INK,ms=4); ax.set_xlim(-2.4,2.4); ax.set_ylim(-2.4,2.4); save(f,"h08_point")
def h08_alt():
    f,ax=gfig(5,3.4); t=np.radians(58)
    seg(ax,(-0.5,0),(4.2,0)); seg(ax,(-0.5,2),(4.2,2)); B=P((1,0)); T=P((1+2/np.tan(t),2))
    seg(ax,B-0.9*np.array([np.cos(t),np.sin(t)]),T+0.9*np.array([np.cos(t),np.sin(t)]))
    arrow_mark(ax,(-0.5,0),(4.2,0),0.82); arrow_mark(ax,(-0.5,2),(4.2,2),0.82)
    ang(ax,B,0,58,0.5,"58°",0.95); ang(ax,T,180,238,0.5,"x",0.92,fs=20)
    ax.set_xlim(-0.7,4.4); ax.set_ylim(-1.0,3.0); save(f,"h08_alt")
def h08_isoext():
    f,ax=gfig(4.8,4.2); B,C=P((0,0)),P((3,0)); A=P((1.5,1.5*np.tan(np.radians(70)))); D=P((4.7,0))
    poly(ax,[A,B,C]); seg(ax,C,D); tick(ax,A,B); tick(ax,A,C)
    ang(ax,A,dirn(A,B),dirn(A,C),0.55,"40°",0.95,fs=15); ang(ax,C,0,dirn(C,A),0.42,"x",0.8,fs=20)
    lab(ax,A,"A",0,0.28); lab(ax,B,"B",-0.25,-0.2); lab(ax,C,"C",0,-0.3); lab(ax,D,"D",0.2,-0.3)
    ax.set_xlim(-0.5,5.0); ax.set_ylim(-0.6,4.5); save(f,"h08_isoext")
def h08_quad():
    f,ax=gfig(5.2,3.6); A=P((0,0)); B=P((5,0)); C=B+3*np.array([np.cos(np.radians(110)),np.sin(np.radians(110))]); D=P((C[1]/np.tan(np.radians(80)),C[1]))
    poly(ax,[A,B,C,D])
    ang(ax,A,0,80,0.42,"2x",0.8,fs=17); ang(ax,B,110,180,0.42,"x + 30",0.95,fs=16)
    ang(ax,C,180,290,0.38,"3x − 10",1.0,fs=16); ang(ax,D,260,360,0.38,"100°",0.78,fs=16)
    ax.set_xlim(-0.4,5.4); ax.set_ylim(-0.4,3.2); save(f,"h08_quad")
def h08_zz():
    f,ax=gfig(5,3.8); Pp=P((2.2,1.5)); U=P((2.2-1.5/np.tan(np.radians(40)),3)); L=P((2.2-1.5/np.tan(np.radians(65)),0))
    seg(ax,(-0.4,3),(4.6,3)); seg(ax,(-0.4,0),(4.6,0)); seg(ax,U,Pp); seg(ax,L,Pp)
    arrow_mark(ax,(-0.4,3),(4.6,3),0.85); arrow_mark(ax,(-0.4,0),(4.6,0),0.85)
    ang(ax,U,320,360,0.55,"40°",1.0,fs=16); ang(ax,L,0,65,0.45,"65°",0.92,fs=16); ang(ax,Pp,140,245,0.35,"x",0.72,fs=20)
    lab(ax,Pp,"P",0.28,0); ax.set_xlim(-0.6,4.8); ax.set_ylim(-0.5,3.5); save(f,"h08_zz")
def h08_isopar():
    f,ax=gfig(5,3.6); B,C=P((0,0)),P((4,0)); A=P((2,2*np.tan(np.radians(52))))
    poly(ax,[A,B,C]); seg(ax,(-0.8,A[1]),(4.8,A[1])); tick(ax,A,B); tick(ax,A,C)
    arrow_mark(ax,(-0.8,A[1]),(4.8,A[1]),0.86); arrow_mark(ax,B,C,0.5)
    ang(ax,A,180,232,0.5,"52°",1.08,fs=16); ang(ax,A,232,308,0.42,"x",0.78,fs=20)
    lab(ax,A,"A",0,0.3); lab(ax,B,"B",-0.25,-0.2); lab(ax,C,"C",0.25,-0.2); lab(ax,(-0.8,A[1]),"D",-0.25,0); lab(ax,(4.8,A[1]),"E",0.25,0)
    ax.set_xlim(-1.2,5.2); ax.set_ylim(-0.5,3.2); save(f,"h08_isopar")
def h09_trap():
    f,ax=gfig(4.8,3.0); pts=[(0,0),(10,0),(8,5),(2,5)]; pts=[P(p)*0.45 for p in pts]; poly(ax,pts,fill="#F3F1EB")
    seg(ax,pts[3],(pts[3][0],0),lw=1.3); ang(ax,(pts[3][0],0),0,90,0.25,right=True)
    ax.plot([pts[3][0]]*2,[0,pts[3][1]],color=INK,lw=1.3,ls="--")
    side(ax,pts[0],pts[1],"10 cm",0.3); side(ax,pts[2],pts[3],"6 cm",0.3); lab(ax,(pts[3][0]+0.45,1.15),"5 cm",fs=16)
    ax.set_xlim(-0.3,4.8); ax.set_ylim(-0.6,2.8); save(f,"h09_trap")
def h09_L():
    f,ax=gfig(4.6,3.8); pts=[P(p)*0.42 for p in [(0,0),(10,0),(10,3),(4,3),(4,8),(0,8)]]; poly(ax,pts,fill="#F3F1EB")
    side(ax,pts[0],pts[1],"10 cm",0.3); side(ax,pts[1],pts[2],"3 cm",0.42); side(ax,pts[4],pts[5],"4 cm",0.3); side(ax,pts[5],pts[0],"8 cm",0.48)
    ax.set_xlim(-0.8,4.9); ax.set_ylim(-0.6,3.8); save(f,"h09_L")
FIGS={k:v for k,v in globals().items() if k.startswith(("h0","h1","h2","h3")) and callable(v)}

def h13_match():
    f,axs=plt.subplots(2,2,figsize=(5.2,4.6)); xs=np.linspace(-3,3,400)
    specs=[("A",lambda x:3-2*x),("B",lambda x:1/x),("C",lambda x:x**2-4),("D",lambda x:x**3/3)]
    for ax,(L,fn) in zip(axs.flat,specs):
        ax.axhline(0,color=INK,lw=1); ax.axvline(0,color=INK,lw=1)
        if L=="B":
            for seg_ in (xs[xs<-0.12],xs[xs>0.12]): ax.plot(seg_,fn(seg_),color=RUST,lw=2.2)
        else: ax.plot(xs,fn(xs),color=RUST,lw=2.2)
        ax.set_xlim(-3,3); ax.set_ylim(-5.5,5.5); ax.set_xticks([]); ax.set_yticks([])
        for s_ in ax.spines.values(): s_.set_visible(False)
        ax.text(-2.9,4.3,L,fontsize=18,fontweight="bold",color=INK)
        ax.text(2.75,0.35,"x",fontsize=13,style="italic"); ax.text(0.2,4.9,"y",fontsize=13,style="italic")
    f.subplots_adjust(wspace=0.12,hspace=0.12)
    for ax in axs.flat:
        r=matplotlib.patches.FancyBboxPatch((0,0),1,1,transform=ax.transAxes,boxstyle="round,pad=0,rounding_size=0.04",fill=False,ec="#C9C6BB",lw=1,clip_on=False); ax.add_patch(r)
    save(f,"h13_match")
FIGS={k:v for k,v in globals().items() if k.startswith(("h0","h1","h2","h3")) and callable(v)}

def venn(name,a_only,both,b_only,out,la="A",lb="B"):
    f,ax=gfig(5.0,3.5)
    ax.add_patch(matplotlib.patches.Rectangle((0,0),10,6.6,fill=False,ec=INK,lw=2))
    for cx in (3.9,6.1): ax.add_patch(matplotlib.patches.Circle((cx,3.2),2.35,fill=False,ec=INK,lw=2))
    ax.text(0.35,6.05,"ξ",fontsize=20,style="italic"); ax.text(1.35,5.35,la,fontsize=19,fontweight="bold"); ax.text(8.25,5.35,lb,fontsize=19,fontweight="bold")
    for x_,s_ in ((2.75,a_only),(5.0,both),(7.25,b_only)): ax.text(x_,3.2,s_,fontsize=19,ha="center",va="center")
    ax.text(9.1,0.6,out,fontsize=19,ha="center",va="center")
    ax.set_xlim(-0.2,10.2); ax.set_ylim(-0.2,6.8); save(f,name)
def h15_v1(): venn("h15_v1","9","5","7","4")
def h15_v2(): venn("h15_v2","12","6","8","4")
def h15_v3(): venn("h15_v3","3x","x","2x + 4","8")
def h17_nl():
    f,ax=plt.subplots(figsize=(6.2,1.5)); ax.axis("off")
    ax.plot([-4.6,5.6],[0,0],color=INK,lw=1.6)
    for v in range(-4,6): ax.plot([v,v],[-0.12,0.12],color=INK,lw=1.4); ax.text(v,-0.42,str(v).replace("-","−"),ha="center",va="center",fontsize=15)
    ax.plot([-2,3],[0.45,0.45],color=RUST,lw=3)
    ax.plot(-2,0.45,"o",ms=13,mfc="white",mec=RUST,mew=2.6); ax.plot(3,0.45,"o",ms=13,mfc=RUST,mec=RUST)
    ax.set_xlim(-4.8,5.8); ax.set_ylim(-0.7,0.8); save(f,"h17_nl")
FIGS={k:v for k,v in globals().items() if k.startswith(("h0","h1","h2","h3")) and callable(v)}

def rtri(name,a,b,la,lb,lc,flip=False):
    """right angle at origin, legs a (horizontal) b (vertical)"""
    f,ax=gfig(4.6,3.6); s=3.2/max(a,b); A=P((0,0)); B=P((a*s,0)); C=P((0,b*s))
    poly(ax,[A,B,C],fill="#F3F1EB"); ang(ax,A,0,90,0.28,right=True)
    side(ax,A,B,la,0.32) ; side(ax,C,A,lb,0.5); side(ax,B,C,lc,0.42)
    ax.set_xlim(-1,a*s+0.8); ax.set_ylim(-0.7,b*s+0.5); save(f,name)
def h18_hyp(): rtri("h18_hyp",12,9,"12 cm","9 cm","x")
def h18_leg(): rtri("h18_leg",7,7.14,"7 cm","x","10 cm")
def h18_iso():
    f,ax=gfig(4.4,3.4); A,B=P((0,0)),P((4,0)); C=P((2,8/12*4)); poly(ax,[A,B,C],fill="#F3F1EB")
    side(ax,A,B,"12 cm",0.32); side(ax,C,A,"10 cm",0.5); side(ax,B,C,"10 cm",0.5)
    ax.set_xlim(-0.8,4.8); ax.set_ylim(-0.7,3.2); save(f,"h18_iso")
def h18_cuboid():
    f,ax=gfig(5,3.6); L,H,d=4.0,1.8,np.array([1.3,0.9])
    A=P((0,0)); B=P((L,0)); C=B+d; D=A+d; E=A+P((0,H)); F_=B+P((0,H)); G=C+P((0,H)); Hh=D+P((0,H))
    for p,q in [(A,B),(B,F_),(F_,E),(E,A),(B,C),(C,G),(G,F_),(E,Hh),(Hh,G)]: seg(ax,p,q)
    for p,q in [(A,D),(D,C),(D,Hh)]: ax.plot([p[0],q[0]],[p[1],q[1]],color=INK,lw=1.3,ls="--")
    ax.plot([A[0],G[0]],[A[1],G[1]],color=RUST,lw=2.4)
    for p,s_,dx,dy in [(A,"A",-.2,-.2),(B,"B",.15,-.22),(C,"C",.22,0),(D,"D",-.2,.12),(E,"E",-.22,.1),(F_,"F",-.28,.22),(G,"G",.22,.1),(Hh,"H",-.1,.25)]: lab(ax,p,s_,dx,dy,fs=16)
    side(ax,A,B,"6 cm",0.3); side(ax,B,C,"4 cm",0.38); side(ax,E,A,"3 cm",0.45)
    ax.set_xlim(-0.8,5.8); ax.set_ylim(-0.6,3.2); save(f,"h18_cuboid")
def cpt(t,r=1.6): return P((r*np.cos(np.radians(t)),r*np.sin(np.radians(t))))
def cfig():
    f,ax=gfig(4.4,4.2); ax.add_patch(matplotlib.patches.Circle((0,0),1.6,fill=False,ec=INK,lw=2)); return f,ax
def dot(ax,p): ax.plot(p[0],p[1],"o",color=INK,ms=4)
def h19_centre():
    f,ax=cfig(); O=P((0,0)); A,B,C=cpt(220),cpt(320),cpt(90)
    for p,q in [(O,A),(O,B),(C,A),(C,B)]: seg(ax,p,q)
    dot(ax,O); ang(ax,C,dirn(C,A),dirn(C,B),0.45,"38°",0.85,fs=16); ang(ax,O,dirn(O,A),dirn(O,B),0.3,"x",0.62,fs=20)
    lab(ax,O,"O",-0.05,0.25,fs=16); lab(ax,A,"A",-0.2,-0.2); lab(ax,B,"B",0.22,-0.2); lab(ax,C,"C",0,0.25)
    ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"h19_centre")
def h19_cyclic():
    f,ax=cfig(); A,B,C,D=cpt(200),cpt(290),cpt(20),cpt(120); poly(ax,[A,B,C,D])
    ang(ax,A,dirn(A,B),dirn(A,D),0.38,"112°",0.85,fs=15); ang(ax,C,dirn(C,D),dirn(C,B),0.38,"x",0.72,fs=20)
    for p,s_,dx,dy in [(A,"A",-.25,0),(B,"B",.05,-.25),(C,"C",.25,0),(D,"D",-.1,.25)]: lab(ax,p,s_,dx,dy)
    ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"h19_cyclic")
def h19_tangents():
    f,ax=gfig(5.2,3.6); ax.add_patch(matplotlib.patches.Circle((0,0),1.3,fill=False,ec=INK,lw=2))
    O=P((0,0)); Pp=P((3.4,0)); t=np.degrees(np.arccos(1.3/3.4)); A=1.3*P((np.cos(np.radians(t)),np.sin(np.radians(t)))); B=P((A[0],-A[1]))
    for p,q in [(O,A),(O,B),(Pp,A),(Pp,B)]: seg(ax,p,q)
    dot(ax,O); ang(ax,A,dirn(A,O),dirn(A,Pp),0.22,right=True); ang(ax,B,dirn(B,Pp),dirn(B,O),0.22,right=True)
    ang(ax,Pp,dirn(Pp,A),dirn(Pp,B),0.55,"46°",0.95,fs=15); ang(ax,O,dirn(O,B),dirn(O,A),0.3,"x",0.6,fs=20)
    lab(ax,O,"O",-0.25,0,fs=16); lab(ax,A,"A",0,0.25); lab(ax,B,"B",0,-0.27); lab(ax,Pp,"P",0.25,0)
    ax.set_xlim(-1.6,3.8); ax.set_ylim(-1.7,1.7); save(f,"h19_tangents")
def h19_semi():
    f,ax=cfig(); O=P((0,0)); A,B,C=cpt(180),cpt(0),cpt(118); poly(ax,[A,B,C]); dot(ax,O)
    ang(ax,A,0,dirn(A,C),0.5,"34°",0.92,fs=15); ang(ax,B,dirn(B,C),180,0.4,"x",0.72,fs=20)
    lab(ax,O,"O",0,-0.25,fs=16); lab(ax,A,"A",-0.25,0); lab(ax,B,"B",0.25,0); lab(ax,C,"C",-0.1,0.25)
    ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"h19_semi")
def h19_altseg():
    f,ax=gfig(4.8,4.3); ax.add_patch(matplotlib.patches.Circle((0,0),1.6,fill=False,ec=INK,lw=2))
    A,B,C=cpt(270),cpt(15),cpt(140); poly(ax,[A,B,C]); seg(ax,(-2.4,-1.6),(2.4,-1.6))
    ang(ax,A,0,dirn(A,B),0.5,"58°",0.92,fs=15); ang(ax,B,dirn(B,C),dirn(B,A),0.38,"72°",0.8,fs=15); ang(ax,A,dirn(A,B),dirn(A,C),0.32,"x",0.66,fs=20)
    lab(ax,A,"A",0,-0.28); lab(ax,B,"B",0.25,0.05); lab(ax,C,"C",-0.2,0.2); lab(ax,(-2.4,-1.6),"T",-0.2,0); lab(ax,(2.4,-1.6),"S",0.2,0)
    ax.set_xlim(-2.7,2.7); ax.set_ylim(-2.0,2.0); save(f,"h19_altseg")
def h19_cyccentre():
    f,ax=cfig(); O=P((0,0)); A,B,C,D=cpt(200),cpt(90),cpt(340),cpt(270)
    for p,q in [(O,A),(O,C),(B,A),(B,C),(D,A),(D,C)]: seg(ax,p,q)
    dot(ax,O); ang(ax,O,dirn(O,A),dirn(O,C),0.3,"140°",0.55,fs=14); ang(ax,D,dirn(D,C),dirn(D,A),0.3,"x",0.62,fs=20)
    lab(ax,O,"O",0,0.25,fs=16)
    for p,s_,dx,dy in [(A,"A",-.25,0),(B,"B",0,.25),(C,"C",.25,0),(D,"D",0,-.27)]: lab(ax,p,s_,dx,dy)
    ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"h19_cyccentre")
FIGS={k:v for k,v in globals().items() if k.startswith(("h0","h1","h2","h3")) and callable(v)}

def trig(name,a,b,theta_at,labs,angle_lab):
    """right angle at A=(0,0), B=(a,0), C=(0,b). labs: dict side->label for 'AB','AC','BC'. theta_at 'B' or 'C'"""
    f,ax=gfig(4.6,3.6); s=3.4/max(a,b); A=P((0,0)); B=P((a*s,0)); C=P((0,b*s))
    poly(ax,[A,B,C],fill="#F3F1EB"); ang(ax,A,0,90,0.25,right=True)
    if "AB" in labs: side(ax,A,B,labs["AB"],0.32)
    if "AC" in labs: side(ax,C,A,labs["AC"],0.5)
    if "BC" in labs: side(ax,B,C,labs["BC"],0.45)
    if theta_at=="B": ang(ax,B,dirn(B,C),180,0.6,angle_lab,1.0,fs=16)
    else: ang(ax,C,270,dirn(C,B),0.6,angle_lab,1.0,fs=16)
    ax.set_xlim(-1,a*s+0.8); ax.set_ylim(-0.7,b*s+0.5); save(f,name)
def h21_sin(): trig("h21_sin",10,7,"B",{"BC":"12 cm","AC":"x"},"35°")
def h21_tan(): trig("h21_tan",10,7,"B",{"AB":"10 cm","AC":"7 cm"},"θ")
def h21_cos(): trig("h21_cos",9,10.7,"B",{"AB":"9 cm","BC":"x"},"50°")
def h21_tree():
    f,ax=gfig(5,3.2); G=P((0,0)); T=P((4,0)); Top=P((4,4*np.tan(np.radians(28))))
    seg(ax,(-0.3,0),(4.6,0)); seg(ax,T,Top,lw=3); ax.plot([G[0],Top[0]],[G[1],Top[1]],color=INK,lw=1.4,ls="--")
    ang(ax,T,90,180,0.22,right=True); ang(ax,G,0,28,0.7,"28°",1.15,fs=16)
    side(ax,G,T,"40 m",0.32); lab(ax,(4.45,1.05),"h",fs=18,style="italic")
    ax.add_patch(matplotlib.patches.Circle((4,2.35),0.45,color="#6B8F5E",zorder=3))
    ax.set_xlim(-0.5,5); ax.set_ylim(-0.6,2.9); save(f,"h21_tree")
def h21_two():
    f,ax=gfig(5.2,3.4); A=P((0,0)); D=P((3.0,0)); B=P((3.0,3.0*np.tan(np.radians(40)))); C=P((4.7,0))
    poly(ax,[A,C,B],fill="#F3F1EB"); seg(ax,D,B); ang(ax,D,90,180,0.22,right=True)
    ang(ax,A,0,40,0.7,"40°",1.12,fs=16); ang(ax,C,dirn(C,B),180,0.45,"θ",0.85,fs=18)
    side(ax,B,A,"14 cm",0.42); side(ax,D,C,"6 cm",0.32)
    for p,s_,dx,dy in [(A,"A",-.25,-.1),(B,"B",0,.28),(C,"C",.25,-.1),(D,"D",0,-.3)]: lab(ax,p,s_,dx,dy)
    ax.set_xlim(-0.6,5.2); ax.set_ylim(-0.6,3.0); save(f,"h21_two")
def cuboid(name,l,w,h,diag=True):
    f,ax=gfig(5,3.6); L,H,d=4.0,2.2*h/5,np.array([1.3,0.9])
    A=P((0,0)); B=P((L,0)); C=B+d; D=A+d; E=A+P((0,H)); F_=B+P((0,H)); G=C+P((0,H)); Hh=D+P((0,H))
    for p,q in [(A,B),(B,F_),(F_,E),(E,A),(B,C),(C,G),(G,F_),(E,Hh),(Hh,G)]: seg(ax,p,q)
    for p,q in [(A,D),(D,C),(D,Hh)]: ax.plot([p[0],q[0]],[p[1],q[1]],color=INK,lw=1.3,ls="--")
    ax.plot([A[0],C[0]],[A[1],C[1]],color=RUST,lw=1.6,ls=":"); ax.plot([A[0],G[0]],[A[1],G[1]],color=RUST,lw=2.4)
    for p,s_,dx,dy in [(A,"A",-.2,-.2),(B,"B",.15,-.22),(C,"C",.22,0),(D,"D",-.2,.12),(E,"E",-.22,.1),(F_,"F",-.28,.22),(G,"G",.22,.1),(Hh,"H",-.1,.25)]: lab(ax,p,s_,dx,dy,fs=16)
    side(ax,A,B,f"{l} cm",0.3); side(ax,B,C,f"{w} cm",0.38); side(ax,E,A,f"{h} cm",0.45)
    ax.set_xlim(-0.8,5.8); ax.set_ylim(-0.6,H+1.3); save(f,name)
def h21_cuboid(): cuboid("h21_cuboid",8,6,5)
def h22_prism():
    f,ax=gfig(5,3.4); d=np.array([2.6,1.2]); A=P((0,0)); B=P((2.4,0)); C=P((1.0,1.6))
    A2,B2,C2=A+d,B+d,C+d
    for p,q in [(A,B),(B,C),(C,A),(B,B2),(C,C2),(B2,C2)]: seg(ax,p,q)
    for p,q in [(A,A2),(A2,B2),(A2,C2)]: ax.plot([p[0],q[0]],[p[1],q[1]],color=INK,lw=1.3,ls="--")
    ax.plot([C[0],C[0]],[0,C[1]],color=INK,lw=1.2,ls="--"); ang(ax,(C[0],0),0,90,0.18,right=True)
    side(ax,A,B,"6 cm",0.3); lab(ax,(C[0]-0.42,0.62),"4 cm",fs=15); side(ax,B,B2,"10 cm",0.35)
    ax.set_xlim(-0.4,5.4); ax.set_ylim(-0.5,3.1); save(f,"h22_prism")
def h22_cone():
    f,ax=gfig(3.6,4.0); r,h=1.5,2.6
    t=np.linspace(0,2*np.pi,200); ax.plot(r*np.cos(t[:100]),0.35*r*np.sin(t[:100]),color=INK,lw=1.3,ls="--"); ax.plot(r*np.cos(t[100:]),0.35*r*np.sin(t[100:]),color=INK,lw=2)
    seg(ax,(-r,0),(0,h)); seg(ax,(r,0),(0,h)); ax.plot([0,0],[0,h],color=INK,lw=1.2,ls="--"); ax.plot([0,r],[0,0],color=INK,lw=1.2,ls="--")
    ang(ax,(0,0),0,90,0.16,right=True); lab(ax,(-0.5,1.05),"8 cm",fs=15); lab(ax,(0.75,-0.25),"6 cm",fs=15); lab(ax,(1.05,1.55),"10 cm",fs=15)
    ax.set_xlim(-1.9,2.0); ax.set_ylim(-0.8,3.0); save(f,"h22_cone")
def h22_comp():
    f,ax=gfig(3.4,4.4); r,h=1.2,2.4
    t=np.linspace(0,2*np.pi,200)
    ax.plot(r*np.cos(t[100:]),0.3*r*np.sin(t[100:]),color=INK,lw=2); ax.plot(r*np.cos(t[:100]),0.3*r*np.sin(t[:100]),color=INK,lw=1.3,ls="--")
    ax.plot(r*np.cos(t),h+0.3*r*np.sin(t),color=INK,lw=1.3,ls="--")
    seg(ax,(-r,0),(-r,h)); seg(ax,(r,0),(r,h)); tt=np.linspace(0,np.pi,100); ax.plot(r*np.cos(tt),h+r*np.sin(tt),color=INK,lw=2)
    ax.plot([0,r],[h,h],color=INK,lw=1.2); lab(ax,(0.6,h+0.2),"3 cm",fs=15); side(ax,(r,0),(r,h),"10 cm",0.55)
    ax.set_xlim(-1.6,2.3); ax.set_ylim(-0.6,3.9); save(f,"h22_comp")
FIGS={k:v for k,v in globals().items() if k.startswith(("h0","h1","h2","h3")) and callable(v)}

def tgrid(name,A,B,lo=-6,hi=6,lA=None,lB=None,extra=None):
    f,ax=axes_grid(lo,hi,size=4.9)
    for pts,col,fc,L,lp in [(A,"#1E4E7C","#D6E4F2","A",lA),(B,RUST,"#F6DED3","B",lB)]:
        xs=[p[0] for p in pts]+[pts[0][0]]; ys=[p[1] for p in pts]+[pts[0][1]]
        ax.fill(xs,ys,color=fc,zorder=2); ax.plot(xs,ys,color=col,lw=2.2,zorder=3)
        c=lp or (np.mean([p[0] for p in pts]),np.mean([p[1] for p in pts]))
        ax.text(c[0],c[1],L,ha="center",va="center",fontsize=15,fontweight="bold",color=col,zorder=4)
    if extra: extra(ax)
    for t in ax.texts:
        if t.get_fontsize()==13: t.set_fontsize(11)
    save(f,name)
def h25_rot(): tgrid("h25_rot",[(1,1),(4,1),(1,3)],[(1,-1),(1,-4),(3,-1)],lA=(1.9,1.6),lB=(1.6,-1.9))
def h25_ref(): tgrid("h25_ref",[(-5,1),(-2,1),(-2,4)],[(3,1),(0,1),(0,4)],lA=(-2.9,1.9),lB=(0.9,1.9))
def h25_enl(): tgrid("h25_enl",[(0,1),(1,1),(0,3)],[(1,2),(3,2),(1,6)],lA=(0.33,1.6),lB=(1.6,3.2))
def h25_half(): tgrid("h25_half",[(2,2),(6,2),(6,4)],[(1,1),(3,1),(3,2)],lA=(4.6,2.6),lB=(2.3,1.3))
def h25_neg(): tgrid("h25_neg",[(1,1),(3,1),(1,2)],[(-2,-2),(-6,-2),(-2,-4)],lA=(1.6,1.3),lB=(-3.2,-2.6))
FIGS={k:v for k,v in globals().items() if k.startswith(("h0","h1","h2","h3")) and callable(v)}
