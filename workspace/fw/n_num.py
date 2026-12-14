from fh import *
from fgen import B
from decimal import Decimal as D
S={}
def gbp(x): return "£"+str(D(str(x)).quantize(D("0.01")))
def dd(x): return format(D(str(x)).normalize(),'f')
op={"+":lambda a,b:a+b,"−":lambda a,b:a-b,"×":lambda a,b:a*b,"÷":lambda a,b:a/b}
# ---------- Money
MENU=tbl(["Item","Price"],[["Burger","£4.25"],["Chips","£1.80"],["Pizza slice","£2.95"],["Drink","£1.15"],["Ice cream","£1.60"]])
G=["£3.45 + £2.30","£8.60 − £3.25","£1.25 + £3.50","£10 − £4.35","Change from £10 after spending £6.70","Change from £20 after spending £13.45","3 × £1.20","4 × £2.50",
   "5 pens at 40p each. Total in pounds?","6 × 75p, in pounds","Write 250p in pounds.","Write £3.07 in pence.","Write 45p in pounds.","Share £12 equally between 4.","£9 ÷ 2","£4.50 + 85p",
   "Round £7.68 to the nearest pound.","Round £12.49 to the nearest pound.","A magazine is £2.40. Cost of 3?","Jo has £5 and spends £1.35. How much is left?","How many 20p coins make £3?","Which is more: £0.70 or 65p?",
   "Which is cheaper: 3 for £1, or 35p each?","£15 ÷ 3"]
GA=["£5.75","£5.35","£4.75","£5.65","£3.30","£6.55","£3.60","£10.00","£2.00","£4.50","£2.50","307p","£0.45","£3.00","£4.50","£5.35","£8","£12","£7.20","£3.65","15","£0.70","3 for £1 (33p each)","£5.00"]
P=dict(B=D("4.25"),C=D("1.80"),Pz=D("2.95"),Dr=D("1.15"),I=D("1.60"))
R=["A burger and chips. Total?","2 pizza slices and a drink. Total?","An ice cream and a drink, paid with £5. Change?","How much more is a burger than a pizza slice?",
   "Kim earns £11.50 an hour for 8 hours. Find her pay.","Ben earns £9.80 an hour for 35 hours. Find his pay.","A wage is £10.50 an hour for 37.5 hours. Find the weekly pay.","A £18-a-month phone contract: cost for a year?",
   "Tickets: adults £12.50, children £7.25. Cost for 2 adults and 3 children?","Electricity costs 28p a unit. Cost of 320 units, in pounds?","4 friends share a £58.60 bill equally. How much each?","A phone costs £12 a month plus 5p per text. Bill for 80 texts?",
   "Gas: 30p a day standing charge for 90 days, plus 1200 units at 7p. Find the bill.","Tickets: adults £8.50, children £5.25. 2 adults and 3 children pay with £50. Change?","Eggs: 6 for £1.50 or 10 for £2.40. Which is the better buy?","Juice: 500 ml for 90p or 2 litres for £3.40. Which is better value?",
   "A bus pass is £14.50 a week. Single fares are £1.60. Jo makes 10 journeys a week. Should she buy the pass?","Pens are 3 for £1.20 or 45p each. How much is saved buying 12 in threes?"]
RA=[gbp(P['B']+P['C']),gbp(2*P['Pz']+P['Dr']),gbp(5-P['I']-P['Dr']),gbp(P['B']-P['Pz']),"£92.00","£343.00","£393.75","£216","£46.75","£89.60","£14.65","£16.00","£111.00","£17.25","10 for £2.40 (24p each against 25p)","2 litres (17p against 18p per 100 ml)","No: 10 × £1.60 = £16 is more than... yes, buy it: £14.50 &lt; £16","£0.60 (£4.80 against £5.40)"]
RA[16]="Yes: 10 singles cost £16, the pass is £14.50"
assert D("10.50")*D("37.5")==D("393.75") and 12+80*D("0.05")==16 and 90*D("0.30")+1200*D("0.07")==111 and 50-(2*D("8.50")+3*D("5.25"))==D("17.25") and 12*D("0.45")-4*D("1.20")==D("0.60")
K=["Shampoo: 250 ml for £1.80, 400 ml for £2.60, or 1 litre for £6.80. Which is the best value? Show working.","Shop A sells £1.80 sandwiches as “3 for the price of 2”. Shop B sells them at £1.30 each. Rob needs 7 sandwiches. Which shop is cheaper, and by how much?",
   "Tom is paid £12 an hour for the first 37 hours, then time-and-a-half. One week he earns £552. How many hours did he work?","A taxi charges £3.50 plus £1.80 per mile. Raj has £30. What is the furthest he can travel, in whole miles?",
   "Sara earns £1450 a month. Rent is 40% of this. Bills are £185 and food £240. She saves the rest. How much does she save in a year?","Plan A: 28p per unit. Plan B: £12 a month plus 24p per unit. Lee uses 350 units a month. Which plan is cheaper, and by how much a year?",
   "A school trip for 35 students costs £420 for the coach plus £6.50 entry each. How much should each student pay?","A room needs 9 litres of paint. 2.5 litre tins cost £14 and 5 litre tins cost £25. What is the cheapest way to buy enough paint?",
   "Car hire is £35 a day plus 12p for each mile over 100 miles. Find the cost of 3 days and 260 miles.","Jo buys 3 books at £7.99 and 2 at £4.49. She pays with two £20 notes. How much change?"]
