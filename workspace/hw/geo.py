import math
INK="#16181D"
def _t(x,y,s,size=13,anchor="middle",w=400,italic=False):
    return f'<text x="{x:.1f}" y="{y:.1f}" font-family="Inter, sans-serif" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{INK}"{" font-style=%sitalic%s"%(chr(34),chr(34)) if italic else ""}>{s}</text>'
def svgwrap(W,H,label,body,maxw=None):
    return f'<svg width="100%" viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="{label}" style="display: block; max-width: {maxw or W:.0f}px; margin: 0 auto">{body}</svg>'
def fit(pts,W,H,pad,padx=None):
    padx=pad+12 if padx is None else padx
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]
    sx=(W-2*padx)/max(1e-9,max(xs)-min(xs)); sy=(H-2*pad)/max(1e-9,max(ys)-min(ys)); s=min(sx,sy)
    ox=padx+((W-2*padx)-s*(max(xs)-min(xs)))/2; oy=pad+((H-2*pad)-s*(max(ys)-min(ys)))/2
    return lambda p:(ox+(p[0]-min(xs))*s, H-(oy+(p[1]-min(ys))*s))
def orient(P,mirror=False,down=False):
    import math
    L=[math.dist(P[i],P[(i+1)%3]) for i in range(3)]; i=L.index(max(L)); a,b=P[i],P[(i+1)%3]
    th=-math.atan2(b[1]-a[1],b[0]-a[0]); c,s=math.cos(th),math.sin(th)
    Q=[((x-a[0])*c-(y-a[1])*s,(x-a[0])*s+(y-a[1])*c) for x,y in P]
    if Q[(i+2)%3][1]<0: Q=[(x,-y) for x,y in Q]
    if mirror: Q=[(-x,y) for x,y in Q]
    if down: Q=[(x,-y) for x,y in Q]
    return Q
def tri(P,sides=None,angles=None,right=None,names=None,W=170,H=120,pad=26,label="Triangle",fs=13,arcs=True):
    """P: 3 math points. sides: {i: label} for side P[i]-P[i+1]. angles: {i: label} at P[i]. right: vertex index."""
    sides=sides or {}; angles=angles or {}
    T=fit(P,W,H,pad); Q=[T(p) for p in P]
    cx=sum(q[0] for q in Q)/3; cy=sum(q[1] for q in Q)/3
    b=f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in Q)}" fill="none" stroke="{INK}" stroke-width="1.8" stroke-linejoin="round"/>'
    for i,lab in sides.items():
        a,c=Q[i],Q[(i+1)%3]; mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
        dx,dy=c[0]-a[0],c[1]-a[1]; L=math.hypot(dx,dy); nx,ny=-dy/L,dx/L
        if (mx+nx-cx)**2+(my+ny-cy)**2<(mx-cx)**2+(my-cy)**2: nx,ny=-nx,-ny
        off=11+len(lab)*2.2*abs(nx)
        b+=_t(mx+nx*off,my+ny*off+4,lab,fs)
    def unit(v): L=math.hypot(*v); return (v[0]/L,v[1]/L)
    for i in range(3):
        if i==right:
            a=Q[i]; u=unit((Q[(i+1)%3][0]-a[0],Q[(i+1)%3][1]-a[1])); v=unit((Q[(i+2)%3][0]-a[0],Q[(i+2)%3][1]-a[1])); s=10
            p1=(a[0]+u[0]*s,a[1]+u[1]*s); p3=(a[0]+v[0]*s,a[1]+v[1]*s); p2=(p1[0]+v[0]*s,p1[1]+v[1]*s)
            b+=f'<polyline points="{p1[0]:.1f},{p1[1]:.1f} {p2[0]:.1f},{p2[1]:.1f} {p3[0]:.1f},{p3[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.3"/>'
    for i,lab in angles.items():
        a=Q[i]; u=unit((Q[(i+1)%3][0]-a[0],Q[(i+1)%3][1]-a[1])); v=unit((Q[(i+2)%3][0]-a[0],Q[(i+2)%3][1]-a[1]))
        ang=math.degrees(math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1]))))
        r=14 if ang>90 else (16 if ang>40 else 22)
        if arcs:
            s1=(a[0]+u[0]*r,a[1]+u[1]*r); s2=(a[0]+v[0]*r,a[1]+v[1]*r)
            cross=u[0]*v[1]-u[1]*v[0]
            b+=f'<path d="M{s1[0]:.1f} {s1[1]:.1f} A{r} {r} 0 0 {1 if cross>0 else 0} {s2[0]:.1f} {s2[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.2"/>'
        bis=unit((u[0]+v[0],u[1]+v[1])); rr=(r+9) if ang>90 else (r+ (12 if ang>40 else 16) + (6 if ang<30 else 0))
        b+=_t(a[0]+bis[0]*rr,a[1]+bis[1]*rr+4,lab,fs-1)
    if names:
        for i,n in enumerate(names):
            if not n: continue
            a=Q[i]; d=unit((a[0]-cx,a[1]-cy)); b+=_t(a[0]+d[0]*12,a[1]+d[1]*12+4,n,fs,w=700)
    return svgwrap(W,H,label,b)
