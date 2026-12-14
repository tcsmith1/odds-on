from helpers import f as Fr
def _idx(L,sub):
    import re
    m=[i for i,x in enumerate(L) if sub in re.sub('<[^>]+>','',x)]; assert len(m)==1,(sub,len(m)); return m[0]
def ins(w,lvl,before,q,a,conv=lambda s:s):
    A={'G':'GA','R':'RA','K':'KA'}[lvl]; i=_idx(w[lvl],before); w[lvl].insert(i,conv(q)); w[A].insert(i,conv(a))
def drop(w,lvl,sub):
    A={'G':'GA','R':'RA','K':'KA'}[lvl]; i=_idx(w[lvl],sub); del w[lvl][i]; del w[A][i]
