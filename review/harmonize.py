import sys, re, collections
sys.path.insert(0, "review")
from align import rows, gwords
from dataio import set_ipa

# word-level decisions (German word, lowercase -> IPA). Monosyllables keep their own stress mark.
CANON2 = {
 "sprach’s": "ˈʃpʁaːxs", "wahrhaftig": "vaːɐ̯ˈhaftɪç", "vorbei": "foːɐ̯ˈbaɪ̯", "vorhanden": "foːɐ̯ˈhandn̩",
 "vordem": "ˈfoːɐ̯deːm", "ebenso": "ˈʔeːbm̩zoː", "drängt": "dʁɛŋt", "drängte": "ˈdʁɛŋtə", "hängte": "ˈhɛŋtə",
 "nunmehr": "nuːnˈmeːɐ̯", "bezwungen": "bəˈt͡svʊŋən", "gehorchten": "ɡəˈhɔʁçtn̩", "gehorchen": "ɡəˈhɔʁçn̩",
 "mütterchen": "ˈmʏtɐçn̩", "elend": "ˈʔeːlɛnt", "elender": "ˈʔeːlɛndɐ", "elenden": "ˈʔeːlɛndn̩", "elende": "ˈʔeːlɛndə",
 "nachbarn": "ˈnaxbaːɐ̯n", "schaun": "ʃaʊ̯n", "frevel": "ˈfʁeːfl̩", "frevler": "ˈfʁeːflɐ", "grausamen": "ˈɡʁaʊ̯zaːmən",
 "dunkle": "ˈdʊŋklə", "städten": "ˈʃtɛːtn̩", "stätte": "ˈʃtɛtə", "untadligen": "ˈʔʊntaːdlɪɡŋ̍", "untadlig": "ˈʔʊntaːdlɪç",
 "untadlige": "ˈʔʊntaːdlɪɡə", "wes": "vɛs", "aiaie": "ʔaɪ̯ˈʔaɪ̯ə", "aithiopen": "ʔaɪ̯tiˈʔoːpm̩", "dorther": "ˈdɔʁtheːɐ̯",
 "hinzugehen": "ˈhɪnt͡suˌɡeːən", "schändliche": "ˈʃɛntlɪçə", "schändliches": "ˈʃɛntlɪçəs", "deswegen": "ˈdɛsveːɡŋ̍",
 "flucht": "flʊxt", "flugs": "flʊks", "jeglichen": "ˈjeːklɪçn̩", "patroklos": "paˈtʁɔklɔs", "seitwärts": "ˈzaɪ̯tvɛʁts",
 "rückwärts": "ˈʁʏkvɛʁts", "heimwärts": "ˈhaɪ̯mvɛʁts", "landeinwärts": "lantˈʔaɪ̯nvɛʁts", "äxte": "ˈʔɛkstə",
 "üblen": "ˈʔyːblən", "üblich": "ˈʔyːplɪç", "vergeblich": "fɛɐ̯ˈɡeːplɪç", "alldem": "ʔalˈdeːm", "erlauchter": "ʔɛɐ̯ˈlaʊ̯xtɐ",
 "geweissagt": "ɡəˈvaɪ̯sˌzaːkt", "peitsche": "ˈpaɪ̯t͡ʃə", "stach": "ʃtaːx", "stachen": "ˈʃtaːxn̩", "thrinakie": "tʁiˈnaːkiə",
 "unsäglich": "ˈʔʊnzɛːklɪç", "zerstreute": "t͡sɛɐ̯ˈʃtʁɔʏ̯tə", "zerstörte": "t͡sɛɐ̯ˈʃtøːɐ̯tə", "überall": "ʔyːbɐˈʔal",
 "allesamt": "ʔaləˈzamt", "angekommen": "ˈʔanɡəˌkɔmən", "bauches": "ˈbaʊ̯xəs", "eher": "ˈʔeːɐ", "entrannen": "ʔɛntˈʁanən",
 "gerücht": "ɡəˈʁʏçt", "gradso": "ˈɡʁaːtzoː", "kap": "kap", "loch": "lɔx", "lebte": "ˈleːptə", "plante": "ˈplaːntə",
 "planten": "ˈplaːntn̩", "schwante": "ˈʃvaːntə", "sturkopf": "ˈʃtuːɐ̯ˌkɔp͡f", "vermöchte": "fɛɐ̯ˈmœçtə",
 "versammeln": "fɛɐ̯ˈzaml̩n", "vorm": "fɔɐ̯m", "wach": "vax", "wächst": "vɛkst", "zart": "t͡saːɐ̯t", "zarten": "ˈt͡saːɐ̯tn̩",
 "zarte": "ˈt͡saːɐ̯tə", "zerlöchert": "t͡sɛɐ̯ˈlœçɐt", "zuchtlosen": "ˈt͡sʊxtˌloːzn̩", "äußere": "ˈʔɔʏ̯səʁə",
 "überheblichen": "ʔyːbɐˈheːplɪçn̩", "übermut": "ˈʔyːbɐˌmuːt", "amphitrites": "ʔamfiˈtʁiːtɛs", "bosheit": "ˈboːshaɪ̯t",
 "davonfuhr": "daˈfɔnˌfuːɐ̯", "düsteren": "ˈdyːstəʁən", "fremdling": "ˈfʁɛmtlɪŋ", "frühgeborne": "ˈfʁyːɡəˌboːɐ̯nə",
 "gefilde": "ɡəˈfɪldə", "heimkehre": "ˈhaɪ̯mˌkeːʁə", "heraussticht": "hɛˈʁaʊ̯sˌʃtɪçt", "hyperion-sohnes": "hypeˈʁiːɔnˌzoːnəs",
 "iphikles": "ˈʔiːfiklɛs", "kroch": "kʁɔx", "nebst": "neːpst", "quält": "kvɛːlt", "schlafgemach": "ˈʃlaːfɡəˌmaːx",
 "schürten": "ˈʃʏʁtn̩", "seitlichen": "ˈzaɪ̯tlɪçn̩", "sprießt": "ʃpʁiːst", "straft": "ʃtʁaːft", "sturz": "ʃtʊʁt͡s",
 "unerfahren": "ˈʔʊnʔɛɐ̯ˌfaːʁən", "versanken": "fɛɐ̯ˈzaŋkŋ̍", "wenngleich": "vɛnˈɡlaɪ̯ç", "rauhreif": "ˈʁaʊ̯ˌʁaɪ̯f",
 "zuallererst": "t͡suˈʔalɐˌʔeːɐ̯st", "achtunggebietend": "ˈʔaxtʊŋɡəˌbiːtn̩t", "allerunglücklichster": "ˈʔalɐˌʔʊnɡlʏklɪçstɐ",
 "schlafend": "ˈʃlaːfn̩t", "hoffend": "ˈhɔfn̩t", "lachend": "ˈlaxn̩t", "fürchtend": "ˈfʏʁçtn̩t", "erduldend": "ʔɛɐ̯ˈdʊldn̩t",
 "irgendeinen": "ˈʔɪʁɡŋ̍tˌʔaɪ̯nən", "betete": "ˈbeːtətə", "pandareos": "panˈdaːʁeɔs", "damastor": "daˈmastoːɐ̯",
 "damastors": "daˈmastoːɐ̯s", "nestors": "ˈnɛstoːɐ̯s", "aigisthos": "ʔaɪ̯ˈɡɪstɔs", "ambrosia": "ʔamˈbʁoːzi̯a",
 "autonoe": "ʔaʊ̯ˈtoːnoə", "haupthaarumwallten": "ˈhaʊ̯ptˌhaːɐ̯ʔʊmˌvaltn̩", "erbost": "ʔɛɐ̯ˈboːst",
 "kälbchen": "ˈkɛlpçn̩", "arzt": "ʔaːɐ̯t͡st", "agamemnon": "ʔaɡaˈmɛmnɔn", "diomedes": "dioˈmeːdɛs",
}
NO_SECONDARY = ("heit", "keit", "schaft", "tum", "lich", "bar", "sam", "haft", "lei", "wärts", "seits", "falls", "mal", "wegs", "halb", "weise", "hin", "her")
UN_PREFIXED = ("unbe", "unge", "unver", "uner", "unent", "unzer")
seg = lambda s: re.sub("[ˈˌ]", "", s)
def nsyl(x):
    return len(re.findall(r"aɪ̯|aʊ̯|ɔʏ̯|[aeiouyøœɛɪʊʏɔəɐ](?!̯)|[nmŋl][̩̍]", x))