def tri_sa(a_len,b_len,C_deg):
    """triangle with two sides from C: returns points with C at origin, CA along x-axis length b, CB at angle C length a."""
    C=(0,0); A=(b_len,0); B=(a_len*math.cos(math.radians(C_deg)),a_len*math.sin(math.radians(C_deg))); return [A,B,C]
def tri_aas(A_deg,B_deg,c_len):
    """A at origin, B at (c,0), angles at A and B."""
    C_deg=180-A_deg-B_deg; b=c_len*math.sin(math.radians(B_deg))/math.sin(math.radians(C_deg))
    return [(0,0),(c_len,0),(b*math.cos(math.radians(A_deg)),b*math.sin(math.radians(A_deg)))]
def tri_sss(a,b,c):
    """sides: a=BC, b=CA, c=AB. A origin, B=(c,0)."""
    x=(b*b+c*c-a*a)/(2*c); y=math.sqrt(max(0,b*b-x*x)); return [(0,0),(c,0),(x,y)]

# ---------------- statistics graphs
def axes(xmin,xmax,xmaj,xmin_,ymin,ymax,ymaj,ymin_,W=330,H=230,xlabel="",ylabel="",ynums=True,ml=44,mb=34,mt=10,mr=12,yfmt="{:g}",xfmt="{:g}"):
    pw,ph=W-ml-mr,H-mt-mb
    X=lambda v:ml+(v-xmin)/(xmax-xmin)*pw; Y=lambda v:mt+ph-(v-ymin)/(ymax-ymin)*ph
    b=""
    import math as _m
    def rng(a,c,s):
        n=int(round((c-a)/s)); return [a+i*s for i in range(n+1)]
    for v in rng(xmin,xmax,xmin_): b+=f'<line x1="{X(v):.1f}" y1="{Y(ymin):.1f}" x2="{X(v):.1f}" y2="{Y(ymax):.1f}" stroke="#E2DFD5" stroke-width="0.6"/>'
    for v in rng(ymin,ymax,ymin_): b+=f'<line x1="{X(xmin):.1f}" y1="{Y(v):.1f}" x2="{X(xmax):.1f}" y2="{Y(v):.1f}" stroke="#E2DFD5" stroke-width="0.6"/>'
    for v in rng(xmin,xmax,xmaj): b+=f'<line x1="{X(v):.1f}" y1="{Y(ymin):.1f}" x2="{X(v):.1f}" y2="{Y(ymax):.1f}" stroke="#C4C0B3" stroke-width="0.9"/>'+_t(X(v),Y(ymin)+13,xfmt.format(v),10)
    for v in rng(ymin,ymax,ymaj):
        b+=f'<line x1="{X(xmin):.1f}" y1="{Y(v):.1f}" x2="{X(xmax):.1f}" y2="{Y(v):.1f}" stroke="#C4C0B3" stroke-width="0.9"/>'
        if ynums: b+=_t(X(xmin)-4,Y(v)+3.5,yfmt.format(v),10,"end")
    b+=f'<line x1="{X(xmin)}" y1="{Y(ymin)}" x2="{X(xmax)}" y2="{Y(ymin)}" stroke="{INK}" stroke-width="1.3"/><line x1="{X(xmin)}" y1="{Y(ymin)}" x2="{X(xmin)}" y2="{Y(ymax)}" stroke="{INK}" stroke-width="1.3"/>'
    b+=_t(ml+pw/2,H-4,xlabel,11)
    b+=f'<text x="11" y="{mt+ph/2:.1f}" font-family="Inter, sans-serif" font-size="11" text-anchor="middle" fill="{INK}" transform="rotate(-90 11 {mt+ph/2:.1f})">{ylabel}</text>'
    return b,X,Y
def histogram(classes,xmin,xmax,xmaj,xmin_,ymax,ymaj,ymin_,xlabel,ylabel="Frequency density",W=330,H=230,ynums=True,title=None,omit=()):
    b,X,Y=axes(xmin,xmax,xmaj,xmin_,0,ymax,ymaj,ymin_,W,H,xlabel,ylabel,ynums,mt=22 if title else 10)
    for i,(a,c,fd) in enumerate(classes):
        if i in omit: continue
        b+=f'<rect x="{X(a):.1f}" y="{Y(fd):.1f}" width="{X(c)-X(a):.1f}" height="{Y(0)-Y(fd):.1f}" fill="#D8E6F0" stroke="{INK}" stroke-width="1.2"/>'
    if title: b+=_t(W/2+10,13,title,11.5,w=600)
    return svgwrap(W,H,(title or "Histogram")+": "+"; ".join(f"{a} to {c}" for a,c,_ in classes),b)
def cf_func(pts):
    from scipy.interpolate import PchipInterpolator
    xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; f=PchipInterpolator(xs,ys)
    import numpy as np
    grid=np.linspace(xs[0],xs[-1],2001); vals=f(grid)
    inv=lambda c: float(np.interp(c,vals,grid))
    return (lambda x: float(f(x))), inv
