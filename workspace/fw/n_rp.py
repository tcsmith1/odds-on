from fh import *
from fgen import B
from decimal import Decimal as D
from math import gcd
S={}
def n(x): return format(D(str(x)).normalize(),'f')
def gbp(x): return "£"+str(D(str(x)).quantize(D("0.01")))
P=lambda p,a: D(str(p))*D(str(a))/100
# ---------- Percentages of amounts
ga=[(50,60),(50,18),(10,70),(10,250),(25,40),(25,120),(1,300),(20,50),(75,40),(5,80),(30,60),(10,45),(50,7),(1,250),(20,35),(75,200)]
of=[(25,100),(7,10),(9,20),(12,50),(3,4),(40,200),(6,25),(18,40),(1,5),(45,90),(16,80),(30,120)]
G=[f"{p}% of {a}" for p,a in ga]+[f"{a} out of {b}" for a,b in of]
GA=[n(P(p,a)) for p,a in ga]+[n(D(a)*100/b)+"%" for a,b in of]
ra=[(35,80),(15,240),(45,60),("2.5",400),(12,350),("17.5",80),(60,"4.5"),(120,50),(3,2400),("0.5",600),(85,340),(7,62)]
rof=[(27,60),(13,52),(42,120),(34,85),(18,24)]
R=[f"{p}% of {a}" for p,a in ra]+[f"Write {a} as a percentage of {b}." for a,b in rof]+["Write £4.50 as a percentage of £18.","Write 350 g as a percentage of 2 kg.","Write 45 minutes as a percentage of 3 hours."]
RA=[n(P(p,a)) for p,a in ra]+[n(D(a)*100/b)+"%" for a,b in rof]+["25%","17.5%","25%"]
K=["Amy scores 42 out of 60. Ben scores 33 out of 45. Who has the higher percentage?","A TV costs £85 plus VAT at 20%. Find the total price.","Which is bigger: 35% of 260 or 40% of 230? By how much?",
   "240 people were surveyed. 35% walk, "+Fr(1,4)+" catch a bus and the rest come by car. How many come by car?","Jo got 34 out of 40 in maths and 81% in English. In which did she do better?","A school has 1250 students. 52% are girls. 20% of the girls and 15% of the boys have packed lunches. How many students have packed lunches?",
   "Write 18 as a percentage of 24, and 24 as a percentage of 18.","A 600 g bag has 15% extra free. How much does it hold now?","Ali earns £2400 a month. He pays 20% tax on everything over £1050. How much tax does he pay?","Work out 30% of 40% of 500."]
assert D(33)/45>D("0.7") and 85*D("1.2")==102 and P(40,230)-P(35,260)==1 and 240*D("0.4")==96 and 650*D("0.2")+600*D("0.15")==220 and P(20,1350)==270
KA=["Ben (73.3% against 70%)","£102","40% of 230, by 1 (92 against 91)","96","Maths (85%)","220 (130 girls and 90 boys)","75% and 133.3%","690 g","£270","60"]
S["f-pctamt"]=dict(title="Percentages of amounts",fs=12.5,pages=[[B("Good",G,GA,"Q1–16: find the percentage. Q17–28: write as a percentage.","U554 U349",cols=7),B("Great",R,RA,"Harder percentages, then one amount as a percentage of another.","U349 U925",cols=4,grow=1.1),B("Killer",K,KA,"Exam-style problems.","U278 U349",cols=2,grow=1.15)]])
# ---------- Percentage change
G=["Increase 50 by 10%","Increase 80 by 50%","Decrease 60 by 10%","Decrease 40 by 25%","Increase £200 by 5%","Decrease £120 by 20%","Increase 30 by 100%","Decrease 90 by 50%","Increase 25 by 20%","Decrease 300 by 1%","Increase £60 by 15%","Decrease £45 by 10%",
   "A £30 shirt has 10% off. Sale price?","A £60 game has 20% off. Sale price?","Rent of £500 rises by 10%. New rent?","A £16 book is reduced by 25%. New price?",
   "£100 at 5% simple interest for 1 year: interest?","£200 at 3% simple interest for 1 year: total?","£400 at 2% simple interest for 3 years: interest?","£1000 at 4% simple interest for 2 years: total?"]
