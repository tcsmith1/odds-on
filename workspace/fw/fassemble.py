import json,re,os,html as H,sys
sys.path.insert(0,'/home/claude/fd'); from skills import SK
P='project/'
R=[r for r in json.load(open('/home/claude/fpos/frank.json')) if r['part']!='OUT']
TOP=[r['sheet'] for r in R if r['part']=='Top 30']; OTHER=[r['sheet'] for r in R if r['part']=='Part 2']
RANK={r['sheet']:r['rank'] for r in R}; LEAD={r['sheet']:r for r in R}
OVR={"line_mxc":"y = mx + c & gradient","trig":"SOHCAHTOA"}
def skn(k): n=OVR.get(k) or SK[k][0]; return n if k in OVR else n[0].lower()+n[1:]
HX={"f-pctamt":"percentages","f-pctchange":"pctchange","f-solve":"equations","f-fracarith":"fractions","f-ratioshare":"h-ratioshare","f-averages":"h-averages","f-units":"h-units","f-speed":"h-measures"}
def pages(s): return [s+".dc.html"]+([s+"-p2.dc.html"] if os.path.exists(P+s+"-p2.dc.html") else [])
def anss(s): return [s+"-answers.dc.html"]+([s+"-answers-p2.dc.html"] if os.path.exists(P+s+"-answers-p2.dc.html") else [])
KICK=r'(?:Foundation key topic worksheet|Foundation Top \d+ · No\. \d+|Foundation: other key topic)'
NAME='<p style="margin: 0; font-size: 12px; color: #4A4E57; text-align: right; white-space: nowrap">Name ____________________</p></header>'
BADGE_RE=r'<div style="display: flex; (?:flex-direction: column; )?align-items: flex-end; gap: (?:14|6)px(?:; flex-shrink: 0)?">(<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 1px; background: #9A3412.*?</div>)?'
def strip(t): return re.sub(BADGE_RE+re.escape(NAME[:-9])+'</div></header>',NAME,t,flags=re.S)
def kick(s): return f"Foundation Top 30 · No. {RANK[s]}" if s in TOP else "Foundation: other key topic"
FT=lambda m,ft:m.group(1)+ft+m.group(2)
for s,h in HX.items():
    for src,dst in ((h+".dc.html",s+"-p2.dc.html"),(h+"-answers.dc.html",s+"-answers-p2.dc.html")):
        t=strip(open("/home/claude/hw/project/"+src).read())
        t=re.sub(r'(Answers · )?(Higher Top \d+ · (?:No\. \d+|Paper 1 extra)|Higher: other key topic|Higher key topic worksheet)',lambda m:(m.group(1) or "")+kick(s)+" · page 2: extra practice (Higher pack)",t)
        t=re.sub(r'(<footer[^>]*><span>)[^<]*(</span>)',lambda m:FT(m,"Extra practice: this page is from the Higher pack, and everything on it is Foundation content"),t)
        open(P+dst,"w").write(t)
for s in TOP+OTHER:
    L=LEAD[s]
    ft=(f"No. {RANK[s]} of the Foundation Top 30" if s in TOP else "Other key topic")+f" · lead skill: {skn(L['lead'])}, {L['papers']}/45 papers, {L['sit']}/15 sittings (2017–2025)"
    for f in [f for f in pages(s)+anss(s) if not (s in HX and f.endswith("-p2.dc.html"))]:
        t=strip(open(P+f).read()); t=re.sub(KICK,kick(s),t); t=re.sub(r'(<footer[^>]*><span>)[^<]*(</span>)',lambda m:FT(m,ft),t,count=1); open(P+f,"w").write(t)
import os as _os; _cwd=_os.getcwd(); _os.chdir('/home/claude/fd'); _g={}; exec(open('/home/claude/fd/final.py').read(),_g); _os.chdir(_cwd)
REC={'J22','N22','J23','N23','J24','N24','J25'}
P1PRI={r['sheet']:r['p1'] for r in R if r['p1']>=12 and sum(r['lead'] in _g['FINAL']['P1'][x] for x in REC)>=5}
def badge(n): return ('<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 1px; background: #9A3412; color: #FFFFFF; border-radius: 6px; padding: 5px 10px 6px">'
    '<p style="margin: 0; font-size: 12px; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; white-space: nowrap"><span style="letter-spacing: 1px">★★★★★</span>&nbsp; Paper 1 priority</p>'
    f'<p style="margin: 0; font-size: 11px; white-space: nowrap">On Paper 1 in {n} of 15 sittings. Revise before Paper 1.</p></div>')
for s,n in P1PRI.items():
    for f in [f for f in pages(s) if not (s in HX and f.endswith("-p2.dc.html"))]:
        t=open(P+f).read(); assert NAME in t, f
        t=t.replace(NAME,'<div style="display: flex; flex-direction: column; align-items: flex-end; gap: 6px; flex-shrink: 0">'+badge(n)+NAME[:-9]+'</div></header>'); open(P+f,"w").write(t)
def title(s): return H.unescape(re.search(r'<h1[^>]*>(.*?)</h1>',open(P+s+".dc.html").read(),re.S).group(1))
def row(a,b,c,d,bold=False):
    return f'<tr><td style="padding: 0 6px; font-weight: 700; text-align: right">{a}</td><td style="padding: 0 6px">{b}</td><td style="padding: 0 6px; text-align: center">{c}</td><td style="padding: 0 6px; color: #4A4E57">{d}</td></tr>'
