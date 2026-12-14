import sys; sys.path.insert(0, "/home/claude/ucheck"); sys.path.insert(0, "/home/claude/examples")
import ufigs
from ufigs import *
import numpy as np, matplotlib.pyplot as plt, matplotlib
OR = "#C2410C"; BLU = "#1E5A9E"
OUT = "/home/claude/blurt/fig/"
def sv(f, name): f.savefig(OUT + name + ".png", dpi=220, bbox_inches="tight", pad_inches=0.03); plt.close(f)
def mini(w=1.5, h=1.35):
    f, ax = plt.subplots(figsize=(w, h)); ax.set_aspect("equal"); ax.axis("off"); return f, ax
def cap(ax, t, y): ax.text(0, y, t, ha="center", va="top", fontsize=8.5, color=INK)
def angle_facts():
    f, axs = plt.subplots(1, 4, figsize=(6.4, 1.75))
    for ax in axs: ax.set_aspect("equal"); ax.axis("off")
    ax = axs[0]; O = P((0, 0)); seg(ax, (-1.2, 0), (1.2, 0), lw=1.6); seg(ax, O, O + 1.1*P((np.cos(np.radians(60)), np.sin(np.radians(60)))), lw=1.6)
    ang(ax, O, 0, 60, 0.35, "a", 0.62, fs=10, c=OR); ang(ax, O, 60, 180, 0.28, "b", 0.55, fs=10, c=BLU); ax.text(0, -0.25, "a + b = 180°", ha="center", va="top", fontsize=8.5)
    ax.set_xlim(-1.3, 1.3); ax.set_ylim(-0.6, 1.1)
    ax = axs[1]
    for d in (80, 200, 320): seg(ax, O, O + 1.0*P((np.cos(np.radians(d)), np.sin(np.radians(d)))), lw=1.6)
    ang(ax, O, 80, 200, 0.42, "a", 0.68, fs=10, c=OR); ang(ax, O, 200, 320, 0.3, "b", 0.58, fs=10, c=BLU); ang(ax, O, -40, 80, 0.2, "c", 0.5, fs=10, c="#3D6B35")
    ax.text(0, -1.0, "a + b + c = 360°", ha="center", va="top", fontsize=8.5); ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.35, 1.1)
    ax = axs[2]
    for d in (30, 150): u = P((np.cos(np.radians(d)), np.sin(np.radians(d)))); seg(ax, O - 1.1*u, O + 1.1*u, lw=1.6)
    ang(ax, O, 30, 150, 0.35, "a", 0.6, fs=10, c=OR); ang(ax, O, 210, 330, 0.35, "a", 0.6, fs=10, c=OR); ang(ax, O, 150, 210, 0.3, "b", 0.55, fs=10, c=BLU); ang(ax, O, -30, 30, 0.3, "b", 0.55, fs=10, c=BLU)
    ax.text(0, -0.75, "vertically opposite\nangles are equal", ha="center", va="top", fontsize=8.5); ax.set_xlim(-1.3, 1.3); ax.set_ylim(-1.3, 0.75)
    ax = axs[3]; A, B, C = P((-1, 0)), P((1, 0)), P((-0.2, 1.1)); poly(ax, [A, B, C], lw=1.6)
    ang(ax, A, 0, dirn(A, C), 0.3, "a", 0.55, fs=10, c=OR); ang(ax, B, dirn(B, C), 180, 0.3, "b", 0.55, fs=10, c=BLU); ang(ax, C, dirn(C, A), dirn(C, B), 0.22, "c", 0.45, fs=10, c="#3D6B35")
    ax.text(0, -0.2, "a + b + c = 180°", ha="center", va="top", fontsize=8.5); ax.set_xlim(-1.3, 1.3); ax.set_ylim(-0.6, 1.3)
    sv(f, "angle_facts")
