import sys; sys.path.insert(0, "/home/claude/ucheck")
from ufigs import *
import numpy as np, matplotlib.pyplot as plt
from matplotlib.patches import Wedge, Arc, Rectangle, Polygon
plt.rcParams["mathtext.fontset"] = "custom"; plt.rcParams["mathtext.rm"] = "Carlito"; plt.rcParams["font.family"] = "Carlito"
BL = "…………"
def tree2(name, a, b, p1, p2, w=5.6, h=3.6, fs=15):
    """Two-stage tree. a=first labels (2), b=second labels (2), p1=(pa, pb) strings, p2=[(pa|a, pb|a),(pa|b, pb|b)]."""
    f, ax = plt.subplots(figsize=(w, h)); ax.axis("off")
    O = (0, 0); A = (2, 1.2); B = (2, -1.2)
    for E, lab_, pr, dy in ((A, a[0], p1[0], 0.28), (B, a[1], p1[1], -0.28)):
        ax.plot([O[0], E[0] - 0.05], [O[1], E[1]], color=INK, lw=1.6)
        ax.text(E[0] + 0.12, E[1], lab_, va="center", fontsize=fs, color=INK)
        ax.text(0.7, E[1]/2 + dy*2.0, pr, ha="center", va="center", fontsize=fs, color=INK)
    for k, (S, prs) in enumerate(((A, p2[0]), (B, p2[1]))):
        s0 = (S[0] + 0.95, S[1])
        for j, (dy, lab_) in enumerate(((0.6, b[0]), (-0.6, b[1]))):
            E = (s0[0] + 2, S[1] + dy)
            ax.plot([s0[0], E[0] - 0.05], [S[1], E[1]], color=INK, lw=1.6)
            ax.text(E[0] + 0.12, E[1], lab_, va="center", fontsize=fs, color=INK)
            ax.text(s0[0] + 0.7, S[1] + dy/2 + (0.55 if dy > 0 else -0.55), prs[j], ha="center", va="center", fontsize=fs, color=INK)
    ax.text(1.0, 2.85, "1st", ha="center", fontsize=13, color="#4A4E57"); ax.text(4.0, 2.85, "2nd", ha="center", fontsize=13, color="#4A4E57")
    ax.set_xlim(-0.2, 6.3); ax.set_ylim(-2.3, 3.1); save(f, name)
def semi(name):
    f, ax = gfig(4.2, 2.4); ax.add_patch(Wedge((0, 0), 2, 0, 180, fill=False, lw=2, ec=INK)); seg(ax, (-2, 0), (2, 0))
    ax.text(0, -0.3, "10 cm", ha="center", va="center", fontsize=15); ax.set_xlim(-2.3, 2.3); ax.set_ylim(-0.6, 2.2); save(f, name)
def sector(name, deg, rlab, alab, w=4.0, h=3.4, start=None):
    f, ax = gfig(w, h); st0 = 90 - deg/2 if start is None else start
    ax.add_patch(Wedge((0, 0), 2, st0, st0 + deg, fill=False, lw=2, ec=INK))
    ang(ax, (0, 0), st0, st0 + deg, 0.42, alab, 0.8, fs=15)
    m = np.radians(st0); ax.text(1.15*np.cos(m) + 0.5*np.sin(m), 1.15*np.sin(m) - 0.5*np.cos(m), rlab, ha="center", va="center", fontsize=15)
    ax.plot(0, 0, "o", color=INK, ms=4); ax.text(0, -0.35, "O", fontsize=14, ha="center")
    ax.set_xlim(-2.4, 2.6); ax.set_ylim(-0.7, 2.2); ax.set_aspect("equal"); save(f, name)
def sqquarter(name):
    f, ax = gfig(3.4, 3.4); ax.add_patch(Polygon([(0, 0), (2, 0), (2, 2), (0, 2)], closed=True, fill=True, fc="#E8D6CC", ec=INK, lw=2))
    ax.add_patch(Wedge((0, 0), 2, 0, 90, fc="white", ec=INK, lw=2))
    for p_, l_, d in (((0, 0), "A", (-0.18, -0.18)), ((2, 0), "B", (0.18, -0.18)), ((2, 2), "C", (0.18, 0.18)), ((0, 2), "D", (-0.18, 0.18))): lab(ax, p_, l_, *d, fs=15)
    ax.text(1, -0.3, "10 cm", ha="center", fontsize=14); ax.set_xlim(-0.5, 2.5); ax.set_ylim(-0.6, 2.4); ax.set_aspect("equal"); save(f, name)