PILL=' <span style="background: #9A3412; color: #FFFFFF; border-radius: 4px; padding: 0 5px; font-size: 10px; font-weight: 700; letter-spacing: 0.05em">PAPER 1 ★★★★★</span>'
NEWT=lambda s:' <span style="font-size: 10px; color: #4A4E57">(+ Higher page)</span>' if s in HX else ''
cap=lambda z:z[0].upper()+z[1:]
rows="".join(row(f"{RANK[s]}.",H.escape(title(s))+(PILL if s in P1PRI else "")+NEWT(s),f"{LEAD[s]['papers']}/45",cap(skn(LEAD[s]['lead']))) for s in TOP)
orw=[row(f"{RANK[s]}.",H.escape(title(s))+NEWT(s),f"{LEAD[s]['papers']}/45","") for s in OTHER]; h_=(len(orw)+1)//2
pr=", ".join(title(s) for s in sorted(P1PRI,key=lambda s:(RANK[s],s)))
th='<tr style="border-bottom: 1.5px solid #16181D"><th style="padding: 2px 6px"></th><th style="padding: 2px 6px; text-align: left">Worksheet</th><th style="padding: 2px 6px">Papers</th><th style="padding: 2px 6px; text-align: left">Lead skill</th></tr>'
C=f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 34px 40px 26px; background: #FFFFFF; color: #16181D; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 7px">
<header style="border-bottom: 3px solid #16181D; padding-bottom: 8px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">AQA 8300 Foundation revision pack</p><h1 style="margin: 4px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 30px; line-height: 1.05; font-weight: 700">Foundation Top 30 & other key topics</h1></header>
<p style="margin: 0; font-size: 11.5px; line-height: 1.35; color: #2B2E35">Based only on the 45 Foundation papers from June 2017 to June 2025. Each worksheet is ranked by its <b>lead skill</b>: the single skill on it that appeared on the most papers (then the most sittings). Skills share a worksheet only when one is a direct step towards the other, and grouping never moves a sheet up the list. Part 2 is every other sheet whose lead skill was on at least 12 of the 45 papers. Each sheet goes Good (grades 1–2), Great (grades 3–4), then Killer (grade 5). Sheets marked (+ Higher page) have a second page of extra practice from the Higher pack, where all of it is Foundation content.</p>
<div style="border: 2px solid #9A3412; background: #FDEDE7; border-radius: 8px; padding: 6px 12px; display: flex; flex-direction: column; gap: 2px"><p style="margin: 0; font-size: 13px; font-weight: 700; color: #9A3412">★★★★★ Paper 1 priority: revise these first for the non-calculator paper</p><p style="margin: 0; font-size: 12px; color: #2B2E35">{pr}: each lead skill was on Paper 1 in at least 12 of the 15 sittings, including at least 5 of the 7 since 2022.</p></div>
<h2 style="margin: 0; font-family: 'Space Grotesk', sans-serif; font-size: 18px; font-weight: 700">Part 1: the Top 30</h2>
<table style="border-collapse: collapse; font-size: 11.5px; line-height: 1.22">{th}{rows}</table>
<h2 style="margin: 3px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 18px; font-weight: 700">Part 2: other key topics worth revising</h2>
<div style="display: flex; gap: 18px"><table style="border-collapse: collapse; font-size: 11.5px; line-height: 1.25; flex: 1">{"".join(orw[:h_])}</table><table style="border-collapse: collapse; font-size: 11.5px; line-height: 1.25; flex: 1">{"".join(orw[h_:])}</table></div>
<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>Ranked by lead skill: papers out of 45, then sittings. Exact ties share a number.</span><span>Contents</span></footer></div>'''
tmpl=open(P+"f-written.dc.html").read(); i=tmpl.index('<div style="width: 794px'); j=tmpl.rindex('</div>',0,tmpl.index('</template>') if '</template>' in tmpl else len(tmpl))
c=tmpl[:i]+C+tmpl[j+6:]; c=re.sub(r'<title>[^<]*</title>','<title>Contents</title>',c,count=1); open(P+"contents.dc.html","w").write(c)
import fguide
g=c.replace(C,fguide.page(title)); g=re.sub(r'<title>[^<]*</title>','<title>Where do I start?</title>',g,count=1); open(P+"guide.dc.html","w").write(g)
order=["contents","guide"]+TOP+OTHER; json.dump(order,open("forder.json","w"))
work=["contents.dc.html","guide.dc.html"]+[f for s in order[2:] for f in pages(s)]; ans=[f for s in order[2:] for f in anss(s)]
json.dump({"Foundation Top 30 worksheets.pdf":work,"Foundation Top 30 worksheets - answers.pdf":ans},open("fsets.json","w"))
cv=json.load(open(P+"canvas.json")); cv["title"]="Foundation Top 30 Worksheets"; B={}; O=[]
for i,s in enumerate([o for o in order if o!="guide"]):
    fs=["contents.dc.html","guide.dc.html"] if s=="contents" else pages(s)+anss(s)
    lab="Contents" if s=="contents" else (f"Top 30 No. {RANK[s]}. " if s in TOP else f"Other No. {RANK[s]}. ")+title(s)
    for k,f in enumerate(fs):
        sfx=(" · Where do I start?" if k==1 else "") if s=="contents" else (" – answers"+(" (page 2)" if f.endswith("-answers-p2.dc.html") else "") if "-answers" in f else (f" (page {k+1})" if len(pages(s))>1 else ""))
        B[f]={"x":k*874,"y":i*1243,"w":794,"h":1123,"title":lab+sfx,"paper":"a4"}; O.append(f)
cv["boards"]=B; cv["order"]=O; json.dump(cv,open(P+"canvas.json","w"),ensure_ascii=False)
print(len(order),len(work),len(ans),len(O),P1PRI)
