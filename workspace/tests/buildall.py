import sys, importlib; sys.path.insert(0,'/home/claude/tests')
import testgen
for spec in sys.argv[1:]:
    mod,slug=spec.split(":"); M=importlib.import_module(mod)
    AUTO={'h-pythag':'Pythagoras','h-trig':'Trig ratios','f-trig':'Trig ratios','h-sinerule':'Sine rule','h-cosrule':'Cosine rule','h-area':'½ab sin C','h-compound':'Compound interest','h-circlearea':'Circle area &amp; circumference'}
    EXTRA={('tf2',16):'Trapezium area',('tf3',27):'Compound interest',('tf5',29):'Prism volume, circle area',('th2',1):'Trapezium area',('th3',2):'Prism volume, circle area',('th4',24):'Circle area',('th3',18):'Pythagoras'}
    for i,q in enumerate(M.T['qs'],1):
        q['fs']=q.get('fs') or EXTRA.get((mod,i)) or AUTO.get(q['topic'])
    print(mod,[(i,q['fs']) for i,q in enumerate(M.T['qs'],1) if q['fs']])
    MED={"H-g5-1":("Gold",1),"H-g5-2":("Gold",2),"H-g5-3":("Gold",3),"H-g5-4":("Gold",4),"H-g6":("Platinum",None),"H-g7-1":("Diamond",1),"H-g7-2":("Diamond",2),"H-g89":("Elite",None),
         "F-g3-1":("Bronze",1),"F-g3-2":("Bronze",2),"F-g3-3":("Bronze",3),"F-g4-1":("Silver",1),"F-g4-2":("Silver",2),"F-g5":("Gold",None)}
    CEIL={"Bronze":"grade 3","Silver":"grade 4","Gold":"grade 5","Platinum":"grade 6","Diamond":"grade 7","Elite":"grade 8–9"}
    NEXT={"Bronze":"Silver","Silver":"Gold","Gold":"Platinum" if M.T["tier"]=="Higher" else None,"Platinum":"Diamond","Diamond":"Elite","Elite":None}
    if slug in MED:
        md,k=MED[slug]; lab=md+(f" {k}" if k else ""); T=M.T
        T["medal"]=md; T["no"]=lab; T["title"]=lab; T["grade"]=md
        T["medal_of"]=(lambda g:"Gold" if g<=5 else "Platinum" if g==6 else "Diamond" if g==7 else "Elite") if T["tier"]=="Higher" else (lambda g:"Bronze" if g<=3 else "Silver" if g==4 else "Gold")
        what={"Gold":"the core every Higher student needs secure" if T["tier"]=="Higher" else "the top end of Foundation","Bronze":"the core every Foundation student needs secure","Silver":"the next step up","Platinum":"the next step up","Diamond":"the harder Higher topics","Elite":"the very hardest content"}[md]
        w=T.get("why") or ""
        import re as _re
        rng=_re.search(r"worksheets? [\d]+ to [\d]+",w)
        T["why"]=(f"{md} covers {what}: no question is harder than {CEIL[md]} standard. "+(f"It tells you where to start on {rng.group(0)}." if rng else "It tells you where to start on each worksheet it covers.")+(f" Then move on to {NEXT[md]}." if NEXT[md] else ""))
    testgen._MEAS.clear(); f,ms,pp=testgen.build(M.T,slug); print(slug,pp,testgen.SP,flush=True)
