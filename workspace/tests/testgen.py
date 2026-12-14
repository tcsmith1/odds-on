import re
"""Diagnostic tests: 80 marks, 9 topics, Good (Q1-9, 2 marks) -> Great (Q10-18, 3) -> Killer (Q19-27, 3-4).
Questions are measured in a browser, packed onto A4 pages, and spare space becomes working space."""
import sys, json, asyncio, re
sys.path.insert(0,'/home/claude/fw'); sys.path.insert(0,'/home/claude/hw'); sys.path.insert(0,'/home/claude/best')
from genh import HEAD, TAIL
from playwright.async_api import async_playwright
COL={"Good":"#1B7A3A","Great":"#A35F00","Killer":"#B3261E"}
def P(text,marks,answer,guide="",ans="Answer",unit="",space=1.0,line=True):
    return dict(text=text,marks=marks,answer=answer,guide=guide,ans=ans,unit=unit,space=space,line=line)
def Q(topic,level,parts,calc=True,fs=None): return dict(topic=topic,level=level,parts=parts,calc=calc,fs=fs)
def chip(t,lv,calc,names,fs=None):
    no,short=names[t]
    c=f'<span style="font-size: 10.5px; font-weight: 700; color: #FFFFFF; background: {COL[lv]}; border-radius: 4px; padding: 1px 7px; white-space: nowrap">Topic {no} · {short}</span>'
    if not calc: c+=f'<span style="font-size: 10.5px; font-weight: 600; color: #4A4E57; border: 1px solid #9A968A; border-radius: 4px; padding: 0 6px; white-space: nowrap">No calculator</span>'
    if fs: c+=f'<span style="display: inline-flex; font-size: 10.5px; border: 1.5px solid #0F5E6E; border-radius: 4px; overflow: hidden; white-space: nowrap"><span style="background: #0F5E6E; color: #FFFFFF; font-weight: 700; padding: 0 5px">F.S</span><span style="color: #0F5E6E; font-weight: 600; padding: 0 6px">{fs}</span></span>'
    return f'<div style="display: flex; gap: 6px; justify-content: flex-end">{c}</div>'
SP=16
def qhtml(n,q,names,mode="measure"):
    parts=""; lab="abcdefgh"; multi=len(q['parts'])>1
    for i,p in enumerate(q['parts']):
        grow=p['marks']*p['space']
        ans=(f'<div style="display: flex; justify-content: flex-end; align-items: baseline; gap: 6px; font-size: 13px"><span>{p["ans"]}</span>'
             f'<span style="display: inline-block; width: 170px; border-bottom: 1px solid #16181D; height: 16px"></span><span style="min-width: 22px">{p["unit"]}</span></div>') if p['line'] else ""
        parts+=(f'<div style="display: flex; flex-direction: column; flex: {str(grow)+" 0 auto" if mode=="page" else "none"}; min-height: {int(18+SP*p["marks"]*p["space"])}px">'
                f'<div style="display: flex; gap: 10px; align-items: flex-start"><p style="margin: 0; width: 24px; flex-shrink: 0; font-size: 13.5px; font-weight: 600">{"("+lab[i]+")" if multi else ""}</p>'
                f'<div style="flex: 1; min-width: 0; font-size: 13.5px; line-height: 1.45">{p["text"]}</div>'
                f'<p style="margin: 0; flex-shrink: 0; font-size: 12px; font-weight: 700; white-space: nowrap">[{p["marks"]} mark{"s" if p["marks"]>1 else ""}]</p></div>'
                f'<div style="flex: 1"></div>{ans}</div>')
    tot=sum(p['marks'] for p in q['parts'])
    return (f'<div class="qb" style="display: flex; gap: 10px; border-top: 1px solid #C9C6BA; padding-top: 7px; flex: {str(tot)+" 1 auto" if mode=="page" else "none"}; min-height: 0">'
            f'<p style="margin: 0; width: 30px; flex-shrink: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 18px; font-weight: 700">{n}</p>'
            f'<div style="flex: 1; display: flex; flex-direction: column; gap: 6px; min-width: 0">{chip(q["topic"],q["level"],q["calc"],names,q.get("fs"))}{parts}</div></div>')
