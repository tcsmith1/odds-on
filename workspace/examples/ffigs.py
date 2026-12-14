"""Foundation lesson-example figures. Same style as figs.py (Higher)."""
from figs import *   # gfig, seg, poly, ang, side, lab, tick, arrow_mark, axes_grid, save, P, INK, RUST, GRID, np, plt, matplotlib
SAND = "#F3F1EB"

def f04_rect():
    f, ax = gfig(4.6, 2.6); pts = [P(p) for p in [(0, 0), (4.4, 0), (4.4, 2.0), (0, 2.0)]]; poly(ax, pts, fill=SAND)
    side(ax, pts[0], pts[1], "2x + 5", 0.32); side(ax, pts[1], pts[2], "x − 1", 0.62)
    ax.set_xlim(-0.3, 5.4); ax.set_ylim(-0.7, 2.3); save(f, "f04_rect")

def f06_tri():
    f, ax = gfig(4.6, 3.2); A, B = P((0, 0)), P((5, 0)); C = P((1.6, 2.9)); poly(ax, [A, B, C], fill=SAND)
    ang(ax, A, 0, dirn(A, C), 0.55, "x", 0.95, fs=18)
    ang(ax, B, dirn(B, C), 180, 0.55, "2x + 10", 1.45, fs=15)
    ang(ax, C, dirn(C, A), dirn(C, B), 0.45, "3x − 10", 0.95, fs=15)
    ax.set_xlim(-0.4, 5.4); ax.set_ylim(-0.4, 3.3); save(f, "f06_tri")

def f10_sq():
    f, ax = gfig(3.4, 3.4); pts = [P(p) for p in [(0, 0), (3, 0), (3, 3), (0, 3)]]; poly(ax, pts, fill=SAND)
    side(ax, pts[0], pts[1], "1 m = 100 cm", 0.32, fs=15); lab(ax, (3.35, 1.5), "1 m = 100 cm", fs=15, rotation=90)
    ax.text(1.5, 1.5, "1 m²", fontsize=22, ha="center", va="center", color=RUST, fontweight="bold")
    ax.set_xlim(-0.3, 3.7); ax.set_ylim(-0.7, 3.3); save(f, "f10_sq")

def f14_nl():
    f, ax = plt.subplots(figsize=(5.6, 1.6)); ax.axis("off")
    ax.annotate("", (10.6, 0), (-10.6, 0), arrowprops=dict(arrowstyle="<->", color=INK, lw=1.6))
    for x in range(-10, 11):
        ax.plot([x, x], [-0.22, 0.22], color=INK, lw=1.4 if x % 5 else 2.0)
        if x % 2 == 0: ax.text(x, -0.38, str(x).replace("-", "−"), ha="center", va="top", fontsize=17, color=INK)
    ax.set_xlim(-11, 11); ax.set_ylim(-1.25, 0.5); save(f, "f14_nl")

def f16_rect():
    f, ax = gfig(4.4, 2.6); pts = [P(p) for p in [(0, 0), (4.2, 0), (4.2, 2.0), (0, 2.0)]]; poly(ax, pts, fill=SAND)
    side(ax, pts[0], pts[1], "x + 5", 0.32); side(ax, pts[1], pts[2], "x", 0.32)
    ax.set_xlim(-0.3, 4.9); ax.set_ylim(-0.7, 2.3); save(f, "f16_rect")

def f17_tp():
    f, ax = gfig(5.6, 2.6)
    T = [P((0, 0)), P((4, 0)), P((1.4, 2.4))]; poly(ax, T, fill=SAND)
    ax.plot([1.4, 1.4], [0, 2.4], color=INK, lw=1.3, ls="--"); ang(ax, (1.4, 0), 0, 90, 0.25, right=True)
    side(ax, T[0], T[1], "10 cm", 0.3); lab(ax, (1.95, 1.0), "6 cm", fs=15)
    lab(ax, (2.0, -0.95), "(a)", fs=16, fontweight="bold")
    Q = [P((5.0, 0)), P((8.6, 0)), P((9.6, 1.6)), P((6.0, 1.6))]; poly(ax, Q, fill=SAND)
    ax.plot([6.0, 6.0], [0, 1.6], color=INK, lw=1.3, ls="--"); ang(ax, (6.0, 0), 0, 90, 0.25, right=True)
    side(ax, Q[0], Q[1], "9 cm", 0.3); lab(ax, (6.55, 0.75), "4 cm", fs=15)
    lab(ax, (7.3, -0.95), "(b)", fs=16, fontweight="bold")
    ax.set_xlim(-0.3, 9.9); ax.set_ylim(-1.2, 2.7); save(f, "f17_tp")