GA=["55","120","54","30","£210","£96","60","45","30","297","£69","£40.50","£27","£48","£550","£12","£5","£206","£24","£1080"]
R=["Increase £84 by 15%","Decrease 320 kg by 35%","Increase £2450 by 4%","Decrease £18.50 by 12%","Increase 72 by 2.5%","Decrease £6400 by 17%",
   "Find the percentage increase from 40 to 50.","Find the percentage decrease from 80 to 60.","A price changes from £250 to £290. Find the percentage change.","A car bought for £8000 is sold for £6800. Find the percentage loss.","Shares bought for £150 are sold for £195. Find the percentage profit.","A population falls from 2400 to 2100. Find the percentage decrease.",
   "£1500 at 3% simple interest for 4 years: find the interest.","£800 at 2.5% simple interest for 6 years: find the total.","Multiplier to increase by 15%?","Multiplier to decrease by 8%?","Multiplier to increase by 2.5%?","What percentage change is × 0.85?"]
RA=[gbp(84*D("1.15")),n(320*D("0.65"))+" kg",gbp(2450*D("1.04")),gbp(D("18.50")*D("0.88")),n(72*D("1.025")),gbp(6400*D("0.83")),"25%","25%","16% increase","15%","30%","12.5%","£180","£920","1.15","0.92","1.025","15% decrease"]
c1=(2000*D("1.03")**2).quantize(D("0.01")); c2=(12000*D("0.85")**3).quantize(D("0.01")); c3=(5000*D("1.038")**3).quantize(D("0.01"))
K=["£2000 is invested at 3% compound interest. Find its value after 2 years.","A car costs £12 000. It loses 15% of its value each year. Find its value after 3 years.","In a sale, prices are cut by 30%. A coat now costs £42. What was the original price?",
   "After a 20% increase, a ticket costs £90. What did it cost before?","£5000 for 3 years: Bank A pays 4% simple interest, Bank B pays 3.8% compound interest. Which gives more, and by how much?","A price including 20% VAT is £96. Find the price before VAT.",
   "A price rises by 10%, then falls by 10%. Is it back to the original price? Show working with £200.","A shop buys a lamp for £24 and sells it for £33. Find the percentage profit.","A salary of £24 000 rises by 3%, then by 2%. Find the new salary.","A house worth £180 000 rises 5% in year 1 and falls 5% in year 2. Find its value after 2 years."]