def cfgraph(pts,xmin,xmax,xmaj,xmin_,ymax,ymaj,ymin_,xlabel,W=330,H=240,title=None,curves=None):
    b,X,Y=axes(xmin,xmax,xmaj,xmin_,0,ymax,ymaj,ymin_,W,H,xlabel,"Cumulative frequency",mt=22 if title else 10)
    import numpy as np
    for P,lab in (curves or [(pts,None)]):
        f,_=cf_func(P); xs=np.linspace(P[0][0],P[-1][0],120)
        b+=f'<polyline points="{" ".join(f"{X(x):.1f},{Y(f(x)):.1f}" for x in xs)}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
        if lab: x=P[-2][0]; b+=_t(X(x)+6,Y(f(x))+12,lab,11,"start",600)
    if title: b+=_t(W/2+10,13,title,11.5,w=600)
    return svgwrap(W,H,(title or "Cumulative frequency graph"),b)
def boxplots(rows,xmin,xmax,xmaj,xmin_,xlabel,W=330,title=None):
    n=len(rows); H=40+46*n+(14 if title else 0)
    mt=(22 if title else 8); b,X,Y=axes(xmin,xmax,xmaj,xmin_,0,n,1,1,W,H,xlabel,"",False,ml=44,mt=mt)
    for i,(lab,(mn,q1,md,q3,mx)) in enumerate(rows):
        yc=Y(n-i-0.5); h=16
        b+=f'<line x1="{X(mn):.1f}" y1="{yc}" x2="{X(q1):.1f}" y2="{yc}" stroke="{INK}" stroke-width="1.5"/><line x1="{X(q3):.1f}" y1="{yc}" x2="{X(mx):.1f}" y2="{yc}" stroke="{INK}" stroke-width="1.5"/>'
        b+=f'<rect x="{X(q1):.1f}" y="{yc-h}" width="{X(q3)-X(q1):.1f}" height="{2*h}" fill="#FFFFFF" stroke="{INK}" stroke-width="1.5"/><line x1="{X(md):.1f}" y1="{yc-h}" x2="{X(md):.1f}" y2="{yc+h}" stroke="{INK}" stroke-width="1.8"/>'
        for v in (mn,mx): b+=f'<line x1="{X(v):.1f}" y1="{yc-8}" x2="{X(v):.1f}" y2="{yc+8}" stroke="{INK}" stroke-width="1.5"/>'
        if lab: b+=_t(6,yc+4,lab,11,"start",700)
    if title: b+=_t(W/2+10,13,title,11.5,w=600)
    return svgwrap(W,H,(title or "Box plot"),b)
def blankgrid(xmin,xmax,xmaj,xmin_,ymax,ymaj,ymin_,xlabel,ylabel,W=330,H=230,ynums=True):
    b,X,Y=axes(xmin,xmax,xmaj,xmin_,0,ymax,ymaj,ymin_,W,H,xlabel,ylabel,ynums); return svgwrap(W,H,"Blank grid to draw on",b)

# ---------------- vectors
def _arrowdefs(id_): return f'<defs><marker id="{id_}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>'
def vgrid(arrows,nx=10,ny=7,u=26,id_="vg"):
    W,H=nx*u+12,ny*u+12; o=6
    b=_arrowdefs(id_)
    for i in range(nx+1): b+=f'<line x1="{o+i*u}" y1="{o}" x2="{o+i*u}" y2="{o+ny*u}" stroke="#D9D6CC" stroke-width="1"/>'
    for j in range(ny+1): b+=f'<line x1="{o}" y1="{o+j*u}" x2="{o+nx*u}" y2="{o+j*u}" stroke="#D9D6CC" stroke-width="1"/>'
    P=lambda x,y:(o+x*u,o+(ny-y)*u)
    for (x1,y1,x2,y2,lab,dx,dy) in arrows:
        a,c=P(x1,y1),P(x2,y2)
        b+=f'<line x1="{a[0]}" y1="{a[1]}" x2="{c[0]}" y2="{c[1]}" stroke="{INK}" stroke-width="2" marker-end="url(#{id_})"/>'
        b+=_t((a[0]+c[0])/2+dx,(a[1]+c[1])/2+dy+4,lab,14,w=700,italic=False)
    return svgwrap(W,H,"Grid with vectors drawn as arrows",b)
def vshape(pts,names,poly,arrows=(),dashed=(),dots=(),W=260,H=170,pad=24,id_="vs",offs=None):
    """pts: dict name->(x,y) math coords; poly: list of names closed; arrows: (n1,n2,label,side); dots: names drawn as points."""
    T=fit(list(pts.values()),W,H,pad); Q={k:T(v) for k,v in pts.items()}
    b=_arrowdefs(id_)
    b+=f'<polygon points="{" ".join(f"{Q[n][0]:.1f},{Q[n][1]:.1f}" for n in poly)}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    for n1,n2 in dashed: b+=f'<line x1="{Q[n1][0]:.1f}" y1="{Q[n1][1]:.1f}" x2="{Q[n2][0]:.1f}" y2="{Q[n2][1]:.1f}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 3"/>'
    cx=sum(q[0] for q in Q.values())/len(Q); cy=sum(q[1] for q in Q.values())/len(Q)
    for n1,n2,lab,side in arrows:
        a,c=Q[n1],Q[n2]; mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; dx,dy=c[0]-a[0],c[1]-a[1]; L=math.hypot(dx,dy); ux,uy=dx/L,dy/L
        s=(mx-ux*7,my-uy*7); e=(mx+ux*7,my+uy*7)
        b+=f'<line x1="{s[0]:.1f}" y1="{s[1]:.1f}" x2="{e[0]:.1f}" y2="{e[1]:.1f}" stroke="{INK}" stroke-width="1.6" marker-end="url(#{id_})"/>'
        nx,ny=-uy,ux
        if ((mx+nx-cx)**2+(my+ny-cy)**2<(mx-cx)**2+(my-cy)**2)!=(side=="in"): nx,ny=-nx,-ny
        b+=_t(mx+nx*13,my+ny*13+5,f"<tspan font-weight='700'>{lab}</tspan>",14)
    for n in dots: b+=f'<circle cx="{Q[n][0]:.1f}" cy="{Q[n][1]:.1f}" r="2.6" fill="{INK}"/>'
    for n,(x,y) in Q.items():
        d=(offs or {}).get(n)
        if d is None:
            vx,vy=x-cx,y-cy; L=math.hypot(vx,vy) or 1; d=(vx/L*13,vy/L*13)
        b+=_t(x+d[0],y+d[1]+4,n,13,w=700)
    return svgwrap(W,H,"Vector diagram",b)

