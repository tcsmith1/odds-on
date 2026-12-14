"""Match-mine diagrams: one clean, describable diagram per slide."""
import sys; sys.path.insert(0, "/home/claude/examples")
import os; os.chdir("/home/claude/mm"); os.makedirs("fig", exist_ok=True)
from figs import *
from matplotlib.patches import Circle, Rectangle, Polygon as PG
SAND = "#F3F1EB"; BLU = "#1F4E8C"; OR = RUST
def C(ax, r=2): ax.add_patch(Circle((0, 0), r, fill=False, ec=INK, lw=2.2))
def pt(a, r=2): return P((r * np.cos(np.radians(a)), r * np.sin(np.radians(a))))
def dot(ax, p, ms=5): ax.plot(*p, "o", color=INK, ms=ms, zorder=5)
def lims(ax, a=-2.7, b=2.7, c=-2.6, d=2.7): ax.set_xlim(a, b); ax.set_ylim(c, d)

# ---------------- circle theorems (H)
def ct_centre():
    f, ax = gfig(4.6, 4.6); C(ax); O = P((0, 0)); A, B, Pp = pt(215), pt(325), pt(100)
    seg(ax, Pp, A); seg(ax, Pp, B); seg(ax, O, A); seg(ax, O, B); dot(ax, O)
    ang(ax, Pp, dirn(Pp, A), dirn(Pp, B), 0.5, "x", 0.85, fs=20)
    ang(ax, O, dirn(O, A), dirn(O, B), 0.45, "2x", 0.8, fs=20, c=OR)
    lab(ax, O, "O", 0.0, 0.3); lab(ax, A, "A", -0.28, -0.15); lab(ax, B, "B", 0.28, -0.15); lab(ax, Pp, "P", 0, 0.3)
    lims(ax); save(f, "mm_ct_centre")
def ct_semi():
    f, ax = gfig(4.6, 4.6); C(ax); O = P((0, 0)); A, B, Cc = pt(180), pt(0), pt(118)
    seg(ax, A, B); seg(ax, A, Cc); seg(ax, B, Cc); dot(ax, O)
    ang(ax, Cc, dirn(Cc, A), dirn(Cc, B), 0.3, right=True, c=OR)
    lab(ax, O, "O", 0, -0.3); lab(ax, A, "A", -0.3, 0); lab(ax, B, "B", 0.3, 0); lab(ax, Cc, "C", -0.1, 0.32)
    lims(ax); save(f, "mm_ct_semi")
def ct_segment():
    f, ax = gfig(4.6, 4.6); C(ax); A, B, Cc, D = pt(205), pt(335), pt(70), pt(125)
    for X in (Cc, D): seg(ax, X, A); seg(ax, X, B)
    seg(ax, A, B, lw=1.4)
    ang(ax, Cc, dirn(Cc, A), dirn(Cc, B), 0.5, "x", 0.85, fs=20, c=OR); ang(ax, D, dirn(D, A), dirn(D, B), 0.5, "x", 0.85, fs=20, c=OR)
    lab(ax, A, "A", -0.3, -0.12); lab(ax, B, "B", 0.3, -0.12); lab(ax, Cc, "C", 0.15, 0.3); lab(ax, D, "D", -0.15, 0.3)
    lims(ax); save(f, "mm_ct_segment")
def ct_cyclic():
    f, ax = gfig(4.6, 4.6); C(ax); A, B, Cc, D = pt(200), pt(300), pt(25), pt(110)
    poly(ax, [A, B, Cc, D])
    ang(ax, A, dirn(A, B), dirn(A, D), 0.45, "x", 0.8, fs=20, c=OR); ang(ax, Cc, dirn(Cc, D), dirn(Cc, B), 0.45, "180° − x", 1.05, fs=16, c=OR)
    lab(ax, A, "A", -0.3, -0.1); lab(ax, B, "B", 0.1, -0.32); lab(ax, Cc, "C", 0.32, 0.05); lab(ax, D, "D", -0.1, 0.32)
    lims(ax); save(f, "mm_ct_cyclic")
