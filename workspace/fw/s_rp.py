from fh import *
from decimal import Decimal as D, ROUND_HALF_UP
S={}
def n(x):
    x=D(str(x)); s=format(x.normalize(),'f'); return s
def gbp(x): return "£"+str(D(str(x)).quantize(D("0.01")))
# ---------- Percentages of amounts (+ as a %)
ga=[(50,60),(50,18),(10,70),(10,250),(25,40),(25,120),(1,300),(20,50),(75,40),(5,80),(30,60)]
of=[(25,100),(7,10),(9,20),(12,50),(3,4),(40,200),(6,25),(18,40)]
G=[f"{p}% of {a}" for p,a in ga]+["10% of £45"]+[f"{a} out of {b}" for a,b in of]
GA=[n(D(p)*a/100) for p,a in ga]+["£4.50"]+[n(D(a)*100/b)+"%" for a,b in of]
ra=[(35,80,""),(15,240,""),(45,60,""),("2.5",400,""),(12,350,"£"),("17.5",80,"£"),(60,"4.5"," kg"),(120,50,"")]
rof=[(27,60),(13,52),(42,120),(34,85)]
R=[f"{p}% of {u if u=='£' else ''}{a}{u if u!='£' else ''}" for p,a,u in ra]+[f"Write {a} as a percentage of {b}." for a,b in rof]
RA=[(u if u=="£" else "")+(n(D(str(p))*D(str(a))/100) if u!="£" else str((D(str(p))*D(str(a))/100).quantize(D('1')) if (D(str(p))*D(str(a))/100)%1==0 else (D(str(p))*D(str(a))/100).quantize(D('0.01'))))+(u if u!="£" else "") for p,a,u in ra]+[n(D(a)*100/b)+"%" for a,b in rof]
K=["Amy scores 42 out of 60. Ben scores 33 out of 45. Who did better? Show your working.","A TV costs £85 plus VAT at 20%. Find the total price.","Which is bigger: 35% of 260 or 40% of 230?",
   "A school has 540 pupils. 45% are boys. How many are girls?","Ali gets 18 out of 24 in a test. The pass mark is 70%. Does he pass?","Work out 30% of 40% of 500."]
