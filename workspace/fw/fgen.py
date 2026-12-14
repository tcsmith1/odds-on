import sys, importlib, json
sys.path.insert(0,'/home/claude/fw')
from genh import HEAD, TAIL, header, footer, band
def build(slug,w):
    fs=w.get('fs',13.5); afs=w.get('afs',12.5)
    pages=w['pages']; n=1; html_pages=[]; allb=[]
    for pi,pg in enumerate(pages):
        body=""
        for b in pg:
            q=b['q']; cols=b.get('cols',4); rows=-(-len(q)//cols)
            body+=band(b['lv'],b.get('ins',''),q,n,b.get('grow',1)*rows,cols,fs=b.get('fs',fs),pre=b.get('pre'),prew=b.get('prew',200),split=b.get('split'),cols2=b.get('cols2'),codes=b.get('codes'))
            allb.append((b,n)); n+=len(q)
        last=pi==len(pages)-1
        h=(HEAD.format(title=w['title']+(f" (page {pi+1})" if len(pages)>1 else ""))+header("Foundation key topic worksheet"+(f" · page {pi+1} of {len(pages)}" if len(pages)>1 else ""),w['title'],"Name ____________________")
           +body+footer("Answers on a separate sheet" if last else "Continued on page 2")+TAIL)
        open(f"project/{slug}{'' if pi==0 else '-p2'}.dc.html","w").write(h)
    ab="".join(band(b['lv'],"",b['a'],st,0,b.get('acols',b.get('cols',4)),True,b.get('afs',afs)) for b,st in allb)
    a=(HEAD.format(title=w['title']+" – answers")+header("Answers · Foundation key topic worksheet",w['title'],"")+ab+'<div style="flex: 1"></div>'+footer("Answer sheet")+TAIL)
    open(f"project/{slug}-answers.dc.html","w").write(a)
def B(lv,q,a,ins="",codes=None,cols=4,**k):
    assert len(q)==len(a),(lv,len(q),len(a),q[:2])
    d=dict(lv=lv,q=q,a=a,ins=ins,codes=codes,cols=cols); d.update(k); return d
if __name__=="__main__":
    for mod in sys.argv[1].split(","):
        M=importlib.import_module(mod)
        for slug,w in M.S.items(): build(slug,w); print("built",slug, sum(len(b['q']) for p in w['pages'] for b in p),"qs")
