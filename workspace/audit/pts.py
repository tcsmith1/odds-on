import re,glob
def num(s,k):
    m=re.search(k+r'="([-\d.]+)"',s); return float(m.group(1)) if m else None
out=[]
for f in sorted(glob.glob('/home/claude/hw/project/*.html')+glob.glob('/home/claude/fw/project/*.html')+glob.glob('/home/claude/tests/project/H-*.html')+glob.glob('/home/claude/tests/project/F-*.html')):
    h=open(f).read()
    for si,svg in enumerate(re.findall(r'<svg.*?</svg>',h,re.S)):
        hy,vx=set(),set()
        for l in re.findall(r'<line [^>]*>',svg):
            y1,y2,x1,x2=num(l,'y1'),num(l,'y2'),num(l,'x1'),num(l,'x2')
            if None in (y1,y2,x1,x2): continue
            if abs(y1-y2)<0.01 and abs(x1-x2)>40: hy.add(y1)
            if abs(x1-x2)<0.01 and abs(y1-y2)>40: vx.add(x1)
        if len(hy)<4 or len(vx)<4: continue
        pts=[]
        for c in re.findall(r'<circle [^>]*>',svg):
            r=num(c,'r')
            if r and r<5: pts.append((num(c,'cx'),num(c,'cy'),'dot'))
        for c in re.findall(r'<(?:path|g)[^>]*(?:cross|marker)[^>]*>',svg): pass
        for pl in re.findall(r'<polyline [^>]*points="([^"]*)"',svg):
            P=[tuple(map(float,p.split(','))) for p in pl.split()]
            if 2<=len(P)<=30: pts+=[(x,y,'vertex') for x,y in P]
        bad=[(round(x,1),round(y,1),k) for x,y,k in pts if not (any(abs(x-g)<0.4 for g in vx) and any(abs(y-g)<0.4 for g in hy))]
        if pts: out.append((f.split('/')[-3]+'/'+f.split('/')[-1],si,(re.search(r'aria-label="([^"]*)"',svg) or [0,''])[1][:60],len(pts),bad[:6]))
for o in out:
    if o[4]: print("BAD",o)
print(len(out),"charts with points checked;",sum(1 for o in out if o[4]),"with off-grid points")
