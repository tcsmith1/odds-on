import json, re, html as H, importlib, sys
from bgen import HEAD, TAIL, header, footer
RED,AMB,GRN="#C0392B","#D68910","#1E8449"
def rag(sz=17):
    c=lambda col,l:f'<span style="display: inline-flex; width: {sz}px; height: {sz}px; border-radius: 50%; border: 1.6px solid {col}; align-items: center; justify-content: center; font-size: 8.5px; font-weight: 700; color: {col}; box-sizing: border-box">{l}</span>'
    return f'<span style="display: inline-flex; gap: 4px">{c(RED,"R")}{c(AMB,"A")}{c(GRN,"G")}</span>'
TH='<tr style="border-bottom: 2px solid #16181D"><th style="padding: 3px 4px; width: 30px; text-align: right">No.</th><th style="padding: 3px 6px; text-align: left">Worksheet</th><th style="padding: 3px 4px; width: 72px; color: #1B7A3A">Good</th><th style="padding: 3px 4px; width: 72px; color: #A35F00">Great</th><th style="padding: 3px 4px; width: 72px; color: #B3261E">Killer</th><th style="padding: 3px 6px; width: 165px; text-align: left">Questions to go back to</th></tr>'
def rows(items,h):
    out=""
    for i,(no,title,p1) in enumerate(items):
        bg="#FAF9F5" if i%2 else "#FFFFFF"
        pill=' <span style="background: #9A3412; color: #FFFFFF; border-radius: 3px; padding: 0 4px; font-size: 9px; font-weight: 700; letter-spacing: 0.04em; white-space: nowrap">P1 ★</span>' if p1 else ""
        out+=(f'<tr style="height: {h}px; background: {bg}; border-bottom: 1px solid #E4E2DA"><td style="padding: 0 4px; text-align: right; font-weight: 700">{no}</td>'
              f'<td style="padding: 0 6px; white-space: nowrap">{H.escape(title)}{pill}</td>'+"".join(f'<td style="text-align: center">{rag()}</td>' for _ in range(3))+
              '<td style="padding: 0 6px; border-left: 1px solid #E4E2DA"></td></tr>')
    return f'<table style="border-collapse: collapse; width: 100%; font-size: 12px">{TH}{out}</table>'
def howto(tier):
    k=lambda col,t,d:f'<div style="display: flex; gap: 8px; align-items: flex-start"><span style="width: 14px; height: 14px; border-radius: 50%; background: {col}; flex-shrink: 0; margin-top: 2px"></span><p style="margin: 0; font-size: 11.5px; line-height: 1.35"><b>{t}</b> {d}</p></div>'
    left=('<div style="flex: 1.15; display: flex; flex-direction: column; gap: 4px; border: 2px solid #16181D; border-radius: 8px; padding: 8px 12px">'
          '<p style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 15px; font-weight: 700">How to use it</p>'
          '<p style="margin: 0; font-size: 11.5px; line-height: 1.4"><b>1. Start at Killer.</b> If you can do the Killer questions, you can do the topic: colour all three green and move on. You do not have to do every level.</p>'
          '<p style="margin: 0; font-size: 11.5px; line-height: 1.4"><b>2. Stuck? Drop down.</b> Try Great, then Good. Being able to do the Good and some of the Great is far better than nothing, so count it as a win and track it here.</p>'
          '<p style="margin: 0; font-size: 11.5px; line-height: 1.4"><b>3. Go back.</b> Write down the questions you got wrong, try them again a few days later, then update your colours.</p></div>')
    right=('<div style="flex: 1; display: flex; flex-direction: column; gap: 5px; border: 2px solid #16181D; border-radius: 8px; padding: 8px 12px">'
           '<p style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 15px; font-weight: 700">Colour each level</p>'
           +k(GRN,"Green:","I got them all right (or made a silly slip that I understand).")
           +k(AMB,"Amber:","some right, some wrong. Write the question numbers in the last column.")
           +k(RED,"Red:","I can't do these questions yet.")
           +f'<p style="margin: 2px 0 0; font-size: 11px; color: #4A4E57">No coloured pens? Circle R, A or G: {rag(15)}. <span style="background: #9A3412; color: #FFFFFF; border-radius: 3px; padding: 0 4px; font-size: 9px; font-weight: 700">P1 ★</span> = Paper 1 priority sheet: do these first.</p></div>')
    return f'<div style="display: flex; gap: 12px">{left}{right}</div>'
