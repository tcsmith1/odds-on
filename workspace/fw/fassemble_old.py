import json,re,os,html as H
from fgroups import TOPG,OTHG
P='project/'; CN=json.load(open('fcounts.json'))
HX={"f-pctamt":"percentages","f-pctchange":"pctchange","f-solve":"equations","f-fracarith":"fractions","f-ratioshare":"h-ratioshare","f-averages":"h-averages","f-units":"h-units"}
TOP=[s for s,_,_ in TOPG]; OTHER=[s for s,_,_ in OTHG]
TOP=sorted([t for t in TOP if t!='f-fracarith'],key=lambda t:-CN[t][0])+['f-fracarith']; OTHER=sorted(OTHER,key=lambda t:(-CN[t][0],-CN[t][1])); NAMEOF={s:n for s,n,_ in TOPG+OTHG}
RANK={s:1+sum(CN[t][0]>CN[s][0] for t in TOP if t!="f-fracarith") for s in TOP}; RANK["f-fracarith"]=31
def pages(s): return [s+".dc.html"]+([s+"-p2.dc.html"] if os.path.exists(P+s+"-p2.dc.html") else [])
KICK=r'(?:Foundation key topic worksheet|Foundation Top \d+ · No\. \d+|Foundation: other key topic)'
FOOT=r'(?:Foundation key topic(?= *<)|No\. \d+ of the Foundation Top 30: [^<]*|Other key topic: [^<]*)'
BADGE_RE=r'<div style="display: flex; (?:flex-direction: column; )?align-items: flex-end; gap: (?:14|6)px(?:; flex-shrink: 0)?">(<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 1px; background: #9A3412.*?</div>)?'
NAME0='<p style="margin: 0; font-size: 12px; color: #4A4E57; text-align: right; white-space: nowrap">Name ____________________</p></header>'
for s,h in HX.items():
    for src,dst in ((h+".dc.html",s+"-p2.dc.html"),(h+"-answers.dc.html",s+"-answers-p2.dc.html")):
        t=open("/home/claude/hw/project/"+src).read()
        t=re.sub(BADGE_RE+re.escape(NAME0[:-9])+'</div></header>',NAME0,t,flags=re.S)
        t=re.sub(r'(Answers · )?(Higher Top \d+ · No\. \d+|Higher: other key topic)',lambda m:(m.group(1) or "")+f"Foundation Top 30 · No. {RANK[s]} · page 2: extra practice (Higher pack)",t)
        t=re.sub(r'(<footer[^>]*><span>)[^<]*(</span>)',lambda m:m.group(1)+"Extra practice: this page is from the Higher pack, and everything on it is Foundation content"+m.group(2),t)
        open(P+dst,"w").write(t)
for s in TOP:
    n,sit,p1=CN[s]; ft=f"No. {RANK[s]} of the Foundation Top 30: on {n} of the 45 Foundation papers, and in every sitting since June 2017"
    if s=="f-fracarith": ft=f"No. 31: in 14 of 15 sittings, just below the cut-off, but on Paper 1 in 12 of 15 and needed everywhere"
    for f in [f for f in pages(s)+[s+"-answers.dc.html"] if not (s in HX and f==s+"-p2.dc.html")]:
        t=open(P+f).read(); t=re.sub(KICK,f"Foundation Top 30 · No. {RANK[s]}",t); t=re.sub(r'(<footer[^>]*><span>)[^<]*(</span>)',lambda m:m.group(1)+ft+m.group(2),t); open(P+f,"w").write(t)
for s in OTHER:
    n,sit,p1=CN[s]; ft=f"Other key topic: on {n} of 45 papers and in {sit} of 15 sittings, June 2017 to June 2025"
    for f in pages(s)+[s+"-answers.dc.html"]:
        t=open(P+f).read(); t=re.sub(KICK,"Foundation: other key topic",t); t=re.sub(r'(<footer[^>]*><span>)[^<]*(</span>)',lambda m:m.group(1)+ft+m.group(2),t); open(P+f,"w").write(t)
P1PRI={s:CN[s][2] for s in TOP if CN[s][2]>=13}
NAME='<p style="margin: 0; font-size: 12px; color: #4A4E57; text-align: right; white-space: nowrap">Name ____________________</p></header>'
def badge(n): return ('<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 1px; background: #9A3412; color: #FFFFFF; border-radius: 6px; padding: 5px 10px 6px">'
    '<p style="margin: 0; font-size: 12px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; white-space: nowrap"><span style="letter-spacing: 1px">★★★★★</span>&nbsp; Paper 1 priority</p>'
    f'<p style="margin: 0; font-size: 11px; white-space: nowrap">On Paper 1 in {n} of 15 sittings. Revise before Paper 1.</p></div>')
for s,n in P1PRI.items():
    for f in [f for f in pages(s) if not (s in HX and f.endswith("-p2.dc.html"))]:
        t=open(P+f).read()
        t=re.sub(r'<div style="display: flex; align-items: flex-end; gap: 14px">(<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 1px; background: #9A3412.*?</div>)?'+re.escape(NAME[:-9])+'</div></header>',NAME,t,flags=re.S)
        assert NAME in t, f
        t=t.replace(NAME,'<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 6px; flex-shrink: 0">'+badge(n)+NAME[:-9]+'</div></header>'); open(P+f,"w").write(t)
