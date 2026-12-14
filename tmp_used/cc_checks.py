import re, html, glob, itertools, importlib, sys, io, contextlib
sys.path.insert(0, "/home/claude/ucheck")
exec(open("/home/claude/sell/copycheck.py").read().split("# --- pack questions")[0])
mods = [f"c{n}" for n in range(31, 59)] + ["f30b"] + [f"f{n}" for n in range(31, 50)]
W = []
for m in mods:
    with contextlib.redirect_stdout(io.StringIO()):
        mod = importlib.import_module(m)
    for i, q in enumerate(mod.Q):
        t = html.unescape(re.sub(r"<[^>]+>", " ", q[2])); t = re.sub(r"\s+", " ", t)
        W.append((f"{m} Q{i+1}", t[:600]))
print(len(P), "paper chunks", len(W), "check questions")
res = []
for (pk, pt), (wk, wt) in itertools.product(P, W):
    if (pk[0] == "H") != wk.startswith("c"): continue
    a, b = toks(pt), toks(wt); na, nb = nums(pt), nums(wt)
    if not a or not b: continue
    j = len(a & b)/min(len(a), len(b)); sn = len(na & nb)
    if j >= 0.4 or sn >= 2: res.append((round(j + 0.25*sn, 2), round(j, 2), sn, pk, wk, sorted(na & nb), pt[:200], wt[:200]))
res.sort(reverse=True)
for r in res[:40]: print(r[:6]); print("   P:", r[6]); print("   W:", r[7])