# ---------------- circle theorems
def circfig(on,extra=None,segs=(),lines=(),O=True,angles=(),rights=(),lengths=(),W=150,H=140,pad=13,label="Circle diagram",names=True,dashed=(),namepos=None):
    pts={k:(math.cos(math.radians(a)),math.sin(math.radians(a))) for k,a in on.items()}
    if O: pts["O"]=(0,0)
    pts.update(extra or {})
    allp=list(pts.values())+[(-1,-1),(1,1)]
    for (p,q) in lines: allp+=[p,q]
    T=fit(allp,W,H,pad,padx=pad+4); Q={k:T(v) for k,v in pts.items()}
    cx,cy=T((0,0)); rr=T((1,0))[0]-cx
    b=f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{rr:.1f}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    for p,q in lines:
        P1,P2=T(p),T(q); b+=f'<line x1="{P1[0]:.1f}" y1="{P1[1]:.1f}" x2="{P2[0]:.1f}" y2="{P2[1]:.1f}" stroke="{INK}" stroke-width="1.4"/>'
    for n1,n2 in segs: b+=f'<line x1="{Q[n1][0]:.1f}" y1="{Q[n1][1]:.1f}" x2="{Q[n2][0]:.1f}" y2="{Q[n2][1]:.1f}" stroke="{INK}" stroke-width="1.4"/>'
    for n1,n2 in dashed: b+=f'<line x1="{Q[n1][0]:.1f}" y1="{Q[n1][1]:.1f}" x2="{Q[n2][0]:.1f}" y2="{Q[n2][1]:.1f}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 3"/>'
    def unit(v): L=math.hypot(*v); return (v[0]/L,v[1]/L)
    def P_(k): return Q[k] if isinstance(k,str) else T(k)
    for v,p1,p2,lab in angles:
        a=P_(v); u=unit((P_(p1)[0]-a[0],P_(p1)[1]-a[1])); w=unit((P_(p2)[0]-a[0],P_(p2)[1]-a[1]))
        ang=math.degrees(math.acos(max(-1,min(1,u[0]*w[0]+u[1]*w[1])))); r=9 if ang>70 else 12
        s1=(a[0]+u[0]*r,a[1]+u[1]*r); s2=(a[0]+w[0]*r,a[1]+w[1]*r); cross=u[0]*w[1]-u[1]*w[0]
        b+=f'<path d="M{s1[0]:.1f} {s1[1]:.1f} A{r} {r} 0 0 {1 if cross>0 else 0} {s2[0]:.1f} {s2[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.1"/>'
        bis=unit((u[0]+w[0],u[1]+w[1])); d=r+(10 if ang>70 else 13)+(4 if ang<35 else 0)
        b+=_t(a[0]+bis[0]*d,a[1]+bis[1]*d+4,lab,11.5)
    for v,p1,p2 in rights:
        a=P_(v); u=unit((P_(p1)[0]-a[0],P_(p1)[1]-a[1])); w=unit((P_(p2)[0]-a[0],P_(p2)[1]-a[1])); s=6
        p_1=(a[0]+u[0]*s,a[1]+u[1]*s); p_3=(a[0]+w[0]*s,a[1]+w[1]*s); p_2=(p_1[0]+w[0]*s,p_1[1]+w[1]*s)
        b+=f'<polyline points="{p_1[0]:.1f},{p_1[1]:.1f} {p_2[0]:.1f},{p_2[1]:.1f} {p_3[0]:.1f},{p_3[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.1"/>'
    for n1,n2,lab,off in lengths:
        a,c=P_(n1),P_(n2); mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2; b+=_t(mx+off[0],my+off[1]+4,lab,11.5)
    if names:
        for k,(x,y) in Q.items():
            d=(namepos or {}).get(k)
            if d is None:
                vx,vy=x-cx,y-cy; L=math.hypot(vx,vy)
                d=(vx/L*9,vy/L*9) if L>1 else (-7,-6)
            b+=_t(x+d[0],y+d[1]+4,k,12.5,w=700)
    b+=f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="1.8" fill="{INK}"/>' if O else ""
    return svgwrap(W,H,label,b)

