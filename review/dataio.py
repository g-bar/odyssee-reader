import glob, re
LINE = re.compile(r'^\((\d+), "([^"]*)", (".*")\),$')
def set_ipa(b, changes):
    """changes: {verse_no: new_ipa}. Rewrites only the IPA field of those lines."""
    left = dict(changes)
    for p in sorted(glob.glob(f"data/b{b:02d}_*.py")):
        lines = open(p, encoding="utf-8").read().split("\n"); dirty = False
        for i, l in enumerate(lines):
            m = LINE.match(l)
            if m and int(m[1]) in left:
                lines[i] = f'({m[1]}, "{left.pop(int(m[1]))}", {m[3]}),'; dirty = True
        if dirty: open(p, "w", encoding="utf-8").write("\n".join(lines))
    assert not left, f"verses not found: {sorted(left)}"