if __name__ == "__main__":
    tree2("n40_t1", ("Red", "Blue"), ("Red", "Blue"), (r"$\dfrac{3}{10}$", BL), [(BL, BL), (BL, BL)])
    tree2("n40_t4", ("Red", "Green"), ("Red", "Green"), (r"$\dfrac{5}{8}$", BL), [(r"$\dfrac{4}{7}$", BL), (BL, BL)])
    semi("n41_semi"); sector("n41_sec", 75, "8 cm", "75°"); sector("n41_sec120", 120, "6 cm", "120°"); sqquarter("n41_sq")

GR = "#C9C6BB"
def gridax(w, h, xlo, xhi, ylo, yhi, xmaj, ymaj, xmin, ymin, xlab, ylab, yticks=True):
    f, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(xlo, xhi); ax.set_ylim(ylo, yhi)
    ax.set_xticks(np.arange(xlo, xhi + 1e-9, xmaj)); ax.set_xticks(np.arange(xlo, xhi + 1e-9, xmin), minor=True)
    ax.set_yticks(np.arange(ylo, yhi + 1e-9, ymaj)); ax.set_yticks(np.arange(ylo, yhi + 1e-9, ymin), minor=True)
    ax.grid(which="major", color="#A9A69A", lw=0.8); ax.grid(which="minor", color="#E2DFD6", lw=0.5); ax.set_axisbelow(True)
    for sp in ("top", "right"): ax.spines[sp].set_visible(False)
    ax.set_xlabel(xlab, fontsize=13); ax.set_ylabel(ylab, fontsize=13); ax.tick_params(labelsize=12)
    if not yticks: ax.set_yticklabels([])
    return f, ax
def hist(ax, edges, fds, col="#E8D6CC"):
    for a, b, d in zip(edges[:-1], edges[1:], fds): ax.add_patch(Rectangle((a, 0), b - a, d, fc=col, ec=INK, lw=1.6))
def n45():
    f, ax = gridax(6.2, 3.6, 140, 190, 0, 6, 10, 1, 2, 0.2, "Height (h cm)", "Frequency density")
    hist(ax, [140, 150, 155, 160, 170, 190], [1.2, 4.0, 5.6, 2.2, 0.4]); save(f, "n45_A")
    f, ax = gridax(6.2, 3.6, 0, 50, 0, 3.5, 10, 0.5, 2, 0.1, "Time (t minutes)", "Frequency density"); save(f, "n45_grid")
    f, ax = gridax(5.6, 3.2, 0, 40, 0, 9, 5, 1, 1, 1, "Mass (m kg)", "Frequency density", yticks=False)
    hist(ax, [0, 10, 15, 25, 40], [3, 8, 5, 2]); save(f, "n45_B")
def boxplot(ax, y, v, h=0.5, col=INK):
    mn, lq, md, uq, mx = v
    ax.plot([mn, lq], [y, y], color=col, lw=1.8); ax.plot([uq, mx], [y, y], color=col, lw=1.8)
    ax.add_patch(Rectangle((lq, y - h/2), uq - lq, h, fill=False, ec=col, lw=1.8)); ax.plot([md, md], [y - h/2, y + h/2], color=col, lw=1.8)
    for e in (mn, mx): ax.plot([e, e], [y - h/3, y + h/3], color=col, lw=1.8)
def bpfig(name, plots, lo=0, hi=60, maj=10, mn=2, xlab="", h=2.0):
    f, ax = plt.subplots(figsize=(6.2, h)); ax.set_xlim(lo, hi); ax.set_ylim(0, len(plots) + 0.6 if plots else 2)
    ax.set_xticks(np.arange(lo, hi + 1e-9, maj)); ax.set_xticks(np.arange(lo, hi + 1e-9, mn), minor=True)
    ax.grid(axis="x", which="major", color="#A9A69A", lw=0.8); ax.grid(axis="x", which="minor", color="#E2DFD6", lw=0.5); ax.set_axisbelow(True)
    ax.set_yticks([]); [ax.spines[s].set_visible(False) for s in ("top", "right", "left")]
    for i, (lab_, v) in enumerate(plots):
        yy = len(plots) - i; boxplot(ax, yy, v); ax.text(lo - (hi - lo)*0.02, yy, lab_, ha="right", va="center", fontsize=13)
    ax.set_xlabel(xlab, fontsize=13); ax.tick_params(labelsize=12); save(f, name)
