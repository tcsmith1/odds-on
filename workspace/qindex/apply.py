import sys
tier=sys.argv[1]
fix={}
for l in open(f'fix_{tier}.txt'):
    l=l.strip()
    if not l or l.startswith('#'): continue
    k,v=l.split('='); assert k not in fix,k; fix[k]=v.strip()
rows=[];seen=set()
for l in open(f'draft_{tier}.txt'):
    p,q,mk,top,codes=l.rstrip('\n').split('|'); k=f'{p}|{q}'; seen.add(k)
    c=fix.get(k,codes)
    rows.append((p,q,mk,top,c))
bad=[k for k in fix if k not in seen]; assert not bad,bad
left=[r for r in rows if r[4]=='' or '?' in r[4]]
print(len(rows),'rows; still blank/unknown:',len(left))
for r in left: print('|'.join(r))
with open(f'tags_{tier}.txt','w') as f:
    for r in rows: f.write('|'.join(r)+'\n')
