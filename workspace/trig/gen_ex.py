import json
def F(n,d): return ("f",n,d)
def line(parts,cls="st"):
    if all(isinstance(p,str) for p in parts): return f'<p class="{cls}">{"".join(parts)}</p>'
    h=f'<div class="srow">'
    for p in parts:
        h+= f'<p class="{cls}">{p}</p>' if isinstance(p,str) else f'<div class="frac"><p class="sfn">{p[1]}</p><p class="sfd">{p[2]}</p></div>'
    return h+'</div>'
def ex(n,lvl,Lvl,question,steps,answer,note):
    s=f'<section id="ex{n}" class="ws"><div class="top"><h2>Example {n}</h2><p class="tag">Exact trig values</p></div>'
    s+=f'<div class="exbody"><h3 class="lvl {lvl}"><u>{Lvl}</u></h3>{line(question,"exq")}<div class="steps">'
    s+="".join(line(st) for st in steps)
    s+=f'</div><div class="ans {lvl}">{line(answer,"st")}</div></div><aside>{note}</aside></section>\n'
    open(f"project/slides/ex{n}.html","w").write(s)
ex(1,"good","Good",["Write down the exact value of cos 0°."],
 [["Use the root trick: for cos, the numbers under the roots count down 4, 3, 2, 1, 0 for 0°, 30°, 45°, 60°, 90°."],
  ["cos 0° =",F("√4","2")],["√4 = 2, so this simplifies:",F("2","2"),"= 1"]],
 ["cos 0° = 1"],"√4 is a whole number, so the fraction simplifies all the way to 1.")
ex(2,"good","Good",["Write down the exact value of cos 30°."],
 [["Root trick again: cos counts down 4, 3, 2, 1, 0, so 30° is the second one."],
  ["cos 30° =",F("√3","2")],["√3 is not a whole number, so there is nothing to simplify. Leave it as it is."]],
 ["cos 30° =",F("√3","2")],"Contrast with example 1: √3 stays as a surd.")
ex(3,"great","Great",["Find the exact value of tan 60°."],
 [["tan = sin ÷ cos"],["sin 60° =",F("√3","2"),"and cos 60° =",F("1","2")],
  ["tan 60° =",F("√3","2"),"÷",F("1","2"),"=",F("√3","2"),"×",F("2","1")],["The 2s cancel, leaving √3."]],
 ["tan 60° = √3"],"Dividing by a fraction: flip and multiply.")
ex(4,"great","Great",["sin x =",F("√2","2"),". Find x, where 0° ≤ x ≤ 90°."],
 [["Write out the sin row from the root trick (it counts up):"],
  ["0°:",F("√0","2"),"30°:",F("√1","2"),"45°:",F("√2","2"),"60°:",F("√3","2"),"90°:",F("√4","2")],
  ["Find",F("√2","2"),"in the row. It sits under 45°."]],
 ["x = 45°"],"Working backwards: find the value in the row, read off the angle.")
ex(5,"killer","Killer",["Write cos 45° + sin 30° in the form a + b√n."],
 [["cos 45° =",F("√2","2"),"and sin 30° =",F("1","2")],
  ["cos 45° + sin 30° =",F("√2","2"),"+",F("1","2")],
  ["Put the part without a root first, and write",F("√2","2"),"as",F("1","2"),"√2"]],
 [F("1","2"),"+",F("1","2"),"√2   (a =",F("1","2"),", b =",F("1","2"),", n = 2)"],"Like Killer question 1.")
ex(6,"killer","Killer",["Write (2 sin 60° + 1)² in the form a + b√n."],
 [["2 sin 60° = 2 ×",F("√3","2"),"= √3, so we need (√3 + 1)²"],
  ["(√3 + 1)(√3 + 1) = √3 × √3 + √3 + √3 + 1"],
  ["√3 × √3 = 3, so this is 3 + 2√3 + 1"]],
 ["4 + 2√3   (a = 4, b = 2, n = 3)"],"Like Killer question 10. Key fact: √3 × √3 = 3.")
css_add='''
.exbody{display:flex;flex-direction:column;gap:30px;flex:1}
.lvl{margin:0;font-family:'Space Grotesk',sans-serif;font-size:56px;font-weight:700}
.lvl.good{color:#1B7A3A}.lvl.great{color:#A35F00}.lvl.killer{color:#B3261E}
.exq{margin:0;font-size:48px;font-weight:600;line-height:1.2;color:#16181D}
.steps{display:flex;flex-direction:column;gap:26px}
.st{margin:0;font-size:38px;line-height:1.25;color:#16181D}
.srow{display:flex;align-items:center;gap:14px;flex-wrap:wrap}
.srow .exq{font-size:48px}
.sfn{margin:0;font-size:32px;line-height:1.1;padding:0 4px 2px 4px;border-bottom:2px solid #16181D;color:#16181D}
.sfd{margin:0;font-size:32px;line-height:1.1;padding-top:2px;color:#16181D}
.ans{margin-top:auto;border:4px solid #16181D;border-radius:14px;padding:18px 28px;align-self:flex-start;background:#FFFFFF}
.ans.good{border-color:#1B7A3A}.ans.great{border-color:#A35F00}.ans.killer{border-color:#B3261E}
'''
c=open("project/deck.css").read()
if ".exbody" not in c: open("project/deck.css","w").write(c+css_add)
d=json.load(open("project/deck.json"))
d["order"]=[f"ex{i}" for i in range(1,7)]+["questions","answers"]; d["cover"]="ex1"
d["sections"]={"s0":{"description":"Six worked examples, two at each level","start":"ex1"},"s1":{"description":"Questions, then answers","start":"questions"}}
json.dump(d,open("project/deck.json","w"))