def ct_tangent():
    f, ax = gfig(4.8, 4.6); C(ax); O = P((0, 0)); Pp = pt(0); seg(ax, O, Pp); dot(ax, O)
    seg(ax, Pp + P((0, -2.3)), Pp + P((0, 2.3)), c=OR)
    ang(ax, Pp, 90, 180, 0.3, right=True)
    lab(ax, O, "O", -0.2, -0.3); lab(ax, Pp, "P", 0.3, -0.3); ax.text(Pp[0] + 0.75, 2.1, "tangent", fontsize=15, color=OR, ha="center", va="center")
    lims(ax, -2.7, 3.4); save(f, "mm_ct_tangent")
def ct_twotan():
    f, ax = gfig(5.6, 4.4); C(ax, 1.6); O = P((0, 0)); T = P((4.2, 0)); a = np.degrees(np.arccos(1.6 / 4.2))
    A, B = pt(a, 1.6), pt(-a, 1.6)
    seg(ax, T, A, c=OR); seg(ax, T, B, c=OR); seg(ax, O, A, lw=1.6); seg(ax, O, B, lw=1.6); dot(ax, O)
    tick(ax, T, A); tick(ax, T, B)
    ang(ax, A, dirn(A, O), dirn(A, T), 0.22, right=True); ang(ax, B, dirn(B, T), dirn(B, O), 0.22, right=True)
    lab(ax, O, "O", -0.25, -0.25); lab(ax, A, "A", -0.1, 0.32); lab(ax, B, "B", -0.1, -0.32); lab(ax, T, "T", 0.3, 0)
    ax.set_xlim(-2.0, 4.8); ax.set_ylim(-2.1, 2.1); save(f, "mm_ct_twotan")
def ct_altseg():
    f, ax = gfig(4.8, 4.8); C(ax); A = pt(270); B, Cc = pt(20), pt(140)
    seg(ax, A + P((-2.4, 0)), A + P((2.4, 0)), c=OR); poly(ax, [A, B, Cc])
    ang(ax, A, 0, dirn(A, B), 0.55, "x", 0.9, fs=20, c=BLU); ang(ax, Cc, dirn(Cc, A), dirn(Cc, B), 0.5, "x", 0.85, fs=20, c=BLU)
    lab(ax, A, "A", 0, -0.35); lab(ax, B, "B", 0.3, 0.1); lab(ax, Cc, "C", -0.3, 0.12)
    lims(ax, -2.8, 2.8, -2.6, 2.5); save(f, "mm_ct_altseg")
def ct_chord():
    f, ax = gfig(4.6, 4.6); C(ax); O = P((0, 0)); A, B = pt(200), pt(340); M = (A + B) / 2
    seg(ax, A, B); seg(ax, O, M, c=OR); dot(ax, O); tick(ax, A, M); tick(ax, M, B)
    ang(ax, M, 0, 90, 0.22, right=True)
    lab(ax, O, "O", 0, 0.3); lab(ax, A, "A", -0.3, -0.05); lab(ax, B, "B", 0.3, -0.05); lab(ax, M, "M", 0, -0.32)
    lims(ax); save(f, "mm_ct_chord")

# ---------------- crossover
def parallel():
    f, ax = gfig(5.4, 3.8); t = np.radians(62)
    seg(ax, (-0.6, 0), (4.6, 0)); seg(ax, (-0.6, 2.2), (4.6, 2.2)); B = P((1.2, 0)); T = P((1.2 + 2.2 / np.tan(t), 2.2))
    seg(ax, B - 1.0 * np.array([np.cos(t), np.sin(t)]), T + 1.0 * np.array([np.cos(t), np.sin(t)]))
    arrow_mark(ax, (-0.6, 0), (4.6, 0), 0.85); arrow_mark(ax, (-0.6, 2.2), (4.6, 2.2), 0.85)
    ang(ax, T, 0, 62, 0.45, "62°", 0.85, fs=16)
    ang(ax, T, 180, 242, 0.45, "a", 0.82, fs=20, c=OR); ang(ax, B, 0, 62, 0.45, "b", 0.82, fs=20, c=OR); ang(ax, B, 62, 180, 0.4, "c", 0.75, fs=20, c=OR)
    ax.set_xlim(-0.8, 4.8); ax.set_ylim(-1.1, 3.3); save(f, "mm_parallel")
