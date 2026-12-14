import sys, os; sys.path.insert(0, "/home/claude/examples")
os.makedirs("/home/claude/ucheck/fig", exist_ok=True)
import figs as _f
from figs import *
def save(f, name): f.savefig(f"/home/claude/ucheck/fig/{name}.png", dpi=200, bbox_inches="tight", pad_inches=0.05, facecolor="white"); plt.close(f)
_f.save = save
def u03_line():
    f, ax = axes_grid(-4, 4); xs = np.array([-0.4, 3.4]); ax.plot(xs, -2*xs + 3, color=RUST, lw=2.4)
    ax.text(-0.75, 3.55, "L", fontsize=18, color=RUST, fontweight="bold"); save(f, "u03_line")

def u08_cross():
    f,ax=gfig(4.2,3.0); O=P((0,0))
    for d in (25,143):
        u=np.array([np.cos(np.radians(d)),np.sin(np.radians(d))]); seg(ax,O-2*u,O+2*u)
    ang(ax,O,25,143,0.42,"118°",0.85,fs=15); ang(ax,O,143,205,0.28,"x",0.62,fs=18); ang(ax,O,205,323,0.42,"y",0.78,fs=18)
    ax.set_xlim(-2.1,2.1); ax.set_ylim(-1.4,1.4); save(f,"u08_cross")
def u08_par():
    f,ax=gfig(4.8,3.2); t=np.radians(62)
    seg(ax,(-0.5,0),(4.3,0)); seg(ax,(-0.5,2),(4.3,2)); B=P((1.2,0)); T=P((1.2+2/np.tan(t),2)); u=np.array([np.cos(t),np.sin(t)])
    seg(ax,B-0.9*u,T+0.9*u); arrow_mark(ax,(-0.5,0),(4.3,0),0.85); arrow_mark(ax,(-0.5,2),(4.3,2),0.85)
    ang(ax,T,0,62,0.45,"74°".replace("74","74"),0.85,fs=15)
    ang(ax,B,0,62,0.45,"a",0.8,fs=18); ang(ax,B,62,180,0.38,"b",0.72,fs=18); ang(ax,T,180,242,0.45,"c",0.8,fs=18)
    ax.set_xlim(-0.7,4.5); ax.set_ylim(-1.0,3.0); save(f,"u08_par")
def u08_iso():
    f,ax=gfig(4.0,3.4); B,C=P((0,0)),P((3,0)); A=P((1.5,1.5*np.tan(np.radians(64)))); poly(ax,[A,B,C]); tick(ax,A,B); tick(ax,A,C)
    ang(ax,B,0,64,0.45,"64°",0.85,fs=15); ang(ax,A,dirn(A,B),dirn(A,C),0.4,"x",0.75,fs=18)
    lab(ax,A,"A",0,0.25); lab(ax,B,"B",-0.22,-0.2); lab(ax,C,"C",0.22,-0.2); ax.set_xlim(-0.5,3.5); ax.set_ylim(-0.5,3.4); save(f,"u08_iso")
def u08_isoext():
    f,ax=gfig(4.6,3.6); B,C=P((0,0)),P((3,0)); A=P((1.5,1.5*np.tan(np.radians(55)))); D=P((4.5,0))
    poly(ax,[A,B,C]); seg(ax,C,D); tick(ax,A,B); tick(ax,A,C)
    ang(ax,C,0,dirn(C,A),0.42,"125°",0.85,fs=15); ang(ax,A,dirn(A,B),dirn(A,C),0.42,"x",0.78,fs=18)
    lab(ax,A,"A",0,0.25); lab(ax,B,"B",-0.22,-0.2); lab(ax,C,"C",0,-0.3); lab(ax,D,"D",0.2,-0.3); ax.set_xlim(-0.5,4.9); ax.set_ylim(-0.6,2.6); save(f,"u08_isoext")
def u08_partri():
    f,ax=gfig(4.8,3.2); B,C=P((0,0)),P((4,0)); A=P((4/(1+np.tan(np.radians(48))/np.tan(np.radians(67))),0)); A=P((A[0],A[0]*np.tan(np.radians(48))))
    poly(ax,[A,B,C]); seg(ax,(-0.7,A[1]),(4.7,A[1])); arrow_mark(ax,(-0.7,A[1]),(4.7,A[1]),0.88); arrow_mark(ax,B,C,0.55)
    ang(ax,A,180,228,0.5,"48°",0.95,fs=15); ang(ax,A,dirn(A,C),360,0.5,"67°",0.95,fs=15); ang(ax,A,228,dirn(A,C),0.35,"x",0.7,fs=18)
    lab(ax,A,"A",0,0.28); lab(ax,B,"B",-0.22,-0.2); lab(ax,C,"C",0.22,-0.2); lab(ax,(-0.7,A[1]),"D",-0.25,0); lab(ax,(4.7,A[1]),"E",0.25,0)
    ax.set_xlim(-1.1,5.1); ax.set_ylim(-0.5,A[1]+0.6); save(f,"u08_partri")