assert D("1.80")/D("2.5")>D("2.60")/4<D("6.80")/10 and 6*D("1.80")*D(2)/3+D("1.80")==9 and 7*D("1.30")==D("9.10") and (552-444)/18==6 and int((30-D("3.5"))/D("1.8"))==14 and (1450*D("0.6")-185-240)*12==5340
assert 350*D("0.28")==98 and 12+350*D("0.24")==96 and D(420)/35+D("6.5")==D("18.5") and 105+160*D("0.12")==D("124.20") and 40-(3*D("7.99")+2*D("4.49"))==D("7.05")
KA=["400 ml (65p per 100 ml; 72p and 68p for the others)","Shop A by 10p (£9.00 against £9.10)","43 hours","14 miles","£5340","Plan B, by £24 a year (£96 against £98 a month)","£18.50","Two 5 litre tins: £50","£124.20","£7.05"]
R2=R[12:]+["Crisps: 6 packs for £1.50, or 10 packs for £2.30. Which is the better buy?","Water: 6 × 500 ml bottles for £2.40, or a 2 litre bottle for 90p. Which is cheaper per litre?","A gym costs £25 to join plus £18 a month. Find the cost for the first year.",
   "Data: 300 MB for £3, or 1 GB for £8 (1 GB = 1000 MB). Which is cheaper per GB?","A holiday is £480 per person. 4 people go. A 10% deposit is paid. How much is the deposit?","Council tax of £1560 a year is paid in 10 equal instalments. How much is each?"]
RA2=RA[12:]+["10 for £2.30 (23p each against 25p)","2 litre bottle (45p a litre against 80p)","£241","1 GB (£8 against £10 per GB)","£192","£156"]
S["f-money"]=dict(title="Money & best buys",fs=13.5,pages=[[B("Good",G,GA,"Add, subtract, find change, and pounds and pence.","U659",cols=6),
  B("Great",R[:12],RA[:12],"Q25–28 use the menu. Then wages and bills.","U659 U453",cols=3,pre=MENU,prew=150,split=6,cols2=3,grow=1.1)],
  [B("Great",R2,RA2,"Bills and best buys.","U659 U721",cols=3),B("Killer",K,KA,"Exam-style money problems. Show your working.","U659 U721",cols=2,grow=1.2)]])
# ---------- Decimals
gd=[("3.4","+","2.5"),("6.8","−","2.3"),("4.5","+","3.75"),("10","−","3.6"),("2.3","×","10"),("4.56","×","100"),("35","÷","10"),("7.2","÷","100"),("0.3","×","2"),("1.2","×","3"),
    ("0.5","×","6"),("4.8","÷","2"),("6.3","÷","3"),("2.5","+","0.75"),("9.1","−","4.6"),("0.06","×","10"),("12.5","−","8.75"),("0.4","×","3"),("5","÷","10"),("8.4","÷","4"),
    ("1.7","+","2.45"),("5","−","1.25"),("0.8","×","5"),("3.6","÷","6"),("0.25","×","4"),("7.04","+","2.9"),("6.2","×","100"),("0.9","÷","3"),("20","−","0.4"),("1.5","×","8")]
G=[f"{a} {o} {b}" for a,o,b in gd]; GA=[dd(op[o](D(a),D(b))) for a,o,b in gd]
rd=[("4.7","×","3"),("2.6","×","1.5"),("0.3","×","0.7"),("0.4","×","0.02"),("12.4","÷","4"),("7.5","÷","0.5"),("3.24","÷","0.6"),("1.8","÷","0.03"),("23.6","+","4.75"),("50","−","17.38"),
    ("6.4","×","0.5"),("0.72","÷","8"),("3.8","×","2.4"),("0.15","×","0.4"),("9.6","÷","0.12"),("14.4","÷","1.2"),("100","−","37.65"),("0.07","×","300"),("2.25","×","16"),("5.6","÷","0.07")]
R=[f"{a} {o} {b}" for a,o,b in rd]; RA=[dd(op[o](D(a),D(b))) for a,o,b in rd]
K=["Given that 23 × 47 = 1081, write down (a) 2.3 × 4.7 (b) 0.23 × 470 (c) 1081 ÷ 4.7 (d) 10.81 ÷ 0.47","A rope is 12.6 m long. How many 0.35 m pieces can be cut from it?","Pens cost £0.45 each. Max has £10. How many pens can he buy, and how much change?",
   "Put in order, smallest first: 0.305, 0.35, 0.3, 0.053, 0.0355","Petrol is £1.42 per litre. A full tank holds 48 litres. Lee’s tank is a quarter full. How much does it cost to fill it?","Kim buys 2.4 kg of apples at £1.85 per kg and 0.75 kg of grapes at £3.60 per kg. Find the total cost.",
   "Ella says 0.2 × 0.4 = 0.8. Explain her mistake and give the right answer.","A bottle holds 1.5 litres. Glasses hold 0.25 litres. How many glasses can be filled from 4 bottles?","Work out (3.2 + 1.8) × 0.6 − 1.25","A plank 3.2 m long has 1.75 m cut off, then 0.8 m more. How much is left, in cm?"]
