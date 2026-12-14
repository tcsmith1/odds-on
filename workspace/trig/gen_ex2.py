import json
exec(open('gen_ex.py').read().split("def ex(")[0])
Q=[("good","Good",["Write down the exact value of cos 0°."]),
   ("good","Good",["Write down the exact value of cos 30°."]),
   ("great","Great",["Find the exact value of tan 60°."]),
   ("great","Great",["sin x =",F("√2","2"),". Find x, where 0° ≤ x ≤ 90°."]),
   ("killer","Killer",["Write cos 45° + sin 30° in the form a + b√n."]),
   ("killer","Killer",["Write (2 sin 60° + 1)² in the form a + b√n."])]
A=[["cos 0° =",F("√4","2"),"=",F("2","2"),"= 1"],["cos 30° =",F("√3","2")],
   ["tan 60° =",F("√3","2"),"÷",F("1","2"),"= √3"],["x = 45°"],
   [F("√2","2"),"+",F("1","2"),"=",F("1","2"),"+",F("1","2"),"√2"],["(√3 + 1)² = 3 + 2√3 + 1 = 4 + 2√3"]]
for i,(l,L,q) in enumerate(Q,1):
    open(f"project/slides/ex{i}.html","w").write(f'<section id="ex{i}" class="ws"><div class="top"><h2>Example {i}</h2><p class="tag">Exact trig values</p></div><div class="exbody"><h3 class="lvl {l}"><u>{L}</u></h3>{line(q,"exq")}</div></section>\n')
cells="".join(f'<div class="ea"><h3 class="lvl {l}"><u>Example {i} · {L}</u></h3>{line(a,"st")}</div>' for i,((l,L,_),a) in enumerate(zip(Q,A),1))
open("project/slides/exans.html","w").write(f'<section id="exans" class="ws"><div class="top"><h2>Example answers</h2><p class="tag">Exact trig values</p></div><div class="eagrid">{cells}</div></section>\n')
c=open("project/deck.css").read()
if ".eagrid" not in c: open("project/deck.css","w").write(c+"\n.eagrid{display:grid;grid-template-columns:1fr 1fr;gap:40px 64px}\n.ea{display:flex;flex-direction:column;gap:14px}\n.ea .lvl{font-size:40px}\n")
d=json.load(open("project/deck.json"))
d["order"]=[f"ex{i}" for i in range(1,7)]+["exans","questions","answers"]
d["sections"]["s0"]["description"]="Six example questions, two at each level, then their answers"
json.dump(d,open("project/deck.json","w"))
