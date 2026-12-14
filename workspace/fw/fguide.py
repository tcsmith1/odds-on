"""Foundation 'Where do I start?' page: same method as Higher. For each grade, take sheets at or below that
Maths Genie grade in rank order (never splitting a shared rank) until every one of the 15 past sittings had at
least the grade boundary in marks on the chosen sheets."""
import json, html as H, sys
sys.path.insert(0,'/home/claude/fpos')
BOUND={3:118,4:159,5:188}   # mean of June 2023, 2024, 2025 AQA boundaries, rounded up
SWAP=[('f-functions','f-rearr')]   # agreed swap: easier sheet in, harder sheet to Extra, only if every boundary still holds
def tiers():
    from fmg import MG
    Q=json.load(open('/home/claude/fpos/fquestions.json')); R=[r for r in json.load(open('/home/claude/fpos/frank.json')) if r['part']!='OUT']
    keep={r['sheet'] for r in R}; sits=sorted({q['sit'] for q in Q})
    def cov(S): return sorted(sum(q['marks'] for q in Q if q['sit']==s and set(q['sheets'])&S) for s in sits)
    chosen=set(); tl={}
    for g in (3,4,5):
        pool=[r for r in R if MG[r['sheet']]<=g and r['sheet'] not in chosen]; added=[]
        for rk in sorted({r['rank'] for r in pool}):
            if cov(chosen)[0]>=BOUND[g]: break
            for r in pool:
                if r['rank']==rk: chosen.add(r['sheet']); added.append(r)
        tl[g]=added
    tl[6]=[r for r in R if r['sheet'] not in chosen]
    by={r['sheet']:r for r in R}
    for a,b in SWAP:
        ga=[g for g in tl if a in [r['sheet'] for r in tl[g]]][0]; gb=[g for g in tl if b in [r['sheet'] for r in tl[g]]][0]
        if ga>gb:
            t2={g:list(v) for g,v in tl.items()}; t2[gb]=[r for r in t2[gb] if r['sheet']!=b]+[by[a]]; t2[ga]=[r for r in t2[ga] if r['sheet']!=a]+[by[b]]
            ok=all(cov({r['sheet'] for h in t2 if h<=g for r in t2[h]})[0]>=BOUND[g] for g in (3,4,5))
            if ok: tl=t2
            print("swap",a,b,"applied" if ok else "REFUSED: a boundary would fail")
    out=[]
    for g in (3,4,5,6):
        tl[g].sort(key=lambda r:r['rank']); v=cov({r['sheet'] for h in tl if h<=g for r in tl[h]}); out.append((g,BOUND.get(g),tl[g],v[0],v[7]))
    unc=sorted(240-sum(q['marks'] for q in Q if q['sit']==s and set(q['sheets'])&keep) for s in sits)
    return out,R,unc,MG
def page(title_of):
    T,R,unc,MG=tiers(); import fassemble_p1; P1=fassemble_p1.P1
    COL={3:"#1B7A3A",4:"#2F6E3B",5:"#A35F00",6:"#4A4E57"}
    rows=""; p1n={}
    for g,b,added,worst,med in T:
        p1n[g]=[r['rank'] for r in added if r['sheet'] in P1]
        items=", ".join(f"<b>{r['rank']}</b> {H.escape(title_of(r['sheet']))}" for r in added)
        if g==6:
            lab="Extra"; bl="all sheets"
            stat=f"The rest of the pack: more marks banked on top of your 5. With every sheet, each past sitting had at least <b>{worst}</b> marks on your sheets (typically {med})."
            add="Then these"
        else:
            lab=str(g); bl=f"{b}/240"
            stat=f"With the sheets above, every one of the 15 sittings had at least <b>{worst}</b> marks on your sheets (boundary {b}); a typical sitting had {med}, so you could drop about {med-b} marks and still reach a {g}."
            add="Start with these" if g==3 else "Add these"
        rows+=(f'<div style="display: flex; gap: 12px; border-top: 1px solid #E4E2DA; padding-top: 12px; padding-bottom: 4px">'
               f'<div style="flex-shrink: 0; width: 66px; text-align: center"><p style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: {34 if g<6 else 22}px; line-height: 1; font-weight: 700; color: {COL[g]}">{lab}</p><p style="margin: 2px 0 0; font-size: 10.5px; color: #4A4E57">{bl}</p></div>'
               f'<div style="display: flex; flex-direction: column; gap: 3px; min-width: 0"><p style="margin: 0; font-size: 14px; font-weight: 700">{add} {len(added)} sheets</p>'
               f'<p style="margin: 0; font-size: 12.5px; line-height: 1.45; color: #2B2E35">{items}</p>'
               f'<p style="margin: 0; font-size: 12px; line-height: 1.4; color: #4A4E57">{stat}</p></div></div>')
    def lst(v): return ", ".join(map(str,v[:-1]))+" and "+str(v[-1]) if len(v)>1 else str(v[0])
    p1txt=f"do the Paper 1 priority sheets ({lst(sorted(r['rank'] for r in R if r['sheet'] in P1))}). They are the most likely topics to come up on Paper 1."
    return f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 34px 40px 26px; background: #FFFFFF; color: #16181D; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 11px">