def f17_trap():
    f, ax = gfig(4.8, 3.0); pts = [P(p) * 0.45 for p in [(0, 0), (9, 0), (7, 4), (2, 4)]]; poly(ax, pts, fill=SAND)
    ax.plot([pts[3][0]] * 2, [0, pts[3][1]], color=INK, lw=1.3, ls="--"); ang(ax, (pts[3][0], 0), 0, 90, 0.22, right=True)
    side(ax, pts[0], pts[1], "9 cm", 0.3); side(ax, pts[2], pts[3], "5 cm", 0.3); lab(ax, (pts[3][0] + 0.42, 0.9), "4 cm", fs=15)
    ax.set_xlim(-0.3, 4.4); ax.set_ylim(-0.6, 2.3); save(f, "f17_trap")

def f17_L():
    f, ax = gfig(4.6, 3.8); s = 0.4
    pts = [P(p) * s for p in [(0, 0), (10, 0), (10, 5), (6, 5), (6, 8), (0, 8)]]; poly(ax, pts, fill=SAND)
    side(ax, pts[0], pts[1], "10 cm", 0.3); side(ax, pts[5], pts[0], "8 cm", 0.48)
    lab(ax, (8.6 * s, 5 * s + 0.24), "4 cm", fs=16); lab(ax, (6 * s + 0.45, 7.4 * s), "3 cm", fs=16)
    ax.set_xlim(-0.8, 4.6); ax.set_ylim(-0.6, 3.6); save(f, "f17_L")

def f17_path():
    f, ax = gfig(4.8, 3.4); s = 0.38
    outer = [P(p) * s for p in [(0, 0), (12, 0), (12, 8), (0, 8)]]; inner = [P(p) * s for p in [(1, 1), (11, 1), (11, 7), (1, 7)]]
    poly(ax, outer, fill="#E4E2DA"); poly(ax, inner, fill="#E7F3EB")
    ax.text(6 * s, 4 * s, "lawn", fontsize=16, ha="center", va="center", color=INK)
    side(ax, inner[0], inner[1], "10 m", -0.28, fs=14); side(ax, inner[3], inner[0], "6 m", -0.4, fs=14)
    lab(ax, (6 * s, 7.5 * s), "path, 1 m wide", fs=13)
    ax.set_xlim(-0.3, 4.9); ax.set_ylim(-0.3, 3.4); save(f, "f17_path")

def f18_lp():
    f, ax = gfig(4.2, 4.6)
    O = P((1.6, 2.9)); seg(ax, (-0.2, 2.9), (3.6, 2.9)); e = O + 1.7 * np.array([np.cos(np.radians(55)), np.sin(np.radians(55))]); seg(ax, O, e)
    ang(ax, O, 0, 55, 0.45, "x", 0.82, fs=20); ang(ax, O, 55, 180, 0.4, "125°", 0.9, fs=17)
    Q = P((1.7, 0.9))
    for d in (30, 130, 270): e = Q + 1.25 * np.array([np.cos(np.radians(d)), np.sin(np.radians(d))]); seg(ax, Q, e)
    ang(ax, Q, 30, 130, 0.32, "100°", 0.75, fs=16); ang(ax, Q, 130, 270, 0.32, "140°", 0.8, fs=16); ang(ax, Q, 270, 30, 0.32, "y", 0.66, fs=20)
    ax.plot(*Q, "o", color=INK, ms=4)
    ax.set_xlim(-0.3, 3.8); ax.set_ylim(-0.45, 4.5); save(f, "f18_lp")

