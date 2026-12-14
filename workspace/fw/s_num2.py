from fh import *
from decimal import Decimal as D, ROUND_HALF_UP
import math
S={}
sup=lambda b,e: f"{b}<sup>{e}</sup>"
# ---------- Place value & ordering
G=["What is the value of the 7 in 3742?","What is the value of the 5 in 51 608?","What is the value of the 3 in 4.37?","What is the value of the 8 in 2.508?",
   "Write 4065 in words.","Write two thousand and nine in figures.","Write forty-five thousand, three hundred in figures.","Write 1.5 million in figures.",
   "Order, smallest first: 52, 25, 205, 250","Order, smallest first: 0.4, 0.04, 0.44, 4","Which is bigger, 0.7 or 0.65?","Which is bigger, 3.09 or 3.1?",
   "Write &lt; or &gt; in the box: 307 "+BOX+" 370","Write &lt; or &gt; in the box: 0.5 "+BOX+" 0.45","38 × 10","4700 ÷ 100"]
GA=["700 (7 hundreds)","50 000","3 tenths (0.3)","8 thousandths (0.008)","Four thousand and sixty-five","2009","45 300","1 500 000","25, 52, 205, 250","0.04, 0.4, 0.44, 4","0.7","3.1","&lt;","&gt;","380","47"]
R=["Order, smallest first: 3.5, 3.05, 3.55, 3.505","Order, largest first: 0.62, 0.6, 0.618, 0.206","Order, smallest first: 1.09, 1.9, 1.1, 1.019","Write a number between 2.3 and 2.4",
   "Write 0.6 million in figures.","Write 3 080 000 in words.","4.6 × 1000","0.37 × 100","52 ÷ 1000","8.4 ÷ 10",
   "Write &lt;, &gt; or = in the box: 0.30 "+BOX+" 0.3","What number is halfway between 3.4 and 3.5?"]
RA=["3.05, 3.5, 3.505, 3.55","0.62, 0.618, 0.6, 0.206","1.019, 1.09, 1.1, 1.9","e.g. 2.35","600 000","Three million and eighty thousand","4600","37","0.052","0.84","=","3.45"]
assert sorted([D("3.5"),D("3.05"),D("3.55"),D("3.505")])==[D("3.05"),D("3.5"),D("3.505"),D("3.55")] and sorted([D("1.09"),D("1.9"),D("1.1"),D("1.019")])==[D("1.019"),D("1.09"),D("1.1"),D("1.9")]
K=["Use the digit cards 3, 8, 1, 6 once each. (a) Make the largest 4-digit number. (b) Make the smallest even number.","Using the cards 2, 7, 0, 5 and a decimal point, make the number closest to 1.","Times in a race (seconds): 12.35, 12.5, 12.305, 12.53. Who was fastest? Write them in order, fastest first.",
   "Ella says 0.25 is bigger than 0.3 because 25 is bigger than 3. Explain why she is wrong.","Given 64 × 35 = 2240, work out 6.4 × 3.5 and 22.4 ÷ 35","Write down the number that is 0.01 more than 4.99."]
KA=["(a) 8631 (b) 1368","0.752? no: 1.025? The closest is 0.752 → use 1.0? (see note)","12.305, 12.35, 12.5, 12.53","0.3 = 0.30, and 30 hundredths is more than 25 hundredths","22.4 and 0.64","5"]
# fix K2 to an unambiguous version
K[1]="Use each of the cards 2, 7, 0, 5 once, with a decimal point, to make the number closest to 1. (Example: 20.57)"
c=[];import itertools
for p in itertools.permutations("2705"):
    for i in range(1,4):
        s="".join(p[:i])+"."+"".join(p[i:])
        if s[0]=="0" and i>1: continue
        c.append(D(s))
