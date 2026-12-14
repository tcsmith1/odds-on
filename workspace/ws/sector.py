import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Arc
import numpy as np
plt.rcParams["font.family"]="STIXGeneral"
S=[(6,60),(10,72),(12,150),(8,135),(15,48),(9,40),(12,90),(5,216),(14,45),("7.5",120)]
for i,(r,a) in enumerate(S,1):
    fig,ax=plt.subplots(figsize=(4.2,3.0),dpi=200); ax.set_aspect("equal"); ax.axis("off")
    R=1.0
    ax.add_patch(Wedge((0,0),R,0,a,fill=False,lw=1.8,ec="black"))
    ax.add_patch(Arc((0,0),0.36,0.36,theta1=0,theta2=a,lw=1.2))
    m=np.radians(a/2); lr=0.33 if a>=60 else 0.42
    ax.text(lr*np.cos(m)+0.04,lr*np.sin(m),f"{a}°",fontsize=14,ha="left" if a<150 else "center",va="center")
    ax.text(R/2,-0.1,f"{r} cm",fontsize=14,ha="center",va="top")
    xs=[R*np.cos(np.radians(t)) for t in np.linspace(0,a,100)]+[0]; ys=[R*np.sin(np.radians(t)) for t in np.linspace(0,a,100)]+[0]
    ax.set_xlim(min(xs+[-0.1])-0.1, max(xs)+1.0); ax.set_ylim(min(ys+[-0.25])-0.05, max(ys)+0.1)
    ax.text(max(xs)+0.25, max(ys), "Not drawn\naccurately", fontsize=13, va="top")
    fig.savefig(f"eq/sec{i}.png",bbox_inches="tight",pad_inches=0.05,facecolor="white"); plt.close(fig)
print("ok")
