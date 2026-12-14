import json, sys, importlib
sys.path.insert(0,'/home/claude/hw')
COL={"Good":"#1B7A3A","Great":"#A35F00","Killer":"#B3261E"}
HEAD=open('/home/claude/ws6/gen.py').read().split("HEAD='''")[1].split("'''")[0]
TAIL=open('/home/claude/ws6/gen.py').read().split("TAIL='''")[1].split("'''")[0]
def header(kick,title,right):
    return (f'<header style="display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid #16181D; padding-bottom: 10px; gap: 16px">'
            f'<div style="display: flex; flex-direction: column; gap: 4px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">{kick}</p>'
            f'<h1 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 30px; line-height: 1.05; font-weight: 700">{title}</h1></div>'
            f'<p style="margin: 0; font-size: 12px; color: #4A4E57; text-align: right; white-space: nowrap">{right}</p></header>')
def footer(t): return f'<footer style="display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>Higher key topic: assessed in every series, 2017–2026</span><span>{t}</span></footer>'
def cell(q,i,start,fs,ans):
    return f'<div style="display: flex; gap: 8px; align-items: flex-start; {"border-top: 1px solid #E4E2DA; padding-top: 6px" if not ans else "padding-top: 2px"}"><p style="margin: 0; font-size: {fs}px; font-weight: 700; min-width: 26px">{start+i}.</p><div style="margin: 0; font-size: {fs}px; line-height: 1.4; min-width: 0">{q}</div></div>'
def grid(qs,start,cols,fs,ans,flex=1):
    rows=-(-len(qs)//cols)
    return f'<div style="flex: {flex}; display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); grid-template-rows: repeat({rows}, auto); align-content: space-between; column-gap: 20px; row-gap: 4px; min-width: 0">{"".join(cell(q,i,start,fs,ans) for i,q in enumerate(qs))}</div>'
def band(level,instr,qs,start,grow,cols,ans=False,fs=14,pre=None,prew=200,split=None,cols2=None,codes=None):
    c=COL[level]
    if pre and not ans:
        n=split or len(qs)
        top=f'<div style="display: flex; gap: 18px; flex: {-(-n//cols)}"><div style="width: {prew}px; flex-shrink: 0">{pre}</div>{grid(qs[:n],start,cols,fs,ans)}</div>'
        rest=qs[n:]
        body=f'<div style="flex: 1; display: flex; flex-direction: column; gap: 4px">{top}'+(grid(rest,start+n,cols2 or cols,fs,ans,-(-len(rest)//(cols2 or cols))) if rest else '')+'</div>'
    else: body=grid(qs,start,cols,fs,ans)
    return (f'<section style="display: flex; flex-direction: column; gap: 5px; flex: {grow}">'
            f'<div style="display: flex; align-items: baseline; gap: 12px"><h2 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 22px; font-weight: 700; color: {c}; text-decoration: underline; text-underline-offset: 4px">{level}</h2>'
            f'<p style="margin: 0; font-size: 13px; color: #4A4E57; flex: 1">{instr}</p>'+(f'<p style="margin: 0; font-size: 11.5px; font-weight: 600; color: #4A4E57; white-space: nowrap; border: 1px solid #C9C6BA; border-radius: 4px; padding: 1px 6px">Sparx {codes}</p>' if codes else '')+f'</div>{body}</section>')
def build(slug,w):
    fs=w.get('fs',14); g,r,k=w['cols']; n1=len(w['G']); n2=len(w['R']); gr=w.get('grow',(1,1.3,1.6)); pre=w.get('pre',{})
    cd=w.get('codes',(None,None,None))
    rows=lambda n,c:-(-n//c)
    B={'G':lambda:band("Good",w['ins'][0],w['G'],1,rows(n1,g)*gr[0],g,fs=fs,pre=pre.get('G'),prew=w.get('prew',200),split=w.get('split',{}).get('G'),cols2=w.get('cols2',{}).get('G'),codes=cd[0]),
       'R':lambda:band("Great",w['ins'][1],w['R'],n1+1,rows(n2,r)*gr[1],r,fs=fs,pre=pre.get('R'),prew=w.get('prew',200),split=w.get('split',{}).get('R'),cols2=w.get('cols2',{}).get('R'),codes=cd[1]),
       'K':lambda:band("Killer",w['ins'][2],w['K'],n1+n2+1,rows(len(w['K']),k)*gr[2],k,fs=fs,pre=pre.get('K'),prew=w.get('prew',200),split=w.get('split',{}).get('K'),cols2=w.get('cols2',{}).get('K'),codes=cd[2])}
    pages=w.get('pages',[('G','R','K')])
    for pi,pg in enumerate(pages):
        last=pi==len(pages)-1
        q=(HEAD.format(title=w['title']+(f" (page {pi+1})" if len(pages)>1 else ""))
           +header("Higher key topic worksheet"+(f" · page {pi+1} of {len(pages)}" if len(pages)>1 else ""),w['title'],"Name ____________________")
           +"".join(B[x]() for x in pg)+footer("Answers on a separate sheet" if last else "Continued on page 2")+TAIL)
        open(f"project/{slug}{'' if pi==0 else '-p'+str(pi+1)}.dc.html","w").write(q)
    ac=w.get('acols',(g,r,k)); afs=w.get('afs',13.5)
    a=(HEAD.format(title=w['title']+" – answers")+header("Answers · Higher key topic worksheet",w['title'],"")
       +band("Good","",w['GA'],1,0,ac[0],True,afs)+band("Great","",w['RA'],n1+1,0,ac[1],True,afs)+band("Killer","",w['KA'],n1+n2+1,0,ac[2],True,afs)+'<div style="flex: 1"></div>'+footer("Answer sheet")+TAIL)
    open(f"project/{slug}-answers.dc.html","w").write(a)
if __name__=="__main__":
    for mod in sys.argv[1].split(","):
        M=importlib.import_module(mod)
        for slug,w in M.S.items():
            assert len(w['G'])==len(w['GA']) and len(w['R'])==len(w['RA']) and len(w['K'])==len(w['KA']),slug
            build(slug,w); print("built",slug)