# ---------------- general figures and 3D
def fig(pts,segs=(),dashed=(),angles=(),rights=(),lengths=(),names=None,W=170,H=130,pad=18,padx=None,label="Diagram",circle=None,thin=(),namepos=None,marks=()):
    """pts: name->(x,y). lengths: (p1,p2,label,side 'l'/'r' or (dx,dy)). names: list of names to label (None = all)."""
    allp=list(pts.values())
    if circle: allp+=[(circle[0][0]-circle[1],circle[0][1]-circle[1]),(circle[0][0]+circle[1],circle[0][1]+circle[1])]
    T=fit(allp,W,H,pad,pad+22 if padx is None else padx); Q={k:T(v) for k,v in pts.items()}
    b=""
    if circle:
        c=T(circle[0]); r=T((circle[0][0]+circle[1],circle[0][1]))[0]-c[0]
        b+=f'<circle cx="{c[0]:.1f}" cy="{c[1]:.1f}" r="{r:.1f}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    for n1,n2 in segs: b+=f'<line x1="{Q[n1][0]:.1f}" y1="{Q[n1][1]:.1f}" x2="{Q[n2][0]:.1f}" y2="{Q[n2][1]:.1f}" stroke="{INK}" stroke-width="1.6" stroke-linecap="round"/>'
    for n1,n2 in thin: b+=f'<line x1="{Q[n1][0]:.1f}" y1="{Q[n1][1]:.1f}" x2="{Q[n2][0]:.1f}" y2="{Q[n2][1]:.1f}" stroke="{INK}" stroke-width="1.1"/>'
    for n1,n2 in dashed: b+=f'<line x1="{Q[n1][0]:.1f}" y1="{Q[n1][1]:.1f}" x2="{Q[n2][0]:.1f}" y2="{Q[n2][1]:.1f}" stroke="{INK}" stroke-width="1.2" stroke-dasharray="4 3"/>'
    def unit(v): L=math.hypot(*v); return (v[0]/L,v[1]/L)
    cx=sum(q[0] for q in Q.values())/len(Q); cy=sum(q[1] for q in Q.values())/len(Q)
    for ag in angles:
        v,p1,p2,lab=ag[:4]
        a=Q[v]; u=unit((Q[p1][0]-a[0],Q[p1][1]-a[1])); w=unit((Q[p2][0]-a[0],Q[p2][1]-a[1]))
        ang=math.degrees(math.acos(max(-1,min(1,u[0]*w[0]+u[1]*w[1])))); r=ag[4] if len(ag)>4 else (11 if ang>60 else 15)
        s1=(a[0]+u[0]*r,a[1]+u[1]*r); s2=(a[0]+w[0]*r,a[1]+w[1]*r); cross=u[0]*w[1]-u[1]*w[0]
        b+=f'<path d="M{s1[0]:.1f} {s1[1]:.1f} A{r} {r} 0 0 {1 if cross>0 else 0} {s2[0]:.1f} {s2[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.1"/>'
        bis=unit((u[0]+w[0],u[1]+w[1])); d=r+(11 if ang>60 else 13)+(5 if ang<30 else 0)
        if len(ag)>5: b+=_t(a[0]+ag[5][0],a[1]+ag[5][1]+4,lab,12)
        else: b+=_t(a[0]+bis[0]*d,a[1]+bis[1]*d+4,lab,12)
    for v,p1,p2 in rights:
        a=Q[v]; u=unit((Q[p1][0]-a[0],Q[p1][1]-a[1])); w=unit((Q[p2][0]-a[0],Q[p2][1]-a[1])); s=7
        q1=(a[0]+u[0]*s,a[1]+u[1]*s); q3=(a[0]+w[0]*s,a[1]+w[1]*s); q2=(q1[0]+w[0]*s,q1[1]+w[1]*s)
        b+=f'<polyline points="{q1[0]:.1f},{q1[1]:.1f} {q2[0]:.1f},{q2[1]:.1f} {q3[0]:.1f},{q3[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.1"/>'
    for n1,n2,lab,side in lengths:
        a,c=Q[n1],Q[n2]; mx,my=(a[0]+c[0])/2,(a[1]+c[1])/2
        if isinstance(side,tuple): dx,dy=side
        else:
            ux,uy=unit((c[0]-a[0],c[1]-a[1])); nx,ny=-uy,ux
            if ((mx+nx-cx)**2+(my+ny-cy)**2<(mx-cx)**2+(my-cy)**2)!=(side=="in"): nx,ny=-nx,-ny
            off=10+len(lab)*2.3*abs(nx); dx,dy=nx*off,ny*off
        b+=_t(mx+dx,my+dy+4,lab,12)
    for mk in marks:
        n1,n2=mk[:2]; k=mk[2] if len(mk)>2 else 1; a,c=Q[n1],Q[n2]; u=unit((c[0]-a[0],c[1]-a[1])); nx,ny=-u[1],u[0]
        for j in range(k):
            t=0.62+j*0.045; m=(a[0]+(c[0]-a[0])*t,a[1]+(c[1]-a[1])*t)
            b+=f'<polyline points="{m[0]-u[0]*5+nx*4:.1f},{m[1]-u[1]*5+ny*4:.1f} {m[0]:.1f},{m[1]:.1f} {m[0]-u[0]*5-nx*4:.1f},{m[1]-u[1]*5-ny*4:.1f}" fill="none" stroke="{INK}" stroke-width="1.3"/>'
    for k in (pts if names is None else names):
        x,y=Q[k]; d=(namepos or {}).get(k)
        if d is None:
            vx,vy=x-cx,y-cy; L=math.hypot(vx,vy) or 1; d=(vx/L*11,vy/L*11)
        b+=_t(x+d[0],y+d[1]+4,k,12.5,w=700)
    return svgwrap(W,H,label,b)