assert D(1081)/D("4.7")==230 and D("10.81")/D("0.47")==23 and D("12.6")/D("0.35")==36 and int(10/D("0.45"))==22 and 10-22*D("0.45")==D("0.10") and D("1.42")*36==D("51.12") and D("2.4")*D("1.85")+D("0.75")*D("3.6")==D("7.14") and 4*D("1.5")/D("0.25")==24 and 5*D("0.6")-D("1.25")==D("1.75")
KA=["(a) 10.81 (b) 108.1 (c) 230 (d) 23","36 pieces","22 pens, 10p change","0.0355, 0.053, 0.3, 0.305, 0.35","£51.12 (36 litres)","£7.14","2 × 4 = 8 and there are two decimal places: 0.08","24 glasses","1.75","65 cm"]
S["f-decimals"]=dict(title="Calculating with decimals",fs=13,pages=[[B("Good",G,GA,"Work these out without a calculator.","U478 U293",cols=6),B("Great",R,RA,"Multiplying and dividing by decimals.","U868 U293",cols=5,grow=1.1),B("Killer",K,KA,"Exam-style problems. No calculator.","U868 U478",cols=2,grow=1.2)]])
# ---------- Written methods
gw=[(345,"+",232),(572,"−",148),(1306,"+",487),(900,"−",356),(23,"×",4),(152,"×",3),(84,"÷",4),(96,"÷",3),(365,"÷",5),(248,"÷",8),(4025,"+",1987),(3004,"−",1268),(67,"×",5),(209,"×",6),(738,"÷",6),(1456,"÷",7),
    (578,"+",264),(803,"−",275),(48,"×",7),(126,"÷",9),(2364,"+",789),(5000,"−",2487),(315,"×",4),(944,"÷",8)]
G=[f"{a} {o} {b}" for a,o,b in gw]; GA=[str(int(op[o](D(a),D(b)))) for a,o,b in gw]
rw=[(47,"×",23),(326,"×",14),(58,"×",37),(672,"÷",16),(1764,"÷",12),(1035,"÷",23),(243,"×",36),(4256,"÷",14),(87,"×",65),(2944,"÷",32),(508,"×",27),(7488,"÷",24)]
for a,o,b in rw:
    if o=="÷": assert a%b==0
R=[f"{a} {o} {b}" for a,o,b in rw]+["A box holds 24 cans. How many cans in 38 boxes?","525 people go into teams of 15. How many teams?","36 calculators at £14 each. Total cost?","Find 1250 + 386 + 2049, then subtract 1798."]
RA=[str(int(op[o](D(a),D(b)))) for a,o,b in rw]+["912","35","£504","1887"]
K=["A coach holds 52 people. How many coaches are needed for 380 people?","Eggs are packed in boxes of 6. How many full boxes can be made from 200 eggs, and how many eggs are left over?","Find the missing digits: &nbsp;4"+BOX+"7 + "+BOX+"85 = 702",
   "A theatre has 28 rows of 35 seats. 847 tickets are sold. How many seats are empty?","A school orders 1250 booklets. They come in packs of 48. How many packs must be ordered, and how many booklets are spare?","Is 46 × 19 or 32 × 27 bigger? By how much?",
   "A ferry carries 32 cars at £85 each and 145 foot passengers at £12 each. Find the total takings.","Sam says 504 ÷ 14 = 26. Use multiplication to check, and give the right answer.","Bottles hold 750 ml. How many bottles can be filled from 20 litres, and how much is left over?","Each digit 1, 2, 3, 4 is used once to make a 2-digit × 2-digit sum. Find the largest possible answer."]
import itertools
best=max(int(f"{p[0]}{p[1]}")*int(f"{p[2]}{p[3]}") for p in itertools.permutations("1234"))
assert -(-380//52)==8 and divmod(200,6)==(33,2) and 417+285==702 and 28*35-847==133 and -(-1250//48)==27 and 27*48-1250==46 and 46*19-32*27==10 and 32*85+145*12==4460 and 504//14==36 and divmod(20000,750)==(26,500)
KA=["8 coaches","33 boxes, 2 left over","417 + 285 = 702","133 seats","27 packs, 46 spare","46 × 19 = 874, bigger by 10","£4460","26 × 14 = 364, not 504. 504 ÷ 14 = 36","26 bottles, 500 ml left over",f"{best} (41 × 32)"]
S["f-written"]=dict(title="Written methods",fs=13,pages=[[B("Good",G,GA,"Use a written method. No calculator.","U127 U453",cols=6),B("Great",R,RA,"Long multiplication, long division and word problems.","U127 U453",cols=4,grow=1.1),B("Killer",K,KA,"Exam-style problems: think about remainders.","U453",cols=2,grow=1.2)]])
