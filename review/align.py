import json, glob, importlib.util, re
de = json.load(open("books.json"))
def load(p):
    s = importlib.util.spec_from_file_location("m", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.PART
def gwords(l):
    return re.findall(r"[A-Za-zÄÖÜäöüßÀ-ÿ’']+(?:[-–][A-Za-zÄÖÜäöüß]+)*", l.replace("*", ""))
def rows(books=range(1, 25)):
    for b in books:
        for p in sorted(glob.glob(f"data/b{b:02d}_*.py")):
            for n, ipa, en in load(p):
                yield b, n, de[b-1]["lines"][n-1], ipa, en
def pairs(books=range(1, 25)):
    for b, n, g, ipa, en in rows(books):
        w = gwords(g); t = [x for x in ipa.split() if x != "|"]
        if len(w) == len(t):
            for a, x in zip(w, t): yield b, n, a, x
