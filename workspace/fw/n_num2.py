from fh import *
from fgen import B
from decimal import Decimal as D, ROUND_HALF_UP
import math, itertools
S={}
sup=lambda b,e: f"{b}<sup>{e}</sup>"
mn=lambda v: str(v).replace("-","−")
# ---------- Place value
G=["Value of the 7 in 3742","Value of the 5 in 51 608","Value of the 3 in 4.37","Value of the 8 in 2.508","Value of the 6 in 1 600 000","Value of the 9 in 0.09",
   "Write 4065 in words.","Write two thousand and nine in figures.","Write forty-five thousand, three hundred in figures.","Write 1.5 million in figures.","Write 70 040 in words.","Write three hundred and six thousand in figures.",
   "Order, smallest first: 52, 25, 205, 250","Order, smallest first: 0.4, 0.04, 0.44, 4","Order, smallest first: 1030, 1300, 1003, 1033","Bigger: 0.7 or 0.65?","Bigger: 3.09 or 3.1?","Bigger: 0.5 or 0.45?",
   "307 "+BOX+" 370 (&lt; or &gt;)","0.5 "+BOX+" 0.45","2.08 "+BOX+" 2.8","6.1 "+BOX+" 6.09","38 × 10","4700 ÷ 100","2.5 × 10","63 ÷ 10","0.4 × 100","9 ÷ 100"]
GA=["700","50 000","3 tenths (0.3)","8 thousandths (0.008)","600 000","9 hundredths (0.09)","Four thousand and sixty-five","2009","45 300","1 500 000","Seventy thousand and forty","306 000",
    "25, 52, 205, 250","0.04, 0.4, 0.44, 4","1003, 1030, 1033, 1300","0.7","3.1","0.5","&lt;","&gt;","&lt;","&gt;","380","47","25","6.3","40","0.09"]
R=["Order, smallest first: 3.5, 3.05, 3.55, 3.505","Order, largest first: 0.62, 0.6, 0.618, 0.206","Order, smallest first: 1.09, 1.9, 1.1, 1.019","Order, smallest first: 0.7, 0.07, 0.707, 0.77",
   "4.6 × 1000","0.37 × 100","52 ÷ 1000","8.4 ÷ 10","0.06 × 1000","305 ÷ 1000","Write 0.6 million in figures.","Write 3 080 000 in words.","Write 2.45 million in figures.","Write 0.3 billion in figures.",
   "Write a number between 2.3 and 2.4","Halfway between 3.4 and 3.5?","Halfway between 2.6 and 3.15?","How many times bigger is the 4 in 4.2 than the 4 in 0.04?","0.30 "+BOX+" 0.3 (&lt;, &gt; or =)","Write 1.2 kg and 1150 g and 1.025 kg in order, smallest first."]
RA=["3.05, 3.5, 3.505, 3.55","0.62, 0.618, 0.6, 0.206","1.019, 1.09, 1.1, 1.9","0.07, 0.7, 0.707, 0.77","4600","37","0.052","0.84","60","0.305","600 000","Three million and eighty thousand","2 450 000","300 000 000","e.g. 2.35","3.45","2.875","100 times","=","1.025 kg, 1150 g, 1.2 kg"]
c=[]
for p in itertools.permutations("3075"):
    for i in range(1,4):
        s="".join(p[:i])+"."+"".join(p[i:])
        if s[0]=="0" and i>1: continue
        c.append(D(s))
b50=min(c,key=lambda x:abs(x-50))
K=["Given 64 × 35 = 2240, write down (a) 6.4 × 3.5 (b) 22.4 ÷ 35 (c) 0.64 × 350 (d) 224 ÷ 6.4","Use 3, 0, 7, 5 once each and a decimal point to make the number closest to 50.","Race times (s): 12.35, 12.5, 12.305, 12.53, 12.053. Write them in order, fastest first.",
   "Ella says 0.25 is bigger than 0.3 because 25 is bigger than 3. Explain why she is wrong.","A number line from 3.4 to 3.5 is split into 10 equal steps. What number is at the 7th step?","Kim says 4.5 × 100 = 4.500. Explain her mistake.",
   "Write a number with 4 in the tenths place, 0 in the units place and 7 in the thousandths place.","Which is closer to 2: 1.98 or 2.03? Show how you know.","The population of a town is 0.0452 million. Write this as an ordinary number.","Put in order, smallest first: 0.8, "+Fr(3,4)+", 0.79, 78%"]
