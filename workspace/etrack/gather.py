import json,re,sys,importlib,html as H
sys.path[:0]=['/home/claude/tests','/home/claude/gmap','/home/claude/best','/home/claude/fw','/home/claude/hw']
import lists
def titles_from(proj,slugs):
    return {s:H.unescape(re.sub(r'<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',open(f"{proj}/{s}.dc.html").read(),re.S).group(1))).strip() for s in slugs}
def medal_of(tier,g):
    if tier=="H": return 0 if g<=5 else 1 if g==6 else 2 if g==7 else 3
    return 0 if g<=3 else 1 if g==4 else 2
OUT={}
for tier in ("H","F"):
    if tier=="H":
        R=[r for r in json.load(open('/home/claude/pos/higher_rank.json')) if r['part']!='OUT']; o=json.load(open('/home/claude/hw/order29.json'))[2:]; proj='/home/claude/hw/project'; p1={r['sheet'] for r in R if r['p1']>=13}; bmods=["h1","h2","h3","h4"]
    else:
        import fassemble_p1
        R=[r for r in json.load(open('/home/claude/fpos/frank.json')) if r['part']!='OUT']; o=json.load(open('/home/claude/fw/forder.json'))[2:]; proj='/home/claude/fw/project'; p1=set(fassemble_p1.P1); bmods=["f1","f2","f3","f4","f5","f6","f7"]
    rank={r['sheet']:r['rank'] for r in R}; part={r['sheet']:r['part'] for r in R}; tt=titles_from(proj,o)
    sheets=[]
    for s in o:
        lv={}
        for n,g in lists.secs(tier,s):
            k=re.sub(r" \d$","",n); lv[k]=min(lv.get(k,99),g)
        sheets.append(dict(slug=s,no=rank[s],title=tt[s],part=part[s],p1=s in p1,med={k:medal_of(tier,g) for k,g in lv.items()}))
    best=[]
    for mod in bmods:
        M=importlib.import_module(mod)
        for sid,sh in M.S.items():
            for p in sh['pages']:
                for t in p: best.append((sid,t['title']))
    OUT[tier]=dict(sheets=sheets,best=best)
# diagnostics
MED={"H-g5-1":("tg5a","Gold 1"),"H-g5-2":("tg5b","Gold 2"),"H-g5-3":("tg5c","Gold 3"),"H-g5-4":("tg5d","Gold 4"),"H-g6":("tg6","Platinum"),"H-g7-1":("tg7a","Diamond 1"),"H-g7-2":("tg7b","Diamond 2"),"H-g89":("tg89","Elite"),
     "F-g3-1":("tf3a","Bronze 1"),"F-g3-2":("tf3b","Bronze 2"),"F-g3-3":("tf3c","Bronze 3"),"F-g4-1":("tf4a","Silver 1"),"F-g4-2":("tf4b","Silver 2"),"F-g5":("tf5a","Gold")}
MN={"H":["Gold","Platinum","Diamond","Elite"],"F":["Bronze","Silver","Gold"]}
for slug,(mod,lab) in MED.items():
    tier=slug[0]; M=importlib.import_module(mod); T=M.T
    order=[]
    for q in T['qs']:
        if q['topic'] not in order: order.append(q['topic'])
    rows=[]
    for t in order:
        qs={q['level']:(i+1,sum(p['marks'] for p in q['parts'])) for i,q in enumerate(T['qs']) if q['topic']==t}
        no,short=T['names'][t]; cells={}
        for lv in ("Good","Great","Killer"):
            if lv in qs: cells[lv]=dict(q=qs[lv][0],m=qs[lv][1])
            else:
                g=T.get('sg',{}).get(t,{}).get(lv); gn=T.get('gnum')
                cells[lv]=dict(grey=(MN[tier][medal_of(tier,g)]+(": not needed yet" if g>gn else ": in earlier tests")) if g else "")
        rows.append(dict(topic=t,no=int(no),title=H.unescape(re.sub(r'<[^>]+>','',T['full'][t])),cells=cells))
    OUT.setdefault("tests",{}).setdefault(tier,[]).append(dict(label=lab,rows=rows,total=sum(p['marks'] for q in T['qs'] for p in q['parts'])))
json.dump(OUT,open("data.json","w"),indent=1)
for tier in "HF": print(tier,len(OUT[tier]['sheets']),len(OUT[tier]['best']),[ (t['label'],len(t['rows']),t['total']) for t in OUT['tests'][tier]])
