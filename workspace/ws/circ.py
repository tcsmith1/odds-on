import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Arc
import numpy as np
plt.rcParams["font.family"]="DejaVu Sans"

def pt(deg, r=1.0): return np.array([r*np.cos(np.radians(deg)), r*np.sin(np.radians(deg))])
def ang(v): return np.degrees(np.arctan2(v[1], v[0]))

def mark(ax, V, P1, P2, label, rad=0.22, italic=False, off=1.9):
    a1, a2 = ang(P1-V), ang(P2-V)
    d = (a2-a1) % 360
    if d > 180: a1, a2 = a2, a1; d = 360-d
    ax.add_patch(Arc(V, 2*rad, 2*rad, theta1=a1, theta2=a1+d, lw=1.1))
    m = np.radians(a1+d/2)
    ax.text(V[0]+off*rad*np.cos(m), V[1]+off*rad*np.sin(m), label, fontsize=13, ha="center", va="center",
            style="italic" if italic else "normal", family="DejaVu Serif" if italic else "DejaVu Sans")

def lab(ax, p, s, d, dist=0.12):
    v = np.array(d)/np.linalg.norm(d)
    ax.text(p[0]+dist*v[0], p[1]+dist*v[1], s, fontsize=14, ha="center", va="center", style="italic")

def draw(fn, phi=135, half=78, cdeg=None, tang=True, radii=False, chords=True, Plab=None, Olab=None, Clab=None, Clab_italic=True, OFF_O=2.2, OFF_P=1.75):
    fig, ax = plt.subplots(figsize=(5.2, 4.6), dpi=200); ax.set_aspect("equal"); ax.axis("off")
    O = np.array([0.0, 0.0]); ax.add_patch(Circle(O, 1, fill=False, lw=1.4))
    ax.plot(0, 0, "ko", ms=3); ax.text(0.08, -0.02, "O", fontsize=13, va="center", style="italic")
    A, B = pt(phi-half), pt(phi+half)
    # make A the lower-left one for labelling consistency
    pts = [O, A, B]
    if tang:
        P = pt(phi, 1/np.cos(np.radians(half)))
        for T in (A, B):
            u = (T-P)/np.linalg.norm(T-P)
            E = T + 0.45*u
            ax.plot([P[0], E[0]], [P[1], E[1]], "k", lw=1.4)
        lab(ax, P, "P", P-O, 0.13); pts.append(P)
        if Plab: mark(ax, P, A, B, Plab, rad=0.28, italic=Plab.startswith("x") or Plab=="y", off=OFF_P)
    if radii:
        ax.plot([0, A[0]], [0, A[1]], "k", lw=1.3); ax.plot([0, B[0]], [0, B[1]], "k", lw=1.3)
        if Olab: mark(ax, O, A, B, Olab, rad=0.16, italic=Olab.startswith("x"), off=OFF_O)
    if cdeg is not None:
        C = pt(cdeg)
        if chords:
            ax.plot([A[0], C[0]], [A[1], C[1]], "k", lw=1.3); ax.plot([B[0], C[0]], [B[1], C[1]], "k", lw=1.3)
        lab(ax, C, "C", C, 0.12)
        if Clab: mark(ax, C, A, B, Clab, rad=0.2, italic=Clab_italic, off=1.9)
    lab(ax, A, "A", A-(pt(phi) if False else O), 0.12); lab(ax, B, "B", B, 0.12)
    allp = np.array(pts + [pt(t) for t in range(0, 360, 10)])
    ax.set_xlim(allp[:, 0].min()-0.35, allp[:, 0].max()+0.35); ax.set_ylim(allp[:, 1].min()-0.35, allp[:, 1].max()+0.75)
    ax.text(allp[:, 0].max()+0.35, allp[:, 1].max()+0.72, "Not drawn\naccurately", fontsize=11, ha="right", va="top")
    fig.savefig(fn, bbox_inches="tight", pad_inches=0.05, facecolor="white"); plt.close(fig)

# Q1: P = 50, find x at C  (half = (180-50)/2 = 65)
draw("eq/c1.png", phi=135, half=65, cdeg=-20, Plab="50°", Clab="x")
# Q2: x = 58 at C, find angle APB = y  (AOB = 116 -> half 58)
draw("eq/c2.png", phi=150, half=58, cdeg=0, Plab="y", Clab="58°", Clab_italic=False)
# Q3: AOB = 124, find x at C, no tangents
draw("eq/c3.png", phi=90, half=62, cdeg=-90, tang=False, radii=True, Olab="124°", Clab="x")
# Q4: AOB = 140, find x at P
draw("eq/c4.png", phi=180, half=70, tang=True, radii=True, Olab="140°", Plab="x", OFF_O=3.2)
# Q5: C = x, P = x + 30
draw("eq/c5.png", phi=120, half=50, cdeg=-40, Plab="x + 30°", Clab="x", OFF_P=2.1)
print("ok")