def u08_zz():
    f,ax=gfig(4.8,3.6); Pp=P((2.4,1.5)); U=P((2.4-1.5/np.tan(np.radians(35)),3)); L=P((2.4-1.5/np.tan(np.radians(58)),0))
    seg(ax,(-0.4,3),(4.6,3)); seg(ax,(-0.4,0),(4.6,0)); seg(ax,U,Pp); seg(ax,L,Pp)
    arrow_mark(ax,(-0.4,3),(4.6,3),0.85); arrow_mark(ax,(-0.4,0),(4.6,0),0.85)
    ang(ax,U,325,360,0.6,"35°",1.05,fs=15); ang(ax,L,0,58,0.45,"58°",0.9,fs=15); ang(ax,Pp,145,238,0.35,"x",0.72,fs=18)
    lab(ax,Pp,"P",0.28,0); ax.set_xlim(-0.6,4.8); ax.set_ylim(-0.5,3.5); save(f,"u08_zz")
def u08_quad():
    f,ax=gfig(5.0,3.2); A=P((0,0)); D=P((3*np.cos(np.radians(50)),3*np.sin(np.radians(50)))); C=P((D[0]+2.2,D[1]))
    B=P((C[0]+D[1]/np.tan(np.radians(80)),0)); poly(ax,[A,B,C,D])
    ang(ax,A,0,50,0.45,"x",0.8,fs=16); ang(ax,B,dirn(B,C),180,0.4,"x + 30",0.85,fs=14); ang(ax,C,180,dirn(C,B),0.35,"2x",0.62,fs=15); ang(ax,D,dirn(D,A),360,0.35,"3x − 20",0.75,fs=14)
    lab(ax,A,"A",-0.2,-0.2); lab(ax,B,"B",0.22,-0.2); lab(ax,C,"C",0.22,0.18); lab(ax,D,"D",-0.2,0.18); ax.set_xlim(-0.5,5.1); ax.set_ylim(-0.5,2.9); save(f,"u08_quad")
def u08_isotop():
    f,ax=gfig(4.8,3.4); A,B=P((0,0)),P((4,0)); C=P((2,2*np.tan(np.radians(38)))); poly(ax,[A,B,C]); tick(ax,C,A); tick(ax,C,B)
    seg(ax,(-0.6,C[1]),(4.6,C[1])); arrow_mark(ax,(-0.6,C[1]),(4.6,C[1]),0.88); arrow_mark(ax,A,B,0.55)
    ang(ax,C,dirn(C,B),360,0.6,"38°",1.05,fs=15); ang(ax,C,dirn(C,A),dirn(C,B),0.35,"x",0.7,fs=18)
    lab(ax,C,"C",0,0.27); lab(ax,A,"A",-0.22,-0.2); lab(ax,B,"B",0.22,-0.2); ax.set_xlim(-0.9,4.9); ax.set_ylim(-0.5,C[1]+0.6); save(f,"u08_isotop")
def u08_proof():
    f,ax=gfig(4.8,3.2); A,B=P((0,0)),P((4,0)); C=P((1.6,2.2)); poly(ax,[A,B,C]); seg(ax,(-0.6,C[1]),(4.6,C[1]))
    arrow_mark(ax,(-0.6,C[1]),(4.6,C[1]),0.88); arrow_mark(ax,A,B,0.55)
    ang(ax,A,0,dirn(A,C),0.45,"a",0.8,fs=17); ang(ax,B,dirn(B,C),180,0.45,"b",0.8,fs=17); ang(ax,C,dirn(C,A),dirn(C,B),0.35,"c",0.68,fs=17)
    lab(ax,(-0.6,C[1]),"P",-0.22,0); lab(ax,(4.6,C[1]),"Q",0.22,0); lab(ax,C,"C",0,0.27); lab(ax,A,"A",-0.22,-0.2); lab(ax,B,"B",0.22,-0.2)
    ax.set_xlim(-0.9,4.9); ax.set_ylim(-0.5,2.8); save(f,"u08_proof")
def all08():
    for k,v in list(globals().items()):
        if k.startswith("u08_"): v()

def u09_para():
    f,ax=gfig(4.4,2.8); s=0.4; pts=[P(p)*s for p in [(0,0),(9,0),(12,6),(3,6)]]; poly(ax,pts,fill="#F3F1EB")
    ax.plot([pts[3][0]]*2,[0,pts[3][1]],color=INK,lw=1.2,ls="--"); ang(ax,(pts[3][0],0),0,90,0.2,right=True)
    side(ax,pts[0],pts[1],"9 cm",0.3); lab(ax,(pts[3][0]+0.35,1.2),"6 cm",fs=15); side(ax,pts[3],pts[0],"7 cm",0.4)
    ax.set_xlim(-0.6,5.1); ax.set_ylim(-0.6,2.8); save(f,"u09_para")
