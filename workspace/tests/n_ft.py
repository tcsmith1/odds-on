from fractions import Fraction as FF
from fh import frac, Fr as FD
from fgen import B
from geo import svgwrap, _t, INK
S={}
def ftree(vals,labs,show,W=300,H=170):
    """vals: total,A,B,A1,A2,B1,B2. labs: (A,B,(A1,A2),(B1,B2)) or None for blank labels. show: set of indices to print."""
    v=[str(x) if i in show else "" for i,x in enumerate(vals)]
    def box(xc,yc,t,w=46,h=22):
        return f'<rect x="{xc-w/2}" y="{yc-h/2}" width="{w}" height="{h}" rx="3" fill="{"#FFFFFF" if t else "#F2F0EA"}" stroke="{INK}" stroke-width="1.4"/>'+_t(xc,yc+5,t,13,w=600)
    x0,x1,x2=26,136,250; y0=H/2; ys1=(y0-42,y0+42); ys2=((y0-64,y0-22),(y0+22,y0+64))
    L=labs or ("","",("",""),("",""))
    b=""
    for i in range(2):
        b+=f'<line x1="{x0+23}" y1="{y0}" x2="{x1-23}" y2="{ys1[i]}" stroke="{INK}" stroke-width="1.3"/>'+_t((x0+x1)/2-4,(y0+ys1[i])/2+(-9 if i==0 else 17),L[i],11)
        for j in range(2):
            b+=f'<line x1="{x1+23}" y1="{ys1[i]}" x2="{x2-23}" y2="{ys2[i][j]}" stroke="{INK}" stroke-width="1.3"/>'+_t(x1+23+(x2-x1-46)*0.38,ys1[i]+(ys2[i][j]-ys1[i])*0.38+(-7 if j==0 else 15),L[2+i][j],10.5)
            b+=box(x2,ys2[i][j],v[3+2*i+j])
        b+=box(x1,ys1[i],v[1+i])
    b+=box(x0,y0,v[0])
    return '<div style="margin-top: 4px">'+svgwrap(W,H,"Frequency tree",b)+'</div>'
def chk(v): t,a,b_,a1,a2,b1,b2=v; assert a+b_==t and a1+a2==a and b1+b2==b_, v
def F(n,d): f=FF(n,d); return FD(str(n),str(d)) if f.denominator==d else FD(str(n),str(d))+" = "+frac(f)
def names(v,labs,show): 
    nm=["total",labs[0],labs[1],f"{labs[0]}, {labs[2][0]}",f"{labs[0]}, {labs[2][1]}",f"{labs[1]}, {labs[3][0]}",f"{labs[1]}, {labs[3][1]}"]
    return "; ".join(f"{nm[i]} {v[i]}" for i in range(7) if i not in show)
G=[];GA=[]
for text,v,labs,show,qb,ab,qc,ac in [
 ("50 people were asked: tea or coffee?",(50,20,30,12,8,9,21),("men","women",("tea","coffee"),("tea","coffee")),{0,1,3,5},"How many chose coffee?","29","A person is picked at random. Find P(woman who chose tea).",F(9,50)),
 ("40 students were asked how they get to school, and whether they were late today.",(40,25,15,4,21,6,9),("walk","bus",("late","on time"),("late","on time")),{0,1,3,5},"How many were late?","10","A student is picked at random. Find P(late).",F(10,40)),
 ("60 dogs at a rescue centre.",(60,24,36,10,14,20,16),("big","small",("brown","black"),("brown","black")),{0,2,3,6},"How many dogs are black?","30","A dog is picked at random. Find P(black).",F(30,60)),
 ("100 phones were checked for cracked screens.",(100,45,55,9,36,22,33),("Apple","other",("cracked","fine"),("cracked","fine")),{0,1,4,5},"How many phones were cracked?","31","A phone is picked at random. Find P(other make and cracked).",F(22,100))]:
    chk(v); G.append(f"{text}<br>a) Fill in the tree.<br>b) {qb}<br>c) {qc}"+ftree(v,labs,show)); GA.append(f"a) {names(v,labs,show)}<br>b) {ab} &nbsp;c) {ac}")
