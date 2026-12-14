INK="#16181D"
def svg(w,h,label,body,maxw=None): return f'<svg width="100%" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" style="display: block; max-width: {maxw or w}px">{body}</svg>'
def T(x,y,t,s=14,anchor="middle",w=400,style=""): return f'<text x="{x}" y="{y}" font-family="Inter, sans-serif" font-size="{s}" font-weight="{w}" text-anchor="{anchor}" fill="{INK}" {style}>{t}</text>'
def L(x1,y1,x2,y2,w=1.6,dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK}" stroke-width="{w}" {"stroke-dasharray=%s"%chr(34)+dash+chr(34) if dash else ""}/>'
def venn(title,a,ab,b,out,la="A",lb="B"):
    body=(f'<rect x="2" y="16" width="196" height="124" fill="none" stroke="{INK}" stroke-width="1.6"/>'+T(4,12,title,12,"start",600)+T(188,32,"ξ",14)
          +f'<circle cx="78" cy="80" r="44" fill="none" stroke="{INK}" stroke-width="1.6"/><circle cx="122" cy="80" r="44" fill="none" stroke="{INK}" stroke-width="1.6"/>'
          +T(40,40,la,14,w=700)+T(160,40,lb,14,w=700)+T(60,85,a,15)+T(100,85,ab,15)+T(140,85,b,15)+T(178,132,out,15))
    return svg(200,142,f"{title}: {la} only {a}, both {ab}, {lb} only {b}, neither {out}",body,200)
def tree(p_first,labels=("Red","Blue"),blank="……"):
    q=blank
    x0,y0=6,90; x1=88; x2=180
    ys1=(40,140); ys2=((18,62),(118,162))
    body=""
    for i,y in enumerate(ys1):
        body+=L(x0,y0,x1-2,y)+T(x1+18,y+5,labels[i],13,"middle",600)
        body+=T((x0+x1)/2-6,(y0+y)/2+(-8 if i==0 else 16),p_first if i==0 else q,13)
        for j,yy in enumerate(ys2[i]):
            body+=L(x1+40,y,x2-2,yy)+T(x2+20,yy+5,labels[j],13,"middle",600)
            body+=T((x1+40+x2)/2-4,(y+yy)/2+(-7 if j==0 else 15),p_first if j==0 else q,13)
    body+=T(60,192,"1st spin",11,w=600)+T(160,192,"2nd spin",11,w=600)
    return svg(225,198,"Tree diagram for two spins: red 0.3 on each first branch, blue blank",body,225)
import math
def grid_lines(lines):
    # grid x,y from -4..5 ; 20px per unit
    u=18; ox,oy=4*u+8,5*u+6; W,H=9*u+16,10*u+12
    b=""
    for i in range(-4,6):
        b+=f'<line x1="{ox+i*u}" y1="{oy-5*u}" x2="{ox+i*u}" y2="{oy+4*u}" stroke="#D9D6CC" stroke-width="1"/>'
    for j in range(-4,6):
        b+=f'<line x1="{ox-4*u}" y1="{oy-j*u}" x2="{ox+4*u}" y2="{oy-j*u}" stroke="#D9D6CC" stroke-width="1"/>'
    b+=L(ox-4*u,oy,ox+4*u,oy,1.4)+L(ox,oy-5*u,ox,oy+4*u,1.4)+T(ox+4*u+4,oy+4,"x",12,"start")+T(ox+4,oy-5*u+2,"y",12,"start")
    for i in (-4,-2,2,4): b+=T(ox+i*u,oy+13,str(i).replace("-","−"),10)
    for j in (-4,-2,2,4): b+=T(ox-4,oy-j*u+4,str(j).replace("-","−"),10,"end")
    for (m,c,lab,lx) in lines:
        xs=[x/10 for x in range(-40,41)]
        pts=[(x,m*x+c) for x in xs if -4<=m*x+c<=5]
        (x1,y1),(x2,y2)=pts[0],pts[-1]
        b+=f'<line x1="{ox+x1*u}" y1="{oy-y1*u}" x2="{ox+x2*u}" y2="{oy-y2*u}" stroke="{INK}" stroke-width="2.2"/>'
        b+=T(ox+lx*u+8,oy-(m*lx+c)*u-4,lab,13,"start",700)
    return svg(W,H,"Grid with straight lines A and B",b,W)
def bearing(theta,mode):
    cx,cy,r=62,64,48
    P=lambda ang,rr:(cx+rr*math.sin(math.radians(ang)),cy-rr*math.cos(math.radians(ang)))
    b=f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-54}" stroke="{INK}" stroke-width="1.6" marker-end="url(#ar{theta})"/>'
    b=f'<defs><marker id="ar{theta}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" fill="{INK}"/></marker></defs>'+b+T(cx,cy-58,"N",12,w=700)
    bx,by=P(theta,r); b+=L(cx,cy,bx,by,2)+f'<circle cx="{cx}" cy="{cy}" r="2.5" fill="{INK}"/>'
    lx,ly=P(theta,r+11); b+=T(lx,ly+4,"B",13,w=700)+T(cx-9 if 0<theta<180 else cx+9,cy+14 if not (90<theta<270) else cy-4,"A",13,w=700)
    if mode=="S":
        b+=L(cx,cy,cx,cy+50,1.4,"4 3"); a1,a2=sorted((180,theta)); val=abs(theta-180)
    elif mode=="N": a1,a2=0,theta; val=theta
    else: a1,a2=theta,360; val=360-theta
    rr=20; (x1,y1),(x2,y2)=P(a1,rr),P(a2,rr)
    b+=f'<path d="M{x1:.1f} {y1:.1f} A{rr} {rr} 0 {1 if a2-a1>180 else 0} 1 {x2:.1f} {y2:.1f}" fill="none" stroke="{INK}" stroke-width="1.4"/>'
    mid=(a1+a2)/2
    if val<35: mx,my=P(mid,24); mx+= 14 if math.sin(math.radians(mid))>=0 else -14; anchor="start" if math.sin(math.radians(mid))>=0 else "end"; b+=T(mx,my+4,f"{val}°",12,anchor)
    else: mx,my=P(mid,33); b+=T(mx,my+4,f"{val}°",12)
    return svg(128,122,f"Bearing diagram: angle {val} degrees marked",b,104)