def isosceles():
    f, ax = gfig(5.4, 4.0); B, Cc = P((0, 0)), P((3, 0)); A = P((1.5, 1.5 * np.tan(np.radians(70)))); D = P((4.6, 0))
    poly(ax, [A, B, Cc]); seg(ax, Cc, D); tick(ax, A, B); tick(ax, A, Cc)
    ang(ax, A, dirn(A, B), dirn(A, Cc), 0.55, "40°", 0.95, fs=16); ang(ax, Cc, 0, dirn(Cc, A), 0.45, "x", 0.8, fs=20, c=OR)
    lab(ax, A, "A", 0, 0.3); lab(ax, B, "B", -0.25, -0.22); lab(ax, Cc, "C", 0, -0.32); lab(ax, D, "D", 0.15, -0.3)
    ax.set_xlim(-0.5, 5.0); ax.set_ylim(-0.6, 4.6); save(f, "mm_isosceles")
def line():
    f, ax = axes_grid(-3, 4, size=4.8, ylo=-3, yhi=6)
    xs = np.array([-1, 3.5]); ax.plot(xs, 2 * xs - 1, color=OR, lw=2.6)
    ax.plot([1, 2, 2], [1, 1, 3], color=BLU, lw=2, ls="--"); ax.text(1.5, 0.65, "1", color=BLU, fontsize=16, ha="center"); ax.text(2.2, 2, "2", color=BLU, fontsize=16)
    ax.plot(0, -1, "o", color=INK, ms=7); ax.text(-2.8, 5.2, "y = 2x − 1", fontsize=17, color=OR, fontweight="bold")
    save(f, "mm_line")
def graphs():
    f, axs = plt.subplots(2, 2, figsize=(5.4, 4.8)); xs = np.linspace(-3, 3, 400)
    specs = [("A", lambda x: x ** 2 - 3), ("B", lambda x: x ** 3 / 3), ("C", lambda x: 1 / x), ("D", lambda x: 2 - x)]
    for ax, (L_, fn) in zip(axs.flat, specs):
        ax.axhline(0, color=INK, lw=1.2); ax.axvline(0, color=INK, lw=1.2)
        if L_ == "C":
            for s_ in (xs[xs < -0.15], xs[xs > 0.15]): ax.plot(s_, fn(s_), color=OR, lw=2.6)
        else: ax.plot(xs, fn(xs), color=OR, lw=2.6)
        ax.set_xlim(-3, 3); ax.set_ylim(-5, 5); ax.set_xticks([]); ax.set_yticks([])
        for s_ in ax.spines.values(): s_.set_edgecolor("#C9C6BB")
        ax.text(-2.85, 3.8, L_, fontsize=19, fontweight="bold")
    f.subplots_adjust(wspace=0.08, hspace=0.08); save(f, "mm_graphs")
def ineq():
    f, axs = plt.subplots(2, 1, figsize=(6.2, 2.6))
    for ax, (lo, lc, hi, hc, lab_) in zip(axs, [(-2, False, 3, True, "A"), (1, True, None, None, "B")]):
        ax.axis("off"); ax.set_xlim(-5.6, 5.6); ax.set_ylim(-0.9, 0.9)
        ax.plot([-5, 5], [0, 0], color=INK, lw=1.6)
        for x in range(-5, 6): ax.plot([x, x], [-0.13, 0.13], color=INK, lw=1.3); ax.text(x, -0.25, str(x).replace("-", "−"), ha="center", va="top", fontsize=13)
        end = hi if hi is not None else 5.2
        ax.plot([lo, end], [0.45, 0.45], color=OR, lw=3)
        if hi is None: ax.annotate("", (5.4, 0.45), (4.6, 0.45), arrowprops=dict(arrowstyle="-|>", color=OR, lw=3, mutation_scale=16))
        for x, cl in [(lo, lc)] + ([(hi, hc)] if hi is not None else []):
            ax.plot(x, 0.45, "o", ms=12, mfc=OR if cl else "white", mec=OR, mew=2.5, zorder=5)
        ax.text(-5.5, 0.45, lab_, fontsize=18, fontweight="bold", va="center")
    save(f, "mm_ineq")
