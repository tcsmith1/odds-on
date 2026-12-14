"""Extra diagrams for the best-of-the-rest sheets."""
import math
from geo import svgwrap, _t, INK
from fh import gridset
C30=math.cos(math.radians(30)); S30=0.5
def iso(cubes,u=22,front=True,label="Solid made of cubes"):
    P=lambda x,y,z:((x+y)*C30*u,(x-y)*S30*u-z*u)
    faces=[]
    for (x,y,z) in sorted(cubes,key=lambda c:(c[0]-c[1]+c[2],c[2])):
        for pts,fill in ((((x,y,z+1),(x+1,y,z+1),(x+1,y+1,z+1),(x,y+1,z+1)),"#FFFFFF"),(((x,y,z),(x+1,y,z),(x+1,y,z+1),(x,y,z+1)),"#E8E5DA"),(((x+1,y,z),(x+1,y+1,z),(x+1,y+1,z+1),(x+1,y,z+1)),"#CFCBBE")):
            faces.append(([P(*p) for p in pts],fill))
    xs=[p[0] for f,_ in faces for p in f]; ys=[p[1] for f,_ in faces for p in f]
    if front:
        mx=max(c[0] for c in cubes)/2+0.5; a=P(mx,-1.6,0); xs+= [a[0]-22]; ys+=[a[1]+16]
    ox=-min(xs)+8; oy=-min(ys)+8; W=max(xs)-min(xs)+16; H=max(ys)-min(ys)+16
    b="".join(f'<polygon points="{" ".join(f"{p[0]+ox:.1f},{p[1]+oy:.1f}" for p in f)}" fill="{fill}" stroke="{INK}" stroke-width="1.3" stroke-linejoin="round"/>' for f,fill in faces)
    if front:
        mx=max(c[0] for c in cubes)/2+0.5; a=P(mx,-1.6,0); e=P(mx,-0.35,0)
        b+=f'<defs><marker id="fa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>'
        b+=f'<line x1="{a[0]+ox:.1f}" y1="{a[1]+oy:.1f}" x2="{e[0]+ox:.1f}" y2="{e[1]+oy:.1f}" stroke="{INK}" stroke-width="1.4" marker-end="url(#fa)"/>'+_t(a[0]+ox-2,a[1]+oy+13,"Front",11,"middle",600)
    return svgwrap(W,H,label,b)
def cells(rows,cols,filled,u=15,label="Drawing on a square grid"): return gridset(rows,cols,set(filled),u=u,label=label)
def netlab(cellmap,rows,cols,u=24,label="Net of a cube"):
    b=""
    for (i,j),t in cellmap.items():
        b+=f'<rect x="{1+j*u}" y="{1+i*u}" width="{u}" height="{u}" fill="#FFFFFF" stroke="{INK}" stroke-width="1.3"/>'+_t(1+j*u+u/2,1+i*u+u/2+5,t,13,"middle",700)
    return svgwrap(cols*u+2,rows*u+2,label,b)
def row(*svgs,gap=14): return '<div style="display: flex; gap: %dpx; align-items: flex-end; flex-wrap: wrap">'%gap+"".join(svgs)+'</div>'
def capt(svg,t): return f'<div style="display: flex; flex-direction: column; align-items: center; gap: 2px">{svg}<span style="font-size: 12px; font-weight: 700">{t}</span></div>'
def side(text,svg,w=130): return f'<div style="display: flex; gap: 10px; align-items: flex-start"><div style="flex: 1; min-width: 0">{text}</div><div style="width: {w}px; flex-shrink: 0">{svg}</div></div>'
import fh as _fh
def curve(fs,x0,x1,y0,y1,u=14,lines=(),pts=(),label="Graph",fsz=8.5,step=0.05):
    """fh.plane with one or more curves drawn (each f clipped to the y-range)."""
    s=_fh.plane(x0,x1,y0,y1,u=u,lines=lines,pts=pts,label=label,fs=fsz)
    ox=16-x0*u; oy=10+y1*u; poly=""
    for f in (fs if isinstance(fs,(list,tuple)) else [fs]):
        seg=[]; x=x0
        while x<=x1+1e-9:
            try: y=f(x)
            except ZeroDivisionError: y=None
            if y is not None and y0-0.05<=y<=y1+0.05: seg.append(f"{ox+x*u:.1f},{oy-y*u:.1f}")
            else:
                if len(seg)>1: poly+=f'<polyline points="{" ".join(seg)}" fill="none" stroke="#16181D" stroke-width="1.9"/>'
                seg=[]
            x+=step
        if len(seg)>1: poly+=f'<polyline points="{" ".join(seg)}" fill="none" stroke="#16181D" stroke-width="1.9"/>'
    return s.replace("</svg>",poly+"</svg>")