def section(lv,rng,marks):
    msg={"Good":"Good: warm-up questions. Everyone should try these.","Great":"Great: a step harder.","Killer":"Killer: exam-style problems. Try every one, even if you only get part of the way."}[lv]
    return f'<div class="qb" style="display: flex; align-items: baseline; gap: 10px; border-top: 2.5px solid {COL[lv]}; padding-top: 5px"><p style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 17px; font-weight: 700; color: {COL[lv]}">Questions {rng}</p><p style="margin: 0; font-size: 12px; color: #4A4E57">{msg}</p></div>'
MEDCOL={"Bronze":("#A0612E","#F6E6D8"),"Silver":("#6B7380","#ECEEF1"),"Gold":("#A77B06","#FBF1D2"),"Platinum":("#3E7C86","#E1F0F1"),"Diamond":("#2F5FB5","#E3EBF8"),"Elite":("#6A2C91","#EFE4F5")}
def medal_badge(T):
    m=T.get("medal")
    if not m: return ""
    c,bg=MEDCOL[m]
    return f'<span style="display: inline-flex; align-items: center; justify-content: center; width: 34px; height: 34px; border-radius: 50%; background: {bg}; border: 3px solid {c}; color: {c}; font-size: 15px; font-weight: 700">★</span>'
def pagehead(T,pn,np_): return f'<div style="display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-bottom: 1px solid #D5D2C6; padding-bottom: 4px"><span>{T["tier"]} · {T["no"]} diagnostic test</span><span>Page {pn} of {np_}</span></div>'
def foot(t): return f'<footer style="display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 5px"><span>Diagnostic test · questions are labelled with the worksheet (topic) number they test</span><span>{t}</span></footer>'
def cover(T):
    total=sum(p['marks'] for q in T['qs'] for p in q['parts'])
    return (f'<header style="display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid #16181D; padding-bottom: 8px; gap: 16px"><div style="display: flex; flex-direction: column; gap: 3px">'
            f'<p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">AQA 8300 {T["tier"]} · diagnostic test</p>'
            f'<h1 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 28px; line-height: 1.05; font-weight: 700; display: flex; align-items: center; gap: 10px">{medal_badge(T)}{T["title"]}</h1></div>'
            f'<div style="display: flex; flex-direction: column; gap: 6px; font-size: 12px; color: #4A4E57; text-align: right"><span>Name ____________________</span><span>Total: ______ / {total}</span></div></header>'
            f'<div style="display: flex; gap: 14px; font-size: 12px; line-height: 1.4; color: #2B2E35; border: 1.5px solid #16181D; border-radius: 8px; padding: 7px 12px">'
            f'<div style="flex: 1"><b>Time:</b> 1 hour 30 minutes. <b>Total:</b> {total} marks. You may use a calculator, except on questions marked <b>No calculator</b>. Show your working. <b style="color: #0F5E6E">F.S</b> = the formula is on your formula sheet: don&#8217;t forget to use it!</div>'
            f'<div style="flex: 1.2"><b>Why this test?</b> {T.get('why') or ('It tells you which of worksheets '+T['range']+' you need.')} Every question shows its topic number. The questions get harder as you go. When you have marked it, fill in the results tracker on the back page.</div></div>')
async def measure(blocks,first_extra):
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        body="".join(f'<div style="width: 714px">{x}</div>' for x in blocks)
        await pg.set_content(f"<html><body style='margin:0;font-family:Inter,sans-serif'>{body}</body></html>"); await pg.wait_for_timeout(200)
        hs=await pg.evaluate("()=>[...document.body.children].map(d=>d.getBoundingClientRect().height)")
        await pg.set_content(f"<html><body style='margin:0;font-family:Inter,sans-serif'><div style='width: 714px; display: flex; flex-direction: column; gap: 10px'>{first_extra}</div></body></html>")
        h0=await pg.evaluate("()=>document.body.firstElementChild.getBoundingClientRect().height")
        await b.close(); return hs,h0
async def _over(files):
    import pathlib
    out=False
    async with async_playwright() as p:
        b=await p.chromium.launch(channel="chrome"); pg=await b.new_page(viewport={"width":794,"height":1123})
        for fn in files:
            h=open("project/"+fn).read(); body=re.sub(r"<helmet>.*?</helmet>","",re.search(r"<x-dc>(.*)</x-dc>",h,re.S).group(1),flags=re.S)
            await pg.set_content(f"<html><body style='margin:0'>{body}</body></html>")
            if await pg.evaluate("()=>[...document.querySelectorAll('.qb')].some(q=>q.scrollHeight>q.clientHeight+2)"): out=True
        await b.close()
    return out