def venn_mm():
    f, ax = gfig(5.0, 3.5)
    ax.add_patch(Rectangle((0, 0), 10, 6.6, fill=False, ec=INK, lw=2))
    ax.add_patch(Circle((3.9, 3.2), 2.35, fill=False, ec=INK, lw=2)); ax.add_patch(Circle((6.1, 3.2), 2.35, fill=False, ec=INK, lw=2))
    ax.text(0.35, 6.0, "ξ", fontsize=20, style="italic"); ax.text(1.35, 5.35, "A", fontsize=19, fontweight="bold"); ax.text(8.25, 5.35, "B", fontsize=19, fontweight="bold")
    for x_, s_ in ((2.75, "7"), (5.0, "4"), (7.25, "9")): ax.text(x_, 3.2, s_, fontsize=20, ha="center", va="center")
    ax.text(9.1, 0.6, "5", fontsize=20, ha="center", va="center")
    ax.set_xlim(-0.2, 10.2); ax.set_ylim(-0.2, 6.8); save(f, "mm_venn")
def pythag():
    f, ax = gfig(4.8, 3.6); A, B, Cc = P((0, 0)), P((4, 0)), P((0, 3)); poly(ax, [A, B, Cc], fill=SAND)
    ang(ax, A, 0, 90, 0.3, right=True); side(ax, A, B, "8 cm", 0.32); side(ax, Cc, A, "6 cm", 0.55); ax.text(2.3, 1.85, "x", fontsize=22, color=OR, style="italic", ha="center", va="center")
    ax.set_xlim(-1.0, 4.5); ax.set_ylim(-0.7, 3.4); save(f, "mm_pythag")
def soh():
    f, ax = gfig(5.0, 3.6); A, B, Cc = P((0, 0)), P((4.4, 0)), P((4.4, 2.6)); poly(ax, [A, B, Cc], fill=SAND)
    ang(ax, B, 90, 180, 0.3, right=True); ang(ax, A, 0, dirn(A, Cc), 0.8, "35°", 1.25, fs=16)
    lab(ax, (2.0, 1.6), "12 cm", fs=17); side(ax, B, Cc, "x", 0.35)
    ax.set_xlim(-0.4, 5.2); ax.set_ylim(-0.5, 3.0); save(f, "mm_soh")
def enlarge():
    f, ax = plt.subplots(figsize=(5.4, 4.4)); ax.set_aspect("equal"); ax.axis("off")
    for x in range(0, 11): ax.plot([x, x], [0, 8], color=GRID, lw=0.8)
    for y in range(0, 9): ax.plot([0, 10], [y, y], color=GRID, lw=0.8)
    Cc = P((1, 1)); A_ = [P(p) for p in [(3, 2), (5, 2), (3, 4)]]; B_ = [Cc + 2 * (p - Cc) for p in A_]
    for p, q in zip(A_, B_): ax.plot([Cc[0], q[0]], [Cc[1], q[1]], color="#9A9890", lw=1.2, ls="--")
    ax.add_patch(PG(A_, closed=True, fc="#D9E4F2", ec=INK, lw=2)); ax.add_patch(PG(B_, closed=True, fc="#F6E3D8", ec=OR, lw=2.2))
    ax.plot(*Cc, "o", color=INK, ms=7); ax.text(Cc[0] - 0.4, Cc[1] - 0.45, "C", fontsize=16, fontweight="bold")
    ax.text(3.4, 2.4, "A", fontsize=16, fontweight="bold"); ax.text(6.0, 3.6, "B", fontsize=16, fontweight="bold", color=OR)
    ax.set_xlim(-0.3, 10.3); ax.set_ylim(-0.3, 8.3); save(f, "mm_enlarge")