def proj(p,k=0.45,ang=35):
    x,y,z=p; return (x+k*y*math.cos(math.radians(ang)), z+k*y*math.sin(math.radians(ang)))
def cuboid(L,Wd,Hh,diag=(),dlabels=(),edge_labels=None,angles=(),W=200,H=150,label="Cuboid",names=True):
    V={"A":(0,0,0),"B":(L,0,0),"C":(L,Wd,0),"D":(0,Wd,0),"E":(0,0,Hh),"F":(L,0,Hh),"G":(L,Wd,Hh),"H":(0,Wd,Hh)}
    P={k:proj(v) for k,v in V.items()}
    solid=[("A","B"),("B","C"),("E","F"),("F","G"),("G","H"),("H","E"),("A","E"),("B","F"),("C","G")]
    hid=[("D","A"),("D","C"),("D","H")]
    lens=[(a,b_,t,s) for (a,b_,t,s) in (edge_labels or [])]
    return fig(P,segs=solid,dashed=hid+list(dlabels),thin=list(diag),lengths=lens,angles=angles,W=W,H=H,pad=20,label=label,names=None if names else [],
               namepos={"A":(-9,8),"B":(9,8),"C":(10,4),"D":(-10,-4),"E":(-9,-6),"F":(4,-10),"G":(9,-7),"H":(-6,-10)})
def pyramid(s,h,edge_labels=(),diag=(),dashed_extra=(),angles=(),rights=(),W=190,H=160,label="Square-based pyramid",names=True):
    V={"A":(0,0,0),"B":(s,0,0),"C":(s,s,0),"D":(0,s,0),"E":(s/2,s/2,h),"M":(s/2,s/2,0)}
    P={k:proj(v,k=0.55) for k,v in V.items()}
    solid=[("A","B"),("B","C"),("A","E"),("B","E"),("C","E")]
    hid=[("D","A"),("D","C"),("D","E")]+list(dashed_extra)
    return fig(P,segs=solid,dashed=hid,thin=list(diag),lengths=list(edge_labels),angles=angles,rights=rights,W=W,H=H,pad=20,label=label,names=None if names else [],
               namepos={"A":(-9,8),"B":(9,8),"C":(10,4),"D":(-10,-3),"E":(0,-11),"M":(-4,11)})

# ---------------- probability trees with blanks
def _prob(x,y,p,anchor_up=True):
    if p is None or p=="":
        return f'<rect x="{x-17:.1f}" y="{y-12:.1f}" width="34" height="22" rx="3" fill="#FFFFFF" stroke="{INK}" stroke-width="1" stroke-dasharray="3 2"/>'
    if "/" in p:
        n,d=p.split("/"); w=max(len(n),len(d))*7+4
        return (f'<rect x="{x-w/2-2:.1f}" y="{y-14:.1f}" width="{w+4:.1f}" height="28" fill="#FFFFFF"/>'+_t(x,y-3,n,12)+
                f'<line x1="{x-w/2:.1f}" y1="{y+0.5:.1f}" x2="{x+w/2:.1f}" y2="{y+0.5:.1f}" stroke="{INK}" stroke-width="1"/>'+_t(x,y+12,d,12))
    w=len(p)*7+4
    return f'<rect x="{x-w/2:.1f}" y="{y-10:.1f}" width="{w:.1f}" height="16" fill="#FFFFFF"/>'+_t(x,y+3,p,12)
def ptree(labels1,probs1,labels2,probs2,heads=("First","Second"),W=340,H=178,label="Probability tree diagram"):
    x0,y0=12,H/2+8; x1=150; x2=306; gap=26
    ys1=[y0-H*0.26,y0+H*0.26]
    b=_t((x0+x1)/2,14,heads[0],11.5,w=600)+_t((x1+x2)/2+10,14,heads[1],11.5,w=600)
    labs=""
    for i,y in enumerate(ys1):
        b+=f'<line x1="{x0}" y1="{y0}" x2="{x1-gap}" y2="{y}" stroke="{INK}" stroke-width="1.4"/>'
        labs+=_t(x1,y+4,labels1[i],12,"middle",700)
        mx,my=(x0+x1-gap)/2,(y0+y)/2; labs+=_prob(mx,my+(-13 if i==0 else 13),probs1[i])
        n=len(labels2[i]); spread=H*0.24
        for j in range(n):
            yy=y+(j-(n-1)/2)*spread
            b+=f'<line x1="{x1+gap}" y1="{y}" x2="{x2-gap}" y2="{yy}" stroke="{INK}" stroke-width="1.4"/>'
            labs+=_t(x2,yy+4,labels2[i][j],12,"middle",700)
            mx,my=(x1+gap+x2-gap)/2,(y+yy)/2; labs+=_prob(mx,my+(-12 if j==0 else 12),probs2[i][j])
    return svgwrap(W,H,label,b+labs)