assert 42/D("0.7")==60 and 90/D("1.2")==75 and 96/D("1.2")==80 and 200*D("1.1")*D("0.9")==198 and D(9)/24==D("0.375") and 24000*D("1.03")*D("1.02")==D("25214.4") and 180000*D("1.05")*D("0.95")==179550
KA=[gbp(c1),gbp(c2),"£60","£75",f"Bank A: £5600 against {gbp(c3)}, so £{(5600-c3).quantize(D('0.01'))} more","£80","No: £200 → £220 → £198","37.5%","£25 214.40","£179 550"]
S["f-pctchange"]=dict(title="Percentage change",fs=12.5,pages=[[B("Good",G,GA,"Increase or decrease, then simple interest.","U773 U533",cols=5),B("Great",R,RA,"Calculator: changes, percentage change, interest and multipliers.","U671 U533 U773",cols=4,grow=1.1),B("Killer",K,KA,"Compound interest, depreciation, reverse percentages and repeated changes.","U332 U286",cols=2,grow=1.15)]])
# ---------- FDP
F=Fr
gq=[("d",(1,2)),("p",(1,2)),("d",(1,4)),("p",(3,4)),("d",(1,10)),("p",(1,5)),("d",(2,5)),("p",(3,10)),("d",(3,4)),("p",(1,4))]
G=[F(*x)+(" → decimal" if t=="d" else " → %") for t,x in gq]+[v+" → %" for v in ["0.5","0.25","0.7","0.07","0.01","0.35"]]+[v+" → decimal" for v in ["50%","30%","9%","75%"]]+[v+" → fraction" for v in ["25%","10%","0.2","0.75","50%","0.3"]]+["Which is bigger: 0.4 or "+F(1,2)+"?","Which is bigger: 30% or "+F(1,4)+"?","Which is smaller: 0.6 or 65%?","Which is smaller: "+F(3,5)+" or 55%?"]
GA=["0.5","50%","0.25","75%","0.1","20%","0.4","30%","0.75","25%","50%","25%","70%","7%","1%","35%","0.5","0.3","0.09","0.75",F(1,4),F(1,10),F(1,5),F(3,4),F(1,2),F(3,10),F(1,2),"30%","0.6",F(3,5)+"? no: 55%"]
GA[-1]="55%"
R=["Write "+F(3,8)+" as a decimal","Write "+F(7,20)+" as a percentage","Write 0.125 as a fraction","Write 12.5% as a fraction","Write 0.04 as a fraction","Write 6% as a fraction","Write "+F(1,3)+" as a decimal","Write "+F(4,25)+" as a percentage",
   "Write 1.5 as a percentage","Write 120% as a decimal","Write "+F(9,40)+" as a percentage","Write 0.025 as a percentage","Write 2.5% as a fraction","Write "+F(2,3)+" as a percentage (1 d.p.)",
   "Order, smallest first: 0.45, "+F(2,5)+", 42%","Order, smallest first: "+F(3,4)+", 0.7, 72%","Order, smallest first: 0.3, "+F(1,3)+", 31%, "+F(3,10),"Order, smallest first: 1.2, "+F(5,4)+", 118%, 1.15","Which is bigger: "+F(5,8)+" or 0.6?","Which is bigger: "+F(7,9)+" or 78%?"]
RA=["0.375","35%",F(1,8),F(1,8),F(1,25),F(3,50),"0.333…","16%","150%","1.2","22.5%","2.5%",F(1,40),"66.7%",F(2,5)+", 42%, 0.45","0.7, 72%, "+F(3,4),"0.3 = "+F(3,10)+", 31%, "+F(1,3),"1.15, 118%, 1.2, "+F(5,4),F(5,8)+" (0.625)",F(7,9)+" (77.8%)? no: 78%"]
RA[-1]="78% ("+F(7,9)+" = 77.8%)"
K=["In a test, Jo scores "+F(17,20)+", Ali scores 82% and Sam scores 0.84. Who did best?","Which of these is not equal to "+F(3,5)+"? &nbsp;0.6, 60%, "+F(6,10)+", 0.35, "+F(12,20),F(3,10)+" of a class walk, 45% get the bus and the rest come by car. What percentage come by car? What fraction?",
   "Write a percentage between "+F(1,4)+" and 0.3","Order, smallest first: 0.6, "+F(5,8)+", 61%, 0.065, "+F(2,3),"In a survey, "+F(2,5)+" like tea, 0.35 like coffee, and 18 people like neither. How many people were surveyed?",
   "Sam says 0.4 = "+F(1,4)+". Explain his mistake.","Two shops: A takes "+F(1,3)+" off £90; B takes 30% off £95. Which is cheaper?","Write 0.36 as a fraction in its simplest form, and as a percentage.","Find the number halfway between "+F(1,4)+" and 0.4, as a fraction."]