def parallel():
    f, axs = plt.subplots(1, 3, figsize=(6.0, 1.9))
    t = np.radians(60); u = np.array([np.cos(t), np.sin(t)])
    def base(ax):
        ax.set_aspect("equal"); ax.axis("off")
        seg(ax, (-1.3, 0), (1.3, 0), lw=1.5); seg(ax, (-1.3, 1), (1.3, 1), lw=1.5)
        arrow_mark(ax, (-1.3, 0), (1.3, 0), 0.85); arrow_mark(ax, (-1.3, 1), (1.3, 1), 0.85)
        B = P((-0.29, 0)); T = B + u / np.sin(t); seg(ax, B - 0.3*u, T + 0.35*u, lw=1.5); ax.set_xlim(-1.4, 1.4); ax.set_ylim(-0.85, 1.4); return B, T
    ax = axs[0]; B, T = base(ax); ang(ax, B, 0, 60, 0.3, "", c=OR); ang(ax, T, 180, 240, 0.3, "", c=OR); ax.text(0, -0.38, "Alternate: equal", ha="center", va="top", fontsize=8.5)
    ax = axs[1]; B, T = base(ax); ang(ax, B, 0, 60, 0.3, "", c=BLU); ang(ax, T, 0, 60, 0.3, "", c=BLU); ax.text(0, -0.38, "Corresponding: equal", ha="center", va="top", fontsize=8.5)
    ax = axs[2]; B, T = base(ax); ang(ax, B, 0, 60, 0.3, "", c="#3D6B35"); ang(ax, T, 240, 360, 0.22, "", c="#3D6B35"); ax.text(0, -0.38, "Co-interior: add to 180°", ha="center", va="top", fontsize=8.5)
    sv(f, "parallel")
def circ(ax):
    ax.set_aspect("equal"); ax.axis("off"); ax.add_patch(matplotlib.patches.Circle((0, 0), 1, fill=False, ec=INK, lw=1.4)); ax.set_xlim(-1.35, 1.35); ax.set_ylim(-1.75, 1.3)
def cp(d): return P((np.cos(np.radians(d)), np.sin(np.radians(d))))
def theorems():
    f, axs = plt.subplots(2, 4, figsize=(6.6, 3.7)); axs = axs.ravel()
    caps = ["Centre = 2 × circumference", "Semicircle = 90°", "Same segment: equal", "Cyclic quad: opposite\nangles add to 180°",
            "Tangent meets radius\nat 90°", "Two tangents: equal", "Perpendicular from centre\nbisects a chord", "Alternate segment"]
    for ax, c in zip(axs, caps): circ(ax); ax.text(0, -1.18, c, ha="center", va="top", fontsize=7.8)
    O = P((0, 0)); kw = dict(lw=1.3)
    ax = axs[0]; A, B, C = cp(220), cp(320), cp(95)
    for p, q in [(O, A), (O, B), (C, A), (C, B)]: seg(ax, p, q, **kw)
    ang(ax, O, dirn(O, A), dirn(O, B), 0.2, "2x", 0.42, fs=8, c=OR); ang(ax, C, dirn(C, A), dirn(C, B), 0.3, "x", 0.55, fs=8, c=OR); dot(ax, O)
    ax = axs[1]; A, B, C = cp(180), cp(0), cp(65); poly(ax, [A, B, C], **kw); dot(ax, O); ang(ax, C, dirn(C, A), dirn(C, B), 0.16, right=True)
    ax = axs[2]; A, B, C, D = cp(215), cp(325), cp(60), cp(120)
    for p, q in [(A, C), (B, C), (A, D), (B, D)]: seg(ax, p, q, **kw)
    ang(ax, C, dirn(C, A), dirn(C, B), 0.28, "x", 0.5, fs=8, c=OR); ang(ax, D, dirn(D, A), dirn(D, B), 0.28, "x", 0.5, fs=8, c=OR)
    ax = axs[3]; A, B, C, D = cp(210), cp(320), cp(35), cp(130); poly(ax, [A, B, C, D], **kw)
    ang(ax, A, dirn(A, B), dirn(A, D), 0.25, "a", 0.45, fs=8, c=OR); ang(ax, C, dirn(C, D), dirn(C, B), 0.25, "180 − a", 0.62, fs=7, c=BLU)
    ax = axs[4]; T = cp(90); seg(ax, O, T, **kw); seg(ax, T + P((-1.1, 0)), T + P((1.1, 0)), **kw); dot(ax, O); ang(ax, T, 270, 360, 0.16, right=True)
    ax = axs[5]; d = 1.55; th = np.degrees(np.arccos(1 / d)); E = P((0, -d)); t1, t2 = cp(270 - th), cp(270 + th)
    seg(ax, E, t1, **kw); seg(ax, E, t2, **kw); tick(ax, E, t1); tick(ax, E, t2); dot(ax, O); ax.set_ylim(-2.25, 1.2)
    for t in ax.texts: t.set_y(-1.72)
    ax = axs[6]; A, B = cp(200), cp(340); seg(ax, A, B, **kw); M = (A + B) / 2; seg(ax, O, M, **kw); dot(ax, O); tick(ax, A, M); tick(ax, M, B); ang(ax, M, 90, 180, 0.13, right=True)
    ax = axs[7]; A = cp(270); seg(ax, A + P((-1.1, 0)), A + P((1.1, 0)), **kw); B, C = cp(20), cp(140); poly(ax, [A, B, C], **kw)
    ang(ax, A, 0, dirn(A, B), 0.32, "x", 0.52, fs=8, c=OR); ang(ax, C, dirn(C, A), dirn(C, B), 0.3, "x", 0.5, fs=8, c=OR)
    sv(f, "theorems")
