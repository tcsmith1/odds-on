import json, sys
src=open('/home/claude/ws6/gen.py').read(); exec(src.split("boards={}")[0])
exec(open('/home/claude/ws6/content3.py').read())
FS=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
def band2(level,instr,qs,start,grow,cols,ans=False,fs=15):
    c=COL[level]
    cells="".join(f'<div style="display: flex; gap: 8px; align-items: flex-start; {"border-top: 1px solid #E4E2DA; padding-top: 6px" if not ans else "padding-top: 2px"}"><p style="margin: 0; font-size: {fs}px; font-weight: 700; min-width: 26px">{start+i}.</p><div style="margin: 0; font-size: {fs}px; line-height: 1.4">{q}</div></div>' for i,q in enumerate(qs))
    rows=-(-len(qs)//cols)
    return (f'<section style="display: flex; flex-direction: column; gap: 5px; flex: {grow}">'
            f'<div style="display: flex; align-items: baseline; gap: 12px"><h2 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 22px; font-weight: 700; color: {c}; text-decoration: underline; text-underline-offset: 4px">{level}</h2>'
            f'<p style="margin: 0; font-size: 13px; color: #4A4E57">{instr}</p></div>'
            f'<div style="flex: 1; display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); grid-template-rows: repeat({rows}, auto); align-content: space-between; column-gap: 22px; row-gap: 4px">{cells}</div></section>')
for slug in (sys.argv[2].split(',') if len(sys.argv)>2 else W):
    w=W[slug]
    fs=FS.get(slug,14); g,r,k=w['cols']; n1=len(w['G']); n2=len(w['R'])
    rg=-(-n1//g); rr=-(-n2//r); rk=-(-len(w['K'])//k)
    q=(HEAD.format(title=w['title'])+header("6★ crossover worksheet",w['title'],"Name ____________________")
       +band2("Good",w['ins'][0],w['G'],1,rg*(2.4 if slug in('angles','area') else 1),g,fs=fs)+band2("Great",w['ins'][1],w['R'],n1+1,rr*(2.0 if slug=='angles' else 1.3),r,fs=fs)+band2("Killer",w['ins'][2],w['K'],n1+n2+1,rk*1.6,k,fs=fs)+footer("Answers on a separate sheet")+TAIL)
    a=(HEAD.format(title=w['title']+" – answers")+header("Answers · 6★ crossover worksheet",w['title'],"")
       +band2("Good","",w['GA'],1,0,g,True,13.5)+band2("Great","",w['RA'],n1+1,0,r,True,13.5)+band2("Killer","",w['KA'],n1+n2+1,0,k,True,13.5)+'<div style="flex: 1"></div>'+footer("Answer sheet")+TAIL)
    open(f"project/{slug}.dc.html","w").write(q); open(f"project/{slug}-answers.dc.html","w").write(a)
print("ok")