def n46():
    bpfig("n46_bp", [("", (12, 20, 26, 35, 48))], xlab="Score", h=1.6)
    f, ax = gridax(6.2, 4.2, 0, 60, 0, 120, 10, 10, 2, 2, "Time (t minutes)", "Cumulative frequency")
    ax.plot([0, 10, 20, 30, 40, 50, 60], [0, 9, 30, 66, 96, 111, 120], color=INK, lw=1.8, marker="o", ms=3.5); save(f, "n46_cf")
    bpfig("n46_blank", [], xlab="", h=1.5)
    bpfig("n46_cmp", [("Boys", (8, 22, 30, 38, 52)), ("Girls", (14, 30, 36, 41, 50))], xlab="Test mark", h=2.3)
    f, ax = gridax(6.2, 4.0, 0, 100, 0, 60, 20, 10, 4, 2, "Mass (m kg)", "Cumulative frequency"); save(f, "n46_cfgrid")
def n48():
    f, ax = gfig(3.6, 3.4); pts = [P((np.cos(np.radians(90 + 72*k)), np.sin(np.radians(90 + 72*k)))) for k in range(5)]
    poly(ax, pts); seg(ax, pts[0], pts[2])
    for p_, l_ in zip(pts, "ABCDE"): lab(ax, p_*1.18, l_, fs=15)
    ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.2, 1.4); ax.set_aspect("equal"); save(f, "n48_pent")
if __name__ == "__main__":
    n45(); n46(); n48()

def n50():
    f, ax = gridax(6.2, 3.8, 0, 150, 0, 35, 30, 5, 6, 1, "Time", "Distance from home (km)")
    ax.set_xticklabels(["9:00", "9:30", "10:00", "10:30", "11:00", "11:30"])
    ax.plot([0, 30, 60, 105, 150], [0, 15, 15, 30, 0], color=INK, lw=2); save(f, "n50_dt")
    f, ax = gridax(6.2, 3.4, 0, 16, 0, 14, 2, 2, 1, 1, "Time (s)", "Velocity (m/s)")
    ax.plot([0, 4, 10, 16], [0, 12, 12, 0], color=INK, lw=2); save(f, "n50_vt")
    f, ax = gridax(5.4, 4.2, 0, 8, 0, 16, 1, 2, 0.2, 0.4, "Time (s)", "Velocity (m/s)")
    t = np.linspace(0, 8, 200); ax.plot(t, 0.25*t**2, color=INK, lw=2); save(f, "n50_curve")
def _vecarrow(ax, a, b, lab_, side=1, fs=16, off=0.22, at=0.5):
    a, b = P(a), P(b); m = a + at*(b - a); d = b - a; nrm = np.array([-d[1], d[0]])/np.linalg.norm(d)
    ax.annotate("", xy=m + d*0.08, xytext=m - d*0.08, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.6, mutation_scale=16))
    ax.text(*(m + side*off*nrm), lab_, fontsize=fs, fontweight="bold", ha="center", va="center", color=INK)