def f18_par():
    f, ax = gfig(5, 3.4); t = np.radians(65)
    seg(ax, (-0.5, 0), (4.4, 0)); seg(ax, (-0.5, 2), (4.4, 2)); B = P((1, 0)); T = P((1 + 2 / np.tan(t), 2))
    seg(ax, B - 0.9 * np.array([np.cos(t), np.sin(t)]), T + 0.9 * np.array([np.cos(t), np.sin(t)]))
    arrow_mark(ax, (-0.5, 0), (4.4, 0), 0.82); arrow_mark(ax, (-0.5, 2), (4.4, 2), 0.82)
    ang(ax, T, 180, 245, 0.45, "65°", 0.9, fs=15)
    ang(ax, B, 0, 65, 0.45, "p", 0.82, fs=19)
    ang(ax, B, 65, 180, 0.4, "q", 0.72, fs=19)
    ax.set_xlim(-0.7, 4.6); ax.set_ylim(-1.0, 3.0); save(f, "f18_par")

def f24_tree():
    f, ax = gfig(3.6, 3.2)
    nodes = {"60": (1.8, 3.0), "6": (0.9, 1.9), "10": (2.7, 1.9), "2a": (0.4, 0.8), "3": (1.4, 0.8), "2b": (2.2, 0.8), "5": (3.2, 0.8)}
    for a, b in [("60", "6"), ("60", "10"), ("6", "2a"), ("6", "3"), ("10", "2b"), ("10", "5")]:
        pa, pb = P(nodes[a]), P(nodes[b]); d = (pb - pa) / np.linalg.norm(pb - pa); seg(ax, pa + d * 0.28, pb - d * 0.28, lw=1.6)
    for k, (x, y) in nodes.items():
        txt = k.rstrip("ab"); prime = txt in ("2", "3", "5")
        if prime: ax.add_patch(matplotlib.patches.Circle((x, y), 0.25, fill=False, ec=RUST, lw=2))
        ax.text(x, y, txt, fontsize=18, ha="center", va="center", color=RUST if prime else INK, fontweight="bold" if prime else "normal")
    ax.set_xlim(0, 3.6); ax.set_ylim(0.4, 3.35); save(f, "f24_tree")

def f26_L():
    f, ax = gfig(4.6, 3.8); s = 0.4
    pts = [P(p) * s for p in [(0, 0), (10, 0), (10, 5), (6, 5), (6, 8), (0, 8)]]; poly(ax, pts, fill=SAND)
    side(ax, pts[0], pts[1], "10 cm", 0.3); side(ax, pts[1], pts[2], "5 cm", 0.48); side(ax, pts[4], pts[5], "6 cm", 0.3); side(ax, pts[5], pts[0], "8 cm", 0.48)
    ax.set_xlim(-0.8, 4.9); ax.set_ylim(-0.6, 3.6); save(f, "f26_L")

def f27_grid():
    f, ax = axes_grid(-5, 5)
    for n, (x, y) in {"A": (3, 2), "B": (-4, 1), "C": (2, -3), "D": (-3, 0), "E": (-2, -4)}.items():
        ax.plot(x, y, "x", color=RUST, ms=10, mew=2.5); ax.text(x + 0.25, y + 0.3, n, fontsize=16, fontweight="bold", color=RUST)
    save(f, "f27_grid")

def f30_match():
    f, ax = gfig(5.6, 1.9)
    def sq(x0, n):
        for i in range(n):
            x = x0 + i
            if i == 0: seg(ax, (x, 0), (x, 1), lw=3, c=RUST)
            seg(ax, (x, 0), (x + 1, 0), lw=3, c=RUST); seg(ax, (x, 1), (x + 1, 1), lw=3, c=RUST); seg(ax, (x + 1, 0), (x + 1, 1), lw=3, c=RUST)
    for x0, n, lab_ in [(0, 1, "4 sticks"), (2.0, 2, "7 sticks"), (5.0, 3, "10 sticks")]:
        sq(x0, n); ax.text(x0 + n / 2, -0.45, lab_, ha="center", va="top", fontsize=14, color=INK)
    ax.set_xlim(-0.3, 8.3); ax.set_ylim(-1.0, 1.2); save(f, "f30_match")

FFIGS = {k: v for k, v in globals().items() if k.startswith("f") and k[1:3].isdigit() and callable(v)}
def make(name): FFIGS[name]()
