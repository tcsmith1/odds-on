import re,html,glob,os,itertools
STOP=set("the a an of and to in is are for on at by with be it this that from as or each one two find work out write show your answer give what how many which use these there has have its their then than more less when if was not all into after before each same".split())
def toks(t):
    w=re.findall(r"[a-z]+",t.lower()); return {x for x in w if len(x)>2 and x not in STOP}
def nums(t):
    n=re.findall(r"\d+(?:\.\d+)?",t); return {x for x in n if not (len(x)==1)}  # ignore single digits
# --- papers
P=[]
for f in sorted(glob.glob("[FH][123].txt")):
    t=open(f).read()
    t=re.sub(r"(Do not write|outside the|box|Turn over.*|\*\w+\*|IB/M/Jun26\S*|\[\d+ marks?\]|Answer\b)","",t)
    parts=re.split(r"\n\s{0,6}(\d{1,2})\s*(?:\(([a-z])\))?\s{2,}",t)
    cur=None
    for i in range(1,len(parts)-2,3):
        q=parts[i]; body=parts[i+2]
        if len(body.strip())<15: continue
        P.append((f[:2]+" Q"+q+(parts[i+1] or ""),re.sub(r"\s+"," ",body)[:600]))
# --- pack questions
W=[]
files=[x for x in glob.glob("/home/claude/hw/project/*.dc.html")+glob.glob("/home/claude/fw/project/*.dc.html")+glob.glob("/home/claude/best/project/*.dc.html")+glob.glob("/home/claude/tests/project/[HF]-g*.dc.html") if 'answers' not in x and '-ms' not in x]
for f in files:
    t=open(f).read(); t=re.sub(r'<(style|script)[^>]*>.*?</\1>','',t,flags=re.S)
    t=re.sub(r'<svg.*?</svg>',lambda m:" "+" ".join(re.findall(r'>([^<]{1,40})<',m.group(0)))+" ",t,flags=re.S)
    t=html.unescape(re.sub(r'<[^>]+>','\n',t)); t=re.sub(r'[ \t]+',' ',t)
    for m in re.finditer(r'\n\s*(\d{1,2})\.\s*\n(.*?)(?=\n\s*\d{1,2}\.\s*\n|\Z)',t,re.S):
        body=re.sub(r'\s+',' ',m.group(2))[:600]
        if len(body)>20: W.append((f.split('/')[-3]+'/'+f.split('/')[-1].replace('.dc.html','')+' Q'+m.group(1),body))
print(len(P),"paper chunks",len(W),"pack questions")
res=[]
for (pk,pt),(wk,wt) in itertools.product(P,W):
    if (pk[0]=='H')!=( 'hw/' in wk or 'H-g' in wk) and not 'best' in wk: pass
    a,b=toks(pt),toks(wt); na,nb=nums(pt),nums(wt)
    if not a or not b: continue
    j=len(a&b)/min(len(a),len(b)); sn=len(na&nb)
    score=j+0.25*sn
    if j>=0.5 or sn>=3: res.append((round(score,2),round(j,2),sn,pk,wk,sorted(na&nb),pt[:160],wt[:160]))
res.sort(reverse=True)
import json; json.dump(res,open("copy_hits.json","w"))
for r in res[:70]: print(r[:6]); print("   P:",r[6]); print("   W:",r[7])