def n51():
    O, A, B = (0, 0), (1.2, 2.4), (3.6, 0)
    f, ax = gfig(4.2, 3.0); poly(ax, [O, A, B]); M = (P(A) + P(B))/2; ax.plot(*M, "o", color=INK, ms=4)
    _vecarrow(ax, O, A, "a", side=1); _vecarrow(ax, O, B, "b", side=-1)
    for p_, l_, d in ((O, "O", (-0.2, -0.1)), (A, "A", (0, 0.22)), (B, "B", (0.22, -0.1)), (M, "M", (0.22, 0.12))): lab(ax, p_, l_, *d, fs=15)
    ax.set_xlim(-0.4, 4.0); ax.set_ylim(-0.5, 2.8); ax.set_aspect("equal"); save(f, "n51_tri")
    O, A, B, C = (0, 0), (3.2, 0), (4.4, 2.0), (1.2, 2.0)
    f, ax = gfig(4.6, 2.8); poly(ax, [O, A, B, C]); _vecarrow(ax, O, A, "a", side=-1); _vecarrow(ax, O, C, "c", side=1)
    for p_, l_, d in ((O, "O", (-0.2, -0.15)), (A, "A", (0.2, -0.15)), (B, "B", (0.2, 0.15)), (C, "C", (-0.2, 0.15))): lab(ax, p_, l_, *d, fs=15)
    ax.set_xlim(-0.5, 4.9); ax.set_ylim(-0.6, 2.4); ax.set_aspect("equal"); save(f, "n51_par")
    O, A, B = (0, 0), (1.2, 2.4), (3.6, 0); M = (P(O) + P(A))/2; N = (P(O) + P(B))/2
    f, ax = gfig(4.2, 3.0); poly(ax, [O, A, B]); seg(ax, M, N, lw=1.5)
    _vecarrow(ax, O, A, "a", side=1, off=0.3, at=0.25); _vecarrow(ax, O, B, "b", side=-1, at=0.25)
    for p_, l_, d in ((O, "O", (-0.2, -0.1)), (A, "A", (0, 0.22)), (B, "B", (0.22, -0.1)), (M, "M", (-0.3, 0.05)), (N, "N", (0, -0.25))): lab(ax, p_, l_, *d, fs=15)
    ax.set_xlim(-0.4, 4.0); ax.set_ylim(-0.5, 2.8); ax.set_aspect("equal"); save(f, "n51_mn")
    O, A, B, C = (0, 0), (3.2, 0), (4.4, 2.0), (1.2, 2.0); M = (P(A) + P(B))/2; Pp = P(M)*2/3
    f, ax = gfig(4.6, 2.8); poly(ax, [O, A, B, C]); seg(ax, O, M, lw=1.4); seg(ax, A, C, lw=1.4); ax.plot(*Pp, "o", color=INK, ms=4)
    _vecarrow(ax, O, A, "a", side=-1); _vecarrow(ax, O, C, "c", side=1)
    for p_, l_, d in ((O, "O", (-0.2, -0.15)), (A, "A", (0.2, -0.15)), (B, "B", (0.2, 0.15)), (C, "C", (-0.2, 0.15)), (M, "M", (0.25, 0)), (Pp, "P", (0.05, 0.25))): lab(ax, p_, l_, *d, fs=15)
    ax.set_xlim(-0.5, 4.9); ax.set_ylim(-0.6, 2.4); ax.set_aspect("equal"); save(f, "n51_par2")
def n52():
    f, ax = gfig(5.6, 2.4)
    A, B, C = P((0, 0)), P((2.0, 0)), P((0.6, 1.4)); poly(ax, [A, B, C])
    D, E, F_ = P((3.0, 0)), P((6.0, 0)), P((3.9, 2.1)); poly(ax, [D, E, F_])
    for p_, l_, d in ((A, "A", (-0.15, -0.15)), (B, "B", (0.15, -0.15)), (C, "C", (0, 0.18)), (D, "D", (-0.15, -0.15)), (E, "E", (0.15, -0.15)), (F_, "F", (0, 0.18))): lab(ax, p_, l_, *d, fs=14)
    side(ax, A, B, "6 cm", off=0.25, fs=13); side(ax, B, C, "8 cm", off=0.35, fs=13); side(ax, D, E, "9 cm", off=0.25, fs=13); side(ax, D, F_, "10.5 cm", off=-0.55, fs=13)
    ax.set_xlim(-0.4, 6.4); ax.set_ylim(-0.6, 2.5); ax.set_aspect("equal"); save(f, "n52_sim")
    f, ax = gfig(4.6, 3.4); A_, D_, E_ = P((1.6, 3.0)), P((0, 0)), P((4.2, 0)); B_, C_ = A_ + 0.4*(D_ - A_), A_ + 0.4*(E_ - A_)
    poly(ax, [A_, D_, E_]); seg(ax, B_, C_); arrow_mark(ax, B_, C_, 0.55); arrow_mark(ax, D_, E_, 0.55)
    for p_, l_, d in ((A_, "A", (0, 0.2)), (B_, "B", (-0.22, 0)), (C_, "C", (0.22, 0)), (D_, "D", (-0.15, -0.18)), (E_, "E", (0.15, -0.18))): lab(ax, p_, l_, *d, fs=14)
    side(ax, A_, B_, "4 cm", off=0.42, fs=13); side(ax, B_, D_, "6 cm", off=0.42, fs=13); side(ax, B_, C_, "5 cm", off=0.22, fs=13)
    ax.set_xlim(-0.6, 4.8); ax.set_ylim(-0.5, 3.4); ax.set_aspect("equal"); save(f, "n52_nest")
