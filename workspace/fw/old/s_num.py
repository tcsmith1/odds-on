from fh import *
from decimal import Decimal as D
import math
S={}
def gbp(x): x=D(str(x)).quantize(D("0.01")); return f"£{x}"
def dd(x): x=D(str(x)).normalize(); s=format(x,'f'); return s
# ---------- Money
MENU=tbl(["Item","Price"],[["Burger","£4.25"],["Chips","£1.80"],["Pizza slice","£2.95"],["Drink","£1.15"],["Ice cream","£1.60"]])
G=["£3.45 + £2.30","£8.60 − £3.25","Find the change from £10 after spending £6.70","Find the change from £20 after spending £13.45","3 × £1.20","5 pens cost 40p each. Find the total in pounds.","Write 250p in pounds.","Write £3.07 in pence.",
   "Share £12 equally between 4 people.","6 × 75p. Give your answer in pounds.","£4.50 + 85p","Round £7.68 to the nearest pound.","A magazine costs £2.40. How much do 3 cost?","Jo has £5. She buys a drink for £1.35. How much is left?","£15 ÷ 3","Which is more, £0.70 or 65p?"]
GA=[gbp(3.45+2.30),gbp(D("8.60")-D("3.25")),gbp(D(10)-D("6.70")),gbp(D(20)-D("13.45")),gbp(3*D("1.20")),"£2.00","£2.50","307p","£3.00",gbp(6*D("0.75")),gbp(D("4.50")+D("0.85")),"£8",gbp(3*D("2.40")),gbp(D(5)-D("1.35")),"£5.00","£0.70"]
R=["Ali buys a burger and chips. How much does he pay?","Sam buys 2 pizza slices and a drink. How much does he pay?","Mia buys an ice cream and a drink. She pays with a £5 note. How much change?","How much more does a burger cost than a pizza slice?",
   "Kim earns £11.50 an hour. She works 8 hours. How much does she earn?","Ben is paid £9.80 an hour. He works 35 hours a week. Find his weekly pay.","A phone contract costs £18 a month. How much is it for a year?",
   "Tickets cost £12.50 for an adult and £7.25 for a child. Find the cost for 2 adults and 3 children.","Electricity costs 28p per unit. Find the cost of 320 units, in pounds.","4 friends share a bill of £58.60 equally. How much does each pay?"]
P=dict(B=D("4.25"),C=D("1.80"),Pz=D("2.95"),Dr=D("1.15"),I=D("1.60"))
RA=[gbp(P['B']+P['C']),gbp(2*P['Pz']+P['Dr']),gbp(5-P['I']-P['Dr']),gbp(P['B']-P['Pz']),gbp(D("11.50")*8),gbp(D("9.80")*35),"£216",gbp(2*D("12.50")+3*D("7.25")),gbp(320*D("0.28")),gbp(D("58.60")/4)]
K=["Eggs: 6 for £1.50, or 10 for £2.40. Which is the better buy? Show your working.","Juice: 500 ml for 90p, or 2 litres for £3.40. Which is better value?",
   "Shop A sells sandwiches for £1.80 with “3 for the price of 2”. Shop B sells them for £1.30 each. Rob needs 6 sandwiches. Which shop is cheaper, and by how much?",
   "Tom is paid £12 an hour for the first 37 hours each week, then time-and-a-half. One week he works 41 hours. Find his pay.",
   "A taxi charges £3.50 plus £1.80 per mile. (a) Find the fare for 12 miles. (b) Raj has £30. How many whole miles can he travel?",
   "Sara earns £1450 a month. She pays £620 rent, £185 bills and £240 on food. She saves the rest. How much does she save in a year?"]