def u09_trap():
    f,ax=gfig(4.4,2.8); s=0.32; pts=[P(p)*s for p in [(0,0),(13,0),(10,6),(3,6)]]; poly(ax,pts,fill="#F3F1EB")
    ax.plot([pts[3][0]]*2,[0,pts[3][1]],color=INK,lw=1.2,ls="--"); ang(ax,(pts[3][0],0),0,90,0.18,right=True)
    side(ax,pts[0],pts[1],"13 cm",0.3); side(ax,pts[2],pts[3],"7 cm",0.3); lab(ax,(pts[3][0]+0.38,0.95),"6 cm",fs=15)
    ax.set_xlim(-0.4,4.6); ax.set_ylim(-0.6,2.4); save(f,"u09_trap")
def u09_L():
    f,ax=gfig(4.4,3.4); s=0.33; pts=[P(p)*s for p in [(0,0),(12,0),(12,5),(7,5),(7,9),(0,9)]]; poly(ax,pts,fill="#F3F1EB")
    side(ax,pts[0],pts[1],"12 cm",0.3); side(ax,pts[5],pts[0],"9 cm",0.45); side(ax,pts[3],pts[4],"4 cm",0.42); side(ax,pts[2],pts[3],"5 cm",0.28)
    ax.set_xlim(-0.8,4.4); ax.set_ylim(-0.6,3.3); save(f,"u09_L")
def u13_sk():
    f,axs=plt.subplots(1,4,figsize=(7.6,2.2)); xs=np.linspace(-2.6,2.6,300)
    specs=[("A",lambda x:-x**3/2),("B",lambda x:2**x),("C",lambda x:4-x**2),("D",lambda x:2*x-1)]
    for ax,(L,fn) in zip(axs,specs):
        ax.axhline(0,color=INK,lw=1); ax.axvline(0,color=INK,lw=1); ax.plot(xs,fn(xs),color=RUST,lw=2.2)
        ax.set_xlim(-2.6,2.6); ax.set_ylim(-5.5,6); ax.set_xticks([]); ax.set_yticks([])
        for s_ in ax.spines.values(): s_.set_visible(False)
        ax.text(-2.5,4.6,L,fontsize=17,fontweight="bold"); ax.text(2.3,0.4,"x",fontsize=12,style="italic"); ax.text(0.15,5.3,"y",fontsize=12,style="italic")
        ax.add_patch(matplotlib.patches.Rectangle((0,0),1,1,transform=ax.transAxes,fill=False,ec="#C9C6BB",lw=1,clip_on=False))
    f.subplots_adjust(wspace=0.1); save(f,"u13_sk")
def all09(): u09_para(); u09_trap(); u09_L()

def u15(name,a,b,c,d,la="A",lb="B"):
    _f.venn.__globals__["save"]=save; _f.venn(name,a,b,c,d,la,lb)
def all15():
    u15("u15_v1","14","6","9","11"); u15("u15_v2","8","5","12","5","F","H"); u15("u15_v3","2x","x + 3","3x","7")
def u17_nl():
    f,ax=plt.subplots(figsize=(6.2,1.5)); ax.axis("off")
    ax.plot([-4.6,5.6],[0,0],color=INK,lw=1.6)
    for v in range(-4,6): ax.plot([v,v],[-0.12,0.12],color=INK,lw=1.4); ax.text(v,-0.42,str(v).replace("-","−"),ha="center",va="center",fontsize=15)
    ax.plot([-3,4],[0.45,0.45],color=RUST,lw=3); ax.plot(-3,0.45,"o",ms=13,mfc=RUST,mec=RUST); ax.plot(4,0.45,"o",ms=13,mfc="white",mec=RUST,mew=2.6)
    ax.set_xlim(-4.8,5.8); ax.set_ylim(-0.7,0.8); save(f,"u17_nl")
def u17_blank():
    f,ax=plt.subplots(figsize=(6.2,1.0)); ax.axis("off")
    ax.plot([-4.6,5.6],[0,0],color=INK,lw=1.6)
    for v in range(-4,6): ax.plot([v,v],[-0.12,0.12],color=INK,lw=1.4); ax.text(v,-0.42,str(v).replace("-","−"),ha="center",va="center",fontsize=15)
    ax.set_xlim(-4.8,5.8); ax.set_ylim(-0.7,0.5); save(f,"u17_blank")

def all18():
    rtri("u18_a",15,8,"15 cm","8 cm","x"); rtri("u18_b",7.94,9,"x","9 cm","12 cm"); cuboid("u18_cub",12,4,3)
def _cf(): f,ax=cfig(); return f,ax
def u19_centre():
    f,ax=_cf(); O=P((0,0)); A,B,C=cpt(215),cpt(325),cpt(100)
    for p,q in [(O,A),(O,B),(C,A),(C,B)]: seg(ax,p,q)
    dot(ax,O); ang(ax,C,dirn(C,A),dirn(C,B),0.45,"47°",0.85,fs=15); ang(ax,O,dirn(O,A),dirn(O,B),0.3,"x",0.62,fs=18)
    lab(ax,O,"O",0,0.25,fs=15); lab(ax,A,"A",-0.2,-0.2); lab(ax,B,"B",0.22,-0.2); lab(ax,C,"C",0,0.25); ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"u19_centre")
