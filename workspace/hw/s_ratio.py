from helpers import *
Fr=f
S={}
S["h-ratioshare"]=dict(title="Sharing in a ratio",cols=(4,3,2),fs=13.5,acols=(3,3,2),
 ins=("Share or simplify. Show your working.","You know one share, or the difference between shares.","Problem solving: set up and solve. Q33 needs angles in polygons."),
 G=["Share £40 in the ratio 3 : 5","Share 72 in the ratio 5 : 7","Share £150 in the ratio 2 : 3 : 5","Share 84 in the ratio 1 : 6",
    "Share £3.60 in the ratio 4 : 5","Share 2.4 kg in the ratio 5 : 3","Share 90 in the ratio 2 : 3 : 4","Simplify 24 : 36",
    "Simplify 1.5 : 4","Simplify 45 minutes : 2 hours","Write 3 : 12 in the form 1 : n","Write 5 : 8 in the form 1 : n"],
 GA=["£15 and £25","30 and 42","£30, £45 and £75","12 and 72","£1.60 and £2","1.5 kg and 0.9 kg","20, 30 and 40","2 : 3","3 : 8","3 : 8","1 : 4","1 : 1.6"],
 R=["A : B = 3 : 4. A gets 27. How much does B get?","Red : blue = 5 : 2. There are 35 red. How many altogether?","Two shares are in the ratio 4 : 7. The difference is 45. Find the total.",
    "A : B : C = 2 : 5 : 6. B gets £27 more than A. How much does C get?","Boys : girls = 4 : 5. What fraction are girls?",Fr(3,8)+" of a class are boys. Write boys : girls.",
    "Squash : water = 1 : 6. How much squash is in 420 ml of drink?","The angles of a triangle are in the ratio 2 : 3 : 4. Find the largest angle.","A rectangle's sides are in the ratio 3 : 5. Its perimeter is 64 cm. Find its area.",
    "Money is shared 3 : 5. The larger share is £18 more. Find the smaller share.","Cement : sand : gravel = 1 : 2 : 4. How much gravel goes with 21 kg of sand?","Shares in the ratio 2 : 7. The smaller is £14.50. Find the larger."],
 RA=["36","49","165","£54",Fr(5,9),"3 : 5","60 ml","80°","240 cm²","£27","42 kg","£50.75"],
 K=["A : B = 3 : 5. A gives B 6 sweets and the ratio becomes 1 : 3. How many sweets are there?","Red : blue = 2 : 3. Adding 10 red makes it 4 : 3. How many counters were there at first?",
    "Dev wins "+Fr(1,3)+" of a prize. Eve and Fay share the rest in the ratio 5 : 3. Eve gives 20% of her share to Dev. What fraction of the prize does Dev have now?",
    "Father : son ages = 7 : 2. In 10 years it will be 9 : 4. Find their ages now.","x : y = 3 : 4. Find (2x + y) : (x + y).",
    "Green paint is blue : yellow = 2 : 3. Jo has 1.5 litres of blue and 2 litres of yellow. What is the most green she can make?",
    "Red : green = 5 : 3, and there are 12 more red than green. 4 red are removed. Find the new ratio.","Share £1260 between A, B and C: A gets twice B, and C gets £60 more than B.",
    "Interior : exterior angle of a regular polygon = 7 : 2. How many sides does it have?","A rectangle's sides are in the ratio 1 : 3. Its area is 75 cm². Find its perimeter.",
    "Two numbers are in the ratio 5 : 3. Adding 6 to each makes the ratio 3 : 2. Find the numbers.","A : B : C = 2 : 3 : x. A total of £180 is shared and B gets £45. Find x."],
 KA=["48 (18 and 30)","25","Eve has "+Fr(5,12)+" and gives "+Fr(1,12)+": Dev has "+Fr(5,12),"35 and 10","10 : 7",m(3,1,3)+" litres (yellow runs out)","26 : 18 = 13 : 9",
     "A £600, B £300, C £360","9 (exterior angle 40°)","40 cm (5 cm by 15 cm)","30 and 18","x = 7"])
