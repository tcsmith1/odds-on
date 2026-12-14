import json
# (question, marks, sheet or None, note)
P={"P1":[("1a",1,"f-written",""),("1b",2,"f-written",""),("1c",1,"f-fracamt",""),("1d",1,"f-powers",""),("2a",1,"f-charts","composite bar chart"),("2b",2,"f-charts",""),
("3a",2,"f-negatives",""),("3b",1,"f-negatives",""),("3c",1,"f-fdp",""),("4a",2,"f-time",""),("4b",2,"f-money",""),("5a",1,"f-charts","two-way table"),("5b",2,"f-prob",""),
("6a",1,"f-shapes",""),("6b",1,"f-shapes",""),("7",3,"f-rounding",""),("8",4,"f-written",""),("9",3,"f-fdp","with negatives"),("10a",2,"f-ratiosimp",""),("10b",2,"f-prob",""),
("11a",1,"f-fracarith",""),("11b",2,"f-fracarith",""),("12",3,"f-money",""),("13a",1,"f-pctamt",""),("13b",2,"f-pctamt",""),("14",2,"f-perim","sides × scale factor, then perimeter"),
("15a",3,"f-realgraph",""),("15b",1,"f-proportion",""),("16",3,"f-angles",""),("17",2,"f-fracamt","a as a fraction of b, units"),("18",3,"f-solve",""),
("19a",2,None,"reciprocal graph d = 120/w"),("19b",2,None,"reciprocal graph"),("20",2,None,"transformations"),("21",3,"f-notation",""),("22",2,"f-indices",""),
("23a",1,None,"column vectors"),("23b",1,None,"column vectors"),("24",2,None,"quadratic sequence"),("25",2,"f-stdform",""),("26",3,"f-ratioshare",""),("27",2,"f-relfreq","")],
"P2":[("1a",1,"f-pctamt",""),("1b",1,"f-fracamt",""),("1c",1,"f-fdp",""),("2a",1,"f-angles","3-letter angle notation"),("2b",1,None,"reflex angle (angle names)"),("2c",1,None,"perpendicular lines"),
("2d",1,None,"congruent shapes"),("3a",2,"f-counting",""),("3b",1,"f-fdp",""),("4a",1,"f-units",""),("4b",2,"f-units",""),("4c",1,"f-units",""),("5a",1,"f-functions",""),("5b",2,"f-functions",""),("5c",1,"f-functions",""),
("6",3,"f-money",""),("7",3,"f-money",""),("8a",1,"f-area",""),("8b",1,"f-coords",""),("8c",1,"f-coords",""),("9a",1,"f-factors",""),("9b",1,"f-factors",""),("9c",1,"f-factors",""),("9d",1,"f-factors",""),
("10",3,"f-pctamt","a as a % of b"),("11a",1,None,"scatter graph"),("11b",2,None,"scatter graph"),("11c",1,None,"scatter graph"),("12",3,"f-fracamt","fractions and % of amounts"),("13",2,"f-averages",""),
("14",4,"f-area","missing lengths from areas"),("15",3,"f-prob","listing pairs"),("16",4,"f-perim",""),("17a",1,"f-ratiosimp",""),("17b",2,"f-fracarith","fraction × fraction"),("18",3,"f-algreason",""),
("19a",1,None,"quadratic graph"),("19b",2,None,"quadratic graph roots"),("20",4,"f-pctchange","compound growth"),("21a",1,None,"plans and elevations"),("21b",1,None,"plans and elevations"),
("22",2,None,"identity: matching coefficients"),("23",3,"f-trig",""),("24",2,"f-speed","density"),("25",4,"f-pctchange","reverse percentage")],
"P3":[("1a",1,"f-charts","pictogram"),("1b",2,"f-charts",""),("2a",1,"f-factors",""),("2b",1,"f-factors",""),("3a",1,"f-notation",""),("3b",1,"f-notation",""),("3c",2,"f-notation",""),("3d",2,"f-expand",""),
("4a",1,None,"estimating everyday masses"),("4b",2,None,"reading a scale"),("4c",2,"f-units",""),("5a",1,"f-decimals",""),("5b",1,"f-decimals",""),("6a",3,"f-money",""),("6b",2,"f-money",""),
("7a",2,"f-counting",""),("7b",2,"f-prob",""),("8",3,"f-money",""),("9a",2,"f-subst",""),("9b",3,"f-subst",""),("10",2,"f-charts",""),("11",3,"f-proportion",""),("12a",3,"f-time",""),("12b",1,"f-time","assumption"),
("13",4,"f-scale",""),("14",2,"f-speed",""),("15a",1,"f-venn",""),("15b",1,"f-venn",""),("15c",1,"f-venn",""),("16",3,None,"Pythagoras"),("17",4,"f-ratioshare","ratio, % and fraction"),
("18a",2,None,"probability tree diagram"),("18b",2,None,"probability tree diagram"),("19",1,"f-decimals","calculator, comparing decimals"),("20a",1,None,"inverse proportion y = k/x"),("20b",1,None,"inverse proportion"),
("21",1,None,"similar shapes"),("22a",1,"f-lines",""),("22b",1,"f-lines",""),("23",5,"f-speed","pressure"),("24a",2,None,"quadratic graph"),("24b",2,None,"quadratic graph"),("25",1,"f-expand","difference of two squares")]}
R={r['sheet']:r for r in json.load(open('/home/claude/fpos/frank.json'))}
tot=0;cov=0;top=0
for p,qs in P.items():
    m=sum(q[1] for q in qs); c=sum(q[1] for q in qs if q[2]); t=sum(q[1] for q in qs if q[2] and R[q[2]]['part']=='Top 30')
    assert m==80,(p,m); tot+=m;cov+=c;top+=t
    print(p,"covered",c,"/80 · Top 30 only",t, "· missed:",", ".join(f"Q{q[0]} {q[3]} ({q[1]})" for q in qs if not q[2]))
print("TOTAL",cov,"/240 · Top 30 only",top)
used={q[2] for qs in P.values() for q in qs if q[2]}
T30=[s for s,r in R.items() if r['part']=='Top 30']
print("Top 30 sheets appearing",len([s for s in T30 if s in used]),"of",len(T30),"; missing:",[s for s in T30 if s not in used])
print("All sheets appearing",len(used),"of",len([s for s,r in R.items() if r['part']!='OUT']),"; not appearing:",[s for s,r in R.items() if r['part']!='OUT' and s not in used])
P1PRI=['f-money','f-decimals','f-written','f-ratiosimp','f-negatives','f-indices','f-fracarith']
print("P1 priority on Paper 1:",[s for s in P1PRI if s in {q[2] for q in P['P1']}], "missing:",[s for s in P1PRI if s not in {q[2] for q in P['P1']}])
import sys; sys.path.insert(0,'/home/claude/fw'); import fguide
T,_,_,_=fguide.tiers(); acc=set()
for g,b,a,w,m in T:
    acc|={r['sheet'] for r in a}; print("tier",g,"boundary",b,"marks on these sheets:",sum(q[1] for qs in P.values() for q in qs if q[2] in acc))