def u19_seg():
    f,ax=_cf(); A,B,C,D=cpt(200),cpt(340),cpt(60),cpt(115)
    for p,q in [(A,C),(B,C),(A,D),(B,D),(A,B)]: seg(ax,p,q)
    ang(ax,D,dirn(D,A),dirn(D,B),0.45,"31°",0.85,fs=15); ang(ax,C,dirn(C,A),dirn(C,B),0.4,"x",0.75,fs=18)
    for p,s_,dx,dy in [(A,"A",-.25,-.05),(B,"B",.25,-.05),(C,"C",.18,.2),(D,"D",-.12,.25)]: lab(ax,p,s_,dx,dy)
    ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"u19_seg")
def u19_cyc():
    f,ax=_cf(); A,B,C,D=cpt(210),cpt(310),cpt(30),cpt(125); poly(ax,[A,B,C,D])
    ang(ax,A,dirn(A,B),dirn(A,D),0.38,"97°",0.82,fs=14); ang(ax,B,dirn(B,C),dirn(B,A),0.38,"74°",0.82,fs=14)
    ang(ax,C,dirn(C,D),dirn(C,B),0.36,"x",0.7,fs=18); ang(ax,D,dirn(D,A),dirn(D,C),0.36,"y",0.7,fs=18)
    for p,s_,dx,dy in [(A,"A",-.25,-.05),(B,"B",.1,-.25),(C,"C",.25,0),(D,"D",-.12,.25)]: lab(ax,p,s_,dx,dy)
    ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"u19_cyc")
def u19_semi():
    f,ax=_cf(); O=P((0,0)); A,B,C=cpt(180),cpt(0),cpt(62); poly(ax,[A,B,C]); dot(ax,O)
    ang(ax,B,dirn(B,C),180,0.45,"28°",0.85,fs=15); ang(ax,A,0,dirn(A,C),0.5,"x",0.85,fs=18)
    lab(ax,O,"O",0,-0.25,fs=15); lab(ax,A,"A",-0.25,0); lab(ax,B,"B",0.25,0); lab(ax,C,"C",0.12,0.25); ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"u19_semi")
def u19_tan():
    f,ax=gfig(5.0,3.4); ax.add_patch(matplotlib.patches.Circle((0,0),1.3,fill=False,ec=INK,lw=2)); O=P((0,0)); T=1.3*P((np.cos(np.radians(58)),np.sin(np.radians(58))))
    u=np.array([np.sin(np.radians(58)),-np.cos(np.radians(58))]); Pp=T+u*(1.3*np.tan(np.radians(58)))
    seg(ax,T-u*0.9,Pp+u*0.3); seg(ax,O,T); seg(ax,O,Pp); dot(ax,O); ang(ax,T,dirn(T,O),dirn(T,Pp),0.22,right=True)
    ang(ax,O,0,58,0.35,"58°",0.7,fs=14); ang(ax,Pp,dirn(Pp,T),dirn(Pp,O),0.5,"x",0.85,fs=18)
    lab(ax,O,"O",-0.25,0,fs=15); lab(ax,T,"T",-0.05,0.27); lab(ax,Pp,"P",0.25,0); ax.set_xlim(-1.6,3.4); ax.set_ylim(-1.5,1.9); save(f,"u19_tan")
def u19_2tan():
    f,ax=gfig(5.2,3.6); ax.add_patch(matplotlib.patches.Circle((0,0),1.3,fill=False,ec=INK,lw=2)); O=P((0,0)); t=62
    A=1.3*P((np.cos(np.radians(t)),np.sin(np.radians(t)))); B=P((A[0],-A[1])); Pp=P((1.3/np.cos(np.radians(t)),0))
    for p,q in [(O,A),(O,B),(Pp,A),(Pp,B)]: seg(ax,p,q)
    dot(ax,O); ang(ax,A,dirn(A,O),dirn(A,Pp),0.2,right=True); ang(ax,B,dirn(B,Pp),dirn(B,O),0.2,right=True)
    ang(ax,O,dirn(O,B),dirn(O,A),0.3,"124°",0.62,fs=13); ang(ax,Pp,dirn(Pp,A),dirn(Pp,B),0.5,"x",0.85,fs=18)
    lab(ax,O,"O",-0.25,0,fs=15); lab(ax,A,"A",0,0.25); lab(ax,B,"B",0,-0.27); lab(ax,Pp,"P",0.25,0); ax.set_xlim(-1.6,3.2); ax.set_ylim(-1.7,1.7); save(f,"u19_2tan")