if __name__ == "__main__":
    n50(); n51(); n52()

def tri(name, Pts, vl, sides, angs, w=4.4, h=3.0, fs=14):
    Pts = [P(p) for p in Pts]; f, ax = gfig(w, h); poly(ax, Pts); cen = sum(Pts)/3
    for i, (p_, l_) in enumerate(zip(Pts, vl)):
        d = p_ - cen; d = d/np.linalg.norm(d); lab(ax, p_ + 0.28*d, l_, fs=15)
    for (i, j), s_ in sides.items():
        a, b = Pts[i], Pts[j]; m = (a + b)/2; dd = b - a; nrm = np.array([-dd[1], dd[0]])/np.linalg.norm(dd)
        if np.dot(nrm, m - cen) < 0: nrm = -nrm
        ax.text(*(m + 0.42*nrm), s_, ha="center", va="center", fontsize=fs, color=INK)
    for i, s_ in angs.items():
        v = Pts[i]; o = [Pts[k] for k in range(3) if k != i]; a1, a2 = dirn(v, o[0]), dirn(v, o[1])
        if (a2 - a1) % 360 > 180: a1, a2 = a2, a1
        ang(ax, v, a1, a2, 0.42, s_, 0.8, fs=fs)
    xs = [p[0] for p in Pts]; ys = [p[1] for p in Pts]
    ax.set_xlim(min(xs) - 0.7, max(xs) + 0.7); ax.set_ylim(min(ys) - 0.6, max(ys) + 0.6); ax.set_aspect("equal"); save(f, name)
def polar(r, d): return (r*np.cos(np.radians(d)), r*np.sin(np.radians(d)))
def n55_n58():
    f, ax = gfig(4.0, 3.0); A, B, C, D = P((0, 2.2)), P((3.4, 0)), P((0.2, 0)), P((3.2, 2.2)); M = (A + B)/2
    seg(ax, A, B); seg(ax, C, D); seg(ax, A, C, lw=1.5); seg(ax, B, D, lw=1.5)
    for p_, l_, d in ((A, "A", (-0.2, 0.1)), (B, "B", (0.2, -0.1)), (C, "C", (-0.2, -0.1)), (D, "D", (0.2, 0.1)), (M, "M", (0, 0.32))): lab(ax, p_, l_, *d, fs=15)
    ax.set_xlim(-0.5, 3.9); ax.set_ylim(-0.5, 2.7); ax.set_aspect("equal"); save(f, "n55_cross")
    f, ax = gfig(3.8, 3.4); A, B, C = P((1.5, 2.6)), P((0, 0)), P((3, 0)); t = 0.35
    D, E, F_ = A + t*(B - A), B + t*(C - B), C + t*(A - C); poly(ax, [A, B, C]); poly(ax, [D, E, F_], lw=1.5)
    for p_, l_, d in ((A, "A", (0, 0.22)), (B, "B", (-0.2, -0.15)), (C, "C", (0.2, -0.15)), (D, "D", (-0.22, 0.05)), (E, "E", (0, -0.25)), (F_, "F", (0.22, 0.05))): lab(ax, p_, l_, *d, fs=15)
    ax.set_xlim(-0.4, 3.4); ax.set_ylim(-0.5, 3.0); ax.set_aspect("equal"); save(f, "n55_equi")
    s = 0.3
    tri("n56_q1", [(0, 0), (11.28*s, 0), polar(12.02*s, 40)], "ABC", {(1, 2): "8 cm", (0, 2): "x"}, {0: "40°", 1: "75°"})
    tri("n56_q2", [(0, 0), (12.59*s, 0), polar(9*s, 52)], "PQR", {(1, 2): "10 cm", (0, 2): "9 cm"}, {0: "52°", 1: "θ"})
    tri("n57_q1", [(0, 0), (9*s, 0), polar(7*s, 50)], "ABC", {(0, 1): "9 cm", (0, 2): "7 cm", (1, 2): "x"}, {0: "50°"})
    tri("n57_q2", [(0, 0), (7*s*1.15, 0), polar(5*s*1.15, 95.74)], "CAB", {(0, 1): "7 cm", (0, 2): "5 cm", (1, 2): "9 cm"}, {0: "θ"})
    tri("n58_q1", [(0, 0), (11*s, 0), polar(8*s, 40)], "PQR", {(0, 1): "11 cm", (0, 2): "8 cm"}, {0: "40°"})
    f, ax = gfig(3.4, 3.2); O = P((0, 0)); r = 1.6; a1, a2 = 40, 140
    ax.add_patch(plt.Circle((0, 0), r, fill=False, ec=INK, lw=1.6)); A_, B_ = P(polar(r, a1)), P(polar(r, a2))
    xs = np.linspace(np.radians(a1), np.radians(a2), 60); pts = np.c_[r*np.cos(xs), r*np.sin(xs)]
    ax.add_patch(Polygon(np.vstack([pts, [B_, A_]]), closed=True, fc="#E8D6CC", ec="none")); seg(ax, A_, B_); seg(ax, O, A_, lw=1.5); seg(ax, O, B_, lw=1.5)
    ang(ax, O, a1, a2, 0.35, "100°", 0.7, fs=13); ax.plot(0, 0, "o", color=INK, ms=4); lab(ax, O, "O", 0, -0.25, fs=14)
    lab(ax, A_, "A", 0.2, 0.05, fs=14); lab(ax, B_, "B", -0.2, 0.05, fs=14); ax.text(0.95, -0.35, "6 cm", fontsize=13)
    seg(ax, O, polar(r, -40), lw=1.2); ax.set_xlim(-1.9, 1.9); ax.set_ylim(-1.9, 1.9); ax.set_aspect("equal"); save(f, "n58_seg")
