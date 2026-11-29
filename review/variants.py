"""List German words transcribed more than one way across the books.

Ignores function words (their form depends on context) and a bare ˈ on or off,
which is sentence stress. Optional argument: only books 1..N.
"""
import sys, collections, re
sys.path.insert(0, "review")
from align import pairs

FUNC = set("der die den dem des das sie du er ihr wir mir dir so da wie zu ja ein eine einen einem einer eines vor für zur ihm ihn dass denn".split())
books = range(1, int(sys.argv[1]) + 1) if len(sys.argv) > 1 else range(1, 25)
forms = collections.defaultdict(collections.Counter); where = collections.defaultdict(list)
for b, n, a, x in pairs(books):
    k = a.lower(); forms[k][x] += 1; where[(k, x)].append(f"{b}.{n}")

out = []
for k, c in forms.items():
    if k in FUNC: continue
    segments = {re.sub("[ˈˌ]", "", f) for f in c}
    stressed = {f for f in c if "ˈ" in f}
    if len(segments) > 1 or len(stressed) > 1:
        out.append((sum(c.values()), k, c))
for tot, k, c in sorted(out, key=lambda t: (-t[0], t[1])):
    print(f"{k} [{tot}] " + "  ".join(f"{f}:{m}" + (f"({','.join(where[(k, f)][:3])})" if m <= 3 else "") for f, m in c.most_common()))
