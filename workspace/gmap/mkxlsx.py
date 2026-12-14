import json,sys,importlib
sys.path.insert(0,'/home/claude/gmap'); from grades2 import H,F
from openpyxl import Workbook
from openpyxl.styles import PatternFill, Font, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.formatting.rule import CellIsRule
from openpyxl.worksheet.table import Table
rows=json.load(open("rows.json"))
out={"Higher":[],"Foundation":[]}; idx={}
for r in rows:
    t,rank,title,sec,_,_,ins,mg=r; k=(t,title); i=idx.get(k,0); idx[k]=i+1; out[t].append([rank,title,sec,i,ins,mg])
def sheets(t):
    R=sorted(json.load(open('/home/claude/pos/higher_rank.json' if t=="Higher" else '/home/claude/fpos/frank.json')),key=lambda r:r['rank'])
    seen=[];[seen.append(r['sheet']) for r in R if r.get('part')!='OUT' and r['sheet'] not in seen]; return seen
COMMENTS={("Higher","FDP & recurring decimals","Great"):"Reminder for the June 2027 version: move recurring decimals to fractions to grade 6. Kept at 7 for now because it rarely comes up on AQA papers."}
final={}
for t in ("Higher","Foundation"):
    S=sheets(t); G=H if t=="Higher" else F; titles=[]; [titles.append(x[1]) for x in out[t] if x[1] not in titles]
    T=dict(zip(titles,S)); res=[]
    for rank,title,sec,i,ins,mg in out[t]:
        s=T[title]; g,ex=G[s]; grade=g[i]; key=sec if t=="Higher" else i
        fmt=lambda q,gr,tp: (f"Q{q}: grade {gr} ({tp})" if q[0].isdigit() else f"{q[0].upper()+q[1:]}: grade {gr} ({tp})")
        above=[fmt(q,gr,tp) for q,gr,tp in ex.get(key,[]) if gr>grade]; below=[fmt(q,gr,tp) for q,gr,tp in ex.get(key,[]) if gr<grade]
        res.append([rank,title,sec,grade,"; ".join(above) or None,"; ".join(below) or None,ins,mg,COMMENTS.get((t,title,sec))])
    final[t]=res
COL={1:"E8E8E8",2:"E8E8E8",3:"E8E8E8",4:"D8F0DC",5:"CDEBE6",6:"D6E4F7",7:"E6DDF5",8:"F9E2CC",9:"F7D4D4"}
NOTE={"Higher":["Higher: the grade of each worksheet section, from Maths Genie's graded topic list, checked against 1st Class Maths' AQA list (its grade wins where they differ at grade 6+).",
 "Grade = the grade of most of the section's questions. Questions at a different grade are listed by number, so the diagnostic tests only use questions at the right grade. Change any grade from the dropdown, and add notes in Your comments."],
 "Foundation":["Foundation: the grade of each worksheet section (1 to 5), from Maths Genie's graded topic list.",
 "Some sheets run over two pages, so they have more than one Good, Great or Killer section, listed in order."]}
def write(path,suffix):
    wb=Workbook(); first=True
    for t in ("Higher","Foundation"):
        ws=wb.active if first else wb.create_sheet(); ws.title=t+suffix; first=False
        ws["A1"]=NOTE[t][0]; ws["A1"].font=Font(bold=True); ws["A2"]=NOTE[t][1]
        ws.append([]); ws.append(["No.","Worksheet","Section","Grade","Questions above this grade","Questions below this grade","What's in it","Maths Genie (whole topic)","Your comments"])
        for r in final[t]: ws.append(r)
        n=len(final[t])+4
        for c in "ABCDEFGHI": ws[f"{c}4"].fill=PatternFill("solid",fgColor="F3F3F3")
        ws.add_table(Table(displayName=f"{t}Map{suffix.strip().replace(' ','')}",ref=f"A4:I{n}"))
        dv=DataValidation(type="list",formula1='"1,2,3,4,5,6,7,8,9"',allow_blank=True); ws.add_data_validation(dv); dv.add(f"D5:D{n}")
        for g,col in COL.items(): ws.conditional_formatting.add(f"D5:D{n}",CellIsRule(operator="equal",formula=[str(g)],fill=PatternFill("solid",fgColor=col),font=Font(bold=True)))
        for c,w in zip("ABCDEFGHI",[6,28,9,7,42,30,55,12,30]): ws.column_dimensions[c].width=w
        for row in ws.iter_rows(min_row=5,max_row=n):
            for cell in row: cell.alignment=Alignment(vertical="top",wrap_text=cell.column_letter in "EFGI")
            row[3].alignment=Alignment(horizontal="center",vertical="top")
        ws.freeze_panes="A5"
    wb.save(path)
if __name__=="__main__": write(sys.argv[1],sys.argv[2])