if __name__ == "__main__":
    n55_n58()

def f33():
    f, ax = gridax(4.6, 4.6, -5, 5, -5, 5, 1, 1, 1, 1, "x", "y")
    ax.axhline(0, color=INK, lw=1.2); ax.axvline(0, color=INK, lw=1.2)
    xs = np.array([-5, 5]); ax.plot(xs, [4, 4], color=RUST, lw=2); ax.plot([-3, -3], [-5, 5], color=RUST, lw=2); ax.plot(xs, xs, color=RUST, lw=2); ax.plot(xs, -xs, color=RUST, lw=2)
    for t_, xy in (("A", (1.6, 4.25)), ("B", (-2.75, -4.6)), ("C", (2.45, 1.45)), ("D", (-1.75, 2.35))): ax.text(*xy, t_, fontsize=15, fontweight="bold", color=RUST)
    save(f, "nf33_lines")
    f, ax = gridax(4.4, 5.2, -2, 4, -4, 8, 1, 1, 1, 1, "x", "y"); ax.axhline(0, color=INK, lw=1.2); ax.axvline(0, color=INK, lw=1.2); save(f, "nf33_grid")
if __name__ == "__main__":
    f33()

def f38_39():
    f, ax = gridax(5.0, 4.0, 0, 50, 0, 80, 10, 10, 2, 2, "Miles", "Kilometres"); ax.plot([0, 50], [0, 80], color=INK, lw=2); save(f, "nf38_conv")
    f, ax = gridax(6.2, 3.6, 0, 180, 0, 20, 30, 5, 6, 1, "Time", "Distance from home (km)")
    ax.set_xticklabels(["10:00", "10:30", "11:00", "11:30", "12:00", "12:30", "13:00"]); ax.plot([0, 60, 90, 165], [0, 18, 18, 0], color=INK, lw=2); save(f, "nf38_ride")
    f, ax = plt.subplots(figsize=(5.4, 3.4)); days = ["Mon", "Tue", "Wed", "Thu", "Fri"]; vals = [12, 18, 9, 15, 21]
    ax.bar(days, vals, color="#E8D6CC", edgecolor=INK, lw=1.4, width=0.6); ax.set_yticks(range(0, 25, 2)); ax.set_ylim(0, 24); ax.grid(axis="y", color="#E2DFD6"); ax.set_axisbelow(True)
    ax.set_ylabel("Books borrowed", fontsize=13); [ax.spines[s].set_visible(False) for s in ("top", "right")]; ax.tick_params(labelsize=12); save(f, "nf39_bar")
    f, ax = plt.subplots(figsize=(3.6, 3.6)); angs = [("Walk", 90), ("Bus", 120), ("Car", 105), ("Cycle", 45)]; st = 90
    for lab_, a in angs:
        ax.add_patch(Wedge((0, 0), 1, st - a, st, fc="white", ec=INK, lw=1.6)); m = np.radians(st - a/2); ax.text(0.6*np.cos(m), 0.6*np.sin(m), f"{lab_}\n{a}°", ha="center", va="center", fontsize=13); st -= a
    m = np.radians(90 - 90 - 120 - 105/2)
    ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.1); ax.set_aspect("equal"); ax.axis("off"); save(f, "nf39_pie")
    f, ax = plt.subplots(figsize=(3.2, 3.2)); ax.add_patch(plt.Circle((0, 0), 1, fill=False, ec=INK, lw=1.6)); ax.plot([0, 0], [0, 1], color=INK, lw=1.4); ax.plot(0, 0, "o", color=INK, ms=3)
    ax.set_xlim(-1.1, 1.1); ax.set_ylim(-1.1, 1.1); ax.set_aspect("equal"); ax.axis("off"); save(f, "nf39_blank")
