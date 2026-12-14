"""'Where do I start?' page. Tiers are computed, not chosen: for each grade, the smallest set of worksheets
(taken in rank order, never splitting a shared rank) whose questions were worth at least the grade boundary
in EVERY one of the 15 past sittings (June 2017 to June 2025, 240 marks each)."""
import json, html as H, re
BOUND={5:95,6:128,7:162,8:190,9:218}   # mean of June 2023, 2024, 2025 AQA boundaries, rounded up
FORCE5={'polygons'}
NOTE={'h-factorise':' (Good and Great sections; a &gt; 1 in Killer is grade 6+)','h-solvequad':' (Good section; a &gt; 1 and the formula in Great are grade 6+)'}
def tiers():
    import sys; sys.path.insert(0,'/home/claude/pos')
    from mg_grades import MG
    Q=json.load(open('/home/claude/pos/questions.json')); R=[r for r in json.load(open('/home/claude/pos/higher_rank.json')) if r['part']!='OUT']
    sits=sorted({q['sit'] for q in Q})
    def cov(S): return sorted(sum(q['marks'] for q in Q if q['sit']==s and set(q['sheets'])&S) for s in sits)
    chosen=set(); out=[]
    for g in (5,6,7):
        pool=[r for r in R if MG[r['sheet']]<=g and r['sheet'] not in chosen]; added=[]
        for rk in sorted({r['rank'] for r in pool}):
            if cov(chosen)[0]>=BOUND[g]: break
            for r in pool:
                if r['rank']==rk: chosen.add(r['sheet']); added.append(r)
        if g==5:
            for r in pool:
                if r['sheet'] in FORCE5 and r['sheet'] not in chosen: chosen.add(r['sheet']); added.append(r)
        v=cov(chosen); out.append((g,BOUND[g],added,v[0],v[7]))
    rest=[r for r in R if r['sheet'] not in chosen]; chosen|={r['sheet'] for r in rest}; v=cov(chosen)
    out.append((8,BOUND[8],rest,v[0],v[7]))
    unc=sorted(240-sum(q['marks'] for q in Q if q['sit']==s and q['sheets']) for s in sits)
    return out,R,(unc[0],unc[-1],v[0],v[-1]),MG
def page(title_of):
    T,R,unc,MG=tiers()
    rk={r['sheet']:r['rank'] for r in R}
    P1L=', '.join(map(str,sorted({r['rank'] for r in R if r['p1']>=13})))
    P1L=P1L.rsplit(', ',1)[0]+' and '+P1L.rsplit(', ',1)[1]
    STATS=f"Histograms (No. {rk['h-histograms']}) and Cumulative frequency &amp; box plots (No. {rk['h-cumfreq']})"
    COL={5:"#1B7A3A",6:"#2F6E3B",7:"#A35F00",8:"#B3261E"}
    rows=""
    for g,b,added,worst,med in T:
        items=", ".join(f"<b>{r['rank']}</b> {H.escape(title_of(r['sheet']))}{NOTE.get(r['sheet'],'') if g==5 else ''}" for r in added)
        lab="8 &amp; 9" if g==8 else str(g); bl="190 / 218" if g==8 else f"{b}/240"
        if g==8:
            stat=f"Everything else in the pack. Know all of this and that is enough for an 8 on its own: every past sitting had at least <b>{worst}</b> marks on these sheets (typically {med}). You will pick up marks on the other topics too, especially if you have been doing past papers alongside this pack, so a 9 is well within reach. Want to be extra sure? See below."
        else:
            stat=f"With the sheets above, every one of the 15 sittings had at least <b>{worst}</b> marks on your sheets (boundary {b}); a typical sitting had {med}, so you could drop about {med-b} marks and still reach a {g}."
        add="Start with these" if g==5 else "Add these"
        rows+=(f'<div style="display: flex; gap: 12px; border-top: 1px solid #E4E2DA; padding-top: 7px">'
               f'<div style="flex-shrink: 0; width: 66px; text-align: center"><p style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: {34 if g<8 else 26}px; line-height: 1; font-weight: 700; color: {COL[g]}">{lab}</p><p style="margin: 2px 0 0; font-size: 10.5px; color: #4A4E57">{bl}</p></div>'
               f'<div style="display: flex; flex-direction: column; gap: 3px; min-width: 0"><p style="margin: 0; font-size: 12.5px; font-weight: 700">{add} {len(added)} sheets</p>'
               f'<p style="margin: 0; font-size: 11px; line-height: 1.35; color: #2B2E35">{items}</p>'
               f'<p style="margin: 0; font-size: 11px; line-height: 1.35; color: #4A4E57">{stat}</p></div></div>')
    return f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 36px 40px 28px; background: #FFFFFF; color: #16181D; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 6px">