def u19_alt():
    f,ax=gfig(4.8,4.3); ax.add_patch(matplotlib.patches.Circle((0,0),1.6,fill=False,ec=INK,lw=2))
    A,B,C=cpt(270),cpt(25),cpt(145); poly(ax,[A,B,C]); seg(ax,(-2.4,-1.6),(2.4,-1.6))
    ang(ax,A,0,dirn(A,B),0.5,"64°",0.92,fs=15); ang(ax,B,dirn(B,C),dirn(B,A),0.38,"70°",0.8,fs=15); ang(ax,A,dirn(A,B),dirn(A,C),0.32,"x",0.66,fs=18)
    lab(ax,A,"A",0,-0.28); lab(ax,B,"B",0.25,0.05); lab(ax,C,"C",-0.2,0.2); lab(ax,(-2.4,-1.6),"T",-0.2,0); lab(ax,(2.4,-1.6),"S",0.2,0)
    ax.set_xlim(-2.7,2.7); ax.set_ylim(-2.0,2.0); save(f,"u19_alt")
def u19_cc():
    f,ax=_cf(); O=P((0,0)); A,B,C,D=cpt(180),cpt(292),cpt(0),cpt(68)
    for p,q in [(O,B),(O,D),(A,B),(A,D),(C,B),(C,D)]: seg(ax,p,q)
    dot(ax,O); ang(ax,O,dirn(O,B),dirn(O,D),0.25,"136°",0.52,fs=12); ang(ax,A,dirn(A,B),dirn(A,D),0.35,"x",0.68,fs=18)
    ang(ax,C,dirn(C,D),dirn(C,B),0.3,"y",0.5,fs=17); lab(ax,O,"O",-0.27,-0.05,fs=15)
    for p,s_,dx,dy in [(A,"A",-.25,0),(B,"B",-.05,-.27),(C,"C",.25,0),(D,"D",0,.25)]: lab(ax,p,s_,dx,dy)
    ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"u19_cc")
def u19_proof():
    f,ax=_cf(); O=P((0,0)); A,B,C=cpt(180),cpt(0),cpt(70); poly(ax,[A,B,C]); seg(ax,O,C); dot(ax,O)
    ang(ax,A,0,dirn(A,C),0.5,"a",0.85,fs=17); ang(ax,B,dirn(B,C),180,0.5,"b",0.85,fs=17)
    lab(ax,O,"O",0,-0.25,fs=15); lab(ax,A,"A",-0.25,0); lab(ax,B,"B",0.25,0); lab(ax,C,"C",0.1,0.25); ax.set_xlim(-2,2); ax.set_ylim(-2,2); save(f,"u19_proof")
def all19():
    for k,v in list(globals().items()):
        if k.startswith("u19_"): v()

def u21_two():
    f,ax=gfig(5.6,3.2); s=0.42; A=P((-8*s,0)); D=P((0,0)); C=P((5*s,0)); B=P((0,8*np.tan(np.radians(40))*s))
    poly(ax,[A,C,B],fill="#F3F1EB"); seg(ax,B,D); ang(ax,D,0,90,0.2,right=True)
    ang(ax,A,0,dirn(A,B),0.55,"40°",0.95,fs=14); ang(ax,C,dirn(C,B),180,0.5,"x",0.85,fs=17)
    side(ax,A,D,"8 cm",0.3); side(ax,D,C,"5 cm",0.3)
    lab(ax,A,"A",-0.25,0); lab(ax,B,"B",0,0.25); lab(ax,C,"C",0.25,0); lab(ax,D,"D",0,-0.3)
    ax.set_xlim(A[0]-0.5,C[0]+0.5); ax.set_ylim(-0.75,B[1]+0.5); save(f,"u21_two")
def all21():
    trig("u21_a",10,7,"B",{"BC":"12 cm","AC":"x"},"35°"); trig("u21_b",10,7,"B",{"AB":"10 cm","AC":"7 cm"},"θ")
    trig("u21_c",9,10.7,"B",{"AB":"9 cm","BC":"x"},"50°"); _f.h21_tree(); u21_two()
from matplotlib.patches import Ellipse, Arc
def _cyl_side(ax,cx,y0,y1,r,e=0.28):
    ax.add_patch(Ellipse((cx,y1),2*r,2*r*e,fill=False,ec=INK,lw=2))
    ax.add_patch(Arc((cx,y0),2*r,2*r*e,theta1=180,theta2=360,ec=INK,lw=2)); ax.add_patch(Arc((cx,y0),2*r,2*r*e,theta1=0,theta2=180,ec=INK,lw=1.3,ls="--"))
    seg(ax,(cx-r,y0),(cx-r,y1)); seg(ax,(cx+r,y0),(cx+r,y1))
def u22_frust():
    f,ax=gfig(4.2,4.0); R,r,H=2.0,0.67,2.6; e=0.28
    ax.add_patch(Ellipse((0,H),2*r,2*r*e,fill=False,ec=INK,lw=2))
    ax.add_patch(Arc((0,0),2*R,2*R*e,theta1=180,theta2=360,ec=INK,lw=2)); ax.add_patch(Arc((0,0),2*R,2*R*e,theta1=0,theta2=180,ec=INK,lw=1.3,ls="--"))
    seg(ax,(-R,0),(-r,H)); seg(ax,(R,0),(r,H)); ax.plot([0,0],[0,H],color=INK,lw=1.2,ls="--"); seg(ax,(0,0),(R,0),lw=1.2); seg(ax,(0,H),(r,H),lw=1.2)
    lab(ax,(R/2,-0.22),"6 cm",fs=13); lab(ax,(r+0.45,H+0.2),"2 cm",fs=13); lab(ax,(-0.45,H/2),"8 cm",fs=13)
    ax.set_xlim(-2.3,2.3); ax.set_ylim(-0.7,3.2); save(f,"u22_frust")