data = list(rows())
# words whose variants differ only by ˌ: pick one per rule
by = collections.defaultdict(collections.Counter)
for b, n, g, ipa, en in data:
    w = gwords(g); t = [x for x in ipa.split() if x != "|"]
    if len(w) == len(t):
        for a, x in zip(w, t): by[(a.lower(), x.replace("ˌ", ""))][x] += 1
SEC = {}
for (k, base), c in by.items():
    if len(c) < 2 or k in CANON2: continue
    with_ = [f for f in c if "ˌ" in f]; without = [f for f in c if "ˌ" not in f]
    if not with_ or not without: continue
    if k.startswith("un") and not k.startswith("unter"): keep = with_ if k.startswith(UN_PREFIXED) else without
    elif k.endswith(NO_SECONDARY) or any(k.endswith(s + e) for s in NO_SECONDARY for e in ("e", "en", "er", "es", "em", "s")): keep = without
    else: keep = with_
    best = max(keep, key=lambda f: c[f])
    for f in c: SEC[(k, f)] = best

FUNC_ARTICLES = {"ein", "eine", "einen", "einem", "einer", "eines"}
log = collections.Counter(); per_book = collections.defaultdict(dict)
for b, n, g, ipa, en in data:
    new = ipa
    w = gwords(g); toks = new.split(" "); idx = [i for i, t in enumerate(toks) if t != "|"]
    if len(w) == len(idx):
        for a, i in zip(w, idx):
            k = a.lower(); t = toks[i]; c = None
            if k in CANON2:
                c = CANON2[k]
                if nsyl(c) == 1: c = ("ˈ" if "ˈ" in t else "") + c.lstrip("ˈ")
            elif (k, t) in SEC: c = SEC[(k, t)]
            elif k not in FUNC_ARTICLES and "ˈ" not in t and nsyl(t) >= 2: c = "ˈ" + t
            if c and c != t:
                log[(k, t, c)] += 1; toks[i] = c
        new = " ".join(toks)
    if new != ipa: per_book[b][n] = new
for key, m in sorted(log.items(), key=lambda x: -x[1]): print(m, *key)
print("verses changed:", sum(len(v) for v in per_book.values()))
if "--apply" in sys.argv:
    for b, ch in per_book.items(): set_ipa(b, ch)
