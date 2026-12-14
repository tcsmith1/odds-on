import html as H, sys, re
sys.path.insert(0,'/home/claude/gmap'); from lists import build
COL={3:"#1B7A3A",4:"#2F6E3B",5:"#1B7A3A",6:"#2F6E3B",7:"#A35F00",8:"#B3261E"}
def lab2(n):
    if all(x.endswith(" 2") for x in n) and len(n)==3: return "page 2"
    return " and ".join(x.replace(" 2"," (page 2)") for x in n)
def page(tier,title_of,p1ranks,nq):
    L,rank,core=build(tier); top=max(L); lo=min(L)
    tname="Higher" if tier=="H" else "Foundation"
    from lists import secs
    def it(s,extra="",g=None):
        if g is not None and not extra:
            S=secs(tier,s); ok=[n for n,x in S if x<=g]
            if len(ok)<len(S):
                p1=[n for n,_ in S if not n.endswith(" 2")]; p2=[n for n,_ in S if n.endswith(" 2")]
                if p2 and set(ok)==set(p1): extra=" (page 1)"
                else:
                    nm=[]; [nm.append(re.sub(r" \d$","",n)) for n in ok if re.sub(r" \d$","",n) not in nm]
                    extra=" ("+(" and ".join(nm) if len(nm)<=2 else ", ".join(nm))+")"
        return f"<b>{rank[s]}</b> {H.escape(title_of(s))}{extra}"
    rows=""
    bounds=", ".join(f"{g} = {d['bound']}" for g,d in L.items() if d['bound'])+(", 9 = 218" if tier=="H" else "")
    for g,d in L.items():
        lab=("8 &amp; 9" if (tier=="H" and g==8) else str(g))
        blocks=""
        if g==lo:
            A=[s for s in d['topics'] if rank[s]<=30]; B=[s for s in d['topics'] if rank[s]>30]
            blocks+=f'<p style="margin: 0; font-size: 11px; line-height: 1.35"><b style="color: {COL[g]}">Part A, the big hitters ({len(A)}):</b> {", ".join(it(s,g=g) for s in A)}</p>'
            if B: blocks+=f'<p style="margin: 0; font-size: 11px; line-height: 1.35"><b style="color: {COL[g]}">Part B, quick wins ({len(B)}):</b> {", ".join(it(s,g=g) for s in B)}</p>'
            nxt=[x for x in L if x>g][0]
            stat=(f"These topics carried <b>{d['typical']}</b> marks on a typical past exam series (never fewer than {d['worst']}). You need about {d['bound']} for a {g}, and {L[nxt]['bound']} for a {nxt}. "
                  f"So don't panic if you can't do everything: you could drop over {d['typical']-d['bound']} of those marks and still get a {g}. Be as thorough as you can, and work from the top of the list, because it comes up most.")
            head=f"Start here: {len(d['topics'])} topics"
        else:
            if d['topics']: blocks+=f'<p style="margin: 0; font-size: 11px; line-height: 1.35"><b style="color: {COL[g]}">New topics ({len(d["topics"])}):</b> {", ".join(it(s,g=g) for s in d["topics"])}</p>'
            if d['stretch']: blocks+=f'<p style="margin: 0; font-size: 11px; line-height: 1.35"><b style="color: {COL[g]}">Harder parts of earlier topics:</b> {", ".join(it(s," ("+lab2(n)+")") for s,n in d["stretch"])}</p>'
            stat=(f"With everything up to here, your topics carried <b>{d['typical']}</b> marks on a typical series (never fewer than {d['worst']}); a {g} needs about {d['bound']}." if d['bound'] else "")
            if tier=="H" and g==top: stat=f"Everything in the pack. Your topics carried <b>{d['typical']}</b> marks on a typical series (never fewer than {d['worst']}); an 8 needs about 190 and a 9 about 218, so a 9 means getting nearly everything right, harder parts included."
            head="Then add"
        rows+=(f'<div style="display: flex; gap: 12px; border-top: 1px solid #E4E2DA; padding-top: 6px">'
               f'<div style="flex-shrink: 0; width: 60px; text-align: center"><p style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: {32 if len(lab)<3 else 24}px; line-height: 1; font-weight: 700; color: {COL[g]}">{lab}</p><p style="margin: 2px 0 0; font-size: 10px; color: #4A4E57">grade</p></div>'
               f'<div style="display: flex; flex-direction: column; gap: 3px; min-width: 0"><p style="margin: 0; font-size: 12.5px; font-weight: 700">{head}</p>{blocks}'
               f'<p style="margin: 0; font-size: 11px; line-height: 1.35; color: #4A4E57">{stat}</p></div></div>')
    p1=", ".join(map(str,p1ranks[:-1]))+" and "+str(p1ranks[-1])
    other="If you are aiming for a 4, the Foundation pack is the better place to start. " if tier=="H" else ""
    return f'''<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 34px 40px 26px; background: #FFFFFF; color: #16181D; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 7px">
<header style="border-bottom: 3px solid #16181D; padding-bottom: 10px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">AQA 8300 {tname} revision pack</p><h1 style="margin: 4px 0 0; font-family: 'Space Grotesk', sans-serif; font-size: 30px; line-height: 1.05; font-weight: 700">Where do I start? Revising for your target grade</h1></header>
<p style="margin: 0; font-size: 11.5px; line-height: 1.4; color: #2B2E35">Every topic sits in the list for the grade of its main skill, with the topics that come up most first. Grades come from Maths Genie's graded topic list{", checked against 1st Class Maths' AQA list" if tier=="H" else ""}. Where only part of a topic is at that grade, the sections you need are shown in brackets, e.g. (Good and Great). The harder part comes back in a later grade's list, and the worksheets mark those questions with a grade badge such as <span style="display: inline-block; font-size: 9.5px; font-weight: 700; color: #FFFFFF; background: #7A4FB5; border-radius: 3px; padding: 0 4px">Grade {7 if tier=="H" else 5}</span>. If that grade is above your target, you can skip those questions. {other}Numbers are the sheet numbers in this pack.</p>
<div style="border: 2px solid #9A3412; background: #FDEDE7; border-radius: 8px; padding: 5px 12px"><p style="margin: 0; font-size: 11.5px; color: #2B2E35"><b style="color: #9A3412">★★★★★ Before anything else:</b> do the Paper 1 priority sheets ({p1}). They are the most likely topics to come up on Paper 1.</p></div>
{rows}
<div style="border: 2px solid #16181D; border-radius: 8px; padding: 6px 12px; display: flex; flex-direction: column; gap: 2px"><p style="margin: 0; font-size: 12px; font-weight: 700">Not sure where you are? Take the diagnostic tests</p><p style="margin: 0; font-size: 11px; line-height: 1.35; color: #2B2E35">{"Climb the medal ladder: Gold 1–4, Platinum, Diamond, Elite. Each tests every topic only up to its level," if tier=="H" else "Climb the medal ladder: Bronze 1–3, Silver 1–2, Gold. Each tests every topic only up to its level,"} and the tracker on the back tells you which worksheet section to start at. Swaps are fine: this is a guide, not a rulebook.</p></div>
<p style="margin: 0; font-size: 10px; line-height: 1.35; color: #4A4E57">How to read the numbers: a question counts towards a topic if the topic is on one of your sheets, including any harder parts, so treat the spare marks as your margin for error. Boundaries change every year; these are the average of June 2023, 2024 and 2025, rounded up, out of 240: {bounds}.</p>
<footer style="margin-top: auto; display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>Computed from all {nq} questions on the 45 {tname} papers, June 2017 to June 2025</span><span>Where do I start?</span></footer></div>'''