def prism():
    f, ax = gfig(5.2, 3.6); d = P((2.4, 1.2))
    F_ = [P((0, 0)), P((3, 0)), P((0, 2.2))]; Bk = [p + d for p in F_]
    seg(ax, Bk[1], Bk[2]); seg(ax, F_[1], Bk[1]); seg(ax, F_[2], Bk[2])
    for p_, q_ in [(F_[0], Bk[0]), (Bk[0], Bk[1]), (Bk[0], Bk[2])]: ax.plot([p_[0], q_[0]], [p_[1], q_[1]], color="#9A9890", lw=1.5, ls=(0, (4, 3)))
    ax.add_patch(PG(F_, closed=True, fc="#F6E3D8", ec=INK, lw=2.2)); ang(ax, F_[0], 0, 90, 0.25, right=True)
    side(ax, F_[0], F_[1], "6 cm", 0.32); side(ax, F_[2], F_[0], "4 cm", 0.5); lab(ax, (F_[1] + Bk[1]) / 2, "10 cm", 0.65, -0.1, fs=16)
    ax.set_xlim(-1.0, 5.8); ax.set_ylim(-0.6, 3.6); save(f, "mm_prism")
def ftree():
    f, ax = gfig(5.6, 3.4)
    def nd(x, y, s): ax.text(x, y, s, fontsize=18, ha="center", va="center", fontweight="bold", bbox=dict(fc="white", ec=INK, boxstyle="round,pad=0.3", lw=1.5))
    nd(0, 0, "80")
    for y, s, l in [(1.0, "50", "adults"), (-1.0, "30", "children")]:
        seg(ax, (0.45, 0), (1.75, y), lw=1.6); nd(2.2, y, s); ax.text(1.0, y * 0.75 + (0.18 if y > 0 else -0.18), l, fontsize=14, ha="right", va="center")
        for dy, s2, l2 in [(0.42, "35" if y > 0 else "12", "tea"), (-0.42, "15" if y > 0 else "18", "coffee")]:
            seg(ax, (2.65, y), (3.9, y + dy), lw=1.6); nd(4.35, y + dy, s2); ax.text(4.85, y + dy, l2, fontsize=14, va="center")
    ax.set_xlim(-0.6, 5.8); ax.set_ylim(-1.75, 1.75); save(f, "mm_ftree")
def loci():
    f, ax = gfig(4.8, 4.2); A, B = P((-1.3, 0)), P((1.3, 0)); r = 1.9
    seg(ax, A, B, lw=2.2); dot(ax, A); dot(ax, B)
    th = np.radians(np.linspace(-52, 52, 50)); ax.plot(A[0] + r * np.cos(th), r * np.sin(th), color="#9A9890", lw=1.3)
    th = np.radians(np.linspace(128, 232, 50)); ax.plot(B[0] + r * np.cos(th), r * np.sin(th), color="#9A9890", lw=1.3)
    h = np.sqrt(r ** 2 - 1.3 ** 2); seg(ax, (0, -2.0), (0, 2.0), c=OR)
    for s_ in (1, -1): dot(ax, (0, s_ * h), 4)
    lab(ax, A, "A", -0.3, -0.05); lab(ax, B, "B", 0.3, -0.05)
    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-2.2, 2.2); save(f, "mm_loci")
def bearing():
    f, ax = gfig(4.6, 4.6); A = P((0, 0)); a = np.radians(65); B = A + 3 * np.array([np.sin(a), np.cos(a)])
    for p in (A, B):
        ax.annotate("", p + P((0, 1.3)), p, arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.8, mutation_scale=16)); ax.text(p[0], p[1] + 1.45, "N", fontsize=16, ha="center", fontweight="bold")
    seg(ax, A, B); dot(ax, A); dot(ax, B)
    ang(ax, A, 25, 90, 0.6, "065°", 1.05, fs=16, c=OR)
    lab(ax, A, "A", -0.3, -0.2); lab(ax, B, "B", 0.3, -0.15)
    ax.set_xlim(-1.0, 3.8); ax.set_ylim(-0.7, 3.2); save(f, "mm_bearing")