def build(T,slug,AVAIL=1123-36-28-20-26-24-48,target=7,maxsp=90):
    tries=0
    while True:
        r=_build(T,slug,AVAIL,target,maxsp)
        if not asyncio.run(_over(r[0][:-1])): return r
        tries+=1
        if tries%3: AVAIL-=15
        else: maxsp=SP
        _MEAS.clear()
def _build(T,slug,AVAIL,target,maxsp):
    global SP
    best=None
    for sp in range(16,maxsp,4):
        SP=sp; r=_pack(T,AVAIL)
        if len(r[0])<=target: best=(sp,r)
        else: break
    SP,(pages,names)=best[0],best[1]
    cap=AVAIL
    while True:
        r=_pack(T,cap-10)
        if len(r[0])>target: break
        cap-=10; pages,names=r
    return _write(T,slug,pages,names)
_MEAS={}
def _pack(T,AVAIL):
    names=T['names']; items=[]; n=0
    LVL=["Good","Great","Killer"]
    assert sum(p['marks'] for q in T['qs'] for p in q['parts'])==T.get('total',80), (T['title'],sum(p['marks'] for q in T['qs'] for p in q['parts']))
    lv=[LVL.index(q['level']) for q in T['qs']]; assert lv==sorted(lv), (T['title'],"levels out of order")
    cnt={l:lv.count(i) for i,l in enumerate(LVL)}; start={}; c=0
    for l in LVL: start[l]=c; c+=cnt[l]
    for q in T['qs']:
        l=q['level']
        if n==start[l] and cnt[l]: items.append(("sec",section(l,f"{start[l]+1} to {start[l]+cnt[l]}" if cnt[l]>1 else f"{start[l]+1}",0)))
        n+=1; items.append(("q",n,q))
    meas=[x[1] if x[0]=="sec" else qhtml(x[1],x[2],names) for x in items]
    key=(id(T),SP)
    if key not in _MEAS: _MEAS[key]=asyncio.run(measure(meas,cover(T)))
    hs,h0=_MEAS[key]
    pages=[[]]; used=h0+10; cap=AVAIL
    for it,h in zip(items,hs):
        if used+h+10>cap and pages[-1] and not (pages[-1][-1][0]=="sec"):
            pages.append([]); used=0
        elif used+h+10>cap and pages[-1] and pages[-1][-1][0]=="sec":
            sec=pages[-1].pop(); pages.append([sec]); used=hs[items.index(sec)]+10
        pages[-1].append(it); used+=h+10
    return pages,names
def _write(T,slug,pages,names):
    npg=len(pages)+1
    files=[]
    for i,pg in enumerate(pages):
        body=(cover(T) if i==0 else pagehead(T,i+1,npg))
        body+=f'<div style="flex: 1; display: flex; flex-direction: column; gap: 10px; min-height: 0">'+"".join(x[1] if x[0]=="sec" else qhtml(x[1],x[2],names,"page") for x in pg)+'</div>'
        body+=foot("Turn over" if i<len(pages)-1 else "Now mark it and fill in the back page")
        f=f"{slug}-p{i+1}.dc.html"; open("project/"+f,"w").write(HEAD.format(title=f"{T['title']} p{i+1}").replace("gap: 14px","gap: 10px")+body+TAIL); files.append(f)
    files.append(tracker(T,slug,npg)); ms=markscheme(T,slug)
    return files,ms,[len(p) for p in pages]