# ---------------- number lines, solids, sketches, motion graphs
def numline(lo,hi,marks=(),seg=None,ray=None,W=160,H=48):
    pad=14; X=lambda v:pad+(v-lo)/(hi-lo)*(W-2*pad); y=30
    b=f'<line x1="{pad-6}" y1="{y}" x2="{W-pad+6}" y2="{y}" stroke="{INK}" stroke-width="1.3"/>'
    for v in range(lo,hi+1):
        b+=f'<line x1="{X(v):.1f}" y1="{y-4}" x2="{X(v):.1f}" y2="{y+4}" stroke="{INK}" stroke-width="1"/>'+_t(X(v),y+16,str(v).replace("-","−"),11)
    if seg: b+=f'<line x1="{X(seg[0]):.1f}" y1="{y-12}" x2="{X(seg[1]):.1f}" y2="{y-12}" stroke="{INK}" stroke-width="2.2"/>'
    if ray:
        v,d=ray; end=W-pad+4 if d>0 else pad-4
        b+=f'<line x1="{X(v):.1f}" y1="{y-12}" x2="{end:.1f}" y2="{y-12}" stroke="{INK}" stroke-width="2.2"/><path d="M{end:.1f} {y-12} l{-7*d} -4 v8 z" fill="{INK}"/>'
    for v,closed in marks:
        b+=f'<circle cx="{X(v):.1f}" cy="{y-12}" r="4.2" fill="{INK if closed else "#FFFFFF"}" stroke="{INK}" stroke-width="1.6"/>'
    return svgwrap(W,H,"Number line",b)
def _ell(cx,cy,rx,ry,dash_back=False):
    if not dash_back: return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
    return (f'<path d="M{cx-rx} {cy} A{rx} {ry} 0 0 0 {cx+rx} {cy}" fill="none" stroke="{INK}" stroke-width="1.5"/>'
            f'<path d="M{cx-rx} {cy} A{rx} {ry} 0 0 1 {cx+rx} {cy}" fill="none" stroke="{INK}" stroke-width="1.1" stroke-dasharray="4 3"/>')
def cylinder(rlab,hlab,W=150,H=130,label="Cylinder"):
    cx,top,bot,rx,ry=72,24,104,38,10
    b=_ell(cx,top,rx,ry)+_ell(cx,bot,rx,ry,True)+f'<line x1="{cx-rx}" y1="{top}" x2="{cx-rx}" y2="{bot}" stroke="{INK}" stroke-width="1.5"/><line x1="{cx+rx}" y1="{top}" x2="{cx+rx}" y2="{bot}" stroke="{INK}" stroke-width="1.5"/>'
    b+=f'<line x1="{cx}" y1="{top}" x2="{cx+rx}" y2="{top}" stroke="{INK}" stroke-width="1.1"/><circle cx="{cx}" cy="{top}" r="1.8" fill="{INK}"/>'+_t(cx+rx/2,top-4,rlab,12)+_t(cx+rx+18,(top+bot)/2+4,hlab,12)
    return svgwrap(W,H,label,b)
def cone(rlab,hlab=None,llab=None,W=150,H=140,label="Cone"):
    cx,apex,base,rx,ry=72,12,112,40,10
    b=f'<line x1="{cx}" y1="{apex}" x2="{cx-rx}" y2="{base}" stroke="{INK}" stroke-width="1.5"/><line x1="{cx}" y1="{apex}" x2="{cx+rx}" y2="{base}" stroke="{INK}" stroke-width="1.5"/>'+_ell(cx,base,rx,ry,True)
    b+=f'<line x1="{cx}" y1="{base}" x2="{cx+rx}" y2="{base}" stroke="{INK}" stroke-width="1.1"/>'+_t(cx+rx/2,base+16,rlab,12)
    if hlab: b+=f'<line x1="{cx}" y1="{apex}" x2="{cx}" y2="{base}" stroke="{INK}" stroke-width="1.1" stroke-dasharray="4 3"/><polyline points="{cx},{base-7} {cx+7},{base-7} {cx+7},{base}" fill="none" stroke="{INK}" stroke-width="1"/>'+_t(cx-12,(apex+base)/2+8,hlab,12,"end")
    if llab: b+=_t(cx+rx/2+14,(apex+base)/2-2,llab,12,"start")
    return svgwrap(W,H,label,b)
def sphere(rlab,hemi=False,W=150,H=120,label="Sphere"):
    cx,cy,r=72,62 if not hemi else 40,46
    if hemi:
        b=f'<path d="M{cx-r} {cy} A{r} {r} 0 0 0 {cx+r} {cy}" fill="none" stroke="{INK}" stroke-width="1.5"/>'+_ell(cx,cy,r,11)
    else:
        b=f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.5"/>'+_ell(cx,cy,r,11,True)
    b+=f'<line x1="{cx}" y1="{cy}" x2="{cx+r}" y2="{cy}" stroke="{INK}" stroke-width="1.1"/><circle cx="{cx}" cy="{cy}" r="1.8" fill="{INK}"/>'+_t(cx+r/2,cy-5,rlab,12)
    return svgwrap(W,H if not hemi else 100,label,b)
