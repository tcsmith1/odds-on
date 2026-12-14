import json,collections
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import FormulaRule,CellIsRule
from openpyxl.utils import get_column_letter as CL
D=json.load(open("data.json"))
INK="16181D"; MUTED="4A4E57"
F=lambda c,**k:PatternFill("solid",fgColor=c)
thin=Side(style="thin",color="D5D2C6"); BOX=Border(top=thin,bottom=thin,left=thin,right=thin)
GOOD,GREAT,KILL="1B7A3A","A6600A","B3261E"
MEDC={"Bronze":"A0612E","Silver":"6B7380","Gold":"A77B06","Platinum":"3E7C86","Diamond":"2F5FB5","Elite":"6A2C91"}
MN={"H":["Gold","Platinum","Diamond","Elite"],"F":["Bronze","Silver","Gold"]}
TN={"H":"Higher","F":"Foundation"}
INPUT=F("FFF8E1"); GREYF=F("ECEAE3"); HEAD=F("F1EFE8")
def title(ws,text,sub):
    ws["A1"]=text; ws["A1"].font=Font(bold=True,size=18,color=INK)
    ws["A2"]=sub; ws["A2"].font=Font(size=10,color=MUTED)

def starters(wb,tier):
    SD=json.load(open("/home/claude/starters/"+("starters.json" if tier=="H" else "startersF.json")))
    P1S={"H":[1,2,10,11,16,29],"F":[1,2,3,13,14,29,30]}[tier]
    TINT={"Good":"E7F3EB","Great":"FBF0E0","Killer":"FAE5E2"}; LC={"Good":GOOD,"Great":GREAT,"Killer":KILL}
    ws=wb.create_sheet("Starters"); ws.sheet_properties.tabColor="9A3412"
    title(ws,f"My starter record · Big 10 starters · {TN[tier]}","After each starter in class, choose ✓ or ✗ for every question. The box colour shows the level you met that topic at.")
    ws["A3"]="Name"; ws["A3"].font=Font(bold=True); ws.merge_cells("B3:C3"); ws["B3"].fill=INPUT; ws["B3"].border=BOX
    ws["E3"]="Good"; ws["E3"].fill=F(TINT["Good"]); ws["E3"].font=Font(bold=True,color=GOOD)
    ws["F3"]="Great"; ws["F3"].fill=F(TINT["Great"]); ws["F3"].font=Font(bold=True,color=GREAT)
    ws["G3"]="Killer"; ws["G3"].font=Font(bold=True,color=KILL); ws["G3"].fill=F(TINT["Killer"])
    for c in ("E3","F3","G3"): ws[c].alignment=Alignment(horizontal="center"); ws[c].border=BOX
    ws["H3"]="← box colours"; ws["H3"].font=Font(size=9,italic=True,color=MUTED)
    nS=len(SD["starters"]); r0=5; c0=4
    hdr=["No.","Topic","Paper 1"]+[f"S{i+1}" for i in range(nS)]+["Ticks","Out of","Killer ticks"]
    for j,h in enumerate(hdr,1):
        c=ws.cell(r0,j,h); c.font=Font(bold=True,color="9A3412" if h=="Paper 1" else INK); c.fill=HEAD; c.border=BOX; c.alignment=Alignment(horizontal="left" if j==2 else "center",vertical="center",wrap_text=True)
    ws.row_dimensions[r0].height=28
    dv=DataValidation(type="list",formula1='"✓,✗"',allow_blank=True,showErrorMessage=True,errorTitle="Tick or cross",error="Choose ✓ or ✗."); ws.add_data_validation(dv)
    lastc=CL(c0+nS-1)
    for ti,(t,name) in enumerate(SD["topics"]):
        r=r0+1+ti
        ws.cell(r,1,t).font=Font(bold=True); ws.cell(r,1).alignment=Alignment(horizontal="center")
        ws.cell(r,2,name)
        if t in P1S: c=ws.cell(r,3,"★★★★★"); c.font=Font(bold=True,color="9A3412",size=9); c.alignment=Alignment(horizontal="center")
        kc=[]
        for si,st in enumerate(SD["starters"]):
            lv=st[ti]["level"]; c=ws.cell(r,c0+si); c.fill=F(TINT[lv]); c.alignment=Alignment(horizontal="center"); dv.add(c.coordinate)
            if lv=="Killer": kc.append(c.coordinate)
        rng=f"{CL(c0)}{r}:{lastc}{r}"
        ws.cell(r,c0+nS,f'=COUNTIF({rng},"✓")'); ws.cell(r,c0+nS+1,f'=COUNTIF({rng},"✓")+COUNTIF({rng},"✗")')
        ws.cell(r,c0+nS+2,"=" + "+".join(f'({x}="✓")*1' for x in kc)+f'&" of {len(kc)}"')
        for j in range(c0+nS,c0+nS+3): ws.cell(r,j).alignment=Alignment(horizontal="center")
        ws.cell(r,c0+nS).font=Font(bold=True)
        for j in range(1,c0+nS+3): ws.cell(r,j).border=BOX
        ws.row_dimensions[r].height=20
    last=r0+len(SD["topics"]); rs=last+1
    ws.cell(rs,2,"Score out of 12").font=Font(bold=True)
    for si in range(nS):
        col=CL(c0+si); c=ws.cell(rs,c0+si,f'=IF(COUNTA({col}{r0+1}:{col}{last})=0,"",COUNTIF({col}{r0+1}:{col}{last},"✓"))'); c.font=Font(bold=True); c.alignment=Alignment(horizontal="center")
    for j in range(1,c0+nS+3): ws.cell(rs,j).fill=HEAD; ws.cell(rs,j).border=BOX
    ws.cell(rs+1,2,"Date").font=Font(color=MUTED)
    dvd=DataValidation(type="date",operator="greaterThan",formula1="45000",allow_blank=True); ws.add_data_validation(dvd)
    for si in range(nS):
        c=ws.cell(rs+1,c0+si); c.number_format="dd/mm"; c.fill=INPUT; c.border=BOX; c.alignment=Alignment(horizontal="center"); dvd.add(c.coordinate)
    grid=f"{CL(c0)}{r0+1}:{lastc}{last}"
    ws.conditional_formatting.add(grid,FormulaRule(formula=[f'{CL(c0)}{r0+1}="✓"'],font=Font(bold=True,color="1B5E20")))
    ws.conditional_formatting.add(grid,FormulaRule(formula=[f'{CL(c0)}{r0+1}="✗"'],font=Font(bold=True,color="8E1B12")))
    notes=["How to use it","Every starter has 12 questions: one per topic. The topics stay in the same rows, so you can see each one improve.",
           "Each starter has 4 Good, 4 Great and 4 Killer questions, and the Killer questions move to a different topic each time.",
           "A ✗ on a Killer is fine: a ✓ next time is progress. ★★★★★ in the Paper 1 column marks a non-calculator priority topic."]
    for i,n in enumerate(notes):
        c=ws.cell(rs+3+i,1,n); c.font=Font(bold=(i==0),size=11 if i==0 else 10,color=INK if i==0 else "2B2E35")
    for j,w in enumerate([6,26,9]+[6]*nS+[7,7,10],1): ws.column_dimensions[CL(j)].width=w
    ws.freeze_panes=f"D{r0+1}"; ws.sheet_view.showGridLines=False