<header style="border-bottom: 3px solid #16181D; padding-bottom: 10px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">AQA 8300 Foundation revision pack</p><h1 style="margin: 4px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 30px; line-height: 1.05; font-weight: 700">Where do I start? Revising for your target grade</h1></header>
<p style="margin: 0; font-size: 12px; line-height: 1.4; color: #2B2E35">Each grade's list only uses topics at or below that grade (grades from Maths Genie), most frequent first. It stops once, in all 15 past sittings (June 2017 to June 2025, all 3 papers, 240 marks), the questions on your sheets were worth at least the grade boundary, <b>even in the least lucky sitting</b>. Numbers are the sheet numbers in this pack. Boundaries change every year; these are the average of June 2023, 2024 and 2025, rounded up: 3 = 118, 4 = 159 and 5 = 188 out of 240.</p>
<p style="margin: 0; font-size: 12px; line-height: 1.4; color: #2B2E35"><b>The good news:</b> if you can do everything on your grade's sheets, that alone would have been enough for at least that grade in every past sitting. You will pick up marks on other topics too, so you will probably do better. A 3 is a base to build on: get it secure, then push on to a 4 and a 5.</p>
<div style="border: 2px solid #9A3412; background: #FDEDE7; border-radius: 8px; padding: 6px 12px"><p style="margin: 0; font-size: 12px; color: #2B2E35"><b style="color: #9A3412">★★★★★ Before anything else:</b> {p1txt}</p></div>
{rows}
<div style="border: 2px solid #16181D; border-radius: 8px; padding: 7px 12px; display: flex; flex-direction: column; gap: 2px; margin-top: 2px"><p style="margin: 0; font-size: 12.5px; font-weight: 700">Swaps are fine: this is a guide, not a rulebook</p><p style="margin: 0; font-size: 11.5px; line-height: 1.35; color: #2B2E35">If a sheet further down looks easier for you to learn, for example Frequency trees before Index laws, go for it. These lists just give you a rough idea of how to build up your revision.</p></div>
<div style="border: 2px solid #7A1C16; background: #F8ECEA; border-radius: 8px; padding: 7px 12px; display: flex; flex-direction: column; gap: 2px"><p style="margin: 0; font-size: 12.5px; font-weight: 700; color: #7A1C16">Want even more?</p><p style="margin: 0; font-size: 11.5px; line-height: 1.35; color: #2B2E35">Mr Smith is making a <b>best of the rest</b> revision tool with the topics that are not in these documents, if you want to be super prepared.</p></div>
<p style="margin: 0; font-size: 10.5px; line-height: 1.35; color: #4A4E57">How to read this: "covered" means the question's topic is on one of the sheets. You still have to get the marks, so the spare marks are your margin for error. A question that needs two topics counts once either sheet is revised.</p>
<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>Computed from all 1,275 questions on the 45 Foundation papers, June 2017 to June 2025</span><span>Where do I start?</span></footer></div>'''
if __name__=="__main__":
    T,R,unc,MG=tiers()
    for g,b,a,w,m in T: print(g,b,len(a),w,m,[r['rank'] for r in a])
    print(unc)
