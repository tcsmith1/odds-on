from helpers import f as Fr
from geo import vgrid, vshape
def cv(a,b): return f'<span style="display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; border-left: 1.5px solid currentColor; border-right: 1.5px solid currentColor; border-radius: 9px; padding: 0 6px; line-height: 1.15; margin: 1px 2px">{a}<span>{b}</span></span>'
def vec(s): return f'<span style="display: inline-block; position: relative; padding-top: 6px; line-height: 1"><svg viewBox="0 0 20 6" preserveAspectRatio="none" aria-hidden="true" style="position: absolute; left: 0; top: 0; width: 100%; height: 6px; overflow: visible"><path d="M1 3 H18 M15 0.8 L19 3 L15 5.2" fill="none" stroke="currentColor" stroke-width="1.1" vector-effect="non-scaling-stroke"/></svg>{s}</span>'
B=lambda s:f"<b>{s}</b>"
a,b_,c=B("a"),B("b"),B("c"); p,q=B("p"),B("q")
h=lambda n,d:Fr(n,d)
V1=vgrid([(1,1,4,3,"p",-8,-8),(6,1,4,4,"q",10,0),(8,6,8,2,"r",10,0),(1,6,6,5,"s",0,-10)],nx=9,ny=7,u=30,id_="v1")
V2=vshape({"O":(0,0),"A":(5,0),"B":(7,3),"C":(2,3),"M":(6,1.5),"N":(1.75,0.75)},None,["O","A","B","C"],arrows=[("O","A","a","out"),("O","C","c","out")],dashed=[("O","B")],dots=["M","N"],W=250,H=150,id_="v2",offs={"N":(9,10),"M":(13,2)})
V3=vshape({"O":(0,0),"P":(5,1),"Q":(1,4),"R":(3,2.5),"S":(2/3,8/3)},None,["O","P","Q"],arrows=[("O","P","p","out"),("O","Q","q","out")],dots=["R","S"],W=230,H=160,id_="v3",offs={"S":(11,4),"R":(12,-3)})
V4=vshape({"O":(0,0),"A":(6,0),"B":(2,4),"M":(4,2),"P":(5,1)},None,["O","A","B"],arrows=[("O","A","a","out"),("O","B","b","out")],dashed=[("O","M")],dots=["M","P"],W=250,H=165,id_="v4",offs={"M":(10,-8),"P":(12,-2)})
def stack(*x): return '<div style="display: flex; flex-direction: column; gap: 10px; align-items: center">'+"".join(x)+"</div>"
S={"h-vectors":dict(title="Vectors",cols=(2,2,1),split={"G":4,"R":12,"K":12},cols2={"G":4},prew=290,fs=13.5,acols=(4,3,2),pages=[("G","R"),("K",)],grow=(1,1,1),
 codes=("U632 U903 U564","U781 U660","U560 U781"),
 pre={"G":V1,"R":stack('<p style="margin: 0; font-size: 12px; font-weight: 600">OABC is a parallelogram</p>',V2,'<p style="margin: 0; font-size: 12px; font-weight: 600">Triangle OPQ</p>',V3),"K":V4},
 ins=("Q1–4: write each vector on the grid as a column vector. For Q5–12, "+a+" = "+cv(3,"−1")+", "+b_+" = "+cv("−2",4)+", "+c+" = "+cv(0,5)+".",
      "Q13–18: M is the midpoint of AB; N is on OB with ON : NB = 1 : 3. Q19–24: R is the midpoint of PQ; S is on OQ with OS : SQ = 2 : 1.",
      "Proof and problem solving. The diagram is for Q25 and Q33. Simplify your answers."),
 G=["p","q","r","s",a+" + "+b_,b_+" − "+a,"3"+a,"2"+b_+" + "+c,a+" − 2"+c,"4"+a+" + 3"+b_,cv("x",2)+" + "+cv(5,"y")+" = "+cv(8,"−1")+". Find x and y.","Which is parallel to "+a+": "+cv(6,"−2")+", "+cv("−3","−1")+" or "+cv(9,3)+"?"],
 GA=[cv(3,2),cv("−2",3),cv(0,"−4"),cv(5,"−1"),cv(1,3),cv("−5",5),cv(9,"−3"),cv("−4",13),cv(3,"−11"),cv(6,8),"x = 3, y = −3",cv(6,"−2")+" = 2"+a],
 R=["Find "+vec("AB"),"Find "+vec("OB"),"Find "+vec("AC"),"Find "+vec("OM"),"Find "+vec("CM"),"Find "+vec("ON"),
    "Find "+vec("PQ"),"Find "+vec("OR"),"Find "+vec("PR"),"Find "+vec("OS"),"Find "+vec("PS"),"Find "+vec("RS")],
 RA=[c,a+" + "+c,c+" − "+a,a+" + "+h(1,2)+c,a+" − "+h(1,2)+c,h(1,4)+"("+a+" + "+c+")",q+" − "+p,h(1,2)+"("+p+" + "+q+")",h(1,2)+"("+q+" − "+p+")",h(2,3)+q,h(2,3)+q+" − "+p,h(1,6)+q+" − "+h(1,2)+p],
 K=["P is on AB with AP : PB = 1 : 3. Find "+vec("OP")+" in terms of "+a+" and "+b_+".",
     "In parallelogram OABC (page 1), X is on AC with AX : XC = 1 : 2. Show that O, X and M lie on a straight line.",
     vec("OA")+" = 2"+a+", "+vec("OB")+" = 2"+b_+". M and N are the midpoints of OA and OB. Show MN is parallel to AB and half its length.",
     vec("OA")+" = "+a+", "+vec("OB")+" = "+b_+", "+vec("OC")+" = 3"+a+", "+vec("OD")+" = 3"+b_+". Show that CD is parallel to AB. How many times longer is it?",
     cv("k",6)+" is parallel to "+cv(2,3)+". Find k.",a+" = "+cv(2,1)+", "+b_+" = "+cv("−1",3)+". Find m and n so that m"+a+" + n"+b_+" = "+cv(7,7)+".",
     "ABCDEF is a regular hexagon with centre O. "+vec("OA")+" = "+a+" and "+vec("OB")+" = "+b_+". Find "+vec("AB")+" and "+vec("OC")+".",
     vec("OP")+" = 2"+a+" + "+b_+", "+vec("OQ")+" = 5"+a+" + 4"+b_+", "+vec("OR")+" = 6"+a+" + 5"+b_+". Show that P, Q and R are collinear.",
     "In the diagram, M is the midpoint of AB. N is on OM with ON : NM = 2 : 1. Find "+vec("ON")+".","A is (1, 2) and B is (4, 6). Write "+vec("AB")+" as a column vector and find its length.",
     a+" + "+b_+" = "+cv(5,1)+" and "+a+" − "+b_+" = "+cv(1,"−7")+". Find "+a+" and "+b_+".",vec("OA")+" = "+a+", "+vec("OB")+" = "+b_+". P is on AB with "+vec("OP")+" = "+Fr("2"+a+" + 3"+b_,5)+". Find AP : PB."],
 KA=[h(3,4)+a+" + "+h(1,4)+b_,vec("OX")+" = "+h(2,3)+a+" + "+h(1,3)+c+" and "+vec("OM")+" = "+a+" + "+h(1,2)+c+" = "+h(3,2)+vec("OX"),vec("MN")+" = "+b_+" − "+a+", "+vec("AB")+" = 2("+b_+" − "+a+")",
     vec("CD")+" = 3("+b_+" − "+a+") = 3"+vec("AB")+": 3 times as long","k = 4","m = 4, n = 1",vec("AB")+" = "+b_+" − "+a+", "+vec("OC")+" = "+b_+" − "+a,vec("PQ")+" = 3("+a+" + "+b_+") = 3"+vec("QR"),
     h(1,3)+"("+a+" + "+b_+")",cv(3,4)+", length 5",a+" = "+cv(3,"−3")+", "+b_+" = "+cv(2,4),"3 : 2"])}