assert D(42)/60==D("0.7") and D(33)/45>D("0.7") and 85*D("1.2")==102 and D("0.35")*260==91 and D("0.4")*230==92 and 540*D("0.55")==297 and D(18)/24==D("0.75") and D("0.3")*D("0.4")*500==60
KA=["Ben (73.3% against 70%)","£102","40% of 230 (92 against 91)","297","Yes, 75%","60"]
S["f-pctamt"]=dict(title="Percentages of amounts",cols=(4,3,2),fs=14,acols=(4,4,2),codes=("U554 U349","U349 U925","U278 U349"),grow=(1,1.1,1.15),
 ins=("Q1–12: find the percentage. Q13–20: write as a percentage.","Build up harder percentages. Then write one number as a percentage of another.","Compare, VAT and problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Percentage change
G=["Increase 50 by 10%","Increase 80 by 50%","Decrease 60 by 10%","Decrease 40 by 25%","Increase £200 by 5%","Decrease £120 by 20%","Increase 30 by 100%","Decrease 90 by 50%",
   "A £30 shirt has 10% off. Find the sale price.","A £60 game has 20% off. Find the sale price.","Rent of £500 goes up by 10%. Find the new rent.","A £16 book is reduced by 25%. Find the new price.",
   "£100 is saved at 5% simple interest for 1 year. How much interest?","£200 is saved at 3% simple interest for 1 year. Find the total.","£400 at 2% simple interest for 3 years. Find the interest.","Increase 25 by 20%"]
GA=["55","120","54","30","£210","£96","60","45","£27","£48","£550","£12","£5","£206","£24","30"]
R=["Increase £84 by 15%","Decrease 320 kg by 35%","Increase £2450 by 4%","Decrease £18.50 by 12%","Find the percentage increase from 40 to 50.","Find the percentage decrease from 80 to 60.",
   "A price changes from £250 to £290. Find the percentage change.","£1500 is invested at 3% simple interest for 4 years. Find the interest.","£800 is invested at 2.5% simple interest for 6 years. Find the total.",
   "What do you multiply by to increase by 15%?","What do you multiply by to decrease by 8%?","A car bought for £8000 is sold for £6800. Find the percentage loss."]
RA=[gbp(84*D("1.15")),n(320*D("0.65"))+" kg",gbp(2450*D("1.04")),gbp(D("18.50")*D("0.88")),"25%","25%",n(D(40)*100/250)+"% increase",gbp(1500*D("0.03")*4),gbp(800+800*D("0.025")*6),"1.15","0.92",n(D(1200)*100/8000)+"%"]
c1=(2000*D("1.03")**2).quantize(D("0.01")); c2=(12000*D("0.85")**3).quantize(D("0.01")); c3=(5000*D("1.038")**3).quantize(D("0.01"))
K=["£2000 is invested at 3% compound interest. Find its value after 2 years.","A car costs £12 000. It loses 15% of its value each year. Find its value after 3 years.","In a sale, prices are reduced by 30%. A coat now costs £42. What was the original price?",
   "After a 20% increase, a ticket costs £90. What did it cost before?","£5000 is invested for 3 years. Bank A pays 4% simple interest. Bank B pays 3.8% compound interest. Which bank gives more, and by how much?","A price including 20% VAT is £96. Find the price before VAT."]
assert 42/D("0.7")==60 and 90/D("1.2")==75 and 96/D("1.2")==80
KA=[gbp(c1),gbp(c2),"£60","£75",f"Bank A: £5600 against {gbp(c3)}, so £{(5600-c3).quantize(D('0.01'))} more","£80"]
S["f-pctchange"]=dict(title="Percentage change",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U773 U533","U671 U533 U773","U332 U286"),grow=(1,1.15,1.15),
 ins=("Increase or decrease. Then simple interest.","Harder changes, percentage change, multipliers and interest.","Compound interest, depreciation and reverse percentages."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- FDP
G=["Write "+Fr(1,2)+" as a decimal","Write "+Fr(1,2)+" as a percentage","Write "+Fr(1,4)+" as a decimal","Write "+Fr(3,4)+" as a percentage","Write "+Fr(1,10)+" as a decimal",
   "Write 0.5 as a percentage","Write 0.25 as a percentage","Write 0.7 as a percentage","Write 0.07 as a percentage","Write 50% as a decimal","Write 30% as a decimal","Write 9% as a decimal",
   "Write 25% as a fraction","Write 10% as a fraction","Write 0.2 as a fraction","Write 0.75 as a fraction","Write "+Fr(1,5)+" as a percentage","Write "+Fr(2,5)+" as a decimal","Write "+Fr(3,10)+" as a percentage","Write 0.01 as a percentage"]
GA=["0.5","50%","0.25","75%","0.1","50%","25%","70%","7%","0.5","0.3","0.09",Fr(1,4),Fr(1,10),Fr(1,5),Fr(3,4),"20%","0.4","30%","1%"]
R=["Write "+Fr(3,8)+" as a decimal","Write "+Fr(7,20)+" as a percentage","Write 0.125 as a fraction","Write 12.5% as a fraction","Write 0.04 as a fraction","Write 6% as a fraction",
   "Write "+Fr(1,3)+" as a decimal","Write "+Fr(4,25)+" as a percentage","Write 1.5 as a percentage","Write 120% as a decimal","Order, smallest first: 0.45, "+Fr(2,5)+", 42%","Order, smallest first: "+Fr(3,4)+", 0.7, 72%"]
RA=["0.375","35%",Fr(1,8),Fr(1,8),Fr(1,25),Fr(3,50),"0.333… (0.3 recurring)","16%","150%","1.2",Fr(2,5)+", 42%, 0.45","0.7, 72%, "+Fr(3,4)]
K=["In a test, Jo scores "+Fr(17,20)+", Ali scores 82% and Sam scores 0.84 of the marks. Who did best?","Which of these is not equal to "+Fr(3,5)+"? &nbsp;0.6, 60%, "+Fr(6,10)+", 0.35",
   "Write "+Fr(2,3)+" as a percentage to 1 decimal place.",Fr(3,10)+" of a class walk to school, 45% get the bus and the rest come by car. What percentage come by car?",
   "Write a percentage that is between "+Fr(1,4)+" and 0.3","Order, smallest first: 0.6, "+Fr(5,8)+", 61%, 0.065"]
KA=["Jo (85%)","0.35","66.7%","25%","e.g. 27%","0.065, 0.6, 61%, "+Fr(5,8)]
S["f-fdp"]=dict(title="Fractions, decimals & percentages",cols=(4,3,2),fs=14,acols=(5,4,2),codes=("U888","U888 U594","U594 U888"),grow=(1,1.1,1.1),
 ins=("Convert. Learn the common ones by heart.","Harder conversions and ordering.","Compare and reason."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Ratio: writing & simplifying
sr=[(2,4),(3,9),(5,10),(4,6),(10,15),(12,8),(6,9),(20,5),(14,21),(18,12),(25,100),(16,24),(8,12),(30,45)]
from math import gcd
G=["There are 3 red and 5 blue counters. Write the ratio red : blue.","There are 7 boys and 4 girls. Write the ratio girls : boys."]+[f"Simplify {a} : {b}" for a,b in sr]+[
   "There are 4 cats and 10 dogs. Write cats : dogs in its simplest form.","For every 2 boys there are 3 girls. There are 6 boys. How many girls?","The ratio is 1 : 3. What fraction is the first part?","The ratio is 2 : 5. What fraction is the second part?"]
GA=["3 : 5","4 : 7"]+[f"{a//gcd(a,b)} : {b//gcd(a,b)}" for a,b in sr]+["2 : 5","9",Fr(1,4),Fr(5,7)]
R=["Simplify 6 : 12 : 18","Simplify 15 : 10 : 25","Write 50 cm : 2 m in its simplest form","Write 300 g : 1.2 kg in its simplest form","Write 45 minutes : 2 hours in its simplest form","Write £1.20 : 80p in its simplest form",
   "Write 4 : 10 in the form 1 : n","Write 5 : 8 in the form 1 : n","Red : blue = 3 : 7. What fraction are blue?","Boys : girls = 4 : 5. What fraction are boys?",Fr(3,8)+" of a class are girls. Write boys : girls.","Simplify 2.5 : 4"]
RA=["1 : 2 : 3","3 : 2 : 5","1 : 4","1 : 4","3 : 8","3 : 2","1 : 2.5","1 : 1.6",Fr(7,10),Fr(4,9),"5 : 3","5 : 8"]
K=["Boys : girls in a class is 2 : 3. What fraction of the class are girls? What percentage?","Jo says 6 : 9 and 10 : 15 are the same ratio. Is she right? Explain.",Fr(1,3)+" of some paint is red and the rest is white. Write red : white.",
   "The length and width of a rectangle are in the ratio 5 : 2. The width is 8 cm. Find the perimeter.","Write 0.4 : 1.2 : 2 in its simplest form.","In a bag, red : green = 3 : 5. Is it possible that there are 20 counters in the bag? Explain."]
KA=[Fr(3,5)+", 60%","Yes: both simplify to 2 : 3","1 : 2","56 cm (length 20 cm)","1 : 3 : 5","No: the total must be a multiple of 8"]
S["f-ratiosimp"]=dict(title="Writing & simplifying ratios",cols=(4,3,2),fs=14,acols=(5,4,2),codes=("U687","U687 U176","U176 U687"),grow=(1,1.1,1.1),
 ins=("Write ratios and simplify them.","Three parts, units, the form 1 : n, and ratios as fractions.","Reasoning with ratios."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Sharing & ratio problems
sh=[(20,1,3),(30,1,2),(40,3,1),(50,2,3),("£60",1,5),(24,5,1),(35,2,5),("£80",3,5),(45,4,5),(100,7,3)]
def share(t,a,b):
    p="£" if str(t)[0]=="£" else ""; v=int(str(t).strip("£"))//(a+b); return f"{p}{a*v} and {p}{b*v}"
G=[f"Share {t} in the ratio {a} : {b}" for t,a,b in sh]+["Cats : dogs = 1 : 3. There are 4 cats. How many dogs?","Red : blue = 2 : 1. There are 10 red. How many blue?","Sugar : flour = 1 : 4. Use 50 g of sugar. How much flour?",
   "Boys : girls = 3 : 2. There are 15 boys. How many girls?","Squash : water = 1 : 6. Use 600 ml of water. How much squash?","Adults : children = 2 : 5. There are 8 adults. How many children?"]
GA=[share(*x) for x in sh]+["12","5","200 g","10","100 ml","20"]
R=["Share £72 in the ratio 4 : 5","Share £150 in the ratio 2 : 3 : 5","Share 84 kg in the ratio 3 : 4","Share £3.60 in the ratio 1 : 2","A and B share money in the ratio 3 : 5. B gets £24 more than A. How much does A get?",
   "Money is shared 2 : 7. The larger share is £56. What was the total?","Two amounts are in the ratio 5 : 3. The smaller is 24. Find the total.","Money is shared 3 : 4 : 5. The middle share is £20. What was the total?",
   "Concrete is cement : sand : gravel = 1 : 2 : 4. How much sand is in 35 kg of concrete?","There are 48 students. Boys : girls = 5 : 7. How many girls?","A prize of £1250 is shared 2 : 3. How much more does the bigger share get?","Red : blue = 4 : 9. There are 36 blue. How many counters in total?"]
RA=["£32 and £40","£30, £45 and £75","36 kg and 48 kg","£1.20 and £2.40","£36","£72","64","£60","10 kg","28","£250","52"]
K=["Ann, Bob and Cal share £180. Ann gets twice as much as Bob. Cal gets three times as much as Bob. How much does Cal get?","Red : blue in a bag is 3 : 5. Six more red are added and now red : blue = 1 : 1. How many blue are there?",
   "The ages of two sisters are in the ratio 2 : 3. Their ages add up to 45. What will the ratio of their ages be in 5 years?","Two numbers are in the ratio 3 : 8. Their difference is 35. Find the two numbers.",
   "Jo and Ali share £240 in the ratio 5 : 3. Jo then gives "+Fr(1,5)+" of her share to Ali. How much does Ali have now?","Orange paint is red : yellow = 2 : 3. Lee has 1.2 litres of red and 2 litres of yellow. What is the most orange paint he can make?"]
assert 180//6*3==90 and 3*3+6==5*3 and (18+5,27+5)==(23,32) and (21,56)==(3*7,8*7) and 90+150//5==120 and 1.2/2*5==3.0
KA=["£90","15 blue","23 : 32 (ages 18 and 27 now)","21 and 56","£120 (£90 + £30)","3 litres (red runs out first)"]
S["f-ratioshare"]=dict(title="Sharing in a ratio",cols=(4,3,2),fs=14,acols=(4,3,2),codes=("U577","U577 U753","U753 U921"),grow=(1,1.15,1.2),
 ins=("Q1–10: share in the ratio. Q11–16: one part is given.","Three parts, differences and totals.","Harder problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
# ---------- Proportion & exchange rates
REC='<div style="display: flex; flex-direction: column; gap: 4px; align-items: center"><p style="margin: 0; font-size: 12.5px; font-weight: 600">Flapjack: makes 12</p>'+tbl(None,[["Butter","120&nbsp;g"],["Sugar","100&nbsp;g"],["Syrup","2&nbsp;tbsp"],["Oats","250&nbsp;g"]])+"</div>"
G=["1 pen costs 30p. How much do 4 cost?","4 apples cost £1.20. How much does 1 cost?","5 books cost £20. How much do 3 cost?","3 bags weigh 6 kg. How much do 7 weigh?",
   "2 tickets cost £18. How much do 5 cost?","A car goes 40 miles on 1 gallon. How far on 3 gallons?","6 eggs make 12 cakes. How many cakes from 3 eggs?","10 litres cost £14. How much is 1 litre?",
   "£1 = €1.20. Change £10 to euros.","£1 = €1.20. Change £50 to euros.","£1 = $1.30. Change £20 to dollars.","£1 = $1.30. Change £100 to dollars.",
   "A recipe for 4 people uses 200 g pasta. How much for 8?","A recipe for 4 people uses 200 g pasta. How much for 2?","8 pencils cost £2. How much do 12 cost?","A recipe for 6 uses 3 eggs. How many for 12?"]
GA=["£1.20","30p","£12","14 kg","£45","120 miles","6","£1.40","€12","€60","$26","$130","400 g","100 g","£3","6"]
R=["How many grams of oats for 24 flapjacks?","How much butter for 6 flapjacks?","How much sugar for 18 flapjacks?","How many grams of oats for 30 flapjacks?",
   "£1 = €1.16. Change £250 to euros.","£1 = €1.16. Change €58 to pounds.","£1 = $1.28. Change $64 to pounds.","1 kg ≈ 2.2 lb. Change 15 kg to pounds (lb).",
   "1 mile ≈ 1.6 km. Change 25 miles to km.","1 mile ≈ 1.6 km. Change 120 km to miles.","7 m of fabric costs £31.50. How much do 4 m cost?","A machine fills 450 bottles in 6 minutes. How many in 15 minutes?"]
RA=["500 g","60 g","150 g","625 g","€290","£50","£50","33 lb","40 km","75 miles","£18","1125"]
assert 250*D("1.16")==290 and 58/D("1.16")==50 and 64/D("1.28")==50 and 15*D("2.2")==33 and D("31.50")/7*4==18 and D(450)/6*15==1125
fr=(D(80)/D("1.15")).quantize(D("0.01")); bk=((300*D("1.14")-250)/D("1.2")).quantize(D("0.01"))
K=["A recipe for 4 people needs 300 g flour and 2 eggs. Mo has 1 kg of flour and 5 eggs. What is the greatest number of people he can make it for?","Trainers cost £72 in the UK and €80 in France. £1 = €1.15. Where are they cheaper, and by how much in pounds?",
   "Max changes £300 to euros at £1 = €1.14. He spends €250. He changes the rest back at £1 = €1.20. How many pounds does he get?","Bob earns £84 for 7 hours of work. How much does he earn for 12 hours?",
   "2.5 litres of paint covers 30 m². How much paint is needed for 48 m²?","1 inch = 2.54 cm. Change 60 inches to cm."]
KA=["10 people (eggs run out first)",f"France, by £{72-fr} (€80 = £{fr})",f"£{bk}","£144","4 litres","152.4 cm"]
S["f-proportion"]=dict(title="Proportion, recipes & exchange rates",cols=(4,2,2),fs=14,acols=(4,4,2),codes=("U721","U721 U610","U610 U721"),pre={"R":REC},prew=180,split={"R":4},cols2={"R":3},grow=(1,1.3,1.2),
 ins=("Find one first, then scale up or down.","Q17–20 use the recipe. Then exchange rates and conversions.","Problems."),G=G,GA=GA,R=R,RA=RA,K=K,KA=KA)