<header style="border-bottom: 3px solid #16181D; padding-bottom: 10px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">AQA 8300 Higher revision pack</p><h1 style="margin: 4px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 30px; line-height: 1.05; font-weight: 700">Where do I start? Revising for your target grade</h1></header>
<p style="margin: 0; font-size: 12px; line-height: 1.4; color: #2B2E35">Each grade's list only uses topics at or below that grade (grades from Maths Genie, which groups 8 and 9 together), most frequent first. It stops once, in all 15 past sittings (June 2017 to June 2025, all 3 papers, 240 marks), the questions on your sheets were worth at least the grade boundary, <b>even in the least lucky sitting</b>. Numbers are the sheet numbers in this pack. Boundaries change every year; these are the average of June 2023, 2024 and 2025, rounded up: 5 = 95, 6 = 128, 7 = 162, 8 = 190 and 9 = 218 out of 240. If you are aiming for a 4, the Foundation pack is the better place to start.</p>
<p style="margin: 0; font-size: 12px; line-height: 1.4; color: #2B2E35"><b>The good news:</b> if you can do everything on your grade's sheets, that alone would have been enough for at least that grade in every past sitting. You will pick up marks on other topics too, so you will probably do better.</p>
<div style="border: 2px solid #9A3412; background: #FDEDE7; border-radius: 8px; padding: 6px 12px"><p style="margin: 0; font-size: 12px; color: #2B2E35"><b style="color: #9A3412">★★★★★ Before anything else:</b> do the Paper 1 priority sheets ({P1L}). They are the most likely topics to come up on Paper 1.</p></div>
{rows}
<div style="border: 2px solid #16181D; border-radius: 8px; padding: 7px 12px; display: flex; flex-direction: column; gap: 2px; margin-top: 2px"><p style="margin: 0; font-size: 12.5px; font-weight: 700"><span style="color: #9A3412; letter-spacing: 1px">★★★★★</span> One statistical diagram, every time</p><p style="margin: 0; font-size: 11.5px; line-height: 1.35; color: #2B2E35">A histogram, cumulative frequency or box plot question has come up in all 15 sittings, but rarely more than one of them on the same paper: the examiners take turns. Whatever grade you are aiming for, they are worth revising as a set: {STATS}.</p></div>
<div style="border: 2px solid #16181D; border-radius: 8px; padding: 7px 12px; display: flex; flex-direction: column; gap: 2px"><p style="margin: 0; font-size: 12.5px; font-weight: 700">Swaps are fine: this is a guide, not a rulebook</p><p style="margin: 0; font-size: 11.5px; line-height: 1.35; color: #2B2E35">If you want to revise cumulative frequency and box plots before negative and fractional indices because you think they are easier to learn, go for it. These lists just give you a rough idea of how to build up your revision.</p></div>
<div style="border: 2px solid #7A1C16; background: #F8ECEA; border-radius: 8px; padding: 7px 12px; display: flex; flex-direction: column; gap: 2px"><p style="margin: 0; font-size: 12.5px; font-weight: 700; color: #7A1C16">Want even more?</p><p style="margin: 0; font-size: 11.5px; line-height: 1.35; color: #2B2E35">Mr Smith is making a <b>best of the rest</b> revision tool with the topics that are not in these documents, if you want to be super prepared.</p></div>
<p style="margin: 0; font-size: 10.5px; line-height: 1.35; color: #4A4E57">How to read this: "covered" means the question's topic is on one of the sheets. You still have to get the marks, so the spare marks are your margin for error. A question that needs two topics counts once either sheet is revised.</p>
<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>Computed from all 1,222 questions on the 45 Higher papers, June 2017 to June 2025</span><span>Where do I start?</span></footer></div>'''
