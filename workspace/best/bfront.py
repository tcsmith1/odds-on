import importlib, sys
from bgen import HEAD, TAIL, header, footer, papers
def front(tier, mods):
    TN={"F":"Foundation","H":"Higher"}[tier]
    rows=""; nt=0
    for mod in mods:
        M=importlib.import_module(mod)
        for sid,sh in M.S.items():
            ts=[t for p in sh['pages'] for t in p]; nt+=len(ts)
            items=""
            for t in ts:
                n=papers(tier,t['skills'])
                freq=f"{n}/45 papers" if n else "spec topic"
                items+=(f'<div style="display: flex; justify-content: space-between; gap: 8px; font-size: 12px; line-height: 1.5"><span>{t["title"]}</span>'
                        f'<span style="color: #4A4E57; white-space: nowrap">{freq}</span></div>')
            rows+=(f'<div style="display: flex; gap: 14px; border-top: 1px solid #E4E2DA; padding: 6px 0">'
                   f'<p style="margin: 0; width: 34px; flex-shrink: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 20px; font-weight: 700">{sid}</p>'
                   f'<div style="flex: 1; display: flex; flex-direction: column"><p style="margin: 0 0 2px; font-size: 13px; font-weight: 700">{sh["title"]}</p>'
                   f'<div style="display: grid; grid-template-columns: 1fr 1fr; column-gap: 26px">{items}</div></div></div>')
    intro=(f'<p style="margin: 0; font-size: 13px; line-height: 1.45; color: #2B2E35">These {nt} topics are on the {TN} specification but get little or no space in the main pack: each came up on fewer than 12 of the 45 papers from June 2017 to June 2025, and some mostly turn up inside other questions. '
           f'Together they are still worth marks, and any one of them could turn up. Each topic has <b>2 Good</b>, <b>2 Great</b> and <b>2 Killer</b> questions, getting harder as you go, with answers on a separate sheet.</p>'
           f'<div style="border: 2px solid #7A1C16; background: #F8ECEA; border-radius: 8px; padding: 8px 12px; display: flex; flex-direction: column; gap: 3px">'
           f'<p style="margin: 0; font-size: 13px; font-weight: 700; color: #7A1C16">How to use this pack</p>'
           f'<p style="margin: 0; font-size: 12px; line-height: 1.4; color: #2B2E35">Finish the main pack first. Then try the Killer questions on each topic: if you can do them, move on. If not, drop to Great, then Good. '
           f'Topics with the most papers come up most often, so start there. Track your progress on the back of your revision tracker.</p></div>')
    body=header(f"Best of the rest · {TN}","Want even more? Best of the rest","Name ____________________")+intro+f'<div style="display: flex; flex-direction: column">{rows}</div>'+'<div style="flex: 1"></div>'+footer(f"Best of the rest · {TN}","Papers: how many of the 45 papers from 2017 to 2025 it appeared on")
    open(f"project/{tier}0-front.dc.html","w").write(HEAD.format(title=f"Best of the rest – {TN}")+body+TAIL)
if __name__=="__main__":
    front("F",["f1","f2","f3","f4","f5","f6","f7"]); front("H",["h1","h2","h3","h4"])