assert D("1.50")/6==D("0.25") and D("2.40")/10==D("0.24") and D("0.90")/5==D("0.18") and D("3.40")/20==D("0.17")
assert 4*D("1.80")==D("7.20") and 6*D("1.30")==D("7.80") and 37*12+4*18==516 and D("3.50")+12*D("1.80")==D("25.10") and int((30-D("3.5"))/D("1.8"))==14 and (1450-620-185-240)*12==4860
KA=["10 for £2.40 (24p each, against 25p each)","2 litres (17p per 100 ml, against 18p)","Shop A by 60p (£7.20 against £7.80)","£516 (£444 + 4 × £18)","(a) £25.10 (b) 14 miles","£4860"]
S["f-money"]=dict(title="Money & best buys",cols=(4,2,2),fs=14,acols=(4,2,2),codes=("U659","U659 U453","U659 U721"),pre={"R":MENU},prew=170,split={"R":4},cols2={"R":2},grow=(1,1.4,1.3),
 ins=("Add, subtract, find change, and convert pounds and pence.","Q17–20 use the menu. Then wages and bills.","Best buys, offers, overtime and budgets."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Decimals
gd=[("3.4","+","2.5"),("6.8","−","2.3"),("4.5","+","3.75"),("10","−","3.6"),("2.3","×","10"),("4.56","×","100"),("35","÷","10"),("7.2","÷","100"),("0.3","×","2"),("1.2","×","3"),
    ("0.5","×","6"),("4.8","÷","2"),("6.3","÷","3"),("2.5","+","0.75"),("9.1","−","4.6"),("0.06","×","10"),("12.5","−","8.75"),("0.4","×","3"),("5","÷","10"),("8.4","÷","4")]
op={"+":lambda a,b:a+b,"−":lambda a,b:a-b,"×":lambda a,b:a*b,"÷":lambda a,b:a/b}
G=[f"{a} {o} {b}" for a,o,b in gd]; GA=[dd(op[o](D(a),D(b))) for a,o,b in gd]
rd=[("4.7","×","3"),("2.6","×","1.5"),("0.3","×","0.7"),("0.4","×","0.02"),("12.4","÷","4"),("7.5","÷","0.5"),("3.24","÷","0.6"),("1.8","÷","0.03"),("23.6","+","4.75"),("50","−","17.38"),("6.4","×","0.5"),("0.72","÷","8")]
R=[f"{a} {o} {b}" for a,o,b in rd]; RA=[dd(op[o](D(a),D(b))) for a,o,b in rd]
K=["Given that 23 × 47 = 1081, write down (a) 2.3 × 4.7 &nbsp;(b) 0.23 × 470 &nbsp;(c) 1081 ÷ 4.7","A rope is 12.6 m long. It is cut into pieces 0.35 m long. How many pieces?","Pens cost £0.45 each. Find the cost of 28 pens.",
   "Put these in order, smallest first: 0.305, 0.35, 0.3, 0.053","A plank 3.2 m long has 1.75 m cut off, then 0.8 m more. How much is left?","Petrol costs £1.42 per litre. Lee buys 35 litres. How much does he pay?"]
assert D("2.3")*D("4.7")==D("10.81") and D("0.23")*470==D("108.1") and D(1081)/D("4.7")==230 and D("12.6")/D("0.35")==36 and D("0.45")*28==D("12.6") and D("3.2")-D("1.75")-D("0.8")==D("0.65") and D("1.42")*35==D("49.70")
KA=["(a) 10.81 (b) 108.1 (c) 230","36 pieces","£12.60","0.053, 0.3, 0.305, 0.35","0.65 m","£49.70"]
S["f-decimals"]=dict(title="Calculating with decimals",cols=(4,3,2),fs=14,acols=(5,4,2),codes=("U478 U293","U868 U293","U868 U478"),grow=(1,1.1,1.2),
 ins=("Work these out without a calculator.","Multiplying and dividing by decimals.","Using facts and solving problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Written methods
gw=[(345,"+",232),(572,"−",148),(1306,"+",487),(900,"−",356),(23,"×",4),(152,"×",3),(84,"÷",4),(96,"÷",3),(365,"÷",5),(248,"÷",8),(4025,"+",1987),(3004,"−",1268),(67,"×",5),(209,"×",6),(738,"÷",6),(1456,"÷",7)]
G=[f"{a} {o} {b}" for a,o,b in gw]; GA=[str(int(op[o](D(a),D(b)))) for a,o,b in gw]
rw=[(47,"×",23),(326,"×",14),(58,"×",37),(672,"÷",16),(1764,"÷",12),(1035,"÷",23)]
R=[f"{a} {o} {b}" for a,o,b in rw]+["A box holds 24 cans. How many cans are in 38 boxes?","525 people are put into teams of 15. How many teams?","A school buys 36 calculators at £14 each. What is the total cost?","Find the total of 1250, 386 and 2049. Then subtract 1798."]
RA=[str(int(op[o](D(a),D(b)))) for a,o,b in rw]+[str(24*38),str(525//15),f"£{36*14}",str(1250+386+2049-1798)]
assert 525%15==0 and 1764%12==0 and 1035%23==0 and 672%16==0
K=["A coach holds 52 people. How many coaches are needed for 380 people?","Eggs are packed in boxes of 6. How many full boxes can be made from 200 eggs, and how many eggs are left over?",
   "Find the missing digits: &nbsp;4"+BOX+"7 + "+BOX+"85 = 702","A theatre has 28 rows of 35 seats. 847 tickets are sold. How many seats are empty?",
   "Jen buys 3 tops at £17 each and 2 pairs of jeans at £24 each. She pays with £100. How much change?","Which is bigger: 46 × 19 or 32 × 27? Show your working."]
assert -(-380//52)==8 and divmod(200,6)==(33,2) and 417+285==702 and 28*35-847==133 and 100-3*17-2*24==1 and 46*19==874 and 32*27==864
KA=["8 coaches","33 boxes, 2 left over","417 + 285 = 702","133 seats","£1","46 × 19 = 874 is bigger (32 × 27 = 864)"]
S["f-written"]=dict(title="Written methods",cols=(4,2,2),fs=14,acols=(4,3,2),codes=("U127 U453","U127 U453","U453"),grow=(1,1.2,1.2),
 ins=("Use a written method. No calculator.","Long multiplication, long division and word problems.","Problems: think about remainders."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
