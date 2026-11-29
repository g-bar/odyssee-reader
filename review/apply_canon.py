import sys, re, difflib, collections
sys.path.insert(0, "review")
from align import rows, gwords
from canon import CANON
from dataio import set_ipa
seg = lambda s: re.sub("[ˈˌ]", "", s)
dry = "--dry" in sys.argv
stats = collections.Counter(); skipped = []
per_book = collections.defaultdict(dict)
for b, n, g, ipa, en in rows():
    w = gwords(g); toks = ipa.split(" ")
    idx = [i for i, t in enumerate(toks) if t != "|"]
    if len(w) != len(idx): continue
    changed = False
    for a, i in zip(w, idx):
        k = a.lower(); t = toks[i]
        if k not in CANON: continue
        c = CANON[k]
        if "ˈ" not in t: c = c.replace("ˈ", "")
        elif "ˈ" not in c: c = "ˈ" + c
        if c == t: continue
        if difflib.SequenceMatcher(None, seg(t), seg(c)).ratio() < 0.3:
            skipped.append(f"{b}.{n} {a}: {t} vs {c}"); continue
        stats[(k, t, c)] += 1; toks[i] = c; changed = True
    if changed: per_book[b][n] = " ".join(toks)
for (k, t, c), m in sorted(stats.items(), key=lambda x: -x[1]): print(f"{m:5} {k}: {t} -> {c}")
print("SKIPPED (too different, likely wrong word):"); print("\n".join(skipped))
print("verses changed:", sum(len(v) for v in per_book.values()))
if not dry:
    for b, ch in per_book.items(): set_ipa(b, ch)
