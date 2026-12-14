import json
exec(open('content.py').read())
COL={"Good":"#1B7A3A","Great":"#A35F00","Killer":"#B3261E"}
HEAD='''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Space+Grotesk:wght@600;700&amp;display=swap" rel="stylesheet">
<style>
body{{margin:0}}
a{{color:#16213A}}a:hover{{color:#C2410C}}
</style>
</helmet>
<div style="width: 794px; height: 1123px; box-sizing: border-box; padding: 36px 40px 28px; background: #FFFFFF; color: #16181D; font-family: Inter, sans-serif; display: flex; flex-direction: column; gap: 14px">'''
TAIL='''</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{"$preview":{"width":794,"height":1123}}'>
class Component extends DCLogic {
renderVals() {
return {};
}
}
</script>
</body>
</html>
'''
def header(kick,title,right):
    return (f'<header style="display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 3px solid #16181D; padding-bottom: 10px; gap: 16px">'
            f'<div style="display: flex; flex-direction: column; gap: 4px"><p style="margin: 0; font-size: 12px; font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: #4A4E57">{kick}</p>'
            f'<h1 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 30px; line-height: 1.05; font-weight: 700">{title}</h1></div>'
            f'<p style="margin: 0; font-size: 12px; color: #4A4E57; text-align: right; white-space: nowrap">{right}</p></header>')
def band(level,instr,qs,start,grow,cols=2,ans=False):
    c=COL[level]
    cells="".join(f'<div style="display: flex; gap: 8px; align-items: flex-start; {"border-top: 1px solid #E4E2DA; padding-top: 8px" if not ans else "padding-top: 2px"}"><p style="margin: 0; font-size: 15px; font-weight: 700; min-width: 22px">{start+i}.</p><p style="margin: 0; font-size: 15px; line-height: 1.45">{q}</p></div>' for i,q in enumerate(qs))
    rows=-(-len(qs)//cols)
    return (f'<section style="display: flex; flex-direction: column; gap: 6px; flex: {grow}">'
            f'<div style="display: flex; align-items: baseline; gap: 12px"><h2 style="margin: 0; font-family: \'Space Grotesk\', sans-serif; font-size: 24px; font-weight: 700; color: {c}; text-decoration: underline; text-underline-offset: 4px">{level}</h2>'
            f'<p style="margin: 0; font-size: 13px; color: #4A4E57">{instr}</p></div>'
            f'<div style="flex: 1; display: grid; grid-template-columns: repeat({cols}, 1fr); grid-template-rows: repeat({rows}, 1fr); column-gap: 28px; row-gap: 4px">{cells}</div></section>')
def footer(t):
    return f'<footer style="display: flex; justify-content: space-between; font-size: 11px; color: #4A4E57; border-top: 1px solid #D5D2C6; padding-top: 6px"><span>Crossover topic: grade 4/5, Foundation &amp; Higher</span><span>{t}</span></footer>'
boards={}; order=[]
for i,(slug,title,ig,it,ik,G,R,K,GA,RA,KA) in enumerate(T):
    q=HEAD.format(title=title)+header("6★ crossover worksheet",title,"Name ____________________")+band("Good",ig,G,1,3)+band("Great",it,R,6,3.6)+band("Killer",ik,K,11,4.6)+footer("Answers on a separate sheet")+TAIL
    a=HEAD.format(title=title+" – answers")+header("Answers · 6★ crossover worksheet",title,"")+band("Good","",GA,1,0,ans=True)+band("Great","",RA,6,0,ans=True)+band("Killer","",KA,11,0,cols=1,ans=True)+'<div style="flex: 1"></div>'+footer("Answer sheet")+TAIL
    for suf,html,x in (("",q,0),("-answers",a,874)):
        fn=f"{slug}{suf}.dc.html"; open("project/"+fn,"w").write(html)
        boards[fn]={"x":x,"y":i*1243,"w":794,"h":1123,"title":title+(" – answers" if suf else ""),"paper":"a4"}; order.append(fn)
json.dump({"v":3,"createdOnFiles":{"v":1,"at":"2026-11-26T14:00:00Z"},"title":"6★ Crossover Worksheets","launch":{"view":"canvas"},"pages":[],"boards":boards,"order":order,"notes":{},"designSystems":[]},open("project/canvas.json","w"))
print(len(order))