def title(s): return H.unescape(re.search(r'<h1[^>]*>(.*?)</h1>',open(P+s+".dc.html").read(),re.S).group(1))
def row(a,b,c,d):
    return f'<tr><td style="padding: 0 6px; font-weight: 700; text-align: right">{a}</td><td style="padding: 0 6px">{b}</td><td style="padding: 0 6px; text-align: center">{c}</td><td style="padding: 0 6px; color: #4A4E57">{d}</td></tr>'
PILL=' <span style="background: #9A3412; color: #FFFFFF; border-radius: 4px; padding: 0 5px; font-size: 10px; font-weight: 700; letter-spacing: 0.05em">PAPER 1 ★★★★★</span>'
rows="".join(row(f"{RANK[s]}.",title(s)+(PILL if s in P1PRI else ""),f"{CN[s][0]}/45"+("*" if s=="f-fracarith" else ""),f"{CN[s][1]}/15 · P1 {CN[s][2]}/15") for s in TOP)
orows="".join(row(f'{i+1}.',title(s),f'{CN[s][0]}/45',f'{CN[s][1]}/15 · P1 {CN[s][2]}/15') for i,s in enumerate(OTHER))
pr=", ".join(title(s) for s in sorted(P1PRI,key=lambda s:(-P1PRI[s],TOP.index(s))))
th='<tr style="border-bottom: 1.5px solid #16181D"><th style="padding: 2px 6px"></th><th style="padding: 2px 6px; text-align: left">Worksheet</th><th style="padding: 2px 6px">Papers</th><th style="padding: 2px 6px; text-align: left">Sittings · Paper 1</th></tr>'
C=f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 34px 40px 26px; background: #FFFFFF; color: #16181D; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 7px">
<header style="border-bottom: 3px solid #16181D; padding-bottom: 8px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">AQA 8300 Foundation revision pack</p><h1 style="margin: 4px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 30px; line-height: 1.05; font-weight: 700">Foundation Top 30 & other key topics</h1></header>
<p style="margin: 0; font-size: 12px; line-height: 1.35; color: #2B2E35">Every Top 30 topic has come up in all 15 Foundation sittings from June 2017 to June 2025 (45 papers). They are ranked by how many papers they were on. *Fraction operations was in 14 of 15 sittings, but it is included because it is on Paper 1 most years and many other topics need it. Each sheet goes Good (grades 1–2), Great (grades 3–4), then Killer (grade 5: if you can do these, you have nailed the topic). Seven sheets have a second page of extra practice from the Higher pack, where all of it is Foundation content.</p>
<div style="border: 2px solid #9A3412; background: #FDEDE7; border-radius: 8px; padding: 7px 12px; display: flex; flex-direction: column; gap: 2px"><p style="margin: 0; font-size: 13px; font-weight: 700; color: #9A3412">★★★★★ Paper 1 priority: revise these first for the non-calculator paper</p><p style="margin: 0; font-size: 12px; color: #2B2E35">{pr}. Each was on Paper 1 in at least 13 of the 15 sittings.</p></div>
<table style="border-collapse: collapse; font-size: 12.5px; line-height: 1.3; width: 100%">{th}{rows}</table>
<h2 style="margin: 3px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 18px; font-weight: 700">Part 2: other key topics worth revising</h2>
<table style="border-collapse: collapse; font-size: 12.5px; line-height: 1.3; width: 100%">{orows}</table>
<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>Ranked by papers out of 45; equal numbers share a rank</span><span>Contents</span></footer></div>'''
tmpl=open(P+"f-written.dc.html").read(); i=tmpl.index('<div style="width: 794px'); j=tmpl.rindex('</div>',0,tmpl.index('</template>') if '</template>' in tmpl else len(tmpl))
c=tmpl[:i]+C+tmpl[j+6:]; c=re.sub(r'<title>[^<]*</title>','<title>Contents</title>',c,count=1); open(P+"contents.dc.html","w").write(c)
order=["contents"]+TOP+OTHER; json.dump(order,open("forder.json","w"))
work=["contents.dc.html"]+[f for s in order[1:] for f in pages(s)]; ans=[f for s in order[1:] for f in [s+"-answers.dc.html"]+([s+"-answers-p2.dc.html"] if os.path.exists(P+s+"-answers-p2.dc.html") else [])]
json.dump({"Foundation Top 30 worksheets.pdf":work,"Foundation Top 30 worksheets - answers.pdf":ans},open("fsets.json","w"))
cv=json.load(open(P+"canvas.json")); cv["title"]="Foundation Top 30 Worksheets"; B={}; O=[]
for i,s in enumerate(order):
    fs=[s+".dc.html"] if s=="contents" else pages(s)+[s+"-answers.dc.html"]+([s+"-answers-p2.dc.html"] if os.path.exists(P+s+"-answers-p2.dc.html") else [])
    lab="Contents" if s=="contents" else (f"Top 30 No. {RANK[s]}. " if s in RANK else "Other: ")+title(s)
    for k,f in enumerate(fs):
        sfx="" if s=="contents" else (" – answers"+(" (page 2)" if f.endswith("-answers-p2.dc.html") else "") if "-answers" in f else (f" (page {k+1})" if len(pages(s))>1 else ""))
        B[f]={"x":k*874,"y":i*1243,"w":794,"h":1123,"title":lab+sfx,"paper":"a4"}; O.append(f)
cv["boards"]=B; cv["order"]=O; json.dump(cv,open(P+"canvas.json","w"),ensure_ascii=False)
print(len(order),len(work),len(ans),len(O),P1PRI,RANK)
