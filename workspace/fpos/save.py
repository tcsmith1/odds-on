import sys,glob
name=sys.argv[1]; txt=sys.stdin.read().strip()
open(name+".txt","w").write(txt+"\n")
for f in sorted(glob.glob("P*.txt")):
    s=sum(int(l.split('|')[1]) for l in open(f) if l.strip())
    if s!=80: print("BAD",f,s)
print(len(glob.glob("P*.txt")),"saved")