def polygon():
    f, ax = gfig(4.6, 4.2); n = 6; pts = [pt(90 + 360 * k / n + 30, 1.8) for k in range(n)]
    poly(ax, pts, fill=SAND); P0, P1, Pm = pts[0], pts[1], pts[-1]; ext = P0 + (P0 - Pm) * 0.6; seg(ax, P0, ext, lw=1.6)
    ang(ax, P0, dirn(P0, P1), dirn(P0, Pm) % 360, 0.45, "i", 0.78, fs=20, c=BLU)
    ang(ax, P0, dirn(P0, ext), dirn(P0, P1), 0.45, "e", 0.8, fs=20, c=OR)
    ax.set_xlim(-2.3, 2.9); ax.set_ylim(-2.1, 2.4); save(f, "mm_polygon")
def scatter():
    f, ax = plt.subplots(figsize=(5.0, 3.8)); rng = np.random.default_rng(7)
    x = rng.uniform(2, 18, 14); y = (3 + 0.9 * x + rng.normal(0, 1.6, 14)).clip(1, 20)
    ax.plot(x, y, "x", color=BLU, ms=8, mew=2); xs = np.array([1, 19]); ax.plot(xs, 3 + 0.9 * xs, color=OR, lw=2.2)
    ax.set_xlim(0, 20); ax.set_ylim(0, 22); ax.set_xlabel("Hours of revision", fontsize=14); ax.set_ylabel("Test score", fontsize=14)
    ax.tick_params(labelsize=12); [ax.spines[s].set_visible(False) for s in ("top", "right")]
    save(f, "mm_scatter")
def dtime():
    f, ax = plt.subplots(figsize=(5.2, 3.8))
    ax.plot([0, 20, 35, 60], [0, 8, 8, 0], color=OR, lw=2.6, marker="o", ms=5)
    ax.set_xlim(0, 65); ax.set_ylim(0, 10); ax.set_xticks(range(0, 61, 10)); ax.set_yticks(range(0, 11, 2)); ax.grid(color=GRID, lw=0.7)
    ax.set_xlabel("Time (minutes)", fontsize=14); ax.set_ylabel("Distance from home (km)", fontsize=14); ax.tick_params(labelsize=12)
    save(f, "mm_dtime")
def tree():
    f, ax = gfig(5.8, 3.8)
    def L_(p, q, s, up):
        m = (P(p) + P(q)) / 2; ax.text(m[0] - 0.05, m[1] + (0.15 if up else -0.15), s, fontsize=16, ha="center", va="bottom" if up else "top", color=BLU, fontweight="bold")
    for i, (c1, p1_) in enumerate([("R", "0.3"), ("B", "0.7")]):
        y1 = 1.0 if i == 0 else -1.0; seg(ax, (0, 0), (1.6, y1), lw=1.8); L_((0, 0), (1.6, y1), p1_, i == 0); ax.text(1.75, y1, c1, fontsize=18, va="center", fontweight="bold")
        for j, (c2, p2_) in enumerate([("R", "0.3"), ("B", "0.7")]):
            y2 = y1 + (0.5 if j == 0 else -0.5); seg(ax, (2.15, y1), (3.7, y2), lw=1.8); L_((2.15, y1), (3.7, y2), p2_, j == 0); ax.text(3.85, y2, c2, fontsize=18, va="center", fontweight="bold")
    ax.text(0.0, 1.9, "1st spin", fontsize=14, color="#4A4E57"); ax.text(2.4, 1.9, "2nd spin", fontsize=14, color="#4A4E57")
    ax.set_xlim(-0.2, 4.4); ax.set_ylim(-1.8, 2.15); save(f, "mm_tree")

# ---------------- higher: histogram, cumulative frequency, vectors
def hist():
    f, ax = plt.subplots(figsize=(5.4, 3.8))
    for a, b, h in [(0, 10, 1.2), (10, 15, 3.2), (15, 20, 2.6), (20, 40, 0.8)]: ax.add_patch(Rectangle((a, 0), b - a, h, fc="#D9E4F2", ec=INK, lw=1.6))
    ax.set_xlim(0, 42); ax.set_ylim(0, 3.6); ax.set_xticks([0, 10, 15, 20, 30, 40]); ax.set_yticks([0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5]); ax.grid(axis="y", color=GRID, lw=0.7)
    ax.set_xlabel("Time, t (minutes)", fontsize=14); ax.set_ylabel("Frequency density", fontsize=14); ax.tick_params(labelsize=12)
    [ax.spines[s].set_visible(False) for s in ("top", "right")]; save(f, "mm_hist")