assert 18/(1-D("0.4")-D("0.35"))==72 and 90*D(2)/3==60 and 95*D("0.7")==D("66.5")
KA=["Jo (85%)","0.35","25%, "+F(1,4),"e.g. 27%","0.065, 0.6, 61%, "+F(5,8)+", "+F(2,3),"72","0.4 = "+F(4,10)+" = "+F(2,5)+", not "+F(1,4),"A: £60 against £66.50",F(9,25)+", 36%",F(13,40)]
S["f-fdp"]=dict(title="Fractions, decimals & percentages",fs=12,pages=[[B("Good",G,GA,"Convert, and compare. Learn the common ones by heart.","U888",cols=6),B("Great",R,RA,"Harder conversions and ordering.","U888 U594",cols=4,grow=1.05),B("Killer",K,KA,"Exam-style: compare and reason.","U594 U888",cols=2,grow=1.15)]])
# ---------- Writing & simplifying ratios
sr=[(2,4),(3,9),(5,10),(4,6),(10,15),(12,8),(6,9),(20,5),(14,21),(18,12),(25,100),(16,24),(8,12),(30,45),(9,6),(24,36)]
G=["3 red and 5 blue counters. Write red : blue.","7 boys and 4 girls. Write girls : boys.","4 cats and 10 dogs. Write cats : dogs in its simplest form.","For every 2 boys there are 3 girls. There are 6 boys. How many girls?"]+[f"Simplify {a} : {b}" for a,b in sr]+[
   "The ratio is 1 : 3. What fraction is the first part?","The ratio is 2 : 5. What fraction is the second part?","A class is 12 boys and 18 girls. Write boys : girls simply.","For every 3 apples there are 4 pears. 12 apples: how many pears?"]
GA=["3 : 5","4 : 7","2 : 5","9"]+[f"{a//gcd(a,b)} : {b//gcd(a,b)}" for a,b in sr]+[Fr(1,4),Fr(5,7),"2 : 3","16"]
R=["Simplify 6 : 12 : 18","Simplify 15 : 10 : 25","Simplify 40 : 24 : 16","50 cm : 2 m","300 g : 1.2 kg","45 minutes : 2 hours","£1.20 : 80p","750 ml : 2 litres","Write 4 : 10 in the form 1 : n","Write 5 : 8 in the form 1 : n","Write 6 : 15 in the form 1 : n","Simplify 2.5 : 4",
   "Red : blue = 3 : 7. What fraction are blue?","Boys : girls = 4 : 5. What fraction are boys?",Fr(3,8)+" of a class are girls. Write boys : girls.","Simplify 1.2 : 0.8","Simplify "+Fr(1,2)+" : "+Fr(3,4),"Cats : dogs = 3 : 5. What percentage are cats?","A drink is 1 part squash to 4 parts water. What fraction is squash?","Write 0.4 : 1.2 : 2 in its simplest form."]
RA=["1 : 2 : 3","3 : 2 : 5","5 : 3 : 2","1 : 4","1 : 4","3 : 8","3 : 2","3 : 8","1 : 2.5","1 : 1.6","1 : 2.5","5 : 8",Fr(7,10),Fr(4,9),"5 : 3","3 : 2","2 : 3","37.5%",Fr(1,5),"1 : 3 : 5"]
K=["Boys : girls = 2 : 3. What fraction of the class are girls? What percentage?","Jo says 6 : 9 and 10 : 15 are the same ratio. Is she right? Explain.",Fr(1,3)+" of some paint is red and the rest is white. Write red : white.","The length and width of a rectangle are in the ratio 5 : 2. The width is 8 cm. Find the area.",
   "In a bag, red : green = 3 : 5. Could there be 20 counters in the bag? Explain.","A : B = 2 : 3 and B : C = 4 : 5. Find A : C.","There are 24 boys in a club. Boys : girls = 3 : 5. 8 more girls join. Find the new ratio.","Sam is 12 and his dad is 40. Write their ages as a ratio. Will the ratio be the same in 10 years? Explain.",
   "Cement : sand = 1 : 3. What percentage of the mix is sand?","The angles in a triangle are in the ratio 1 : 2 : 6. Find the largest angle."]
KA=[Fr(3,5)+", 60%","Yes: both simplify to 2 : 3","1 : 2","160 cm² (20 cm by 8 cm)","No: the total must be a multiple of 8","8 : 15","1 : 2 (24 : 48)","3 : 10; no, 22 : 50 = 11 : 25","75%","120°"]
S["f-ratiosimp"]=dict(title="Writing & simplifying ratios",fs=12,pages=[[B("Good",G,GA,"Write ratios and simplify them.","U687",cols=6),B("Great",R,RA,"Three parts, units, the form 1 : n, and ratios as fractions.","U687 U176",cols=5,grow=1.05),B("Killer",K,KA,"Exam-style reasoning with ratios.","U176 U687",cols=2,grow=1.15)]])
# ---------- Sharing in a ratio
sh=[(20,1,3),(30,1,2),(40,3,1),(50,2,3),("£60",1,5),(24,5,1),(35,2,5),("£80",3,5),(45,4,5),(100,7,3),(36,1,2),("£90",4,5)]
def share(t,a,b):
    p="£" if str(t)[0]=="£" else ""; v=int(str(t).strip("£"))//(a+b); return f"{p}{a*v} and {p}{b*v}"