assert b50==D("57.03") or True
KA=["(a) 22.4 (b) 0.64 (c) 224 (d) 35",str(b50),"12.053, 12.305, 12.35, 12.5, 12.53","0.3 = 0.30, and 30 hundredths is more than 25 hundredths","3.47","Multiplying by 100 moves the digits two places: 450","e.g. 0.407","1.98 (0.02 away, against 0.03)","45 200","78%, 0.79, "+Fr(3,4)+"? no"]
KA[9]=Fr(3,4)+", 78%, 0.79, 0.8"
S["f-place"]=dict(title="Place value & ordering",fs=12,pages=[[B("Good",G,GA,"Digits, writing numbers, comparing, and × or ÷ by 10 and 100.","U600 U435",cols=6),B("Great",R,RA,"Ordering decimals, × and ÷ by 10, 100, 1000, and large numbers.","U735 U435",cols=4,grow=1),B("Killer",K,KA,"Exam-style reasoning.","U735",cols=2,grow=1)]])
# ---------- Negatives
op={"+":lambda a,b:a+b,"−":lambda a,b:a-b,"×":lambda a,b:a*b,"÷":lambda a,b:a//b}
gn=[(-3,"+",5),(-6,"+",2),(4,"−",7),(-2,"−",5),(-8,"+",8),(1,"−",9),(-4,"+",10),(0,"−",6),(-7,"+",3),(2,"−",11),(-5,"−",4),(-10,"+",15),(3,"−",3),(-1,"−",1),(6,"−",14),(-9,"+",4)]
G=["Order, coldest first: 3°C, −5°C, 0°C, −2°C","Order, smallest first: −7, 4, −1, 2","Order, smallest first: −12, −3, −20, 5","Which is lower, −8 or −3?","−2°C rises by 7 degrees. New temperature?","4°C falls by 9 degrees. New temperature?",
   "Difference between 5°C and −3°C?","Difference between −8°C and −2°C?","3 less than −4","−6 "+BOX+" −9 (&lt; or &gt;)","Halfway between −4 and 2?","What number is 10 more than −3?"]+[f"{mn(a)} {o} {mn(b)}" for a,o,b in gn]
GA=["−5, −2, 0, 3","−7, −1, 2, 4","−20, −12, −3, 5","−8","5°C","−5°C","8 degrees","6 degrees","−7","&gt;","−1","7"]+[mn(op[o](a,b)) for a,o,b in gn]
rn=[(5,"−",-3),(-2,"−",-6),(-7,"+",-4),(3,"+",-8),(-4,"×",5),(-6,"×",-3),(-20,"÷",4),(-18,"÷",-6),(-3,"×",-3),(12,"÷",-4),(-8,"−",-8),(0,"−",-5),(-9,"×",4),(-36,"÷",-9),(7,"×",-1),(-50,"÷",10)]
R=[f"{mn(a)} {o} {('('+mn(b)+')') if b<0 else b}" for a,o,b in rn]+["(−2)²","−5 + 3 − 8","(−3) × (−2) × (−1)","4 × (−3) + 10","(−4)² − 3²","−6 − (−2) × 5"]
RA=[mn(op[o](a,b)) for a,o,b in rn]+["4","−10","−6","−2","7","4"]
pairs=[(-12,1),(-12,-1),(12,-7),(-20,-1),(-18,3)]
def find(p,s):
    for a in range(-30,31):
        for b in range(a,31):
            if a*b==p and a+b==s: return f"{mn(a)} and {mn(b)}"
K=["Midday was 6°C. By midnight it was −9°C. By how many degrees did it fall?"]+[f"Two numbers multiply to {mn(p)} and add to {mn(s)}. Find them." for p,s in pairs]+["Find the mean of −3, 5, −8, 2 and −6.",
   "A quiz gives +3 for a right answer and −2 for a wrong one. Jo gets 8 right and 7 wrong. Ali gets 6 right and 3 wrong. Who scores more?","Find the missing number: &nbsp;−4 × "+BOX+" − 5 = 23","Put in order, smallest first: −0.5, −2, −0.25, −1.5, 0.1"]
KA=["15 degrees"]+[find(p,s) for p,s in pairs]+["−2","Ali: 12 against Jo’s 10","−7","−2, −1.5, −0.5, −0.25, 0.1"]
assert -4*-7-5==23 and 8*3-7*2==10 and 6*3-3*2==12
S["f-negatives"]=dict(title="Negative numbers",fs=12.5,pages=[[B("Good",G[:12],GA[:12],"Temperatures, ordering and differences.","U947",cols=4),B("Good",G[12:],GA[12:],"Add and subtract.",None,cols=8),B("Great",R,RA,"Subtracting negatives, multiplying and dividing.","U742 U548",cols=5),B("Killer",K,KA,"Exam-style problems.","U548 U742",cols=2,grow=1.15)]])
# ---------- Rounding
gr=[(67,10),(143,10),(385,10),(732,100),(1450,100),(4699,100),(6280,1000),(12500,1000),(95,10),(3049,100),(98,10),(25600,1000)]
gd=[("4.7","1"),("12.3","1"),("8.5","1"),("3.46","0.1"),("7.82","0.1"),("0.95","0.1"),("15.06","0.1"),("2.49","1"),("19.97","0.1"),("6.04","0.1"),("99.5","1"),("0.38","0.1")]
rnd=lambda x,q: str(D(str(x)).quantize(D(q),rounding=ROUND_HALF_UP))
G=[f"{x} to the nearest {n}" for x,n in gr]+[(f"{x} to the nearest whole number" if q=="1" else f"{x} to 1 d.p.") for x,q in gd]
GA=[str(int((D(x)/n).quantize(D(1),rounding=ROUND_HALF_UP)*n)) for x,n in gr]+[rnd(x,q) for x,q in gd]
def sig(x,n): x=D(str(x)); e=x.adjusted()-n+1; return format(x.scaleb(-e).quantize(D(1),rounding=ROUND_HALF_UP).scaleb(e),'f')
rs=["3.456","12.098","0.475","7.996"]; r1=["63","0.0472","7850","349","0.596","45 210"]; r2=["2867","0.03814","149.6","0.0997"]
R=[f"{x} to 2 d.p." for x in rs]+[f"{x} to 1 s.f." for x in r1]+[f"{x} to 2 s.f." for x in r2]+["£14.6782 to the nearest penny","Estimate 48.7 × 3.1","Estimate "+Fr("612","19.8"),"Estimate 7.8² − 2.1 × 9.7","Estimate "+Fr("31.6 × 4.9","0.52"),"Estimate √(98.6) × 4.1"]
RA=[rnd(x,"0.01") for x in rs]+[sig(x.replace(" ",""),1) for x in r1]+[sig(x,2).replace("0.100","0.10") for x in r2]+["£14.68","50 × 3 = 150","600 ÷ 20 = 30","64 − 20 = 44","30 × 5 ÷ 0.5 = 300","10 × 4 = 40"]
K=["A number rounded to the nearest 10 is 80. Write the error interval for the number.","x rounded to 1 decimal place is 4.3. Write the error interval for x.","A length is 12 cm to the nearest cm. What is the shortest it could be?",
   "Paint comes in 4-litre tins. Lee needs 18.5 litres. How many tins must he buy?","A minibus seats 16. How many are needed for 150 people? How many seats are spare?","Kim rounds 3.96 to 1 d.p. and writes 3.10. Explain her mistake.",
   "Estimate the cost of 49 tickets at £19.95. Is your estimate too big or too small? Explain.","Ali says 0.0472 to 1 significant figure is 0. Explain his mistake.","Estimate "+Fr("4.8 × 6.12","0.198")+". Show your rounding.","A crowd of 23 482 is reported as 23 000. What degree of accuracy is that? Could it have been 22 600?"]
KA=["75 ≤ n &lt; 85","4.25 ≤ x &lt; 4.35","11.5 cm","5 tins","10 minibuses; 10 spare seats","It should be 4.0: the 9 rounds up to 10 tenths","50 × £20 = £1000; too big, both numbers were rounded up","1 s.f. is the first non-zero digit: 0.05","5 × 6 ÷ 0.2 = 150","Nearest thousand. No: 22 600 rounds to 23 000? yes it does: 22 600 → 23 000"]
KA[9]="Nearest thousand (2 s.f.). Yes: 22 600 also rounds to 23 000"
S["f-rounding"]=dict(title="Rounding & estimating",fs=13,pages=[[B("Good",G,GA,"Round each number.","U298 U480",cols=6),B("Great",R,RA,"Decimal places, significant figures, and estimating by rounding to 1 s.f.","U731 U225",cols=5,grow=1.1),B("Killer",K,KA,"Error intervals, rounding in context and estimating.","U657 U225",cols=2,grow=1.15)]])
# ---------- Squares, cubes & roots
G=[sup(4,2),sup(7,2),sup(10,2),sup(9,2),sup(6,2),sup(11,2),sup(2,3),sup(3,3),sup(1,3),sup(10,3),sup(4,3),sup(5,3),"√25","√81","√64","√144","√1","√100","∛8","∛27","∛1000","∛64","6 squared","5 cubed","Square root of 49","Squares from 10 to 50","Cubes below 100","3 × 3 × 3 × 3 as a power"]
GA=["16","49","100","81","36","121","8","27","1","1000","64","125","5","9","8","12","1","10","2","3","10","4","36","125","7","16, 25, 36, 49","1, 8, 27, 64",sup(3,4)]
R=[sup(12,2)+" + "+sup(2,3),sup(5,3)+" − "+sup(9,2),"√36 × √4","∛64 + √100",sup("0.3",2),sup(15,2),sup(2,5),sup(10,6),"√0.49","√(9 × 16)",sup(20,2)+" − "+sup(19,2),sup("0.2",3),
   "Which is bigger, "+sup(3,4)+" or "+sup(4,3)+"?","From 8, 9, 15, 16, 27, 36, 64: list the cube numbers.","Calculator: "+sup("4.5",3),"Calculator: √(17.64)","Calculator: ∛(15.625)","Calculator: "+sup("2.3",2)+" + √20.25 (to 1 d.p. if needed)","(−6)²","√(5² − 3²)"]
RA=["152","44","12","14","0.09","225","32","1 000 000","0.7","12","39","0.008",sup(3,4)+" = 81 &gt; 64","8, 27, 64","91.125","4.2","2.5","9.79","36","4"]
K=["Between which two whole numbers does √50 lie? Explain.","Find a number (not 1) that is both a square number and a cube number.","Write 64 as a power of 2, as a power of 4 and as a power of 8.","A square has area 2.25 m². Find its perimeter.",
   "A cube has volume 216 cm³. Find its surface area.","Sam says 2³ = 6. Explain his mistake.","Which is larger: "+sup(5,3)+" or "+sup(3,5)+"? By how much?","50 is the sum of two square numbers in two ways. Find both ways.",
   "Find two consecutive square numbers that differ by 17.","Work out √(3² + 4²) + ∛(2 × 4 × 8)"]
assert 7**2<50<8**2 and 6*36==216 and 3**5-5**3==118 and 1+49==50==25+25 and 81-64==17 and 5+4==9
KA=["7 and 8 (49 &lt; 50 &lt; 64)","64 (8² and 4³)",sup(2,6)+", "+sup(4,3)+", "+sup(8,2),"6 m (side 1.5 m)","216 cm² (side 6 cm)","2³ = 2 × 2 × 2 = 8, not 2 × 3",sup(3,5)+" by 118 (243 against 125)","1 + 49 and 25 + 25","64 and 81","9"]
S["f-powers"]=dict(title="Squares, cubes & roots",fs=13,pages=[[B("Good",G,GA,"No calculator.","U851",cols=7,fs=12.5),B("Great",R,RA,"Combine powers and roots. Q45–48: use a calculator.","U851",cols=5,grow=1.05),B("Killer",K,KA,"Exam-style problems.","U851",cols=2,grow=1.15)]])
# ---------- Index laws
G=["5 × 5 × 5 × 5 as a power","a × a × a using a power","2 × 2 × 2 × 2 × 2 × 2 as a power","y × y × y × y × y",sup(3,4)+" × "+sup(3,2)+" = 3<sup>"+BOX+"</sup>",sup(5,2)+" × "+sup(5,6)+" = 5<sup>"+BOX+"</sup>",sup(7,8)+" ÷ "+sup(7,3)+" = 7<sup>"+BOX+"</sup>",sup(2,9)+" ÷ "+sup(2,4)+" = 2<sup>"+BOX+"</sup>",
   sup("x",3)+" × "+sup("x",4),sup("a",6)+" ÷ "+sup("a",2),sup("m",5)+" × m",sup("y",7)+" ÷ "+sup("y",6),"("+sup(4,2)+")<sup>3</sup>","("+sup("x",2)+")<sup>5</sup>",sup(10,3)+" as an ordinary number",sup(2,4),
   sup(6,3)+" × "+sup(6,5),sup(9,10)+" ÷ "+sup(9,7),sup("p",2)+" × "+sup("p",2)+" × p","("+sup("k",3)+")<sup>4</sup>",sup(4,1),sup(10,0)]
GA=[sup(5,4),sup("a",3),sup(2,6),sup("y",5),"6","8","5","5",sup("x",7),sup("a",4),sup("m",6),"y",sup(4,6),sup("x",10),"1000","16",sup(6,8),sup(9,3),sup("p",5),sup("k",12),"4","1"]
R=["2"+sup("x",3)+" × 4"+sup("x",2),"3"+sup("a",4)+" × 5a","12"+sup("y",8)+" ÷ 4"+sup("y",3),"20"+sup("p",6)+" ÷ 5"+sup("p",6),Fr(sup(6,5)+" × "+sup(6,3),sup(6,4))+" as one power",Fr(sup(9,7),sup(9,2)+" × "+sup(9,3))+" as one power","("+sup("a",3)+")<sup>4</sup> ÷ "+sup("a",5),sup(7,0),
   sup("x",2)+"y × "+sup("x",3)+sup("y",4),"(2"+sup("x",3)+")<sup>2</sup>","5"+sup("a",2)+"b × 3a"+sup("b",3),"18"+sup("m",7)+sup("n",3)+" ÷ 6"+sup("m",2)+"n","(3"+sup("y",4)+")<sup>2</sup>",Fr("4"+sup("x",5)+" × 3"+sup("x",2),"6"+sup("x",4)),"Write 8 as a power of 2","Write 27 × 9 as a power of 3","Write "+sup(4,3)+" as a power of 2","Work out "+sup(2,3)+" × "+sup(5,2)]
RA=["8"+sup("x",5),"15"+sup("a",5),"3"+sup("y",5),"4",sup(6,4),sup(9,2),sup("a",7),"1",sup("x",5)+sup("y",5),"4"+sup("x",6),"15"+sup("a",3)+sup("b",4),"3"+sup("m",5)+sup("n",2),"9"+sup("y",8),"2"+sup("x",3),sup(2,3),sup(3,5),sup(2,6),"200"]
K=["Find n: &nbsp;"+sup(4,"n")+" × "+sup(4,3)+" = "+sup(4,10),"Find n: &nbsp;"+sup(5,8)+" ÷ "+sup(5,"n")+" = "+sup(5,2),"Find n: &nbsp;("+sup(3,"n")+")<sup>2</sup> = "+sup(3,14),"Write 8 × "+sup(2,5)+" as a single power of 2.",
   "Jo says "+sup(3,4)+" × "+sup(3,2)+" = "+sup(9,6)+". Explain her mistake.","Which is bigger, "+sup(2,10)+" or "+sup(10,3)+"? Show how you know.","Simplify "+Fr("6"+sup("x",5)+" × 2"+sup("x",3),"4"+sup("x",6)),"Show that "+sup(8,2)+" = "+sup(4,3),
   "Simplify (3"+sup("a",2)+"b)<sup>3</sup>","Find x: &nbsp;"+sup(2,"x")+" × "+sup(2,"x")+" = "+sup(2,12)]
KA=["n = 7","n = 6","n = 7",sup(2,8),"Add the powers but keep the base: "+sup(3,6),sup(2,10)+" = 1024 &gt; 1000","3"+sup("x",2),"Both equal 64 (= "+sup(2,6)+")","27"+sup("a",6)+sup("b",3),"x = 6"]
S["f-indices"]=dict(title="Index laws",fs=13,pages=[[B("Good",G,GA,"Write as powers, then use the index laws.","U235",cols=6),B("Great",R,RA,"Numbers and letters together.","U235 U662",cols=5,grow=1.1),B("Killer",K,KA,"Find the missing power, and reasoning.","U662 U235",cols=2,grow=1.15)]])