if __name__ == "__main__":
    f38_39()

from figs import venn as _venn
def f40():
    f, ax = gfig(3.8, 3.6); r = 1.6; ax.add_patch(plt.Circle((0, 0), r, fill=False, ec=INK, lw=1.8)); O = P((0, 0)); ax.plot(0, 0, "o", color=INK, ms=4)
    seg(ax, O, polar(r, 40)); ax.text(*(P(polar(0.8, 40)) + P((-0.12, 0.18))), "A", fontsize=15, fontweight="bold", color=RUST)
    seg(ax, polar(r, 200), polar(r, 20)); ax.text(*(P(polar(0.55, 200)) + P((0.0, -0.28))), "B", fontsize=15, fontweight="bold", color=RUST)
    seg(ax, polar(r, 235), polar(r, 305)); ax.text(0, -1.12, "C", fontsize=15, fontweight="bold", color=RUST, ha="center")
    T_ = P(polar(r, 130)); d = P((np.cos(np.radians(40)), np.sin(np.radians(40)))); seg(ax, T_ - 1.2*d, T_ + 1.2*d); ax.text(*(T_ + 1.1*d + P((0.12, 0.05))), "D", fontsize=15, fontweight="bold", color=RUST)
    th = np.linspace(np.radians(-30), np.radians(10), 30); ax.plot(1.78*np.cos(th), 1.78*np.sin(th), color=RUST, lw=3); ax.text(1.95, -0.35, "E", fontsize=15, fontweight="bold", color=RUST)
    ax.text(0.1, -0.25, "O", fontsize=13); ax.set_xlim(-2.5, 2.4); ax.set_ylim(-2.0, 2.4); ax.set_aspect("equal"); save(f, "nf40_circ")
def ftree(name, root, mid, leaf, lab1, lab2, w=5.6, h=3.4):
    f, ax = plt.subplots(figsize=(w, h)); ax.axis("off")
    def bx(x, y, t): ax.add_patch(Rectangle((x - 0.42, y - 0.25), 0.84, 0.5, fc="white", ec=INK, lw=1.5)); ax.text(x, y, t, ha="center", va="center", fontsize=14)
    R_ = (0.5, 0); M = [(3, 1.3), (3, -1.3)]; L = [(5.6, 2.0), (5.6, 0.6), (5.6, -0.6), (5.6, -2.0)]
    bx(*R_, root)
    for i, (m_, t) in enumerate(zip(M, mid)):
        ax.plot([R_[0] + 0.42, m_[0] - 0.42], [R_[1], m_[1]], color=INK, lw=1.4); bx(*m_, t)
        ax.text((R_[0] + m_[0])/2 - 0.1, (R_[1] + m_[1])/2 + (0.32 if i == 0 else -0.32), lab1[i], ha="center", va="center", fontsize=12.5)
        for j in range(2):
            l_ = L[2*i + j]; ax.plot([m_[0] + 0.42, l_[0] - 0.42], [m_[1], l_[1]], color=INK, lw=1.4); bx(*l_, leaf[2*i + j])
            ax.text((m_[0] + l_[0])/2 + 0.05, (m_[1] + l_[1])/2 + (0.25 if j == 0 else -0.25), lab2[j], ha="center", va="center", fontsize=12.5)
    ax.set_xlim(0, 6.2); ax.set_ylim(-2.5, 2.5); save(f, name)