def build(tier):
    wb=Workbook(); tests=D['tests'][tier]
    # ---------- test tabs first (so refs exist); create main tab at index 0 later
    refs=collections.defaultdict(lambda:collections.defaultdict(list))   # no -> level -> [(tab,scorecell,maxcell)]
    for t in tests:
        ws=wb.create_sheet(t['label']); md=t['label'].split()[0]
        title(ws,f"{t['label']} diagnostic test · results",f"AQA GCSE Maths {TN[tier]} · type your mark for each question into the yellow boxes. 'Start at' fills itself in.")
        ws["A1"].font=Font(bold=True,size=18,color=MEDC[md])
        ws["A3"]="Name"; ws["A3"].font=Font(bold=True); ws["B3"].fill=INPUT; ws["B3"].border=BOX
        ws["D3"]="Date taken"; ws["D3"].font=Font(bold=True); ws.merge_cells("E3:F3"); ws["E3"].fill=INPUT; ws["E3"].border=BOX; ws["E3"].number_format="dd/mm/yyyy"
        hdr=["No.","Worksheet","Good: Q","Mark","Out of","Great: Q","Mark","Out of","Killer: Q","Mark","Out of","Total","Out of","Start the worksheet at"]
        r0=5
        for j,h in enumerate(hdr,1):
            c=ws.cell(r0,j,h); c.font=Font(bold=True,color={3:GOOD,4:GOOD,5:GOOD,6:GREAT,7:GREAT,8:GREAT,9:KILL,10:KILL,11:KILL}.get(j,INK)); c.fill=HEAD; c.alignment=Alignment(horizontal="center" if j!=2 else "left",vertical="center",wrap_text=True); c.border=BOX
        ws.row_dimensions[r0].height=30
        r=r0+1; scorecells=[]
        for row in t['rows']:
            ws.cell(r,1,row['no']).font=Font(bold=True); ws.cell(r,1).alignment=Alignment(horizontal="center")
            ws.cell(r,2,row['title'])
            lost=[]; tested=[]
            for k,lv in enumerate(("Good","Great","Killer")):
                cq,cs,cm=3+3*k,4+3*k,5+3*k; c=row['cells'][lv]
                if 'q' in c:
                    ws.cell(r,cq,f"Q{c['q']}").alignment=Alignment(horizontal="center"); ws.cell(r,cq).font=Font(color=MUTED)
                    sc=ws.cell(r,cs); sc.fill=INPUT; sc.alignment=Alignment(horizontal="center")
                    ws.cell(r,cm,c['m']).alignment=Alignment(horizontal="center")
                    S=f"{CL(cs)}{r}"; M=f"{CL(cm)}{r}"; scorecells.append(S)
                    dv=DataValidation(type="whole",operator="between",formula1="0",formula2=str(c['m']),showErrorMessage=True,errorTitle="Check the mark",error=f"This question is out of {c['m']}."); ws.add_data_validation(dv); dv.add(S)
                    lost.append((lv,S,M)); tested.append(S)
                    refs[row['no']][lv].append((t['label'],S,M))
                else:
                    ws.merge_cells(start_row=r,start_column=cq,end_row=r,end_column=cm)
                    g=ws.cell(r,cq,c['grey']); g.fill=GREYF; g.font=Font(size=9,color=MUTED,italic=True); g.alignment=Alignment(horizontal="center",vertical="center",wrap_text=True)
            tot=ws.cell(r,12,"=IF(COUNT("+",".join(tested)+")=0,\"\",SUM("+",".join(tested)+"))"); tot.alignment=Alignment(horizontal="center"); tot.font=Font(bold=True)
            ws.cell(r,13,sum(row['cells'][lv].get('m',0) for lv in ("Good","Great","Killer"))).alignment=Alignment(horizontal="center")
            f='"Skip it for now"'
            for lv,S,M in reversed(lost): f=f'IF(AND(ISNUMBER({S}),{S}<{M}),"{lv}",{f})'
            st=ws.cell(r,14,f'=IF(COUNT({",".join(tested)})=0,"",{f})'); st.font=Font(bold=True); st.alignment=Alignment(horizontal="center")
            for j in range(1,15): ws.cell(r,j).border=BOX
            ws.row_dimensions[r].height=30
            r+=1
        last=r-1
        ws.cell(r,2,"Test total").font=Font(bold=True)
        ws.cell(r,12,f'=IF(COUNT({CL(12)}{r0+1}:{CL(12)}{last})=0,"",SUM({CL(12)}{r0+1}:{CL(12)}{last}))').font=Font(bold=True,size=12)
        ws.cell(r,13,t['total']).font=Font(bold=True)
        ws.cell(r,14,f'=IF({CL(12)}{r}="","",ROUND({CL(12)}{r}/{CL(13)}{r}*100,0)&"%")').font=Font(bold=True)
        for j in (12,13,14): ws.cell(r,j).alignment=Alignment(horizontal="center")
        # CF on start-at
        rng=f"N{r0+1}:N{last}"
        ws.conditional_formatting.add(rng,FormulaRule(formula=[f'N{r0+1}="Skip it for now"'],fill=F("C8E6C9")))
        ws.conditional_formatting.add(rng,FormulaRule(formula=[f'N{r0+1}="Killer"'],fill=F("F8D7D3")))
        ws.conditional_formatting.add(rng,FormulaRule(formula=[f'N{r0+1}="Great"'],fill=F("FBE3C4")))
        ws.conditional_formatting.add(rng,FormulaRule(formula=[f'N{r0+1}="Good"'],fill=F("D7EBDD")))
        r+=2
        notes=["Where do I start on each worksheet?",
               "Full marks: skip it for now and colour it green on My tracker.",
               "Only lost Killer marks: start at the Killer questions.",
               "Lost Great marks: start at Great.   Lost Good marks: start at Good. That is fine: everyone starts somewhere.",
               "Grey boxes: that part of the worksheet belongs to another medal test. Stop before it for now.",
               "This test only checks a few questions per topic, so it is a quick guide, not a verdict."]
        for i,n in enumerate(notes):
            c=ws.cell(r+i,1,n); c.font=Font(bold=(i==0),size=11 if i==0 else 10,color=INK if i==0 else "2B2E35")
        widths=[6,34,8,7,7,8,7,7,8,7,7,7,7,22]
        for j,w in enumerate(widths,1): ws.column_dimensions[CL(j)].width=w
        ws.freeze_panes=f"C{r0+1}"
        ws.sheet_view.showGridLines=False
    # ---------- main tracker
    ws=wb["Sheet"]; ws.title="My tracker"; wb.move_sheet(ws,offset=-len(tests))
    title(ws,f"My revision tracker · AQA GCSE Maths {TN[tier]}","Choose Red, Amber or Green for each level as you revise. The Diagnostic column fills itself in from your medal test tabs.")
    ws["A3"]="Name"; ws["A3"].font=Font(bold=True); ws.merge_cells("B3:C3"); ws["B3"].fill=INPUT; ws["B3"].border=BOX
    ws["D3"]="Aiming for"; ws["D3"].font=Font(bold=True); ws.merge_cells("E3:F3"); ws["E3"]=MN[tier][0]; ws["E3"].fill=INPUT; ws["E3"].border=BOX; ws["E3"].font=Font(bold=True)
    dvm=DataValidation(type="list",formula1='"'+",".join(MN[tier])+'"',allow_blank=False); ws.add_data_validation(dvm); dvm.add("E3")
    ws["Z3"]='=MATCH(E3,{'+",".join(f'"{m}"' for m in MN[tier])+'},0)-1'
    ws["G3"]="← medal you are working towards. Parts of worksheets beyond it turn grey."; ws["G3"].font=Font(size=9,italic=True,color=MUTED)
    r0=7
    hdr=["No.","Worksheet","Paper 1","Good","Great","Killer","Diagnostic: start at","Questions to go back to","Last updated"]
    for j,h in enumerate(hdr,1):
        c=ws.cell(r0,j,h); c.font=Font(bold=True,color={4:GOOD,5:GREAT,6:KILL}.get(j,INK)); c.fill=HEAD; c.border=BOX; c.alignment=Alignment(horizontal="left" if j in (2,8) else "center",vertical="center",wrap_text=True)
    ws.row_dimensions[r0].height=28
    dvr=DataValidation(type="list",formula1='"Red,Amber,Green"',allow_blank=True); ws.add_data_validation(dvr)
    dvd=DataValidation(type="date",operator="greaterThan",formula1="45000",allow_blank=True); ws.add_data_validation(dvd)
    r=r0+1; first=r
    def section(text,sub):
        nonlocal r
        ws.merge_cells(start_row=r,start_column=1,end_row=r,end_column=9)
        c=ws.cell(r,1,f"{text}   ·   {sub}"); c.font=Font(bold=True,size=12,color="FFFFFF"); c.fill=F(INK); c.alignment=Alignment(vertical="center")
        for j in (10,11,12): ws.cell(r,j,99)
        ws.row_dimensions[r].height=22; r+=1
    def rowfmt(rr):
        for j in range(1,10): ws.cell(rr,j).border=BOX
        ws.row_dimensions[rr].height=20
    for part,label,sub in (("Top 30","Part 1: the Top 30","most likely to come up"),("Part 2","Part 2: other key topics","once the Top 30 are going well")):
        section(label,sub)
        for s in [x for x in D[tier]['sheets'] if x['part']==part]:
            ws.cell(r,1,s['no']).font=Font(bold=True); ws.cell(r,1).alignment=Alignment(horizontal="center")
            ws.cell(r,2,s['title'])
            if s['p1']: c=ws.cell(r,3,"★ priority"); c.font=Font(bold=True,color="9A3412",size=9); c.alignment=Alignment(horizontal="center")
            for k,lv in enumerate(("Good","Great","Killer")):
                c=ws.cell(r,4+k); c.alignment=Alignment(horizontal="center"); dvr.add(c.coordinate)
                ws.cell(r,10+k,s['med'].get(lv,99))
            # diagnostic formula
            any_=[x for lv in ("Good","Great","Killer") for tb,S,M in refs[s['no']].get(lv,[]) for x in [f"'{tb}'!{S}"]]
            if any_:
                f=f'IF(COUNT({",".join(any_)})>0,"Skip it for now","")'
                for lv in ("Killer","Great","Good"):
                    L=refs[s['no']].get(lv,[])
                    if not L: continue
                    cond="OR("+",".join(f"AND(ISNUMBER('{tb}'!{S}),'{tb}'!{S}<'{tb}'!{M})" for tb,S,M in L)+")"
                    f=f'IF({cond},"{lv}",{f})'
                ws.cell(r,7,"="+f).alignment=Alignment(horizontal="center")
            ws.cell(r,9).number_format="dd/mm/yyyy"; dvd.add(ws.cell(r,9).coordinate)
            rowfmt(r); r+=1
    section("Best of the rest","extra topics for students who want even more: one colour per topic")
    for sid,t in D[tier]['best']:
        ws.cell(r,1,sid).font=Font(bold=True,color=MUTED); ws.cell(r,1).alignment=Alignment(horizontal="center"); ws.cell(r,2,t)
        c=ws.cell(r,4); c.alignment=Alignment(horizontal="center"); dvr.add(c.coordinate)
        ws.merge_cells(start_row=r,start_column=5,end_row=r,end_column=6)
        g=ws.cell(r,5,"one colour per topic"); g.fill=GREYF; g.font=Font(size=9,italic=True,color=MUTED); g.alignment=Alignment(horizontal="center")
        ws.cell(r,10,0); ws.cell(r,11,99); ws.cell(r,12,99)
        ws.cell(r,9).number_format="dd/mm/yyyy"; dvd.add(ws.cell(r,9).coordinate)
        rowfmt(r); r+=1
    last=r-1
    grid=f"D{first}:F{last}"
    ws.conditional_formatting.add(grid,FormulaRule(formula=[f'D{first}="Green"'],fill=F("A5D6A7"),font=Font(bold=True,color="1B5E20")))
    ws.conditional_formatting.add(grid,FormulaRule(formula=[f'D{first}="Amber"'],fill=F("FFD59A"),font=Font(bold=True,color="8A4B00")))
    ws.conditional_formatting.add(grid,FormulaRule(formula=[f'D{first}="Red"'],fill=F("F4B6B0"),font=Font(bold=True,color="8E1B12")))
    ws.conditional_formatting.add(grid,FormulaRule(formula=[f'AND(J{first}<>99,J{first}>$Z$3)'],fill=GREYF))
    dg=f"G{first}:G{last}"
    for val,col in (("Skip it for now","C8E6C9"),("Killer","F8D7D3"),("Great","FBE3C4"),("Good","D7EBDD")):
        ws.conditional_formatting.add(dg,FormulaRule(formula=[f'G{first}="{val}"'],fill=F(col)))
    # progress summary
    inr=f"(J{first}:L{last}<=$Z$3)"
    ws["A4"]="My progress"; ws["A4"].font=Font(bold=True,size=12)
    lab=[("B5","Green"),("D5","Amber"),("F5","Red")]
    ws["A5"]="Sections"; ws["A5"].font=Font(color=MUTED,size=9)
    ws["B5"]=f'=SUMPRODUCT((D{first}:F{last}="Green")*{inr})&" green"'
    ws["C5"]=f'=SUMPRODUCT((D{first}:F{last}="Amber")*{inr})&" amber"'
    ws["D5"]=f'=SUMPRODUCT((D{first}:F{last}="Red")*{inr})&" red"'
    ws.merge_cells("E5:F5"); ws["E5"]=f'=SUMPRODUCT({inr}*1)&" up to my medal"'
    ws["G5"]=f'=ROUND(SUMPRODUCT((D{first}:F{last}="Green")*{inr})/SUMPRODUCT({inr}*1)*100,0)&"% green"'
    ws["G5"].font=Font(bold=True,size=14,color=GOOD)
    ws["B5"].fill=F("A5D6A7"); ws["C5"].fill=F("FFD59A"); ws["D5"].fill=F("F4B6B0")
    for c in ("B5","C5","D5","E5"): ws[c].alignment=Alignment(horizontal="center"); ws[c].font=Font(bold=True)
    ws["H4"]="Green: I got them all right (or a silly slip I understand).  Amber: some right, some wrong: note the questions.  Red: I can't do these yet."
    ws["H5"]="Start at Killer. Stuck? Drop to Great, then Good. Go back to wrong questions a few days later."
    for c in ("H4","H5"): ws[c].font=Font(size=9,color="2B2E35"); ws[c].alignment=Alignment(wrap_text=True,vertical="top")
    ws.row_dimensions[4].height=36; ws.row_dimensions[5].height=36
    for col in ("J","K","L","Z"): ws.column_dimensions[col].hidden=True
    for j,w in enumerate([6,36,10,10,10,10,18,40,13],1): ws.column_dimensions[CL(j)].width=w
    ws.freeze_panes=f"C{r0+1}"; ws.sheet_view.showGridLines=False
    for t in tests: wb[t['label']].sheet_properties.tabColor=MEDC[t['label'].split()[0]]
    ws.sheet_properties.tabColor=INK
    starters(wb,tier)
    out=f"/home/claude/etrack/{TN[tier]}-GCSE-Maths-electronic-tracker.xlsx"; wb.save(out); print(out,last-first+1,"rows")
for t in "HF": build(t)