def u22_caps():
    f,ax=gfig(3.4,4.2); r=1.0; H=2.6; e=0.28
    _cyl_side(ax,0,0,H,r,e); ax.add_patch(Arc((0,H),2*r,2*r,theta1=0,theta2=180,ec=INK,lw=2))
    seg(ax,(0,0),(r,0),lw=1.2); lab(ax,(r/2+0.1,-0.42),"3 cm",fs=13); dot(ax,(0,0))
    ax.annotate("",(r+0.35,0),(r+0.35,H),arrowprops=dict(arrowstyle="<->",lw=1.2,color=INK)); lab(ax,(r+0.75,H/2),"8 cm",fs=13)
    ax.set_xlim(-1.3,2.0); ax.set_ylim(-0.55,H+1.15); save(f,"u22_caps")
def u22_prism():
    f,ax=gfig(4.6,3.0); A,B,Cc=P((0,0)),P((1.8,0)),P((0.9,1.2)); d=P((1.9,0.9))
    poly(ax,[A,B,Cc],fill="#F3F1EB"); seg(ax,B,B+d); seg(ax,Cc,Cc+d); seg(ax,B+d,Cc+d); ax.plot(*zip(A,A+d),color=INK,lw=1.3,ls="--"); ax.plot(*zip(A+d,B+d),color=INK,lw=1.3,ls="--"); ax.plot(*zip(A+d,Cc+d),color=INK,lw=1.3,ls="--")
    ax.plot([0.9,0.9],[0,1.2],color=INK,lw=1.2,ls=":"); side(ax,A,B,"6 cm",0.25); lab(ax,(1.2,0.42),"4 cm",fs=12); side(ax,B,B+d,"10 cm",0.32)
    ax.set_xlim(-0.3,4.0); ax.set_ylim(-0.5,2.4); save(f,"u22_prism")
def all22(): u22_frust(); u22_caps(); u22_prism()
def sgrid(name,shapes,lo=-6,hi=6,extra=None):
    f,ax=axes_grid(lo,hi,size=4.6); cols=[("#1E4E7C","#D6E4F2"),(RUST,"#F6DED3"),("#3D6B35","#DDEBD7")]
    for i,(pts,L,lp) in enumerate(shapes):
        col,fc=cols[i]; xs=[p[0] for p in pts]+[pts[0][0]]; ys=[p[1] for p in pts]+[pts[0][1]]
        ax.fill(xs,ys,color=fc,zorder=2); ax.plot(xs,ys,color=col,lw=2.2,zorder=3)
        ax.text(lp[0],lp[1],L,ha="center",va="center",fontsize=14,fontweight="bold",color=col,zorder=4)
    for t in ax.texts:
        if t.get_fontsize()==13: t.set_fontsize(10)
    save(f,name)
def all25():
    sgrid("u25_tr",[([(-5,1),(-3,1),(-3,4)],"A",(-3.7,1.9)),([(0,-2),(2,-2),(2,1)],"B",(1.3,-1.1))])
    sgrid("u25_ref",[([(-5,1),(-2,1),(-2,4)],"A",(-2.9,1.9)),([(3,1),(0,1),(0,4)],"B",(0.9,1.9))])
    sgrid("u25_rot",[([(1,1),(4,1),(1,3)],"A",(1.9,1.6)),([(1,-1),(1,-4),(3,-1)],"B",(1.6,-1.9))])
    sgrid("u25_enl",[([(0,1),(1,1),(0,3)],"A",(0.33,1.6)),([(1,2),(3,2),(1,6)],"B",(1.6,3.2))])
    sgrid("u25_c",[([(2,1),(4,1),(4,2)],"C",(3.4,1.35))])
    sgrid("u25_neg",[([(1,1),(3,1),(1,2)],"A",(1.6,1.3)),([(-2,-2),(-6,-2),(-2,-4)],"B",(-3.2,-2.6))])
    sgrid("u25_t",[([(1,1),(3,1),(3,2)],"T",(2.4,1.35))])
    sgrid("u25_half",[([(2,2),(6,2),(6,4)],"A",(4.6,2.6)),([(1,1),(3,1),(3,2)],"B",(2.3,1.3))])
    sgrid("u25_p",[([(2,2),(6,2),(2,4)],"P",(3.0,2.6))])

