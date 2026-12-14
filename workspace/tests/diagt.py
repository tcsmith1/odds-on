import math
from geo import fig
def parallel(top,bot,top_at="ll",bot_at="ur",W=230,H=120,gap=2):
    th=math.radians(62); k=1/math.tan(th); g=gap
    pts={"A":(0,g),"B":(6,g),"C":(0,0),"D":(6,0),"T":(2+g*k,g),"U":(2,0),"P":(2-0.7*k,-0.7),"Q":(2+(g+0.7)*k,g+0.7)}
    rays={"ll":("A","U"),"lr":("B","U"),"ul":("A","Q"),"ur":("B","Q")}
    raysb={"ll":("C","P"),"lr":("D","P"),"ul":("C","T"),"ur":("D","T")}
    ang=[("T",*rays[top_at],top,16,(-34,18) if top_at=="ll" else None),("U",*raysb[bot_at],bot,16,(-36,-12) if bot_at=="ul" else None)]
    ang=[a if a[5] else a[:5] for a in ang]
    return fig(pts,segs=[("A","B"),("C","D"),("P","Q")],angles=ang,names=["A","B","C","D"],W=W,H=H,label="Two parallel lines AB and CD crossed by a transversal")
def isos(W=210,H=120):
    pts={"A":(0,3),"B":(-1.3,0),"C":(1.3,0),"D":(3.0,0)}
    return fig(pts,segs=[("A","B"),("A","C"),("B","D")],angles=[("A","B","C","40°"),("C","A","D","y")],names=["A","B","C","D"],W=W,H=H,label="Isosceles triangle ABC with BC extended to D")
from geo import axes, svgwrap, INK, _t
def lgraph(segs,xr,yr,xl,yl,W=250,H=170,label="Graph",xfmt="{:g}"):
    b,X,Y=axes(xr[0],xr[1],xr[2],xr[3],yr[0],yr[1],yr[2],yr[3],W=W,H=H,xlabel=xl,ylabel=yl,xfmt=xfmt)
    b+=f'<polyline points="{" ".join(f"{X(a):.1f},{Y(c):.1f}" for a,c in segs)}" fill="none" stroke="{INK}" stroke-width="2"/>'
    return svgwrap(W,H,label,b)