def tracker(T,slug,npg):
    names=T['names']; rows=""
    order=[]
    for i,q in enumerate(T['qs']):
        if q['topic'] not in order: order.append(q['topic'])
    nrow=len(order); RH=56 if nrow<=10 else max(34,int(600/nrow)) if nrow<=13 else max(32,int((640 if nrow>=17 else 700)/nrow))
    for t in order:
        qs={q['level']:(i+1,sum(p['marks'] for p in q['parts'])) for i,q in enumerate(T['qs']) if q['topic']==t}
        tot=sum(m for _,m in qs.values()); no,short=names[t]
        def cell(lv):
            if lv in qs: return f'<td style="padding: 4px; text-align: center; border-left: 1px solid #E4E2DA"><span style="font-size: 11px; color: #4A4E57">Q{qs[lv][0]}</span><br><span style="font-size: 13px; white-space: nowrap">___ / {qs[lv][1]}</span></td>'
            g=T.get('sg',{}).get(t,{}).get(lv); gn=T.get('gnum')
            mo=T.get("medal_of"); txt=((mo(g) if mo else f"Grade {g}")+(": not needed yet" if (g and gn and g>gn) else (": in earlier tests" if g else ""))) if g else ""
            return f'<td style="padding: 4px; text-align: center; border-left: 1px solid #E4E2DA; background: repeating-linear-gradient(135deg, #EFEDE6, #EFEDE6 5px, #E4E1D7 5px, #E4E1D7 10px); font-size: 10.5px; line-height: 1.25; color: #4A4E57">{txt}</td>'
        opts=["Skip it"]+[l for l in ("Killer","Great","Good") if l in qs]
        circ="".join(f'<span style="border: 1.3px solid #16181D; border-radius: 10px; padding: 0 6px; font-size: 10.5px; white-space: nowrap">{w}</span>' for w in opts)
        rows+=(f'<tr style="border-bottom: 1px solid #C9C6BA; height: {RH}px"><td style="padding: 4px 6px; font-family: \'Space Grotesk\', sans-serif; font-size: 18px; font-weight: 700; text-align: center">{no}</td>'
               f'<td style="padding: 4px 6px; font-size: 12.5px">{T["full"][t]}</td>'+cell("Good")+cell("Great")+cell("Killer")+
               f'<td style="padding: 4px; text-align: center; border-left: 1px solid #E4E2DA; font-size: 13px; font-weight: 700; white-space: nowrap">___ / {tot}</td>'
               f'<td style="padding: 4px 6px; border-left: 1px solid #E4E2DA"><div style="display: flex; gap: 4px; flex-wrap: wrap">{circ}</div></td></tr>')
    th=('<tr style="border-bottom: 2px solid #16181D; font-size: 11.5px"><th style="padding: 4px">No.</th><th style="text-align: left; padding: 4px 6px">Worksheet</th>'
        f'<th style="color: {COL["Good"]}">Good</th><th style="color: {COL["Great"]}">Great</th><th style="color: {COL["Killer"]}">Killer</th><th>Total</th><th style="text-align: left; padding: 4px 6px">Start the worksheet at (circle)</th></tr>')
    if nrow>=14:
        rows=rows.replace('font-size: 12.5px','font-size: 11.5px').replace('font-size: 13px','font-size: 12px').replace('font-size: 10.5px','font-size: 9.5px').replace('font-size: 18px','font-size: 16px').replace('padding: 0 6px; font-size: 9.5px','padding: 0 5px; font-size: 9.5px')
    rule=('<div style="display: flex; gap: 12px"><div style="flex: 1; border: 2px solid #16181D; border-radius: 8px; padding: 8px 12px; font-size: 12px; line-height: 1.45">'
          '<p style="margin: 0 0 3px; font-family: \'Space Grotesk\', sans-serif; font-size: 15px; font-weight: 700">Where do I start on each worksheet?</p>'
          '<b>Full marks:</b> skip it for now. Colour it green on your revision tracker.<br><b>Only lost Killer marks:</b> start at the Killer questions.<br><b>Lost Great marks:</b> start at Great.<br><b>Lost Good marks:</b> start at Good. That is fine: everyone starts somewhere.<br><b>Grey boxes:</b> that part of the worksheet belongs to a later medal test. Stop before it for now.</div>'
          '<div style="flex: 0.8; border: 2px solid #7A1C16; background: #F8ECEA; border-radius: 8px; padding: 8px 12px; font-size: 12px; line-height: 1.45">'
          '<p style="margin: 0 0 3px; font-family: \'Space Grotesk\', sans-serif; font-size: 15px; font-weight: 700; color: #7A1C16">Remember</p>'
          'This test only checks a few questions per topic, so it is a quick guide, not a verdict. A topic you skipped might still need a quick look before the exam. '
          'Most students find they only need some of these worksheets, not all of them.</div></div>')
    if nrow>=17:
        rows=re.sub(r'</span><br>(<span style="font-size: 1[23]px; white-space: nowrap">)',r'</span>&nbsp; \1',rows)
        rows=rows.replace(': in earlier tests',': earlier test').replace(': not needed yet',': not yet').replace('<td style="padding: 4px; text-align: center; border-left','<td style="padding: 2px 4px; text-align: center; border-left')
    if nrow>=14: rule=rule.replace('font-size: 12px; line-height: 1.45','font-size: 11px; line-height: 1.35').replace('padding: 8px 12px','padding: 6px 10px')
    body=(f'<header style="border-bottom: 3px solid #16181D; padding-bottom: 8px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">{T["tier"]} · {T["no"]} diagnostic test · page {npg} of {npg}</p>'
          f'<h1 style="margin: 3px 0 0; font-family: \'Space Grotesk\', sans-serif; font-size: 28px; font-weight: 700">My results tracker</h1></header>'
          '<p style="margin: 0; font-size: 12.5px; line-height: 1.45">Mark your test with the mark scheme. For each topic, write your score for each question, then circle where to start on that worksheet. Worksheet numbers match your revision pack.</p>'
          f'<table style="border-collapse: collapse; width: 100%">{th}{rows}</table>'+rule
          +('' if nrow>=11 else '<div style="border: 1.5px dashed #9A968A; border-radius: 8px; padding: 8px 12px; display: flex; flex-direction: column; gap: 8px"><p style="margin: 0; font-size: 13px; font-weight: 700">The worksheets I need to do, most important first:</p>'
          '<div style="border-bottom: 1px solid #9A968A; height: 22px"></div><div style="border-bottom: 1px solid #9A968A; height: 22px"></div></div>')
          +'<div style="flex: 1"></div>'+foot("Copy your colours onto your revision tracker"))
    f=f"{slug}-p{npg}.dc.html"; open("project/"+f,"w").write(HEAD.format(title=f"{T['title']} results").replace("gap: 14px","gap: 10px")+body+TAIL); return f