def triprism(blab,hlab,llab,W=170,H=120,label="Triangular prism"):
    P={"a":(0,0,0),"b":(6,0,0),"c":(2,0,4),"a2":(0,9,0),"b2":(6,9,0),"c2":(2,9,4)}
    Q={k:proj(v,k=0.42,ang=30) for k,v in P.items()}
    return fig(Q,segs=[("a","b"),("b","c"),("c","a"),("b","b2"),("c","c2"),("b2","c2")],dashed=[("a","a2"),("a2","b2"),("a2","c2")],lengths=[("a","b",blab,(0,13)),("b2","c2",llab,(0,0)) if False else ("b","b2",llab,(12,8))],names=[],W=W,H=H,label=label) if False else _triprism(blab,hlab,llab,W,H,label)
def _triprism(blab,hlab,llab,W,H,label):
    P={"a":(0,0,0),"b":(6,0,0),"c":(2,0,4),"a2":(0,9,0),"b2":(6,9,0),"c2":(2,9,4),"m":(2,0,0)}
    Q={k:proj(v,k=0.42,ang=30) for k,v in P.items()}
    return fig(Q,segs=[("a","b"),("b","c"),("c","a"),("b","b2"),("c","c2"),("b2","c2")],dashed=[("a","a2"),("a2","b2"),("a2","c2"),("c","m")],lengths=[("a","b",blab,(0,13)),("c","m",hlab,(-12,0)),("b","b2",llab,(16,8))],rights=[("m","b","c")],names=[],W=W,H=H,label=label)
def sketch(f,xr=(-3,3),yr=(-4,4),W=118,H=96,label="Sketch graph",asym=False):
    ml=6;mt=6; pw,ph=W-2*ml,H-2*mt
    X=lambda x:ml+(x-xr[0])/(xr[1]-xr[0])*pw; Y=lambda y:mt+ph-(y-yr[0])/(yr[1]-yr[0])*ph
    b=f'<line x1="{X(xr[0])}" y1="{Y(0)}" x2="{X(xr[1])}" y2="{Y(0)}" stroke="#8A877C" stroke-width="1"/><line x1="{X(0)}" y1="{Y(yr[0])}" x2="{X(0)}" y2="{Y(yr[1])}" stroke="#8A877C" stroke-width="1"/>'
    b+=_t(X(xr[1])-3,Y(0)-4,"x",9,"end")+_t(X(0)+4,Y(yr[1])+8,"y",9,"start")
    segs=[[]]; N=240
    for i in range(N+1):
        x=xr[0]+(xr[1]-xr[0])*i/N
        try: y=f(x)
        except ZeroDivisionError: y=None
        if y is None or y<yr[0]-0.5 or y>yr[1]+0.5 or (asym and abs(x)<0.02):
            if segs[-1]: segs.append([])
            continue
        segs[-1].append((X(x),Y(max(yr[0]-0.5,min(yr[1]+0.5,y)))))
    for s in segs:
        if len(s)>1: b+=f'<polyline points="{" ".join(f"{a:.1f},{c:.1f}" for a,c in s)}" fill="none" stroke="{INK}" stroke-width="2"/>'
    b=f'<defs><clipPath id="c{id(f)}"><rect x="0" y="0" width="{W}" height="{H}"/></clipPath></defs><g clip-path="url(#c{id(f)})">'+b+'</g>'
    return svgwrap(W,H,label,b)
def motion(pts,xmax,xmaj,xmin_,ymax,ymaj,ymin_,xlabel,ylabel,W=330,H=220,title=None,curve=None):
    b,X,Y=axes(0,xmax,xmaj,xmin_,0,ymax,ymaj,ymin_,W,H,xlabel,ylabel,mt=22 if title else 10)
    if pts: b+=f'<polyline points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x,y in pts)}" fill="none" stroke="{INK}" stroke-width="2"/>'
    if curve:
        f,a,c=curve; xs=[a+(c-a)*i/100 for i in range(101)]
        b+=f'<polyline points="{" ".join(f"{X(x):.1f},{Y(f(x)):.1f}" for x in xs)}" fill="none" stroke="{INK}" stroke-width="2"/>'
    if title: b+=_t(W/2+10,13,title,11.5,w=600)
    return svgwrap(W,H,title or "Graph",b)
def cyl_hemi(rlab,hlab,W=130,H=150,label="Cylinder with a hemisphere on top"):
    cx,top,bot,rx,ry=62,62,132,34,9
    b=(f'<path d="M{cx-rx} {top} A{rx} {rx} 0 0 1 {cx+rx} {top}" fill="none" stroke="{INK}" stroke-width="1.5"/>'+_ell(cx,top,rx,ry,True)+_ell(cx,bot,rx,ry,True)
       +f'<line x1="{cx-rx}" y1="{top}" x2="{cx-rx}" y2="{bot}" stroke="{INK}" stroke-width="1.5"/><line x1="{cx+rx}" y1="{top}" x2="{cx+rx}" y2="{bot}" stroke="{INK}" stroke-width="1.5"/>'
       +f'<line x1="{cx}" y1="{bot}" x2="{cx+rx}" y2="{bot}" stroke="{INK}" stroke-width="1.1"/>'+_t(cx+rx/2,bot+18,rlab,12)+_t(cx+rx+16,(top+bot)/2+4,hlab,12))
    return svgwrap(W,H,label,b)