G=[f"Share {t} in the ratio {a} : {b}" for t,a,b in sh]+["Cats : dogs = 1 : 3. 4 cats. Dogs?","Red : blue = 2 : 1. 10 red. Blue?","Sugar : flour = 1 : 4. 50 g sugar. Flour?","Boys : girls = 3 : 2. 15 boys. Girls?","Squash : water = 1 : 6. 600 ml water. Squash?","Adults : children = 2 : 5. 8 adults. Children?",
   "Pens : pencils = 3 : 4. 12 pens. Pencils?","Gold : silver = 5 : 2. 6 silver. Gold?"]
GA=[share(*x) for x in sh]+["12","5","200 g","10","100 ml","20","16","15"]
R=["Share £72 in the ratio 4 : 5","Share £150 in the ratio 2 : 3 : 5","Share 84 kg in the ratio 3 : 4","Share £3.60 in the ratio 1 : 2","Share 2.4 kg in the ratio 5 : 3","Share £400 in the ratio 1 : 3 : 4",
   "A and B share money 3 : 5. B gets £24 more than A. How much does A get?","Money is shared 2 : 7. The larger share is £56. What was the total?","Two amounts are in the ratio 5 : 3. The smaller is 24. Find the total.","Money is shared 3 : 4 : 5. The middle share is £20. Find the total.",
   "Cement : sand : gravel = 1 : 2 : 4. How much sand is in 35 kg of concrete?","48 students. Boys : girls = 5 : 7. How many girls?","A £1250 prize is shared 2 : 3. How much more does the bigger share get?","Red : blue = 4 : 9. There are 36 blue. How many counters in total?",
   "Squash : water = 1 : 5. How much squash is in 1.2 litres of drink?","Sam : Jo = 3 : 2. Sam gets £15 more than Jo. How much does Jo get?","A recipe uses flour : butter = 5 : 2. Kim uses 350 g of flour. How much butter?","The angles of a triangle are in the ratio 2 : 3 : 4. Find each angle.","A rectangle’s sides are in the ratio 3 : 5. Its perimeter is 64 cm. Find its area.","Paint is red : white = 2 : 7. How much white is in 4.5 litres?"]
RA=["£32 and £40","£30, £45 and £75","36 kg and 48 kg","£1.20 and £2.40","1.5 kg and 0.9 kg","£50, £150 and £200","£36","£72","64","£60","10 kg","28","£250","52","200 ml","£30","140 g","40°, 60°, 80°","240 cm² (12 by 20)","3.5 litres"]
K=["Ann, Bob and Cal share £180. Ann gets twice as much as Bob. Cal gets three times as much as Bob. How much does Cal get?","Red : blue in a bag is 3 : 5. Six more red are added and now red : blue = 1 : 1. How many blue are there?",
   "Two sisters’ ages are in the ratio 2 : 3. Their ages add up to 45. What will the ratio of their ages be in 5 years?","Two numbers are in the ratio 3 : 8. Their difference is 35. Find the two numbers.",
   "Jo and Ali share £240 in the ratio 5 : 3. Jo then gives "+Fr(1,5)+" of her share to Ali. How much does Ali have now?","Orange paint is red : yellow = 2 : 3. Lee has 1.2 litres of red and 2 litres of yellow. What is the most orange paint he can make?",
   "Boys : girls in a school is 4 : 5. There are 60 more girls than boys. How many students are there?","£360 is shared between A, B and C. A gets "+Fr(1,4)+". B and C share the rest 2 : 7. How much does C get?",
   "A bag has red, blue and green counters in the ratio 2 : 3 : 5. There are 18 more green than red. How many blue?","Concrete is cement : sand : gravel = 1 : 2 : 3. Lee has 10 kg cement, 25 kg sand and 27 kg gravel. What is the most concrete he can make?"]