def markscheme(T,slug):
    names=T['names']; rows=""
    for i,q in enumerate(T['qs']):
        no,short=names[q['topic']]; lab="abcdefgh"
        for j,p in enumerate(q['parts']):
            rows+=(f'<tr style="border-bottom: 1px solid #E4E2DA; vertical-align: top"><td style="padding: 3px 6px; font-weight: 700; white-space: nowrap">{i+1}{"("+lab[j]+")" if len(q["parts"])>1 else ""}</td>'
                   f'<td style="padding: 3px 6px; white-space: nowrap; color: {COL[q["level"]]}; font-weight: 600">{no}</td><td style="padding: 3px 6px"><b>{p["answer"]}</b>'+(f'<br><span style="color: #4A4E57">{p["guide"]}</span>' if p.get("guide") else "")+
                   f'</td><td style="padding: 3px 6px; text-align: center">{p["marks"]}</td></tr>')
    th='<tr style="border-bottom: 2px solid #16181D"><th style="padding: 3px 6px; text-align: left">Q</th><th style="padding: 3px 6px">Topic</th><th style="padding: 3px 6px; text-align: left">Answer and marking guidance</th><th style="padding: 3px 6px">Marks</th></tr>'
    allrows=rows.split("</tr>")[:-1]; half=(len(allrows)+1)//2
    files=[]
    for k,chunk in enumerate((allrows[:half],allrows[half:])):
        body=(f'<header style="border-bottom: 3px solid #16181D; padding-bottom: 8px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">Mark scheme · {T["tier"]} · {T["no"]} diagnostic test · page {k+1} of 2</p>'
              f'<h1 style="margin: 3px 0 0; font-family: \'Space Grotesk\', sans-serif; font-size: 26px; font-weight: 700">{T["title"]} · mark scheme</h1></header>'
              +('<p style="margin: 0; font-size: 12px; color: #4A4E57">M = method mark, A = accuracy mark. Give method marks for correct working even if the final answer is wrong. "oe" means "or equivalent".</p>' if k==0 else "")
              +f'<table style="border-collapse: collapse; width: 100%; font-size: 12px; line-height: 1.35">{th}{"</tr>".join(chunk)}</tr></table><div style="flex: 1"></div>'+foot("Mark scheme"))
        f=f"{slug}-ms{k+1}.dc.html"; open("project/"+f,"w").write(HEAD.format(title=f"{T['title']} mark scheme").replace("gap: 14px","gap: 10px")+body+TAIL); files.append(f)
    return files