def cfbox():
    from scipy.interpolate import PchipInterpolator as PI
    f, (ax, bx) = plt.subplots(2, 1, figsize=(5.4, 4.6), gridspec_kw=dict(height_ratios=[3.2, 1], hspace=0.12), sharex=True)
    xs = np.array([0, 10, 20, 30, 40, 50]); cf = np.array([0, 6, 22, 48, 72, 80]); g = PI(xs, cf); xx = np.linspace(0, 50, 300)
    ax.plot(xx, g(xx), color=OR, lw=2.4); ax.plot(xs[1:], cf[1:], "x", color=INK, ms=8, mew=2)
    ax.set_xlim(0, 52); ax.set_ylim(0, 85); ax.set_yticks(range(0, 81, 20)); ax.grid(color=GRID, lw=0.7); ax.set_ylabel("Cumulative frequency", fontsize=13); ax.tick_params(labelsize=12)
    inv = lambda y: xx[np.argmin(abs(g(xx) - y))]; q1, q2, q3 = inv(20), inv(40), inv(60)
    bx.add_patch(Rectangle((q1, 0.3), q3 - q1, 0.4, fc="#D9E4F2", ec=INK, lw=1.6)); bx.plot([q2, q2], [0.3, 0.7], color=INK, lw=2)
    bx.plot([4, q1], [0.5, 0.5], color=INK, lw=1.6); bx.plot([q3, 48], [0.5, 0.5], color=INK, lw=1.6); bx.plot([4, 4], [0.38, 0.62], color=INK, lw=1.6); bx.plot([48, 48], [0.38, 0.62], color=INK, lw=1.6)
    bx.set_ylim(0, 1); bx.set_yticks([]); [bx.spines[s].set_visible(False) for s in ("top", "right", "left")]
    bx.set_xlabel("Mass (kg)", fontsize=13); bx.tick_params(labelsize=12); save(f, "mm_cfbox")
def vectors():
    f, ax = gfig(5.4, 3.8); O, A, B = P((0, 0)), P((4, 0)), P((1.4, 2.6)); Cc = A + B; M = (A + Cc) / 2
    for p, q in [(O, A), (O, B)]:
        ax.annotate("", q, p, arrowprops=dict(arrowstyle="-|>", color=BLU, lw=2.4, mutation_scale=18, shrinkA=0, shrinkB=0))
    seg(ax, A, Cc); seg(ax, B, Cc); dot(ax, M); seg(ax, O, M, lw=1.6, c=OR)
    arrow_mark(ax, O, A, 0.5); arrow_mark(ax, B, Cc, 0.5)
    ax.text(2.0, -0.4, "a", fontsize=20, color=BLU, fontweight="bold", style="italic"); ax.text(0.35, 1.5, "b", fontsize=20, color=BLU, fontweight="bold", style="italic")
    lab(ax, O, "O", -0.3, -0.15); lab(ax, A, "A", 0.3, -0.2); lab(ax, B, "B", -0.25, 0.25); lab(ax, Cc, "C", 0.3, 0.2); lab(ax, M, "M", 0.38, 0)
    ax.set_xlim(-0.6, 6.0); ax.set_ylim(-0.8, 3.1); save(f, "mm_vectors")

ALL = [ct_centre, ct_semi, ct_segment, ct_cyclic, ct_tangent, ct_twotan, ct_altseg, ct_chord, parallel, isosceles, line, graphs, ineq, venn_mm, pythag, soh,
       enlarge, prism, ftree, loci, bearing, polygon, scatter, dtime, tree, hist, cfbox, vectors]
if __name__ == "__main__":
    for fn in ALL: fn()
    print("ok", len(ALL))