best=min(c,key=lambda x:abs(x-1)); KA[1]=str(best)
S["f-place"]=dict(title="Place value & ordering",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U600 U435","U735 U435","U735"),grow=(1,1.15,1.2),
 ins=("Value of digits, writing numbers, and ordering.","Ordering decimals and multiplying or dividing by 10, 100 and 1000.","Digit cards and reasoning."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Negative numbers
gn=[(-3,"+",5),(-6,"+",2),(4,"−",7),(-2,"−",5),(-8,"+",8),(1,"−",9),(-4,"+",10),(0,"−",6)]
op={"+":lambda a,b:a+b,"−":lambda a,b:a-b,"×":lambda a,b:a*b,"÷":lambda a,b:a//b}
neg=lambda x: str(x).replace("-","−")
G=["Order, coldest first: 3°C, −5°C, 0°C, −2°C","Order, smallest first: −7, 4, −1, 2","Which is lower, −8 or −3?","The temperature is −2°C. It rises by 7 degrees. What is it now?",
   "The temperature is 4°C. It falls by 9 degrees. What is it now?","What is the difference between 5°C and −3°C?","What number is 3 less than −4?","Write &lt; or &gt;: −6 "+BOX+" −9"]+[f"{neg(a)} {o} {neg(b)}" for a,o,b in gn]
GA=["−5, −2, 0, 3","−7, −1, 2, 4","−8","5°C","−5°C","8 degrees","−7","&gt;"]+[neg(op[o](a,b)) for a,o,b in gn]
rn=[(5,"−",-3),(-2,"−",-6),(-7,"+",-4),(3,"+",-8),(-4,"×",5),(-6,"×",-3),(-20,"÷",4),(-18,"÷",-6),(-3,"×",-3),(12,"÷",-4)]
R=[f"{neg(a)} {o} {('('+neg(b)+')') if b<0 else b}" for a,o,b in rn]+["Work out (−2)²","Work out −5 + 3 − 8"]
RA=[neg(op[o](a,b)) for a,o,b in rn]+["4","−10"]
K=["The midday temperature was 6°C. By midnight it was −9°C. By how many degrees did it fall?","Find two numbers that multiply to give −12 and add to give 1.","The mean of −3, 5, −8 and 2 is what?",
   "In a quiz, a correct answer scores +3 and a wrong answer scores −2. Jo gets 8 right and 7 wrong. What is her score?","Find the missing number: &nbsp;−4 × "+BOX+" = 28","Put these in order, smallest first: −0.5, −2, −0.25, −1.5"]
assert 4*-3==-12 and 4+-3==1 and (-3+5-8+2)/4==-1 and 8*3-7*2==10 and 28/-4==-7
KA=["15 degrees","4 and −3","−1","10","−7","−2, −1.5, −0.5, −0.25"]
S["f-negatives"]=dict(title="Negative numbers",cols=(4,4,2),fs=14,acols=(4,4,2),codes=("U947","U742 U548","U548 U742"),grow=(1,1,1.2),
 ins=("Temperatures, ordering, adding and subtracting.","Subtracting negatives, multiplying and dividing.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Rounding
def rnd(x,q): return str(D(str(x)).quantize(D(q),rounding=ROUND_HALF_UP))
def rten(x,n): return str(int(D(str(x)/n).quantize(D(1),rounding=ROUND_HALF_UP)*n)) if isinstance(x,int) else None
gr=[(67,10),(143,10),(385,10),(732,100),(1450,100),(4699,100),(6280,1000),(12500,1000)]
gd=[("4.7","1"),("12.3","1"),("8.5","1"),("3.46","0.1"),("7.82","0.1"),("0.95","0.1"),("15.06","0.1"),("2.49","1")]
G=[f"Round {x} to the nearest {n}" for x,n in gr]+[(f"Round {x} to the nearest whole number" if q=="1" else f"Round {x} to 1 decimal place") for x,q in gd]
GA=[str(int((D(x)/n).quantize(D(1),rounding=ROUND_HALF_UP)*n)) for x,n in gr]+[rnd(x,q) for x,q in gd]
def sig(x,n): x=D(str(x)); e=x.adjusted()-n+1; return format(x.scaleb(-e).quantize(D(1),rounding=ROUND_HALF_UP).scaleb(e),'f')
rs=[("3.456","0.01"),("12.098","0.01"),("0.475","0.01")]
r1=["63","0.0472","7850","349","0.596"]
r2=["2867","0.03814","149.6"]
R=[f"Round {x} to 2 decimal places" for x,_ in rs]+[f"Round {x} to 1 significant figure" for x in r1]+[f"Round {x} to 2 significant figures" for x in r2]+["Round £14.6782 to the nearest penny."]
RA=[rnd(x,q) for x,q in rs]+[sig(x,1) for x in r1]+[sig(x,2) for x in r2]+["£14.68"]
RA=[a.replace("E","") for a in RA]
K=["A number rounded to the nearest 10 is 80. What is the smallest it could be?","Estimate 48.7 × 3.1 by rounding each number to 1 significant figure.","Estimate "+Fr("612","19.8")+" by rounding to 1 significant figure.",
   "A crowd of 23 482 is reported as 23 000. What has it been rounded to?","Paint comes in 4-litre tins. Lee needs 18.5 litres. How many tins must he buy?","Kim rounds 3.96 to 1 decimal place and writes 3.10. Explain her mistake."]
KA=["75","50 × 3 = 150","600 ÷ 20 = 30","Nearest thousand (or 2 significant figures)","5 tins","It should be 4.0: the 9 rounds up, making 4.0, not 3.10"]
S["f-rounding"]=dict(title="Rounding",cols=(4,3,2),fs=14,acols=(4,4,2),codes=("U298 U480","U731 U298","U731 U225"),grow=(1,1.1,1.15),
 ins=("Nearest 10, 100 and 1000; whole numbers and 1 decimal place.","2 decimal places and significant figures.","Rounding in context, and estimating."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Squares, cubes & roots
G=[sup(4,2),sup(7,2),sup(10,2),sup(9,2),sup(2,3),sup(3,3),sup(1,3),sup(10,3),"√25","√81","√64","√144","∛8","∛27","∛1000","6 squared","5 cubed","The square root of 49","List the square numbers between 10 and 50.","Write 3 × 3 × 3 × 3 as a power of 3."]
GA=["16","49","100","81","8","27","1","1000","5","9","8","12","2","3","10","36","125","7","16, 25, 36, 49",sup(3,4)]
R=[sup(12,2)+" + "+sup(2,3),sup(5,3)+" − "+sup(9,2),"√36 × √4","∛64 + √100",sup("0.3",2),sup(15,2),sup(2,5),sup(10,6),"Which is bigger, "+sup(3,4)+" or "+sup(4,3)+"?","From 8, 9, 15, 16, 27, 36, 64: list the cube numbers.","√(9 × 16)",sup(20,2)+" − "+sup(19,2)]
RA=[str(144+8),str(125-81),"12","14","0.09","225","32","1 000 000",sup(3,4)+" (81 &gt; 64)","8, 27, 64","12","39"]
K=["Between which two whole numbers does √50 lie?","Find a number that is both a square number and a cube number (other than 1).","Find √(5² + 12²)","Write 64 as a power of 2, and as a power of 4.",
   "A square has an area of 169 cm². Find its perimeter.","A cube has a volume of 216 cm³. Find the length of one edge."]
assert 7**2<50<8**2 and math.isqrt(25+144)==13 and 2**6==64==4**3 and 13*4==52 and 6**3==216
KA=["7 and 8","64 (8² and 4³)","13",sup(2,6)+" and "+sup(4,3),"52 cm","6 cm"]
S["f-powers"]=dict(title="Squares, cubes & roots",cols=(5,4,2),fs=14,acols=(5,4,2),codes=("U851","U851","U851"),grow=(1,1,1.1),
 ins=("Work these out. No calculator.","Combine powers and roots.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Index laws
G=["Write 5 × 5 × 5 × 5 as a power of 5.","Write a × a × a using a power.","Write 2 × 2 × 2 × 2 × 2 × 2 as a power of 2.","Write y × y × y × y × y using a power.",
   sup(3,4)+" × "+sup(3,2)+" = 3<sup>"+BOX+"</sup>",sup(5,2)+" × "+sup(5,6)+" = 5<sup>"+BOX+"</sup>",sup(7,8)+" ÷ "+sup(7,3)+" = 7<sup>"+BOX+"</sup>",sup(2,9)+" ÷ "+sup(2,4)+" = 2<sup>"+BOX+"</sup>",
   "Simplify "+sup("x",3)+" × "+sup("x",4),"Simplify "+sup("a",6)+" ÷ "+sup("a",2),"Simplify "+sup("m",5)+" × m","Simplify "+sup("y",7)+" ÷ "+sup("y",6),
   "Simplify ("+sup(4,2)+")<sup>3</sup>","Simplify ("+sup("x",2)+")<sup>5</sup>","Write "+sup(10,3)+" as an ordinary number.","Work out "+sup(2,4)]
GA=[sup(5,4),sup("a",3),sup(2,6),sup("y",5),"6","8","5","5",sup("x",7),sup("a",4),sup("m",6),"y",sup(4,6),sup("x",10),"1000","16"]
R=["Simplify 2"+sup("x",3)+" × 4"+sup("x",2),"Simplify 3"+sup("a",4)+" × 5a","Simplify 12"+sup("y",8)+" ÷ 4"+sup("y",3),"Simplify 20"+sup("p",6)+" ÷ 5"+sup("p",6),
   "Write as a single power: "+Fr(sup(6,5)+" × "+sup(6,3),sup(6,4)),"Write as a single power: "+Fr(sup(9,7),sup(9,2)+" × "+sup(9,3)),"Simplify ("+sup("a",3)+")<sup>4</sup> ÷ "+sup("a",5),"Work out "+sup(7,0),
   "Simplify "+sup("x",2)+"y × "+sup("x",3)+sup("y",4),"Simplify (2"+sup("x",3)+")<sup>2</sup>"]
RA=["8"+sup("x",5),"15"+sup("a",5),"3"+sup("y",5),"4",sup(6,4),sup(9,2),sup("a",7),"1",sup("x",5)+sup("y",5),"4"+sup("x",6)]
K=["Find n: &nbsp;"+sup(4,"n")+" × "+sup(4,3)+" = "+sup(4,10),"Find n: &nbsp;"+sup(5,8)+" ÷ "+sup(5,"n")+" = "+sup(5,2),"Write 8 × "+sup(2,5)+" as a single power of 2.",
   "Jo says "+sup(3,4)+" × "+sup(3,2)+" = "+sup(9,6)+". Explain her mistake.","Which is bigger, "+sup(2,10)+" or "+sup(10,3)+"?","Simplify "+Fr("6"+sup("x",5)+" × 2"+sup("x",3),"4"+sup("x",6))]
assert 2**10==1024
KA=["n = 7","n = 6",sup(2,8),"She multiplied the bases. It should be "+sup(3,6)+" (the base stays 3)",sup(2,10)+" = 1024 is bigger than 1000","3"+sup("x",2)]
S["f-indices"]=dict(title="Index laws",cols=(4,2,2),fs=14,acols=(4,3,2),codes=("U235","U235 U662","U662 U235"),grow=(1,1.1,1.1),
 ins=("Write as powers, then use the index laws.","Numbers and letters together.","Find the missing power, and reasoning."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
