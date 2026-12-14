import re,html,os,json
def secq(paths):
    t="".join(open(p).read() for p in paths if os.path.exists(p))
    parts=re.split(r'<h2[^>]*>(Good|Great|Killer)</h2>',t); out=[]
    for i in range(1,len(parts),2):
        b=re.sub(r'<span data-fs="1".*?</span></span>','',parts[i+1],flags=re.S)
        b=re.sub(r'<svg.*?</svg>',' [fig] ',b,flags=re.S)
        b=re.sub(r'<sup[^>]*>(.*?)</sup>',r'^(\1)',b,flags=re.S)
        # stacked fractions: Fr components -> (a)/(b) best effort
        b=html.unescape(re.sub(r'<[^>]+>',' ',b)); b=re.sub(r'\s+',' ',b)
        b=re.sub(r'No\. \d+ of the .*','',b)
        m=re.search(r'Sparx( U\d+)+',b); head=b[:m.end()] if m else ""; body=b[m.end():] if m else b
        qs=re.split(r'(?:(?<=\s)|^)(\d{1,2})\. ',body); Q={}
        for k in range(1,len(qs),2): Q[int(qs[k])]=qs[k+1].strip()
        out.append((parts[i],head.strip(),body[:0],Q))
    return out
