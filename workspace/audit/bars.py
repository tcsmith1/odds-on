import re,glob,sys
def num(s,k):
    m=re.search(k+r'="([-\d.]+)"',s); return float(m.group(1)) if m else None
res={}
for f in sorted(glob.glob('/home/claude/hw/project/*.html')+glob.glob('/home/claude/fw/project/*.html')+glob.glob('/home/claude/tests/project/*.html')):
    h=open(f).read()
    for si,svg in enumerate(re.findall(r'<svg.*?</svg>',h,re.S)):
        rects=[r for r in re.findall(r'<rect [^>]*>',svg) if 'fill="#FFFFFF"' not in r and 'fill="white"' not in r and 'fill="none"' not in r]
        if not rects: continue
        hy=set()
        for l in re.findall(r'<line [^>]*>',svg):
            y1,y2,x1,x2=num(l,'y1'),num(l,'y2'),num(l,'x1'),num(l,'x2')
            if None not in (y1,y2,x1,x2) and abs(y1-y2)<0.01 and abs(x1-x2)>20: hy.add(round(y1,1))
        if len(hy)<3: continue
        bad=[]
        for r in rects:
            y=num(r,'y'); hgt=num(r,'height')
            if y is None or hgt is None or hgt<1: continue
            if not any(abs(y-g)<0.35 for g in hy): bad.append(round(y,1))
        if bad:
            lab=re.search(r'aria-label="([^"]*)"',svg); res.setdefault(f.split('/')[-3]+'/'+f.split('/')[-1],[]).append((si,(lab.group(1)[:70] if lab else ''),bad,len(rects)))
for k,v in res.items(): print(k,v)
print(len(res),"files with off-grid bars")
