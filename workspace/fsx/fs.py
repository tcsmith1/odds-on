import re,sys
def pill(label):
    return (f'<span data-fs="1" style="display: inline-flex; align-items: stretch; margin-left: 10px; vertical-align: middle; font-size: 11px; line-height: 1.35; letter-spacing: 0; text-transform: none; border: 1.5px solid #0F5E6E; border-radius: 4px; overflow: hidden; white-space: nowrap">'
            f'<span style="background: #0F5E6E; color: #FFFFFF; font-weight: 700; padding: 0 5px">F.S</span><span style="color: #0F5E6E; font-weight: 600; padding: 0 6px">Formula sheet: {label}</span></span>')
def clean(h): return re.sub(r'<span data-fs="1".*?</span></span>','',h,flags=re.S)
def sheet(path,label):
    h=clean(open(path).read())
    m=re.search(r'(<p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0\.1em; text-transform: uppercase; color: #4A4E57">)(.*?)(</p>)',h)
    assert m,path; h=h[:m.end(2)]+pill(label)+h[m.end(2):]; open(path,"w").write(h)
def section(path,lv,label):
    h=clean(open(path).read())
    m=re.search(rf'<h2[^>]*>{lv}</h2>',h)
    if not m: return False
    h=h[:m.end()]+pill(label)+h[m.end():]; open(path,"w").write(h); return True
H="/home/claude/hw/project/"; F="/home/claude/fw/project/"; B="/home/claude/best/project/"
import os
def both(base,fn,*a):
    for s in ("","-p2"):
        p=base+fn+s+".dc.html"
        if os.path.exists(p): fn_=a[0]; fn_(p,*a[1:])
SHEET={H:{"h-pythag":"Pythagoras","h-trig":"trig ratios (SOH CAH TOA)","h-sinerule":"sine rule","h-cosrule":"cosine rule","h-area":"area = ½ab sin C","h-compound":"compound interest","h-circlearea":"circle area &amp; circumference","area":"trapezium area"},
       F:{"f-trig":"trig ratios (SOH CAH TOA)"},
       B:{"F1":"Pythagoras, circle area &amp; circumference","H3-p2":"Pythagoras, circle area"}}
SECT={H:[("h-volume","Good","prism volume, circle area"),("h-solvequad","Great","quadratic formula")],
      F:[("f-volume","Great","prism volume, circle area"),("f-volume","Killer","prism volume, circle area"),("f-pctchange","Killer","compound interest"),("f-area","Great","trapezium area"),("f-area","Killer","trapezium area")]}
n=0
for base,d in SHEET.items():
    for s,l in d.items():
        for suf in ("","-p2"):
            p=base+s+suf+".dc.html"
            if s.endswith("-p2"): p=base+s+".dc.html"
            if os.path.exists(p): sheet(p,l); n+=1
            if s.endswith("-p2"): break
for base,L in SECT.items():
    done={}
    for s,lv,l in L:
        for suf in ("","-p2"):
            p=base+s+suf+".dc.html"
            if not os.path.exists(p): continue
            h=open(p).read()
            if re.search(rf'<h2[^>]*>{lv}</h2>',h):
                if p not in done: h=clean(h); done[p]=1; open(p,"w").write(h)
                m=re.search(rf'<h2[^>]*>{lv}</h2>',h); h=h[:m.end()]+pill(l)+h[m.end():]; open(p,"w").write(h); n+=1
print(n)
