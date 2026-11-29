import glob, importlib.util, json, re, sys
def load(p):
    s = importlib.util.spec_from_file_location("m", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m.PART
ok = set("abdefhijklmnopstuvxyzçøŋœɐɔəɛɡɪʁʃʊʏʔˈˌː |") | {"̩", "̯", "̍", "͡"}
checks = {
    "word-initial vowel without ʔ": r"(?:^| )[ˈˌ]?[aeiouyøœɛɪʊʏɔəɐ]",
    "ɔɪ̯ (use ɔʏ̯)": r"ɔɪ̯",
    "-en not assimilated after velar/labial": r"[ɡk]n̩|[bp]n̩",
    "long weak form without stress mark": r"(?:^| )(?:ziː|duː|miːɐ̯|diːɐ̯|viːɐ̯|ʔiːɐ̯|daː|zoː|viː|fyːɐ̯|foːɐ̯|t͡suːɐ̯)(?= |$)",
    "double or edge space": r"  |^ | $",
    "bad dem form dɛm": r"(?:^| )dɛm(?= |$)",
    "p+f without tie": r"pf",
}
de_all = json.load(open("books.json"))
for b in [int(x) for x in sys.argv[1:]] or range(1, 25):
    rows = [r for p in sorted(glob.glob(f"data/b{b:02d}_*.py")) for r in load(p)]
    de = de_all[b - 1]["lines"]; issues = 0
    assert [r[0] for r in rows] == list(range(1, len(de) + 1)), f"book {b}: numbering or missing verses"
    for n, ipa, en in rows:
        g = re.sub(r"[,;:.!?»«“”’]+\s*$", "", de[n - 1].replace("*", ""))
        want = len(re.findall(r"[,;:.!?–](?=\s)", g)); out = []
        if ipa.count(" | ") != want: out.append(f"bars {ipa.count(' | ')} want {want}")
        if set(ipa) - ok: out.append(f"bad chars {set(ipa) - ok}")
        out += [name for name, pat in checks.items() if re.search(pat, ipa)]
        if "—" in en or not en.strip(): out.append("english empty or em dash")
        for o in out: print(f"{b}.{n} {o} | {de[n-1]}\n    {ipa}"); issues += 1
    print(f"BOOK {b}: {len(rows)} verses, {issues} issues", file=sys.stderr)