def rtf(name, w, h, labs, theta="θ", fs=14):
    A, B, C = P((0, 0)), P((w, 0)), P((w, h)); f, ax = gfig(4.2, 3.0); poly(ax, [A, B, C])
    s_ = 0.22; ax.plot([w - s_, w - s_, w], [0, s_, s_], color=INK, lw=1.2)
    ang(ax, A, 0, np.degrees(np.arctan2(h, w)), 0.55, theta, 0.95, fs=fs)
    for (a, b), t in labs.items():
        p1, p2 = [A, B, C][a], [A, B, C][b]; m = (p1 + p2)/2; dd = p2 - p1; nrm = np.array([-dd[1], dd[0]])/np.linalg.norm(dd); cen = (A + B + C)/3
        if np.dot(nrm, m - cen) < 0: nrm = -nrm
        ax.text(*(m + 0.5*nrm), t, ha="center", va="center", fontsize=fs)
    ax.set_xlim(-0.5, w + 0.8); ax.set_ylim(-0.6, h + 0.4); ax.set_aspect("equal"); save(f, name)
def numline(name, specs, lo=-5, hi=5, h=None):
    n = len(specs); f, ax = plt.subplots(figsize=(6.0, 0.85*n + 0.2 if h is None else h)); ax.axis("off")
    for i, sp in enumerate(specs):
        y = n - 1 - i; ax.plot([lo - 0.3, hi + 0.3], [y, y], color=INK, lw=1.3)
        for k in range(lo, hi + 1): ax.plot([k, k], [y - 0.08, y + 0.08], color=INK, lw=1); ax.text(k, y - 0.3, str(k).replace("-", "−"), ha="center", fontsize=11)
        if sp is None: continue
        a, ca, b, cb = sp; yy = y + 0.25
        ax.plot([lo - 0.3 if a is None else a, hi + 0.3 if b is None else b], [yy, yy], color=RUST, lw=2.2)
        if a is None: ax.annotate("", xy=(lo - 0.3, yy), xytext=(lo, yy), arrowprops=dict(arrowstyle="-|>", color=RUST, lw=2))
        if b is None: ax.annotate("", xy=(hi + 0.3, yy), xytext=(hi, yy), arrowprops=dict(arrowstyle="-|>", color=RUST, lw=2))
        for v_, c_ in ((a, ca), (b, cb)):
            if v_ is not None: ax.plot(v_, yy, "o", ms=8, mfc=RUST if c_ else "white", mec=RUST, mew=2)
        ax.text(lo - 0.9, y, f"({'abcd'[i]})", fontsize=12, va="center")
    ax.set_xlim(lo - 1.1, hi + 0.5); ax.set_ylim(-0.6, n - 0.4); save(f, name)
def f40_49():
    f40()
    _venn("nf45_v1", "14", "6", "18", "12", "Cat", "Dog"); _venn("nf45_blank", "", "", "", "", "A", "B"); _venn("nf45_blank2", "", "", "", "", "F", "T")
    ftree("nf46_t1", "80", ["50", ""], ["35", "", "12", ""], ["adult", "child"], ["card", "cash"])
    ftree("nf46_blank", "", ["", ""], ["", "", "", ""], ["", ""], ["", ""])
    rtf("nf47_name", 3.2, 2.0, {(0, 1): "q", (1, 2): "p", (0, 2): "r"})
    rtf("nf47_q3a", 3.2, 2.2, {(0, 2): "12 cm", (1, 2): "x"}, "40°"); rtf("nf47_q3b", 3.2, 2.6, {(0, 2): "20 cm", (0, 1): "x"}, "50°")
    rtf("nf47_q4a", 3.2, 1.9, {(0, 1): "9 cm", (1, 2): "x"}, "32°"); rtf("nf47_q4b", 3.0, 2.5, {(0, 2): "15 cm", (0, 1): "x"}, "55°")
    rtf("nf47_q5a", 3.0, 2.5, {(1, 2): "7 cm", (0, 2): "10 cm"}); rtf("nf47_q5b", 2.2, 2.9, {(0, 1): "5 cm", (1, 2): "8 cm"}); rtf("nf47_q6", 3.6, 1.7, {(1, 2): "6 cm", (0, 2): "x"}, "25°")
    numline("nf49_read", [(-1, False, None, False), (None, False, 3, True), (-2, True, 4, False), (0, True, None, False)])
    numline("nf49_blank", [None, None, None])
if __name__ == "__main__":
    f40_49()
