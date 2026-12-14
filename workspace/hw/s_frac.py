import sys, copy
from fractions import Fraction as Fr
sys.path.insert(0,'/home/claude/ws6')
import content2
from helpers import f
w=copy.deepcopy(content2.W["fractions"])
w["G"]+=["Write 15 as a fraction of 40.","Write 35 minutes as a fraction of an hour."]; w["GA"]+=[f(3,8),f(7,12)]
w["R"]+=["Write 45p as a fraction of £1.80.","Write 75&nbsp;cm as a fraction of 2&nbsp;m.","Write 3&nbsp;m as a fraction of 240&nbsp;cm."]; w["RA"]+=[f(1,4),f"{f(75,200)} = {f(3,8)}",f"{f(300,240)} = {f(5,4)}"]
assert Fr(15,40)==Fr(3,8) and Fr(35,60)==Fr(7,12) and Fr(45,180)==Fr(1,4) and Fr(75,200)==Fr(3,8) and Fr(300,240)==Fr(5,4)
w["ins"]=("One step. Simplify your answer.","Mixed numbers and more than one step. Q27–29: same units first.","Problem solving. Show your working.")
w["codes"]=("U736 U475 U544","U793 U224 U538","U874")
w["fs"]=13.5
S={"fractions":w}
