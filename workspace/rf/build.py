import re
from fractions import Fraction as Fr
P="/home/claude/hw/project/"
FS=13
def cell(n,body,top=True):
    return (f'<div style="display: flex; gap: 8px; align-items: flex-start; {"border-top: 1px solid #E4E2DA; padding-top: 6px" if top else "padding-top: 2px"}">'
            f'<p style="margin: 0; font-size: {FS}px; font-weight: 700; min-width: 26px">{n}.</p>'
            f'<div style="margin: 0; font-size: {FS}px; line-height: 1.4; min-width: 0">{body}</div></div>')
def grid(cells,cols=2,rows=None):
    rows=rows or -(-len(cells)//cols)
    return (f'<div style="flex: 1; display: grid; grid-template-columns: repeat({cols}, minmax(0, 1fr)); grid-template-rows: repeat({rows}, auto); '
            f'align-content: space-between; column-gap: 20px; row-gap: 4px; min-width: 0">'+"".join(cells)+'</div>')
TD='border: 1px solid #16181D; padding: 3px 8px; text-align: center; font-size: 12.5px'
TH=TD+'; background: #F1EFE8; font-weight: 600'
def table(rows,head_col=True,head_row=True,blank_w=34):
    out='<table style="border-collapse: collapse; margin: 5px 0 2px">'
    for ri,r in enumerate(rows):
        out+='<tr>'
        for ci,c in enumerate(r):
            hdr=(head_row and ri==0) or (head_col and ci==0)
            st=TH if hdr else TD
            if c=="": st+=f'; min-width: {blank_w}px'
            out+=f'<td style="{st}">{c}</td>'
        out+='</tr>'
    return out+'</table>'
def frac(a,b): return f'<span style="display: inline-flex; flex-direction: column; align-items: center; vertical-align: middle; font-size: 0.85em; line-height: 1.05; margin: 0 1px"><span>{a}</span><span style="border-top: 1px solid currentColor; padding: 0 2px">{b}</span></span>'
# ---------- checks
assert Fr(1,10)+Fr(3,10)+Fr(1,4)+Fr(35,100)==1
g_a,g_t,b_m,T=20,45,18,80; g_m=g_t-g_a; b_t=T-g_t; b_a=b_t-b_m; assert (g_m,b_a,b_t,g_a+b_a,g_m+b_m)==(25,17,35,37,43)
x=(1-0.25-0.15)/4; assert abs(x-0.15)<1e-9 and abs(3*x-0.45)<1e-9
assert 420/0.7*0.3==180 and 0.24*50==12
silver=60-22; sp=silver-15; rp=30-sp; re_=22-rp; assert (rp,re_)==(7,15)
assert Fr(1,4)*Fr(2,7)==Fr(1,14) and 21*14==294 and 0.6*0.8*250==120
assert Fr(1,7)*5+2*Fr(1,7)==1 and 2*Fr(1,7)*210==60 and 200*0.5-0.15*200*2==40
u30=90-40; run=90-52; ur=run-23; assert ur==15 and run==38 and u30-ur==35
# ---------- Good Q7 as a table
Q7=("The table shows the probabilities of a biased spinner landing on 1, 2, 3 or 4."+
    table([["Number","1","2","3","4"],["Probability","0.1","0.3","0.25","<i>x</i>"]])+"Work out the value of <i>x</i>.")
# ---------- Great (page 1)
G13=("80 students each choose art or music. Complete the two-way table."+
     table([["","Art","Music","Total"],["Girls","20","","45"],["Boys","","18",""],["Total","","","80"]]))
G14="Use your table from Q13. A student is chosen at random. Work out P(the student chose music)."
G15="Use your table from Q13. A boy is chosen at random. Work out the probability that he chose art."
G16=("Sam rolls a dice. The table shows the relative frequency of a 6 after different numbers of rolls."+
     table([["Number of rolls","10","100","1000"],["Relative frequency of a 6","0.3","0.2","0.17"]])+
     "Which is the best estimate of P(6)? Give a reason. Is the dice likely to be fair?")
G17=("A spinner can land on red, blue, green or yellow. The table shows the probabilities."+
     table([["Colour","Red","Blue","Green","Yellow"],["Probability","0.25","3<i>x</i>","<i>x</i>","0.15"]])+"Work out P(blue).")
G18="Kim spins a spinner 20 times and gets 9 reds. She says P(red) = 0.45. How could she get a more reliable estimate?"
# ---------- Great (page 2, continued)
G19="A spinner is spun 50 times. The relative frequency of red is 0.24. How many times did it land on red?"
G20="A biased coin is thrown. It lands on tails 420 times. The relative frequency of heads is 0.3. How many times did it land on heads?"
G21="60 cars are either red or silver, and either petrol or electric. 22 are red. 15 of the silver cars are electric. 30 are petrol. A red car is chosen at random. Work out the probability that it is electric."
G22=("Ann and Bob each flip the same coin."+table([["","Number of flips","Number of heads"],["Ann","20","12"],["Bob","200","104"]])+
     "Whose results give the more reliable estimate of P(head)? Give a reason, and write down that estimate.")
# ---------- Killer
K=[("A and B are independent events. P(A) = 0.3 and P(B) = 0.5. Work out P(A and B)."),
   ("A fair coin is flipped and a fair dice is rolled. Work out P(head and a 6)."),
   ("A spinner lands on red or blue or other colours. Red and blue are mutually exclusive. P(red) = 0.2 and P(blue) = 0.45. Work out P(red or blue)."),
   ("P(pass theory test) = 0.8 and P(pass practical test) = 0.6, independently. Work out P(passes exactly one test)."),
   ("For a spinner, P(red) = 0.4. It is spun twice. Work out P(at least one red)."),
   ("Two groups test the same coin."+table([["","Flips","Heads"],["Group A","50","27"],["Group B","1000","495"]])+"What is the best estimate of P(head)? Explain your answer."),
   (None,"A café sells 4 starters, 6 mains and 3 desserts. A meal is one starter, one main and one dessert. How many different meals are possible?"),
   ("Box X: green and yellow counters in the ratio 1 : 3. Box Y: green and yellow counters in the ratio 2 : 5. In each go, Jo takes one counter at random from each box, then puts both back. She wins if both are green. Jo wins 21 times. Estimate how many goes she had."),
   ("Bag A: 4 white and 6 black beads. Bag B: white and black beads in the ratio 1 : 4. In each game, one bead is taken at random from each bag, then replaced. A game is won if both are black. Estimate the number of wins in 250 games."),
   ("The table shows the probabilities for a biased dice."+table([["Score","1","2","3","4","5","6"],["Probability","<i>x</i>","<i>x</i>","<i>x</i>","<i>x</i>","<i>x</i>","2<i>x</i>"]])+"Work out <i>x</i>. The dice is rolled 210 times. Estimate the number of 6s."),
   ("At a school fair, a game costs 50p a go. P(winning £2) = 0.15. The game is played 200 times. Estimate the stall's profit."),
   ("90 gym members are under 30 or aged 30 and over. Each either swims or runs. 52 swim. 23 of the 40 members aged 30 and over run. A runner is chosen at random. Work out P(they are under 30).")]
K[2]="A spinner is spun once. P(red) = 0.2 and P(blue) = 0.45. Red and blue are mutually exclusive. Work out P(red or blue)."
# ---------- page 1
h=open(P+"h-relfreq.dc.html").read()
m=re.search(r'(<p style="margin: 0; font-size: 13px; font-weight: 700; min-width: 26px">7\.</p><div style="[^"]*">)(.*?)(</div></div>)',h); assert m
h=h[:m.start(2)]+Q7+h[m.end(2):]
i=h.rfind('<section',0,h.find('>Great<')); j=h.find('</section>',i)+10; sec=h[i:j]
k=sec.find('<div style="flex: 1; display: grid')
head=sec[:k].replace("Relative frequency, expected outcomes and two-way tables.","Two-way tables, tables of probabilities and relative frequency. Continues on page 2.")
newsec=head+grid([cell(13,G13),cell(14,G14),cell(15,G15),cell(16,G16),cell(17,G17),cell(18,G18)],2,3)+'</section>'
h=h[:i]+newsec+h[j:]
open(P+"h-relfreq.dc.html","w").write(h)
# ---------- page 2
h2=open(P+"h-relfreq-p2.dc.html").read()
i=h2.rfind('<section',0,h2.find('>Killer<')); j=h2.find('</section>',i)+10; ks=h2[i:j]
kk=ks.find('<div style="flex: 1; display: grid')
khead=ks[:kk].replace('flex: 6"','flex: 6"')
cells=[]
for n,q in enumerate(K,23):
    body=q[1] if isinstance(q,tuple) else q
    cells.append(cell(n,body))
knew=re.sub(r'flex: [\d.]+"','flex: 6"',khead,count=1)+grid(cells,2,6)+'</section>'
ghead=head.replace(">Great<",">Great <span style=\"font-size: 15px; font-weight: 600\">(continued)</span><").replace("Two-way tables, tables of probabilities and relative frequency. Continues on page 2.","Relative frequency and more two-way tables.")
ghead=re.sub(r'flex: [\d.]+"','flex: 2.2"',ghead,count=1)
gsec=ghead+grid([cell(19,G19),cell(20,G20),cell(21,G21),cell(22,G22)],2,2)+'</section>'
h2=h2[:i]+gsec+knew+h2[j:]
open(P+"h-relfreq-p2.dc.html","w").write(h2)
print("built")