def u15_shaded(name="u15_sh"):
    f,ax=gfig(5.0,3.5)
    ax.add_patch(matplotlib.patches.Rectangle((0,0),10,6.6,fill=False,ec=INK,lw=2))
    ax.add_patch(matplotlib.patches.Circle((3.9,3.2),2.35,fc="#B9C3CF",ec="none"))
    ax.add_patch(matplotlib.patches.Circle((6.1,3.2),2.35,fc="white",ec="none"))
    for cx in (3.9,6.1): ax.add_patch(matplotlib.patches.Circle((cx,3.2),2.35,fill=False,ec=INK,lw=2))
    ax.text(0.35,6.05,"ξ",fontsize=20,style="italic"); ax.text(1.35,5.35,"A",fontsize=19,fontweight="bold"); ax.text(8.25,5.35,"B",fontsize=19,fontweight="bold")
    ax.set_xlim(-0.2,10.2); ax.set_ylim(-0.2,6.8); save(f,name)
def all15b():
    all15(); u15("u15_blank","","","",""); u15_shaded()

def _vang(ax,V,A,B,txt,r=0.42,lr=0.82,fs=15):
    a1,a2=dirn(V,A),dirn(V,B)
    if (a2-a1)%360>180: a1,a2=a2,a1
    ang(ax,V,a1,a2 if a2>a1 else a2+360,r,txt,lr,fs=fs)
def f18_line():
    f,ax=gfig(4.4,2.4); O=P((0,0)); seg(ax,(-2,0),(2,0)); u=P((np.cos(np.radians(47)),np.sin(np.radians(47)))); seg(ax,O,O+1.8*u)
    ang(ax,O,0,47,0.5,"47°",0.95,fs=15); ang(ax,O,47,180,0.38,"x",0.72,fs=18); ax.set_xlim(-2.1,2.1); ax.set_ylim(-0.4,1.6); save(f,"f18_line")
def f18_point():
    f,ax=gfig(3.6,3.0); O=P((0,0))
    for d in (90,210,310): seg(ax,O,O+1.5*P((np.cos(np.radians(d)),np.sin(np.radians(d)))))
    ang(ax,O,90,210,0.48,"120°",0.85,fs=14); ang(ax,O,210,310,0.34,"100°",0.78,fs=14); ang(ax,O,-50,90,0.22,"x",0.6,fs=18)
    ax.set_xlim(-1.6,1.6); ax.set_ylim(-1.4,1.6); save(f,"f18_point")
def _tri(name,A,B,C,labs,ticks=(),ext=None,w=4.4,h=3.2,lim=None):
    f,ax=gfig(w,h); poly(ax,[A,B,C])
    for a,b in ticks: tick(ax,a,b)
    V={"A":(A,B,C),"B":(B,C,A),"C":(C,A,B)}
    for k,(t,r,lr,fs) in labs.items(): v,p,q=V[k]; _vang(ax,v,p,q,t,r,lr,fs)
    if ext: D=ext[0]; seg(ax,C,D); _vang(ax,C,D,A,ext[1],0.45,0.88,15)
    xs=[A[0],B[0],C[0]]+([ext[0][0]] if ext else []); ys=[A[1],B[1],C[1]]
    ax.set_xlim(min(xs)-0.5,max(xs)+0.5); ax.set_ylim(min(ys)-0.4,max(ys)+0.4); save(f,name)
def f18_par():
    f,ax=gfig(4.8,3.0); t=np.radians(62)
    seg(ax,(-0.5,0),(4.3,0)); seg(ax,(-0.5,2),(4.3,2)); B=P((1.2,0)); T=P((1.2+2/np.tan(t),2)); u=np.array([np.cos(t),np.sin(t)])
    seg(ax,B-0.8*u,T+0.8*u); arrow_mark(ax,(-0.5,0),(4.3,0),0.85); arrow_mark(ax,(-0.5,2),(4.3,2),0.85)
    ang(ax,B,0,62,0.5,"62°",0.92,fs=15); ang(ax,T,180,242,0.42,"x",0.78,fs=18); ang(ax,T,242,360,0.34,"y",0.66,fs=18)
    ax.set_xlim(-0.7,4.5); ax.set_ylim(-0.9,2.9); save(f,"f18_par")
def f18_quad():
    f,ax=gfig(4.6,3.0); A,B,C,D=P((0,0)),P((4,0)),P((3.4,2.3)),P((0.6,2.0)); poly(ax,[A,B,C,D])
    _vang(ax,A,B,D,"85°",0.42,0.8,14); _vang(ax,B,C,A,"x",0.4,0.75,18); _vang(ax,C,D,B,"95°",0.36,0.72,14); _vang(ax,D,A,C,"110°",0.36,0.72,14)
    ax.set_xlim(-0.4,4.4); ax.set_ylim(-0.4,2.7); save(f,"f18_quad")
