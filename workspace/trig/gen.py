import json
def F(n,d): return ("f",n,d)
def row(num,parts):
    if all(isinstance(p,str) for p in parts):
        return f'<p class="q">{num}.&#160;&#160;{"".join(parts)}</p>'
    h=f'<div class="row"><p class="q">{num}.&#160;&#160;{parts[0]}</p>' if isinstance(parts[0],str) else f'<div class="row"><p class="q">{num}.</p>'
    rest=parts[1:] if isinstance(parts[0],str) else parts
    for p in rest:
        if isinstance(p,str): h+=f'<p class="q">{p}</p>'
        else: h+=f'<div class="frac"><p class="fn">{p[1]}</p><p class="fd">{p[2]}</p></div>'
    return h+'</div>'
def col(cls,title,instr,items):
    return f'<div class="col"><h3 class="{cls}"><u>{title}</u></h3><p class="instr">{instr}</p><div class="list">'+"".join(row(i+1,p) for i,p in enumerate(items))+'</div></div>'
GQ=[["sin 30°"],["cos 60°"],["sin 90°"],["cos 0°"],["sin 45°"],["cos 30°"],["sin 60°"],["cos 45°"],["sin 0°"],["cos 90°"]]
TQ=[["tan 45°"],["tan 60°"],["tan 0°"],["tan 30°"],["sin x =",F("1","2")],["cos x =",F("√3","2")],["tan x = 1"],["cos x = 0"],["sin x =",F("√2","2")],["tan x = √3"]]
KQ=[["sin 30° + cos 30°"],["sin 60° − cos 60°"],["tan 45° + tan 60°"],["cos 30° × tan 30°"],["sin 45° × cos 45°"],["tan 60° × sin 60°"],["2 sin 60° + tan 30°"],["(sin 30° + cos 30°)²"],["tan 60° × (1 + tan 30°)"],["(2 cos 45° + 1)²"]]
GA=[[F("1","2")],[F("1","2")],["1"],["1"],[F("√2","2")],[F("√3","2")],[F("√3","2")],[F("√2","2")],["0"],["0"]]
TA=[["1"],["√3"],["0"],[F("√3","3"),"&#160;&#160;(or&#160;",F("1","√3"),")"],["x = 30°"],["x = 30°"],["x = 45°"],["x = 90°"],["x = 45°"],["x = 60°"]]
KA=[[F("1","2"),"+",F("1","2"),"√3"],["−",F("1","2"),"+",F("1","2"),"√3"],["1 + √3"],[F("1","2")],[F("1","2")],[F("3","2")],["0 +",F("4","3"),"√3"],["1 +",F("1","2"),"√3"],["1 + √3"],["3 + 2√2"]]
I=("Write down the exact value.","Exact value, or find x (0° ≤ x ≤ 90°).","Answer in the form a + b√n.")
def slide(sid,title,cols,note):
    return f'<section id="{sid}" class="ws"><div class="top"><h2>{title}</h2><p class="tag">Exact trig values</p></div><div class="cols">'+"".join(cols)+f'</div><aside>{note}</aside></section>\n'
q=slide("questions","Good, great, killer",[col("good","Good",I[0],GQ),col("great","Great",I[1],TQ),col("killer","Killer",I[2],KQ)],"Good: recall sin and cos. Great: tan, plus working backwards to the angle. Killer: combine values and simplify surds.")
a=slide("answers","Answers",[col("good","Good",I[0],GA),col("great","Great",I[1],TA),col("killer","Killer",I[2],KA)],"Killer 7: a = 0, b = 4/3. Killer 9: √3 × √3/3 = 1.")
open("project/slides/questions.html","w").write(q); open("project/slides/answers.html","w").write(a)
css='''body{font-family:'Inter',sans-serif;color:#16181D}
section.ws{background:#FAFAF7;padding:88px 112px;display:flex;flex-direction:column;gap:36px}
.top{display:flex;justify-content:space-between;align-items:baseline;border-bottom:3px solid #16181D;padding-bottom:14px}
.top h2{margin:0;font-family:'Space Grotesk',sans-serif;font-size:60px;font-weight:700;color:#16181D}
.tag{margin:0;font-size:28px;font-weight:600;color:#4A4E57}
.cols{display:grid;grid-template-columns:1fr 1fr 1fr;gap:56px;flex:1}
.col{display:flex;flex-direction:column;gap:8px}
.col h3{margin:0;font-family:'Space Grotesk',sans-serif;font-size:52px;font-weight:700}
.col h3.good{color:#1B7A3A}.col h3.great{color:#A35F00}.col h3.killer{color:#B3261E}
.instr{margin:0 0 10px 0;font-size:26px;color:#4A4E57}
.list{display:flex;flex-direction:column;justify-content:space-between;flex:1}
.q{margin:0;font-size:34px;line-height:1.2;color:#16181D}
.row{display:flex;align-items:center;gap:10px}
.frac{display:flex;flex-direction:column;align-items:center}
.fn{margin:0;font-size:26px;line-height:1.1;padding:0 4px 2px 4px;border-bottom:2px solid #16181D;color:#16181D}
.fd{margin:0;font-size:26px;line-height:1.1;padding-top:2px;color:#16181D}
'''
open("project/deck.css","w").write(css)
json.dump({"v":5,"createdOnFiles":{"v":1,"at":"2026-11-23T10:50:00Z"},"lists":"css","format":{"v":1,"shared":["project/deck.css"]},"title":"Exact Trig Values: Good, Great, Killer","order":["questions","answers"],"cover":"questions","sections":{"s1":{"description":"Questions, then answers","start":"questions"}},
 "faces":{"inter":{"family":"Inter","href":"https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&display=swap"},"space-grotesk":{"family":"Space Grotesk","href":"https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@600;700&display=swap"}},"designSystems":[]},open("project/deck.json","w"))
