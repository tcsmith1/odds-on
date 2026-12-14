from fractions import Fraction as Q
from helpers import f as Fr, m as Mx
INK="#16181D"
def frac(q,mixed=False):
    q=Q(q)
    if q.denominator==1: return str(q.numerator)
    if mixed and abs(q)>1:
        w=int(q); r=abs(q-w); return Mx(str(w),r.numerator,r.denominator)
    return Fr(q.numerator,q.denominator)
def bar(n,sh,W=120,H=22,label="Bar"):
    w=W/n; b="".join(f'<rect x="{1+i*w:.1f}" y="1" width="{w:.1f}" height="{H}" fill="{"#9FB7D9" if i<sh else "#FFFFFF"}" stroke="{INK}" stroke-width="1.2"/>' for i in range(n))
    return f'<svg viewBox="0 0 {W+2} {H+2}" width="{W+2}" height="{H+2}" role="img" aria-label="{label}" style="display: block">{b}</svg>'
def grid(r,c,sh,u=16,label="Grid"):
    b="".join(f'<rect x="{1+j*u}" y="{1+i*u}" width="{u}" height="{u}" fill="{"#9FB7D9" if i*c+j<sh else "#FFFFFF"}" stroke="{INK}" stroke-width="1.1"/>' for i in range(r) for j in range(c))
    return f'<svg viewBox="0 0 {c*u+2} {r*u+2}" width="{c*u+2}" height="{r*u+2}" role="img" aria-label="{label}" style="display: block">{b}</svg>'
def cq(text,svg,row=False): return f'<div style="display: flex; {"flex-direction: row; align-items: center; gap: 10px" if row else "flex-direction: column; gap: 3px"}"><span>{text}</span>{svg}</div>'
def tbl(head,rows,fs=12.5):
    th="".join(f'<th style="border: 1px solid {INK}; padding: 2px 8px; font-weight: 600; background: #F2F0EA">{h}</th>' for h in head) if head else ""
    tr="".join("<tr>"+"".join(f'<td style="border: 1px solid {INK}; padding: 1px 8px; text-align: center">{c}</td>' for c in r)+"</tr>" for r in rows)
    return f'<table style="border-collapse: collapse; font-size: {fs}px; margin: 0 auto">'+(f"<tr>{th}</tr>" if th else "")+f"{tr}</table>"
BOX='<span style="display: inline-block; width: 22px; height: 18px; border: 1.3px solid #16181D; vertical-align: middle; margin: 0 2px"></span>'
def eqf(a,b,c,d):  # a/b = c/d with None for box
    s=lambda x: BOX if x is None else str(x)
    return f'{Fr(s(a),s(b))} = {Fr(s(c),s(d))}'
from geo import fig
def shp(P,labs,W=150,H=105,rights=(),dashed=(),extra=(),angles=(),label="Shape",pad=16,padx=38):
    """P: list of (x,y) in maths coords. labs: list per edge i->i+1 (None skip) or (label,'in'/'out'/(dx,dy))."""
    pts={f"p{i}":p for i,p in enumerate(P)}; k=len(P)
    segs=[(f"p{i}",f"p{(i+1)%k}") for i in range(k)]
    L=[]
    for i,l in enumerate(labs):
        if l is None: continue
        if isinstance(l,tuple): L.append((f"p{i}",f"p{(i+1)%k}",l[0],l[1]))
        else: L.append((f"p{i}",f"p{(i+1)%k}",l,"out"))
    for (p,q,l,s) in extra: pts.setdefault(p,None); L.append((p,q,l,s))
    R=[(f"p{i}",f"p{(i-1)%k}",f"p{(i+1)%k}") for i in rights]
    return fig(pts,segs=segs,dashed=dashed,lengths=L,rights=R,names=[],W=W,H=H,pad=pad,padx=padx,label=label,angles=angles)
def rect(w,h,lw,lh,W=140,H=80): return shp([(0,0),(w,0),(w,h),(0,h)],[lw,lh,None,None],W=W,H=H,label=f"Rectangle {lw} by {lh}")
def gridset(r,c,cells,u=19,label="Shape on a centimetre grid"):
    b="".join(f'<rect x="{1+j*u}" y="{1+i*u}" width="{u}" height="{u}" fill="{"#9FB7D9" if (i,j) in cells else "#FFFFFF"}" stroke="#9A9A9A" stroke-width="0.8"/>' for i in range(r) for j in range(c))
    return f'<svg viewBox="0 0 {c*u+2} {r*u+2}" width="{c*u+2}" height="{r*u+2}" role="img" aria-label="{label}" style="display: block">{b}</svg>'