from geo import axes as _axes
def scatter(pts,xr,yr,xl,yl,W=230,H=170,label="Scatter graph"):
    b,X,Y=_axes(xr[0],xr[1],xr[2],xr[3],yr[0],yr[1],yr[2],yr[3],W=W,H=H,xlabel=xl,ylabel=yl)
    for x,y in pts: b+=f'<path d="M{X(x)-3.5:.1f} {Y(y)-3.5:.1f} L{X(x)+3.5:.1f} {Y(y)+3.5:.1f} M{X(x)-3.5:.1f} {Y(y)+3.5:.1f} L{X(x)+3.5:.1f} {Y(y)-3.5:.1f}" stroke="{INK}" stroke-width="1.6"/>'
    return svgwrap(W,H,label,b)
def linegraph(vals,labels,yr,xl,yl,W=300,H=170,label="Line graph"):
    n=len(vals); b,X,Y=_axes(0,n-1,1,1,yr[0],yr[1],yr[2],yr[3],W=W,H=H,xlabel=xl,ylabel=yl,xfmt="")
    for i,l in enumerate(labels): b+=_t(X(i),Y(yr[0])+12,l,9)
    b+=f'<polyline points="{" ".join(f"{X(i):.1f},{Y(v):.1f}" for i,v in enumerate(vals))}" fill="none" stroke="{INK}" stroke-width="1.8"/>'
    b+="".join(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="2.6" fill="{INK}"/>' for i,v in enumerate(vals))
    return svgwrap(W,H,label,b)
def scale(lo,hi,major,minor,arrow,unit="",W=270,H=56,fmt="{:g}",label="Measuring scale"):
    pad=22; X=lambda v:pad+(v-lo)/(hi-lo)*(W-2*pad); y=34
    b=f'<rect x="{pad-6}" y="{y-14}" width="{W-2*pad+12}" height="16" fill="#F2F0EA" stroke="{INK}" stroke-width="1.2"/>'
    n=int(round((hi-lo)/minor))
    for i in range(n+1):
        v=lo+i*minor; big=abs((v-lo)/major-round((v-lo)/major))<1e-6
        b+=f'<line x1="{X(v):.1f}" y1="{y+2}" x2="{X(v):.1f}" y2="{y+2-(13 if big else 7)}" stroke="{INK}" stroke-width="{1.3 if big else 0.9}"/>'
        if big: b+=_t(X(v),y+15,fmt.format(round(v,6)).replace("-","−")+(" "+unit if i==n and unit else ""),10.5)
    b+=f'<path d="M{X(arrow):.1f} {y-15} l-5 -9 h10 z" fill="{INK}"/>'
    return svgwrap(W,H,label,b)
def angle_fig(deg,W=170,H=110,label="Angle"):
    import math as m
    O=(24 if deg<=90 else 90,H-18); r=120 if deg<=90 else 70
    A=(O[0]+r,O[1]); B=(O[0]+r*m.cos(m.radians(deg)),O[1]-r*m.sin(m.radians(deg)))
    b=f'<polyline points="{A[0]:.1f},{A[1]:.1f} {O[0]:.1f},{O[1]:.1f} {B[0]:.1f},{B[1]:.1f}" fill="none" stroke="{INK}" stroke-width="1.6"/>'
    b+=f'<path d="M{O[0]+16:.1f} {O[1]} A16 16 0 0 0 {O[0]+16*m.cos(m.radians(deg)):.1f} {O[1]-16*m.sin(m.radians(deg)):.1f}" fill="none" stroke="{INK}" stroke-width="1.1"/>'
    return svgwrap(W,H,label,b)
def pie(parts,W=170,H=150,r=62,label="Pie chart"):
    import math as m
    cx,cy=W/2,H/2; a0=90; b=""
    for name,ang in parts:
        a1=a0-ang
        p0=(cx+r*m.cos(m.radians(a0)),cy-r*m.sin(m.radians(a0))); p1=(cx+r*m.cos(m.radians(a1)),cy-r*m.sin(m.radians(a1)))
        b+=f'<path d="M{cx} {cy} L{p0[0]:.1f} {p0[1]:.1f} A{r} {r} 0 {1 if ang>180 else 0} 1 {p1[0]:.1f} {p1[1]:.1f} Z" fill="#FFFFFF" stroke="{INK}" stroke-width="1.4"/>'
        mid=m.radians((a0+a1)/2); rf=0.6 if ang>=60 else 1.3; b+=_t(cx+r*rf*m.cos(mid),cy-r*rf*m.sin(mid)+4,name,9.5,"middle",600)
        a0=a1
    return svgwrap(W,H,label,b)