def all18f():
    f18_line(); f18_point(); f18_par(); f18_quad()
    A,B=P((0,0)),P((4,0)); C=P((4*np.tan(np.radians(48))/(np.tan(np.radians(65))+np.tan(np.radians(48))),0)); C=P((C[0],C[0]*np.tan(np.radians(65))))
    _tri("f18_tri",A,B,C,{"A":("65°",0.45,0.85,14),"B":("48°",0.5,0.92,14),"C":("x",0.35,0.68,18)})
    C2=P((1.5,1.5*np.tan(np.radians(70)))); _tri("f18_iso",P((0,0)),P((3,0)),C2,{"C":("40°",0.45,0.88,14),"A":("x",0.4,0.75,18)},ticks=((C2,P((0,0))),(C2,P((3,0)))),w=3.6,h=3.4)
    C3=P((2.6,2.4)); _tri("f18_ext",P((0,0)),P((3.6,1e-9)),C3,{},)
    # exterior-angle triangle: angles 58 at A, 64 at B, exterior at B
    A,B=P((0,0)),P((4,0)); t1,t2=np.radians(58),np.radians(64); xC=4*np.tan(t2)/(np.tan(t1)+np.tan(t2)); C=P((xC,xC*np.tan(t1)))
    f,ax=gfig(4.8,3.0); poly(ax,[A,B,C]); seg(ax,B,(5.4,0)); _vang(ax,A,B,C,"58°",0.5,0.92,14); _vang(ax,C,A,B,"64°",0.38,0.74,14); ang(ax,B,0,dirn(B,C),0.42,"x",0.78,fs=18)
    ax.set_xlim(-0.4,5.6); ax.set_ylim(-0.4,C[1]+0.4); save(f,"f18_ext")
    A,B=P((0,0)),P((4.2,0)); C=P((1.3,2.3)); _tri("f18_alg",A,B,C,{"A":("2x",0.45,0.85,15),"B":("x",0.5,0.9,16),"C":("x + 20",0.35,0.85,13)})
    f,ax=gfig(4.8,3.2); A,B=P((0,0)),P((4,0)); C=P((2,2*np.tan(np.radians(52)))); poly(ax,[A,B,C]); tick(ax,C,A); tick(ax,C,B)
    seg(ax,(-0.6,C[1]),(4.6,C[1])); arrow_mark(ax,(-0.6,C[1]),(4.6,C[1]),0.88); arrow_mark(ax,A,B,0.55)
    ang(ax,C,dirn(C,B),360,0.6,"52°",1.05,fs=15); ang(ax,C,dirn(C,A),dirn(C,B),0.35,"x",0.7,fs=18)
    ax.set_xlim(-0.9,4.9); ax.set_ylim(-0.5,C[1]+0.6); save(f,"f18_isopar")
def all17f():
    f,ax=gfig(4.6,3.6); pts=[(0,0),(10,0),(10,5),(6,5),(6,8),(0,8)]; s=0.38; Ps=[P((x*s,y*s)) for x,y in pts]; poly(ax,Ps,fill="#F3F1EB")
    side(ax,Ps[0],Ps[1],"10 m",0.3); side(ax,Ps[1],Ps[2],"5 m",0.42); side(ax,Ps[4],Ps[5],"6 m",0.3); side(ax,Ps[5],Ps[0],"8 m",0.42)
    ax.set_xlim(-0.8,4.6); ax.set_ylim(-0.6,3.6); save(f,"f17_L")
    f,ax=gfig(4.2,3.6); s=0.5; R=[P((0,0)),P((6*s,0)),P((6*s,4*s)),P((3*s,7*s)),P((0,4*s))]; poly(ax,R,fill="#F3F1EB"); ax.plot([0,6*s],[4*s,4*s],color=INK,lw=1.2,ls="--"); ax.plot([3*s,3*s],[4*s,7*s],color=INK,lw=1.2,ls=":")
    side(ax,R[0],R[1],"6 m",0.3); side(ax,R[1],R[2],"4 m",0.4); lab(ax,(3*s+0.35,5.5*s),"3 m",fs=14)
    ax.set_xlim(-0.6,3.6); ax.set_ylim(-0.6,3.9); save(f,"f17_house")

def f26_L():
    f,ax=gfig(4.8,2.6); pts=[(0,0),(12,0),(12,3),(9,3),(9,5),(0,5)]; s=0.32; Ps=[P((x*s,y*s)) for x,y in pts]; poly(ax,Ps,fill="#F3F1EB")
    side(ax,Ps[0],Ps[1],"12 cm",0.28); side(ax,Ps[1],Ps[2],"3 cm",0.42); side(ax,Ps[4],Ps[5],"9 cm",0.28); side(ax,Ps[5],Ps[0],"5 cm",0.42)
    ax.set_xlim(-0.7,4.6); ax.set_ylim(-0.55,2.05); save(f,"f26_L")
def f27_grid():
    f,ax=axes_grid(-5,5,size=4.2)
    for (x,y),L,dx,dy in [((3,2),"A",0.35,0.3),((-2,4),"B",-0.35,0.3),((-4,-3),"C",-0.35,0.3),((1,-4),"D",0.4,0.3)]:
        ax.plot(x,y,marker="x",ms=10,mew=2.4,color="#1E4E7C",zorder=5); ax.text(x+dx,y+dy,L,fontsize=14,fontweight="bold",color="#1E4E7C",ha="center",va="center",zorder=5)
    for t in ax.texts:
        if t.get_fontsize()==13: t.set_fontsize(10)
    save(f,"f27_grid")