def plane(x0,x1,y0,y1,u=22,pts=(),polys=(),lines=(),label="Coordinate grid",fs=11,dot=True):
    W=(x1-x0)*u+30; H=(y1-y0)*u+26; ox=16-x0*u; oy=10+y1*u
    P=lambda x,y:(ox+x*u,oy-y*u)
    b=""
    for i in range(x0,x1+1): b+=f'<line x1="{P(i,y0)[0]}" y1="{P(i,y0)[1]}" x2="{P(i,y1)[0]}" y2="{P(i,y1)[1]}" stroke="#D9D6CC" stroke-width="0.9"/>'
    for j in range(y0,y1+1): b+=f'<line x1="{P(x0,j)[0]}" y1="{P(x0,j)[1]}" x2="{P(x1,j)[0]}" y2="{P(x1,j)[1]}" stroke="#D9D6CC" stroke-width="0.9"/>'
    if x0<=0<=x1: b+=f'<line x1="{P(0,y0)[0]}" y1="{P(0,y0)[1]}" x2="{P(0,y1)[0]}" y2="{P(0,y1)[1]}" stroke="#16181D" stroke-width="1.3"/>'
    if y0<=0<=y1: b+=f'<line x1="{P(x0,0)[0]}" y1="{P(x0,0)[1]}" x2="{P(x1,0)[0]}" y2="{P(x1,0)[1]}" stroke="#16181D" stroke-width="1.3"/>'
    for i in range(x0,x1+1):
        if i!=0: b+=f'<text x="{P(i,0)[0]}" y="{P(i,0)[1]+12 if y0<0<=y1 or y0==0 else P(i,y0)[1]+12}" font-family="Inter, sans-serif" font-size="{fs-1}" text-anchor="middle" fill="#4A4E57">{str(i).replace("-","−")}</text>'
    for j in range(y0,y1+1):
        if j!=0: b+=f'<text x="{P(0,j)[0]-4 if x0<0<=x1 or x0==0 else P(x0,j)[0]-4}" y="{P(0,j)[1]+3.5}" font-family="Inter, sans-serif" font-size="{fs-1}" text-anchor="end" fill="#4A4E57">{str(j).replace("-","−")}</text>'
    b+=f'<text x="{P(x1,0)[0]+8}" y="{P(x1,0)[1]+4}" font-family="Inter, sans-serif" font-size="{fs}" font-style="italic" fill="#16181D">x</text><text x="{P(0,y1)[0]+5}" y="{P(0,y1)[1]+2}" font-family="Inter, sans-serif" font-size="{fs}" font-style="italic" fill="#16181D">y</text>'
    for poly,lab,fill in polys:
        b+=f'<polygon points="{" ".join(f"{P(*q)[0]},{P(*q)[1]}" for q in poly)}" fill="{fill}" stroke="#16181D" stroke-width="1.5"/>'
        cxp=sum(q[0] for q in poly)/len(poly); cyp=sum(q[1] for q in poly)/len(poly)
        b+=f'<text x="{P(cxp,cyp)[0]}" y="{P(cxp,cyp)[1]+4}" font-family="Inter, sans-serif" font-size="{fs+1}" font-weight="700" text-anchor="middle" fill="#16181D">{lab}</text>'
    for (xa,ya,xb,yb,lab) in lines:
        b+=f'<line x1="{P(xa,ya)[0]}" y1="{P(xa,ya)[1]}" x2="{P(xb,yb)[0]}" y2="{P(xb,yb)[1]}" stroke="#16181D" stroke-width="1.8"/>'
        if lab: b+=f'<text x="{P(xb,yb)[0]+4}" y="{P(xb,yb)[1]-3}" font-family="Inter, sans-serif" font-size="{fs+1}" font-weight="700" fill="#16181D">{lab}</text>'
    for (xx,yy,lab) in pts:
        q=P(xx,yy); b+=f'<circle cx="{q[0]}" cy="{q[1]}" r="2.6" fill="#16181D"/><text x="{q[0]+5}" y="{q[1]-4}" font-family="Inter, sans-serif" font-size="{fs+1}" font-weight="700" fill="#16181D">{lab}</text>'
    return f'<svg viewBox="0 0 {W} {H}" width="100%" style="display: block; max-width: {W}px; margin: 0 auto" role="img" aria-label="{label}">{b}</svg>'