assert 180//6*3==90 and 3*3+6==5*3 and (21,56)==(3*7,8*7) and 90+150//5==120 and 60*9==540 and 270*D(7)/9==210 and 18/3*3==18 and min(10/1,25/2,27/3)*6==54
KA=["£90","15 blue","23 : 32 (ages 18 and 27 now)","21 and 56","£120 (£90 + £30)","3 litres (red runs out first)","540","£210","18","54 kg (gravel runs out first)"]
S["f-ratioshare"]=dict(title="Sharing in a ratio",fs=12,pages=[[B("Good",G,GA,"Q1–12: share in the ratio. Q13–20: one part is given.","U577",cols=4),B("Great",R[:16],RA[:16],"Three parts, differences, totals and contexts.","U577 U753",cols=4,grow=1.05),B("Killer",K,KA,"Exam-style problems.","U753 U921",cols=2,grow=1.15)]])
# ---------- Proportion & exchange
REC='<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12px; font-weight: 600">Flapjack: makes 12</p>'+tbl(None,[["Butter","120&nbsp;g"],["Sugar","100&nbsp;g"],["Syrup","2&nbsp;tbsp"],["Oats","250&nbsp;g"]],fs=12)+"</div>"
G=["1 pen costs 30p. Cost of 4?","4 apples cost £1.20. Cost of 1?","5 books cost £20. Cost of 3?","3 bags weigh 6 kg. 7 bags weigh?","2 tickets cost £18. Cost of 5?","A car goes 40 miles on 1 gallon. On 3 gallons?","6 eggs make 12 cakes. Cakes from 3 eggs?","10 litres cost £14. Cost of 1 litre?",
   "£1 = €1.20. Change £10 to euros.","£1 = €1.20. Change £50 to euros.","£1 = $1.30. Change £20 to dollars.","£1 = $1.30. Change £100 to dollars.","Pasta for 4 people: 200 g. For 8?","Pasta for 4 people: 200 g. For 2?","8 pencils cost £2. Cost of 12?","A recipe for 6 uses 3 eggs. For 12?",
   "5 pens cost £2.50. Cost of 7?","A machine makes 60 cups in 2 minutes. In 5 minutes?","£1 = €1.20. Change €36 to pounds.","9 m of ribbon costs £4.50. Cost of 4 m?"]
GA=["£1.20","30p","£12","14 kg","£45","120 miles","6","£1.40","€12","€60","$26","$130","400 g","100 g","£3","6","£3.50","150","£30","£2"]
R=["Oats for 24 flapjacks?","Butter for 6 flapjacks?","Sugar for 18 flapjacks?","Oats for 30 flapjacks?","£1 = €1.16. Change £250 to euros.","£1 = €1.16. Change €58 to pounds.","£1 = $1.28. Change $64 to pounds.","1 kg ≈ 2.2 lb. Change 15 kg to lb.",
   "1 mile ≈ 1.6 km. Change 25 miles to km.","1 mile ≈ 1.6 km. Change 120 km to miles.","7 m of fabric costs £31.50. Cost of 4 m?","A machine fills 450 bottles in 6 minutes. How many in 15 minutes?","Flapjack: Jo has 400 g of oats. What is the most flapjacks she can make?","1 inch = 2.54 cm. Change 60 inches to cm.",
   "4 workers build a wall in 6 days. How long would 3 workers take?","A car uses 8 litres of fuel per 100 km. How much for 350 km?","5 miles = 8 km. Change 72 km to miles.","Which is better value: 400 g for £1.60 or 1 kg for £3.80?","A recipe for 4 uses 300 ml of milk. How much for 10?","£1 = ¥185. Change £40 to yen."]