R=[];RA=[]
for text,v,labs,qb,ab in [
 ("80 pupils sat a test and 50 passed. 30 of those who passed had revised. 6 of those who failed had revised.",(80,50,30,30,20,6,24),("pass","fail",("revised","did not"),("revised","did not")),"A pupil is picked at random. Find P(did not revise).",F(44,80)),
 (f"120 people use a gym. {frac(FF(3,4))} are adults. {frac(FF(2,3))} of the adults swim. 12 of the children swim.",(120,90,30,60,30,12,18),("adult","child",("swim","no swim"),("swim","no swim")),"A person is picked at random. Find P(swims).",F(72,120))]:
    chk(v); R.append(f"{text}<br>a) Complete the frequency tree.<br>b) {qb}"+ftree(v,labs,set())); RA.append(f"a) {', '.join(map(str,v))} (total, {labs[0]}, {labs[1]}, then the four end boxes)<br>b) {ab}")
K=[];KA=[]
for text,v,labs,qb,ab in [
 ("240 students: boys : girls = 3 : 5. 40% of the boys and 30% of the girls have a part-time job.",(240,90,150,36,54,45,105),("boy","girl",("job","no job"),("job","no job")),"b) Find P(a student has a job).<br>c) A girl is picked at random. Find P(she has a job).",F(81,240)+" &nbsp;c) "+F(45,150)),
 ("80 patients: three times as many had the flu jab as did not. 6 with the jab got flu, and half of those without it got flu.",(80,60,20,6,54,10,10),("jab","no jab",("flu","no flu"),("flu","no flu")),"b) Find P(a patient got flu).<br>c) Were people with the jab less likely to get flu? Show how you decide.",F(16,80)+" &nbsp;c) Yes: "+F(6,60)+" against "+F(10,20)),
 ("200 people: P(adult) = 0.6. A quarter of the adults and 20 of the children are vegetarian.",(200,120,80,30,90,20,60),("adult","child",("veggie","not"),("veggie","not")),"b) Find P(a person is vegetarian).<br>c) What fraction of the vegetarians are children?",F(50,200)+" &nbsp;c) "+F(20,50)),
 ("A team played 50 games, 28 of them at home. They won 20 home games and 9 away games.",(50,28,22,20,8,9,13),("home","away",("won","not won"),("won","not won")),"b) Find P(a game was won).<br>c) What fraction of the away games were won?",F(29,50)+" &nbsp;c) "+F(9,22)),
 ("150 dogs: 40% are puppies. 15 puppies are trained, and 70 adult dogs are trained.",(150,60,90,15,45,70,20),("puppy","adult",("trained","not"),("trained","not")),"b) Find P(a dog is not trained).<br>c) Which group has the bigger fraction trained?",F(65,150)+" &nbsp;c) Adults: "+F(70,90)+" against "+F(15,60)),
 (f"120 people ate at a café. 70 had a starter, and {frac(FF(5,7))} of those had a dessert. 20 people had neither.",(120,70,50,50,20,30,20),("starter","no starter",("dessert","none"),("dessert","none")),"b) Find P(a person had a dessert).<br>c) Find P(a person had a dessert but no starter).",F(80,120)+" &nbsp;c) "+F(30,120))]:
    chk(v); K.append(f"{text}<br>a) Label the branches and fill in the tree.<br>{qb}"+ftree(v,None,set())); KA.append(f"a) {', '.join(map(str,v))} ({labs[0]}/{labs[1]}, then {labs[2][0]}/{labs[2][1]})<br>b) {ab}")
assert 90*0.4==36 and 150*0.3==45 and 200*0.6==120 and 150*0.4==60 and 70*5//7==50
S["f-freqtree"]=dict(title="Frequency trees",fs=12.5,afs=11.5,pages=[[B("Good",G,GA,"Some boxes are filled in. Fill in the rest, then answer the questions.","U280",cols=2,acols=1),
  B("Great",R,RA,"Use the information to complete each tree, then answer the probability question.","U280 U510",cols=2,acols=1)],
  [B("Killer",K,KA,"Exam-style. Label each tree and fill it in from the information. Give probabilities as fractions.","U280 U510",cols=2,acols=1)]])