S["h-ratiocombine"]=dict(title="Combining & changing ratios",cols=(4,3,2),fs=13.5,acols=(3,3,2),
 ins=("Make the shared part the same, then combine.","Ratios from equations, fractions and decimals.","Ratios that change. Set up an equation."),
 G=["a : b = 2 : 3, b : c = 3 : 5. Find a : b : c","a : b = 1 : 4, b : c = 4 : 7. Find a : b : c","a : b = 3 : 2, b : c = 4 : 5. Find a : b : c","a : b = 5 : 2, b : c = 3 : 1. Find a : b : c",
    "a : b = 2 : 5, b : c = 10 : 3. Find a : b : c","a : b = 4 : 3, b : c = 6 : 7. Find a : b : c","Use Q3 to find a : c","Use Q4 to find a : c",
    "a : b = 3 : 4, b : c = 2 : 5. Find a : c","Cats : dogs = 2 : 3, dogs : rabbits = 1 : 4. Find cats : rabbits","a : b = 1 : 2, b : c = 3 : 4. Find a : b : c","Red : blue = 3 : 5, blue : green = 2 : 3. Find red : green"],
 GA=["2 : 3 : 5","1 : 4 : 7","6 : 4 : 5","15 : 6 : 2","4 : 10 : 3","8 : 6 : 7","6 : 5","15 : 2","3 : 10","1 : 6","3 : 6 : 8","2 : 5"],
 R=["9x = 4y. Find x : y","3a = 5b. Find a : b","x = 1.5y and y : z = 2 : 5. Find x : z","p : q = 2 : 5 and 3r = 4q. Find p : r",
    "A : B = 4 : 1.5 and B : C = 3 : 2. Write C : A in the form 1 : n","x : y = 2 : 3 and y : z = 0.5 : 1. Find x : z","a is 40% of b. Find a : b",
    "x is "+Fr(2,3)+" of y, and z is "+Fr(1,4)+" of y. Find x : y : z","Write 3 : 8 in the form n : 1","a : b = 3 : 5, b : c = 2 : 7. Write a : c in the form 1 : n",
    "P : Q = 4 : 9, Q : R = 3 : 2, P + Q + R = 95. Find P, Q and R.","A club has boys : girls = 3 : 4 and 56 members. 8 more boys join. Find the new ratio."],
 RA=["4 : 9","5 : 3","3 : 5","3 : 10","1 : 4","1 : 3","2 : 5","8 : 12 : 3","0.375 : 1","1 : 5.83 (1 : "+Fr(35,6)+")","20, 45 and 30","32 : 32 = 1 : 1"],
 K=["Red : blue = 5 : 3. Removing 6 red makes it 1 : 1. How many counters were there at first?","Boys : girls = 4 : 5. 3 boys leave and 3 girls join; now it is 1 : 2. How many were there at first?",
    "A : B = 3 : 2. A gives £20 to B and they become equal. How much did each have?","4x = 3y and 2y = 5z. Find x : y : z",
    "a : b = 2 : 3 and a : c = 5 : 4. Find b : c","x : y = 3 : 5. Find (x + y) : (y − x)","(2x + 3y) : (x − y) = 9 : 1. Find x : y",
    "Milk : dark chocolates = 7 : 3. Jo eats 6 milk ones and it becomes 5 : 3. How many chocolates were there at first?","a : b = 2 : 3, b : c = 4 : 5 and c − a = 21. Find a, b and c.",
    "Boys : girls = 6 : 5. "+Fr(3,4)+" of boys and "+Fr(2,5)+" of girls stay for lunch. Find the ratio of boys to girls at lunch.","Two squares have areas in the ratio 9 : 16. Find the ratio of their perimeters.",
    "Bag A has red : blue = 1 : 3, bag B has red : blue = 2 : 3. They hold the same number of counters and are tipped together. Find red : blue."],
 KA=["24 (15 red, 9 blue)","27 (12 boys, 15 girls)","A £120, B £80","15 : 20 : 8","15 : 8","4 : 1","12 : 7","30","24, 36 and 45","9 : 4","3 : 4","13 : 27"])
import re
_pat=re.compile(r'((?:[A-Za-z]+|\(2x \+ 3y\)|\(x \+ y\)|\(2x \+ y\)) : (?:[A-Za-z]+|\(x − y\)|\(y − x\)|\(x \+ y\))(?: : [A-Za-z]+)*|[\d.]+(?: : [\d.x]+)+)')
def nw(s): return _pat.sub(lambda m:f'<span style="white-space: nowrap">{m.group(1)}</span>',s)
for w in S.values():
    for k in ('G','R','K','GA','RA','KA'): w[k]=[nw(x) if '<' not in x or 'span' in x else x for x in w[k]]
from restore import ins, drop
_s=S["h-ratioshare"]
drop(_s,'R','The smaller is £14.50'); ins(_s,'R','B gets £27 more than A',"Pens : pencils : rubbers = 4 : 7 : 2. There are 30 more pencils than rubbers. How many items altogether?","78",nw)
drop(_s,'K','Find (2x + y)'); ins(_s,'K','Dev wins',"Gina gets "+Fr(1,4)+" of some money. Hal : Ivy = 2 : 7. Ivy gives 30% of her share to Gina. What fraction of the total does Ivy have left?","Ivy had "+Fr(7,12)+" and keeps 70%: "+Fr(49,120),nw)
_c=S["h-ratiocombine"]
drop(_c,'R','40% of b'); drop(_c,'R','Write 3 : 8 in the form n : 1')
ins(_c,'R','x = 1.5y',"3x = 2y and y : z = 3 : 4. Find x : z","1 : 2",nw)
ins(_c,'R','A : B = 4 : 1.5',"P : Q = 9 : 2.5 and Q : R = 4 : 3. Write P : R in the form n : 1","4.8 : 1",nw)
S["h-ratioshare"]["codes"]=("U577 U687","U753 U176","U676 U595")
S["h-ratiocombine"]["codes"]=("U921","U676 U921","U865 U676")