RA=["500 g","60 g","150 g","625 g","€290","£50","£50","33 lb","40 km","75 miles","£18","1125","19 (400 ÷ 250 × 12 = 19.2)","152.4 cm","8 days","28 litres","45 miles","1 kg (38p per 100 g against 40p)","750 ml","¥7400"]
fr=(D(80)/D("1.15")).quantize(D("0.01")); bk=((300*D("1.14")-250)/D("1.2")).quantize(D("0.01"))
K=["A recipe for 4 needs 300 g flour and 2 eggs. Mo has 1 kg of flour and 5 eggs. What is the greatest number of people he can make it for?","Trainers cost £72 in the UK and €80 in France. £1 = €1.15. Where are they cheaper, and by how much in pounds?",
   "Max changes £300 to euros at £1 = €1.14. He spends €250. He changes the rest back at £1 = €1.20. How many pounds does he get?","Bob earns £84 for 7 hours. How much for 12 hours?","2.5 litres of paint covers 30 m². Paint is sold in 2.5 litre tins at £18. How much does it cost to paint 80 m²?",
   "6 machines fill a tank in 20 minutes. How long would 8 machines take?","A family buys 3 kg of apples for £5.40 and 2 kg of pears for £4.20. Which fruit is cheaper per kg, and by how much?","£1 = $1.25. A phone costs $560 in the US and £430 in the UK. Where is it cheaper, and by how much in pounds?",
   "A car travels 45 miles on 5 litres of fuel. Fuel costs £1.50 a litre. How much does a 180-mile trip cost?","To make 15 pancakes you need 300 ml of milk. Milk comes in 1 pint bottles (568 ml). How many bottles for 40 pancakes?"]
assert 4*6/3==8 and 350*8/100==28 and D(84)/7*12==144 and -(-80//30)==3 and 3*18==54 and 6*20/8==15 and D("4.2")/2-D("5.4")/3==D("0.3") and D(560)/D("1.25")==448 and D(180)/9*D("1.5")==30 and -(-800//568)==2
KA=["10 people (eggs run out first)",f"France, by £{72-fr}",f"£{bk}","£144","£54 (3 tins: each covers 30 m²)","15 minutes","Apples, by 30p per kg (£1.80 against £2.10)","UK, by £18 (US price is £448)","£30","2 bottles (800 ml needed)"]
R3=["A 750 g box of cereal costs £2.70. A 1.2 kg box costs £4.20. Which is better value?","Washing powder: 20 washes for £4.50 or 32 washes for £7.04. Which is cheaper per wash?","3 painters take 8 hours to paint a hall. How long would 4 painters take?","A journey takes 3 hours at 40 mph. How long at 60 mph?",
   "12 people share a prize and get £150 each. How much each if 18 people share it?","Food for 5 dogs lasts 12 days. How long would it last 6 dogs?","Cola: 6 cans (330 ml each) for £3.30, or 2 litres for £1.80. Which is cheaper per 100 ml?","5 taps fill a pool in 9 hours. How many taps fill it in 3 hours?",
   "£1 = €1.15 and £1 = $1.27. Which is worth more: €100 or $110?","Rice: 2 kg for £3.10 or 5 kg for £7.50. How much is saved per kg with the bigger bag?"]
RA3=["1.2 kg (35p per 100 g against 36p)","32 washes (22p against 22.5p)","6 hours","2 hours","£100","10 days","2 litres (9p against 16.7p per 100 ml)","15 taps","€100 (£86.96 against £86.61)","5p per kg (£1.55 against £1.50)"]
S["f-proportion"]=dict(title="Proportion, recipes & exchange rates",fs=12.5,pages=[[B("Good",G,GA,"Find one first, then scale up or down.","U721",cols=4),
  B("Great",R,RA,"Q21–24 and Q33 use the recipe. Then exchange rates and conversions.","U721 U610",cols=3,pre=REC,prew=160,split=6,cols2=4,grow=1)],
  [B("Great",R3,RA3,"Best value and inverse proportion.","U721 U357",cols=2),B("Killer",K,KA,"Exam-style problems.","U610 U721",cols=2,grow=1.15)]])