def soh():
    f, ax = mini(2.2, 1.5); A, B, C = P((0, 0)), P((2.4, 0)), P((2.4, 1.4)); poly(ax, [A, B, C], lw=1.6)
    ang(ax, B, 90, 180, 0.18, right=True); ang(ax, A, 0, dirn(A, C), 0.45, "θ", 0.7, fs=11, c=OR)
    ax.text(1.05, 0.95, "hyp", fontsize=10, rotation=30, ha="center"); ax.text(2.62, 0.7, "opp", fontsize=10, va="center"); ax.text(1.2, -0.12, "adj", fontsize=10, ha="center", va="top")
    ax.set_xlim(-0.2, 3.1); ax.set_ylim(-0.4, 1.6); sv(f, "soh")
def shapes(name="shapes", hi=True):
    f, axs = plt.subplots(1, 5, figsize=(6.6, 1.05)); x = np.linspace(-2, 2, 400)
    data = [("y = x²", x, x**2), ("y = −x²", x, -x**2), ("y = x³", x, x**3), ("y = 1/x", None, None)] + ([("y = kˣ", x, 2**x)] if hi else [])
    if not hi: plt.close(f); f, axs = plt.subplots(1, 4, figsize=(5.4, 1.05))
    for ax, (t, X, Y) in zip(axs, data):
        ax.axhline(0, color=INK, lw=0.8); ax.axvline(0, color=INK, lw=0.8); ax.set_xticks([]); ax.set_yticks([])
        for s in ax.spines.values(): s.set_visible(False)
        if X is None:
            for xs in (np.linspace(0.12, 2, 100), np.linspace(-2, -0.12, 100)): ax.plot(xs, 1 / xs, color=BLU, lw=1.8)
            ax.set_ylim(-4, 4)
        else: ax.plot(X, Y, color=BLU, lw=1.8)
        if t == "y = kˣ": ax.set_ylim(-0.5, 4); ax.plot(0, 1, "o", ms=3, color=OR)
        ax.set_title(t, fontsize=9)
    sv(f, name)
angle_facts(); parallel(); theorems(); soh(); shapes(); shapes("shapes_f", False)

def pyth():
    f, ax = mini(2.2, 1.4); A, B, C = P((0, 0)), P((2.4, 0)), P((2.4, 1.4)); poly(ax, [A, B, C], lw=1.6)
    ang(ax, B, 90, 180, 0.18, right=True)
    ax.text(1.0, 0.98, "hypotenuse", fontsize=9.5, rotation=30, ha="center", color=OR, fontweight="bold")
    ax.set_xlim(-0.2, 2.8); ax.set_ylim(-0.25, 1.6); sv(f, "pyth")
pyth()