def bor_grid(tier,mods,h=21):
    items=[]
    for mod in mods:
        M=importlib.import_module(mod)
        for sid,sh in M.S.items():
            for p in sh['pages']:
                for t in p: items.append((sid,t['title']))
    cell=lambda sid,t:(f'<div style="display: flex; align-items: center; gap: 8px; height: {h}px; border-bottom: 1px solid #E4E2DA; font-size: 11.5px">'
                       f'<span style="width: 24px; font-weight: 700; color: #4A4E57">{sid}</span><span style="flex: 1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis">{H.escape(t)}</span>{rag(15)}</div>')
    half=(len(items)+1)//2
    return (f'<div style="display: grid; grid-template-columns: 1fr 1fr; column-gap: 24px"><div>{"".join(cell(*x) for x in items[:half])}</div><div>{"".join(cell(*x) for x in items[half:])}</div></div>')
def build(tier,order,rank,part,p1,titles,mods,h1,h2):
    TN={"F":"Foundation","H":"Higher"}[tier]
    top=[(rank[s],titles[s],s in p1) for s in order if part[s]=="Top 30"]; oth=[(rank[s],titles[s],s in p1) for s in order if part[s]=="Part 2"]
    sec=lambda t,sub="":f'<div style="display: flex; align-items: baseline; gap: 10px"><h2 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 18px; font-weight: 700">{t}</h2><p style="margin: 0; font-size: 11.5px; color: #4A4E57">{sub}</p></div>'
    p1html=(header(f"AQA 8300 {TN} revision pack","My revision tracker","Name ____________________")+howto(tier)
            +sec("Part 1: the Top 30","Most likely to come up. Numbers match the worksheets.")+rows(top,h1)+'<div style="flex: 1"></div>'
            +footer(f"{TN} revision tracker","Part 2 and Best of the rest overleaf"))
    p2html=(header(f"AQA 8300 {TN} revision tracker · page 2","Part 2 & Best of the rest","")
            +sec("Part 2: other key topics","Still worth revising once the Top 30 are going well.")+rows(oth,h2)
            +sec("Best of the rest","Extra topics for students who want even more. One colour per topic.")+bor_grid(tier,mods)
            +'<div style="flex: 1"></div>'+footer(f"{TN} revision tracker","Keep this sheet with your worksheets"))
    open(f"project/tracker-{tier}.dc.html","w").write(HEAD.format(title=f"{TN} revision tracker")+p1html+TAIL)
    open(f"project/tracker-{tier}-p2.dc.html","w").write(HEAD.format(title=f"{TN} revision tracker (page 2)")+p2html+TAIL)
def titles_from(proj,slugs):
    return {s:H.unescape(re.sub(r'<[^>]+>','',re.search(r'<h1[^>]*>(.*?)</h1>',open(f"{proj}/{s}.dc.html").read(),re.S).group(1))) for s in slugs}
if __name__=="__main__":
    R=[r for r in json.load(open('/home/claude/pos/higher_rank.json')) if r['part']!='OUT']; o=json.load(open('/home/claude/hw/order29.json'))[2:]
    build("H",o,{r['sheet']:r['rank'] for r in R},{r['sheet']:r['part'] for r in R},{r['sheet'] for r in R if r['p1']>=13},titles_from('/home/claude/hw/project',o),["h1","h2","h3","h4"],int(sys.argv[1]) if len(sys.argv)>1 else 24,int(sys.argv[2]) if len(sys.argv)>2 else 22)
    sys.path.insert(0,'/home/claude/fw'); import fassemble_p1
    R=[r for r in json.load(open('/home/claude/fpos/frank.json')) if r['part']!='OUT']; o=json.load(open('/home/claude/fw/forder.json'))[2:]
    build("F",o,{r['sheet']:r['rank'] for r in R},{r['sheet']:r['part'] for r in R},fassemble_p1.P1,titles_from('/home/claude/fw/project',o),["f1","f2","f3","f4","f5","f6","f7"],int(sys.argv[3]) if len(sys.argv)>3 else 25,int(sys.argv[4]) if len(sys.argv)>4 else 24)
