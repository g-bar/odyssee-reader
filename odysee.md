# Odyssee DE / IPA / EN

Homer's Odyssey in Steinmann's German hexameter translation, every verse with an IPA transcription and an English translation. The outputs are the phone reader (`index.html`, synced to the audiobook, see `reader.md`) and the study PDF `Odyssee_DE_IPA_EN.pdf`. This file holds the conventions, the tools and the review state. Run every command from this folder.

## State (November 2026)

- **IPA:** all 24 books reviewed line by line in November 2026, with a cross-book consistency pass on top. The target is how a trained voice actor reads the verse aloud in educated Standard German. The data is consistent across books; keep it that way (see Tools).
- **English:** reviewed for books 7, 8 and 10-24 (September-October 2026). Books 1-6 and 9 have never had their English reviewed.
- **PDF:** `Odyssee_DE_IPA_EN.pdf` was last built on 2026-10-25, before the November IPA pass; rebuild it with `python3 build.py`.

### To do

1. **English review of books 1-6 and 9** (3,612 verses), line by line against the English conventions below, one reviewer per book (see Reviewing at scale; `review/BRIEF.md` needs its goal and checklist switched to English). Expect the defects found in the other books' drafts: added or dropped content, lines not aligned with their verse, recurring phrases in a synonym ("sparkling-eyed", "salt flood"), quotation marks that do not follow » « and › ‹.
2. **Recurring English phrases across all 24 books.** Books 7, 8 and 10-24 were reviewed one book at a time; nobody has checked that the phrases in the Recurring phrases list are worded identically in every book. Do this after item 1, with a script in the spirit of `review/variants.py`: for each trigger in the German (gefiederte Worte, Salzflut, der göttliche Dulder, funkeläugig, …), list the English of every verse that contains it and fix the outliers.
3. **Decide the open IPA questions** (not applied yet):
   - When Duden allows two stress patterns, the current rule picks the first syllable. For un- adjectives (unsäglich, untadlig, untrüglich, unversehrt, unermesslich), hierher(kommen), gleichwohl and vollauf, a trained speaker, and often the meter, stresses the second syllable instead. Adopting this means scanning each occurrence (roughly 50-100 verses) and choosing by the meter.
   - Vocalized r after short vowels (vɔɐ̯t for Wort), common in modern trained speech, was considered and not adopted: r after a short vowel stays ʁ unless this is reopened.

Rebuild the PDF once these are done.

## Files

- `books.json`: the 24 books, each `{"n", "title", "sub", "lines"}`, made from `Homer_Odyssee.txt` by `extract.py`. The German is `lines[n-1]` with `*` removed. Correct; never edited or regenerated.
- `data/bNN_a.py`, `bNN_b.py`, …: `PART = [(verse_no, "ipa", "english"), ...]`, about 100 verses per file, numbered from 1 per book and consecutive across files. The only IPA/English source. No brackets in the data: the builds add them.
- `build_web.py`: writes the reader (`index.html`, `odyssee_data.js`). `build.py`: writes `odyssee.html` and the PDF with headless Chrome.
- `sync/`: audiobook audio and per-verse timing for the reader (see `reader.md`).
- `review/`: review tooling (see Tools) and `review/notes.md`, the per-book findings of the November 2026 pass.
- Git tracks the deployed site plus this file, `reader.md` and `review/` (see `.gitignore`); the data, sources and build scripts stay on disk only. The repo is public.

## Making a correction

1. Edit the IPA or English of the verse in `data/bNN_*.py` (or use `set_ipa`, see Tools).
2. `python3 review/validate.py NN` must print only the accepted flags listed under Phrase bars and Tools.
3. For an IPA change to a recurring word or name, run `python3 review/variants.py` and make every book agree.
4. `python3 build_web.py`, then commit and push `index.html` and `odyssee_data.js` (see `reader.md`). Rebuild the PDF with `python3 build.py` when needed.

Ground rules: never edit `books.json` or `extract.py`. Every German word appears once in the IPA, in order, as spelled. No em dashes anywhere, in English lines or notes. Do not install anything; python3, pypdf and Google Chrome are there.

## Reviewing at scale

A full review pass works book by book: one reviewer per book, all reading this file and `review/BRIEF.md`. Lessons from the November 2026 pass:

- Reviewers working in parallel drift apart. Each must apply this file's rules, never their own; proposals for new rules go to the coordinator, who decides once and adds the decision to the brief for the books still to come.
- Per-book review misses what only shows across books. `review/variants.py` lists every word transcribed more than one way, and it found real errors even in books reviewed twice (`faŋ` for fing, short `tʁaf`, a tie bar in `p͡lat͡s`, names stressed differently from book to book). Run it at the end of every pass.
- Most errors the validator cannot see: IPA of a different word (Fremde as Ferne, weitaus as weithin), dropped or extra words (a stray "hatte"), contracted forms where the text spells them out (ʔɪns for "in das"), wrong word order. Compare word by word with the German, not only with the rules.
- The drafts of books 1-6, 9 and 18-24 had the same systematic defects: der/die/den/dem long everywhere and `dɛm`/`dɛn` as articles, missing glottal stops and tie bars, unassimilated -en, "drauf" as `daˈʁaʊ̯f`, phrase bars where the German has no punctuation, a spurious der/die before a demonstrative ("scharten diese sich" as `diː ˈdiːzə zɪç`). If new draft text is ever added, expect them.
- The epithet pitfall: recurring Homeric formulas ("der göttliche Dulder Odysseus", "die gefiederten Worte") feel stressed enough for the long pronoun form. They are not; they take the short article. Books 18-24 had to be re-swept for this once. If a formula "feels" like it deserves the long form, check books 7, 8 and 11 instead of trusting the feeling.

## IPA conventions

The target is Standard German (Duden Standardlautung) as a trained speaker reads the line aloud, in the context of the sentence: weak forms and assimilations, not dictionary citation forms word by word. The text is hexameter: keep every syllable the printed text has, and let the meter decide where Duden allows two forms of the same word (see Knie). Transcribe by hand. Canonical forms for about 400 recurring words and names are in `review/canon.py` (`CANON`) and `review/harmonize.py` (`CANON2`).

### Glottal stop [ʔ]

- Before every word-initial vowel, function words included: ʔʊnt, ʔʊm, ʔɪn, ʔɪst, ʔɛs, ʔɛɐ̯, ʔaɪ̯n, ʔaʊ̯f, ʔals, ʔan, ʔiːm, ʔɔʏ̯ç.
- Inside a word, before a stressed vowel-initial part and after prefixes: bəˈʔaɪ̯lən, t͡suˈʔeːɐ̯st, fɛɐ̯ˈʔaɪ̯ntə, fɔlˈʔɛndn̩, zoˈʔɔft, ʁɪŋsˈʔʊm, dʊʁçˈʔaʊ̯s, baɪ̯ʔaɪ̯ˈnandɐ, ˈʔaʊ̯sʔɛɐ̯ˌleːzən, ˈt͡sɔʁnʔɛɐ̯ˌfʏlt, ˈʔʊnʔɛɐ̯ˌfʏlt, ˈʔeːɐ̯dn̩ʔɛɐ̯ˌʃʏtʁɐ.
- In Greek names, at a vowel clash before the stressed vowel: laˈʔoːdamas, laˈʔɛʁtɛs, deˈʔiːfobɔs, ʔaɪ̯ˈʔaɪ̯ə.
- Not before the unstressed und inside numbers: ˈt͡svaɪ̯ʊntˌfʏnft͡sɪç.

### Weak forms

Unstressed function words take their weak form. When the same word carries stress (contrast, emphasis, pointing), it takes the full form with a stress mark.

| Word | Unstressed | Stressed |
|---|---|---|
| der, die, den, dem (article) | dɛɐ̯, di, dən, dəm | |
| der, die, den, dem (relative or demonstrative pronoun) | deːɐ̯, diː, deːn, deːm | ˈdeːɐ̯, ˈdiː, ˈdeːn, ˈdeːm |
| des, das | dɛs, das | ˈdas |
| ein, eine, einen, einem, einer (article) | ʔaɪ̯n, ʔaɪ̯nə, ʔaɪ̯nən, ʔaɪ̯nəm, ʔaɪ̯nɐ | ˈʔaɪ̯n… when it means "one" (pronoun or number) |
| sie, du | zi, du | ˈziː, ˈduː |
| wir, ihr, mir, dir | vɪɐ̯, ʔɪɐ̯, mɪɐ̯, dɪɐ̯ | ˈviːɐ̯, ˈʔiːɐ̯, ˈmiːɐ̯, ˈdiːɐ̯ |
| er | ʔɛɐ̯ | ˈʔeːɐ̯ |
| für, vor, zur | fʏɐ̯, fɔɐ̯, t͡sʊɐ̯ | |
| so, da, wie, ja, zu | zo, da, vi, ja, t͡su | ˈzoː, ˈdaː, ˈviː, ˈjaː, ˈt͡suː |

- Unstressed possessive ihr is ʔɪɐ̯. The inflected forms keep the full vowel: ˈʔiːʁə, ˈʔiːʁən, ˈʔiːʁəm.
- These keep their long vowel even when unstressed: ihm ʔiːm, ihn ʔiːn, nun nuːn, nur nuːɐ̯, hier hiːɐ̯, schon ʃoːn, nach naːx, wo voː, also ˈʔalzo.
- Always short: mɪç, dɪç, zɪç, mɪt, fɔn, nɪçt, dɔx, dɛn (denn), dan, vɛn, ʔɪm, ʔam, t͡sʊm, baɪ̯m, ʔʊns, vɛs.
- Contractions: sprach's ˈʃpʁaːxs, sie's zis, du's dus, da's das, wie's vis, gibt's ɡiːpts, wird's vɪʁts, ist's ʔɪsts, sich's zɪçs, hab' haːp, werd' veːɐ̯t, könnt' kœnt, weis' vaɪ̯s, wär' vɛːɐ̯. Forms the text spells out are transcribed out: "in das" ʔɪn das (not ʔɪns), "von dem" fɔn dəm, "bei dem" baɪ̯ dəm, "durch das" dʊʁç das, "vor dem" fɔɐ̯ dəm; "vorm" itself is fɔɐ̯m.
- "so": correlative or exclamatory (so ... wie, so ... dass, "so groß wie") is ˈzoː; narrative "So sprach", "So also" is zo.
- The formula "Ihm/Ihr entgegnete drauf" starts unstressed: ʔiːm, ʔɪɐ̯.

### der/die/den/dem: article or pronoun

Classify every occurrence in context; there is no shortcut. The plain article is far more common in narration (roughly 5-10 times).

- **Article** ("the") → short: "die Segel", "den Mast", "dem Schiff", "der Wind". This includes appositive epithets with an implied noun ("Kirke, die prächtig gelockte", "Melampus, der Seher"), substantivized adjectives ("die Toten", "der Beste"), fixed phrases ("der Reihe nach"), the epithet+name formulas in either order ("der göttliche Dulder Odysseus", "die kluge Penelopeia", "Odysseus, den Städtezerstörer", "Zeus, der Wolkenballer"), "sprach die (gefiederten) Worte", and articles inside a clause already opened by a conjunction (wo, wenn, als, während, dass, da, ehe, weil, ob, bis): "wo die achtbare Königin weilt".
- **Relative pronoun** ("who, which, that") → long, unstressed unless emphasized: "die Gefährten, die mit dir fuhren", "den ich erst in die Hütte geführt".
- **Demonstrative pronoun**, standing alone as subject or object → long: "Die aber stöhnten gewaltig", "Den schaffte ich hinauf", "der ich allein bin". Words marked `*like this*` in the German are emphatic: add the stress mark (ˈdeːm). "die/der des X" standing for a noun ("die des edlen Antilochos", the soul of) is a pronoun: diː.
- "denen" is deːnən (ˈdeːnən when stressed), never deːn.

### Stress

- Mark stress with ˈ on content words, on stressed separable particles (ˈʔan, ˈʔaʊ̯f, ˈʔap, ˈʔaʊ̯s, ˈhɪn, ˈmɪt, ˈʔaɪ̯n, ˈloːs, ˈhaɪ̯m) and on function words that carry sentence stress. Unstressed monosyllabic function words get no mark.
- Every word of two or more syllables carries its lexical stress mark, auxiliaries and modals included (ˈhatə, ˈvɛːʁə, ˈveːɐ̯də, ˈvɔltə, ˈʔiːnən, ˈʔaːbɐ, ˈʔʊntɐ, ˈʔyːbɐ). Only the article ein- (ʔaɪ̯nən, ʔaɪ̯nəm) stays unmarked.
- Use ˌ for the second stem of a compound or separable verb: ˈhaɪ̯mˌfaːɐ̯t, ˈfɛstˌmaːl, ˈlaɪ̯pˌʁɔk, ˈʁuːmˌfɔlən, ˈmaːsˌloːs, ˈt͡saːlˌʁaɪ̯ç, ˈʔanˌʃlaːk. No ˌ on suffixes (-heit, -keit, -schaft, -tum, -lich, -bar, -sam, -haft, -lei, -wärts, -seits, -falls, -mal, -halb, -weise: ˈɡɔthaɪ̯t, ˈʔaxtbaːʁə, ˈʃtanthaftəm) or on adverbs in -hin/-her (ˈvaɪ̯thɪn, ˈdɔʁtheːɐ̯). un- + simple stem has no ˌ (ˈʔʊnhaɪ̯l, ˈʔʊntaːdlɪç); un- + prefixed stem has it (ˈʔʊnʔɛɐ̯ˌmɛslɪç, ˈʔʊnbəˌkant, ˈʔʊnɡəˌʁɛçtə).
- Separable verbs stress the particle: ˈʔʊmˌp͡flyːkt, ˈt͡suːˌzɛːət, ˈt͡suːˌtʁuːk, ˈt͡suːɡəˌʃpɔnən, ˈheːɐ̯ɡəˌʁɪçtət. Inseparable verbs stress the stem: ʔʊmˈʃliːst, ʔʊmˈʁandət, ʔyːbɐˈtʁɛfn̩, ʔyːbɐˈhoːlən, dʊʁçˈkveːʁən.
- Words stressed on a later syllable (Duden): neːbm̩ʔaɪ̯ˈnandɐ, ʔʊntɐʔaɪ̯ˈnandɐ, dʊʁçʔaɪ̯ˈnandɐ, deːɐ̯ˈɡlaɪ̯çn̩, ʔalsˈbalt, ʔalsˈdan, ʔɪmɐˈfɔʁt, t͡saɪ̯tˈleːbm̩s, zoˈɡaːɐ̯, zoˈdan, zoˈmɪt, fiˈlaɪ̯çt, fiːlˈmeːɐ̯, laɪ̯pˈhaftɪç, ʔʊntɐˈveːks, fɛʁnˈʔap, vaɪ̯tˈʔap, zaɪ̯tˈʔap, vaɪ̯tˈheːɐ̯, hɪntɐˈheːɐ̯, dʁaʊ̯fˈhɪn, dʁaʊ̯fˈloːs, ʔɪnsɡəˈzamt, ʔaləˈzamt, ʔalˈtaːɐ̯ (Altar), maʁˈkiːʁʊŋ, ʔyːbɐˈleːɡŋ̍ (the adjective), ʔyːbɐˈʔal, ʔyːbɐˈdiːs, ʔʊnʔaʊ̯sˈlœʃlɪç, vaːɐ̯ˈhaftɪç, nuːnˈmeːɐ̯, naːxˈdeːm, deːɐ̯ˈvaɪ̯l, ʔalˈdeːm, ʔapˈhandn̩, ʔalˈmɛːlɪç, baɪ̯ˈzaɪ̯tə, ʔɪmɐˈt͡suː, fɔʁtˈʔan, mɪtˈzamt, ʔʊmˈheːɐ̯, ʔɛmˈpoːɐ̯, ʔɛntˈlaŋ, ʔɪnˈmɪtn̩, ʔɪnˈdɛs, hɛɐ̯ˈbaɪ̯, foːɐ̯ˈbaɪ̯, foːɐ̯ˈhandn̩, foˈʁan, foˈʁaʊ̯s, foˈʁyːbɐ.
- Where Duden allows both, use first-syllable stress (but see To do, item 3): ˈʔʊnʃtɛʁplɪç, ˈʔʊnʔɛntlɪç, ˈʔʊnmøːklɪç, ˈʔʊnzɛːklɪç, ˈvaɪ̯tʔaʊ̯s, ˈʔyːbɐʔaʊ̯s, ˈɡlaɪ̯çˌvoːl, ˈhiːɐ̯heːɐ̯, ˈdɔʁthɪn, ˈdɔʁtheːɐ̯, ˈfoːɐ̯heːɐ̯, ˈfoːɐ̯deːm, ˈdɛsveːɡŋ̍.

### Unstressed endings

- -en after t d s z ʃ t͡s f v x ç becomes n̩: ˈʁeːdn̩, ˈʃlaːfn̩, ˈmaxn̩, ˈʁaɪ̯çlɪçn̩, ˈhɛʁt͡sn̩, ˈløːvn̩.
- -en after b p becomes m̩: ˈhaːbm̩, ˈneːbm̩, ˈziːbm̩, ˈʔeːbm̩, ʔɛɐ̯ˈpʁoːbm̩.
- -en after ɡ k becomes ŋ̍: ˈzaːɡŋ̍, ˈlɔkŋ̍, faɪ̯ˈaːkŋ̍, ˈmɛçtɪɡŋ̍, ˈjuːɡŋ̍t.
- -en after vowels, nasals, l and ʁ stays ən: ˈkɔmən, ˈkœnən, ˈʃtɛlən, ˈhøːʁən, ˈnɔʏ̯ən, ˈhoːən.
- The same assimilation applies to roots in -end/-eng that are not participles: ˈjuːɡŋ̍t (Jugend), ˈtuːɡŋ̍t, ˈʔɪʁɡŋ̍t (irgend-, ˈʔɪʁɡŋ̍tvoː), ˈnɪʁɡŋ̍ts, ˈʔaːbm̩t, ˈʔaːbm̩ts.
- Other endings: -el l̩, -eln l̩n (fɛɐ̯ˈzaml̩n), -er ɐ, -ern ɐn, -em əm (ˈʃnɛləm, ˈfʁɛmdəm, ˈjeːdəm), -es əs, -chen çn̩ (ˈmɛːtçn̩, ˈmʏtɐçn̩, ˈkɛlpçn̩), -ens n̩s (ˈhɛʁt͡sn̩s, ˈʔeːɐ̯stn̩s), -ere/-eren/-erem əʁə/əʁən/əʁəm (ˈʔandəʁə, ˈvaɪ̯təʁə, ˈʔʊnzəʁəm).
- Present participles:
  - -end after an obstruent is n̩t, assimilated after labials and velars: ˈɡlaɪ̯çn̩t, ˈzɪt͡sn̩t, bəˈtastn̩t, ˈlaxn̩t, ˈleːbm̩t, ˈʃvaɪ̯ɡŋ̍t.
  - -end after a vowel, nasal or ʁ is ənt: ˈzeːnənt, ˈʃvɪmənt, ˈt͡sʏʁnənt.
  - Inflected -ende, -enden, -ender always keep the schwa: əndə, əndn̩, əndɐ (ˈbʁɛnəndə, ˈlɔʏ̯çtəndn̩, ˈʃpʁaɪ̯t͡səndn̩, ˈvaltəndə).
  - Stems in -el or -er: ˈfʊŋkl̩ndn̩, ˈʃɪmɐndn̩, ˈvɛksl̩nt.

### r

- After a long vowel, before a consonant or at the end of the word: ɐ̯. Examples: jaːɐ̯, ʃveːɐ̯t, ˈʔeːɐ̯də, ˈfyːɐ̯tə, ʔɛɐ̯ˈfaːɐ̯t, vaːɐ̯st, ˈfʊʁçtbaːɐ̯stn̩, heːɐ̯t (Herd), ˈheːɐ̯də, ˈveːɐ̯dn̩, ˈhøːɐ̯tə.
- After a short vowel, keep ʁ: vɔʁt, ˈhɛʁt͡s, ɡɛʁn, ˈvɛʁmtə, ɡəˈʔɛʁɡɐt, pɛʁˈzøːnlɪç.
- Before a vowel: ʁ. Examples: ˈmeːʁəs, ˈʃpeːʁən, ˈʃveːʁɐn, ˈhaɪ̯mˌkeːʁə, ˈʔeːʁə, ˈvɛːʁə, ˈhøːʁə.
- The prefixes er-, ver- and zer- are ʔɛɐ̯, fɛɐ̯ and t͡sɛɐ̯. Unstressed -er is ɐ (ˈzeːɐ, ˈnɛːɐ, ˈtʁoːɐ). "ehern" is ˈʔeːɐn, ˈʔeːɐnə.

### Consonants and vowels

- Final devoicing applies everywhere, including inside words and before suffixes: ˈmɛːkdə, ˈjeːklɪç, ˈmøːklɪç, ˈʔyːplɪç, fɛɐ̯ˈɡeːplɪç, ˈʃɛntlɪç, ˈɡʁʏntlɪç, ˈʔøːtnɪs, ˈʔɔpˌdax, ˈʔeːɐ̯tbəˌveːɡɐ, veːɐ̯t (werd'), vaɪ̯s (weis'). The endings -ig, -ige and -igs are ɪç, ɪɡə and ɪçs (ˈkøːnɪç, ˈkøːnɪɡə, ˈkøːnɪçs).
- An obstruent before a contracted -nen/-ner/-ne keeps its voice (Duden ordnen ˈɔʁdnən): ˈʔaɪ̯ɡnən, ˈɡɔldnən, ˈvaɪ̯nˌfaʁbnən, ˈfiːlɡəˌpʁiːznɐ, ˈhɪnɡəˌʃiːdnən. Only the suffix -nis devoices.
- Vowel length and quality follow Duden. Found wrong in drafts: ɡiːpt, ɡiːp, ˈhaɪ̯maːt, vuːks (Wuchs, wuchs), vʊxt (Wucht), ˈʃtɛːtə, ˈʃtɛːtn̩ (but Stätte ˈʃtɛtə), ˈnɛːçstə, ˈnɛːmlɪç, hɔlt, ʔeːɐ̯t͡s, ʔaːɐ̯t, ʔaːɐ̯t͡st (Arzt), ʔeːɐ̯st, t͡saːɐ̯t, ˈtʁɛːfə, ʃluːk, tʁaːf, bʁaːx, ʃtaːx, kaːmst, zaːkt, fɪŋ, ˈvoːɡə, ˈboːtʃaft, ˈboːshaɪ̯t, ˈhɔxt͡saɪ̯t, ˈplaːntə, ʔɛɐ̯ˈboːst, ˈʃuːfn̩, loːs, ˈʔanɡəˌboːt, ˈneːmən, ɡəˈleːɐ̯t, ɡəˈʃɛːə, ˈnaxbaːɐ̯, ˈʃɪkzaːl, veːk (Weg) but vɛk (weg), kʁɔx, lɔx, flʊxt, flʊks.
- ç after front vowels, l, n and ʁ; x after back vowels: ɡəˈhɔʁçn̩, ˈbaʊ̯xəs, ʔɛɐ̯ˈlaʊ̯xtɐ, ˈʃlʊxtn̩.
- Affricates take the tie bar: t͡s, p͡f, t͡ʃ (kɔp͡f, kamp͡f, ˈp͡faɪ̯lɐ; plat͡s has no tie between p and l). No affricate across a morpheme seam: ˈʃlɛpˌfyːsɪɡə, ɡəˈlaɪ̯ts, ɡəˈbuːɐ̯tsˌʃtat, ˈhaɪ̯mvɛʁts, ˈʁaːtzaːm, ˈʔapfaːɐ̯bəˌʁaɪ̯t. A consonant doubled at a compound seam is written twice: ˈʃnɛlˌlaʊ̯f, ˈʃɪfˌfaːɐ̯t, ˈʁʏkˌkeːɐ̯, ˈt͡suːkˌkʁaft.
- n becomes ŋ before ɡ inside a morpheme (ˈʔɪŋɡʁɪm), not across a prefix seam (ˈʔanɡəˌkɔmən, vɛnˈɡlaɪ̯ç) and not across word boundaries.
- s is voiced (z) in a syllable onset before a vowel, even after a consonant across a morpheme seam: ˈʃɪkzaːl, ˈʔalzaɪ̯ts, ˈbaɪ̯tˌzaɪ̯ts, ɡəˈvaɪ̯sˌzaːkt.
- Homographs: Weg veːk / weg vɛk; Knie singular kniː, plural ˈkniː where one syllable scans (most lines) and ˈkniːə where the meter needs two (usually line-final "die Knie"); sieh (imperative) ziː; da as adverb or conjunction; das/dass.
- Duden forms chosen where drafts varied: vorbei foːɐ̯ˈbaɪ̯, werden ˈveːɐ̯dn̩, Frevel ˈfʁeːfl̩, hängte ˈhɛŋtə, drängte ˈdʁɛŋtə, Mädchen ˈmɛːtçn̩, ebenso ˈʔeːbm̩zoː, elend ˈʔeːlɛnt (ˈʔeːlɛndɐ).

### Transcribe what the line spells

- The syllables must match the printed German. For example: sichre ˈzɪçʁə, andrer ˈʔandʁɐ, anderen ˈʔandəʁən, andern ˈʔandɐn, unsere ˈʔʊnzəʁə, unsres ˈʔʊnzʁəs, Aussehn ˈʔaʊ̯sˌzeːn but Aussehen ˈʔaʊ̯sˌzeːən, gehn ɡeːn but gehen ˈɡeːən, drauf dʁaʊ̯f but darauf daˈʁaʊ̯f, dran dʁan, warn vaːɐ̯n, dunkle ˈdʊŋklə.
- Every word of the German line appears once and in order. Nothing is added or dropped.

### Symbols

- Diphthongs are aɪ̯, aʊ̯, ɔʏ̯. Never write ɔɪ̯ or eɪ̯, not even in names: ˈfɔʏ̯bɔs, ʔɔʏ̯ˈbɔʏ̯a, peneloˈpaɪ̯a.
- Syllabic consonants are n̩, m̩, ŋ̍, l̩. Non-syllabic i is i̯, as in ʔoˈɡyːɡi̯a, ˈheːli̯ɔs, ˈtʁaːki̯ən.
- Use IPA characters only: ɡ not g, ː not :, ʁ not r.

### Phrase bars

- Put one ` | ` (space, bar, space) for each punctuation mark inside the German line: `, ; : . ! ?` and a dash with spaces on both sides (–).
- Put none for punctuation at the end of the line, for quotation marks, or for a dash that is directly followed by a comma.
- Two different marks with no word between them (`! –`, `. –`, `? –,`) are one pause: one bar, and none at the end of the line. The validator counts them literally and flags these verses; that is expected: 1.405, 2.272, 2.327, 4.341, 4.443, 4.465, 4.624, 11.510, 13.187, 15.300, 15.495, 16.101, 17.132, 17.182, 21.28, 22.370, 24.204, 24.461.

### Greek names

- **Stress:** use the Latin rule. Stress the second-to-last syllable if it is long (long vowel, diphthong or closed syllable); otherwise stress the one before it. Greek η and ω count as long. Examples: deˈmoːdokɔs, ʔalˈkiːnoɔs, ʔanˈtiːnoɔs, ˈʔɔʏ̯ʁytɔs, ˈpoːlybɔs, ʔeˈpaɪ̯ɔs, ʔaɡaˈmɛmnɔn, klytoˈneːɔs, paɪ̯ˈzeːnoːɐ̯, poˈlʏktoːɐ̯. Established usage overrides the rule in a few names: paˈtʁɔklɔs, lotoˈfaːɡŋ̍, laˈpiːtn̩.
- **Endings:** -eus is one syllable, ɔʏ̯s, never eʊ̯s (ʔoˈdʏsɔʏ̯s, ˈpeːlɔʏ̯s, ˈʔaːtʁɔʏ̯s, meˈlantɔʏ̯s). -es is ɛs (ˈheːʁaklɛs, ˈʔaːʁɛs, ʔamfiˈtʁiːtɛs). -os is ɔs. -or is oːɐ̯ (ˈnɛstoːɐ̯, ˈmɛntoːɐ̯, ˈkastoːɐ̯). Final -o is o, final -e is ə (ʔaˈʁeːtə, ʔaʊ̯ˈtoːnoə).
- **Letters:** ei is aɪ̯, oi is ɔʏ̯. ch is ç after front vowels and x after back vowels. Sch in Scheria is sç.
- **Names** (German IPA, then the English form if it differs). Every other name used in the books is in `review/canon.py` and `review/harmonize.py`, or consistent across books as `review/variants.py` shows.
  - Phaeacians: Alkinoos ʔalˈkiːnoɔs (Alcinous), Arete ʔaˈʁeːtə, Nausikaa naʊ̯ˈziːkaa (Nausicaa), Nausithoos naʊ̯ˈziːtoɔs (Nausithous), Rhexenor ʁɛˈkseːnoːɐ̯, Laodamas laˈʔoːdamas, Halios ˈhaːli̯ɔs (Halius), Klytoneos klytoˈneːɔs (Clytoneus), Echeneos ʔeçeˈneːɔs (Echeneus), Pontonoos pɔnˈtoːnoɔs (Pontonous), Demodokos deˈmoːdokɔs (Demodocus), Euryalos ʔɔʏ̯ˈʁyːalɔs (Euryalus), Phaiaken faɪ̯ˈaːkŋ̍ (singular faɪ̯ˈaːkə), Scheria ˈsçeːʁi̯a.
  - Ithaca: Penelopeia peneloˈpaɪ̯a, Telemachos teˈleːmaxɔs, Laertes laˈʔɛʁtɛs, Eumaios ʔɔʏ̯ˈmaɪ̯ɔs, Eurykleia ʔɔʏ̯ʁyˈklaɪ̯a, Eurynome ʔɔʏ̯ˈʁyːnomə, Mentor ˈmɛntoːɐ̯, Melantheus meˈlantɔʏ̯s, Melanthios meˈlanti̯ɔs, Melantho meˈlanto, Philoitios fiˈlɔʏ̯ti̯ɔs, Theoklymenos teoˈklyːmenɔs, Ikarios ʔiˈkaːʁi̯ɔs.
  - Suitors: Antinoos ʔanˈtiːnoɔs, Eurymachos ʔɔʏ̯ˈʁyːmaxɔs, Amphinomos ʔamˈfiːnomɔs, Ktesippos kteˈzɪpɔs, Leiodes laɪ̯ˈʔoːdɛs, Agelaos ʔaɡeˈlaːɔs, Amphimedon ʔamˈfiːmedɔn, Eupeithes ʔɔʏ̯ˈpaɪ̯tɛs, Damastor daˈmastoːɐ̯, Polyktor poˈlʏktoːɐ̯.
  - Gods: Athene ʔaˈteːnə (Athena), Pallas ˈpalas, Zeus t͡sɔʏ̯s, Kronion kʁoˈniːɔn, Poseidon poˈzaɪ̯dɔn, Apollon ʔaˈpɔlɔn, Phoibos ˈfɔʏ̯bɔs (Phoebus), Hephaistos heˈfaɪ̯stɔs (Hephaestus), Hermes ˈhɛʁmɛs, Ares ˈʔaːʁɛs, Artemis ˈʔaʁtemɪs, Aphrodite ʔafʁoˈdiːtə, Kythere kyˈteːʁə (Cytherea), Helios ˈheːli̯ɔs, Hera ˈheːʁa, Eos ˈʔeːɔs, Gaia ˈɡaɪ̯a, Muse ˈmuːzə, Chariten çaˈʁiːtn̩ (the Graces), Kalypso kaˈlʏpso, Kirke ˈkɪʁkə (Circe), Persephoneia pɛʁzefoˈnaɪ̯a, Atlas ˈʔatlas, Daimon ˈdaɪ̯mɔn, Ambrosia ʔamˈbʁoːzi̯a, Ägis ˈʔɛːɡɪs.
  - Heroes: Odysseus ʔoˈdʏsɔʏ̯s, Achilleus ʔaˈxɪlɔʏ̯s (Achilles), Peleus ˈpeːlɔʏ̯s, Agamemnon ʔaɡaˈmɛmnɔn, Aigisthos ʔaɪ̯ˈɡɪstɔs, Atreus ˈʔaːtʁɔʏ̯s, Menelaos meneˈlaːɔs (Menelaus), Helena ˈheːlena, Nestor ˈnɛstoːɐ̯, Peisistratos paɪ̯ˈzɪstʁatɔs, Diomedes dioˈmeːdɛs, Patroklos paˈtʁɔklɔs, Antilochos ʔanˈtiːloxɔs, Idomeneus ʔiˈdoːmenɔʏ̯s, Neleus ˈneːlɔʏ̯s, Teiresias taɪ̯ˈʁeːzi̯as, Elpenor ʔɛlˈpeːnoːɐ̯, Eurylochos ʔɔʏ̯ˈʁyːloxɔs, Autolykos ʔaʊ̯ˈtoːlykɔs, Deiphobos deˈʔiːfobɔs, Epeios ʔeˈpaɪ̯ɔs, Philoktetes filɔkˈteːtɛs, Herakles ˈheːʁaklɛs, Eurytos ˈʔɔʏ̯ʁytɔs, Rhadamanthys ʁadaˈmantʏs, Tityos ˈtiːtyɔs, Erechtheus ʔeˈʁɛçtɔʏ̯s.
  - Peoples and places: Achaier ʔaˈxaɪ̯ɐ (Achaeans), Argeier ʔaʁˈɡaɪ̯ɐ (Argives), Argeierin ʔaʁˈɡaɪ̯əʁɪn, Danaer ˈdaːnaɐ (Danaans), Troer ˈtʁoːɐ (Trojans), Troja ˈtʁoːja, Ilion ˈʔiːli̯ɔn, Kyklopen kyˈkloːpm̩, Lotophagen lotoˈfaːɡŋ̍, Aithiopen ʔaɪ̯tiˈʔoːpm̩, Aiaie ʔaɪ̯ˈʔaɪ̯ə, Thrinakie tʁiˈnaːkiə, Charybdis çaˈʁʏpdɪs, Lakedaimon lakeˈdaɪ̯mɔn, Maleia maˈlaɪ̯a, Ogygia ʔoˈɡyːɡi̯a, Euboia ʔɔʏ̯ˈbɔʏ̯a, Olympos ʔoˈlʏmpɔs, Athen ʔaˈteːn, Argos ˈʔaʁɡɔs.
  - Common nouns: Heros ˈheːʁɔs, Heroen heˈʁoːən, Herold ˈheːʁɔlt, Herolde ˈheːʁɔldə.

## English conventions

- **Faithful:** translate Steinmann's German closely, one verse per line. Do not add or drop content (for example, no adjective the German does not have).
- **Line alignment:** each English line renders its own German verse. If English word order pushes words across a line break, rearrange so each line still holds what its verse says. See 8.66-67 ("…against the stately pillar / leaning it, and he hung…") and 8.567-569.
- **Quotation marks:** “ ” open and close exactly where the German » « do. Single guillemets › ‹ (a quote inside a quote) become English single quotes ‘ ’, level for level. Books 9-12 are Odysseus's own narration (opened with » in book 9, closed with « at the end of book 12), so speech quoted inside it is single-quoted. Use ’ for apostrophes. No em dashes: use commas, semicolons, colons or parentheses.
- **Names:** use the usual English forms listed above.
- **Recurring phrases:** keep them the same throughout, with exactly this wording (drafts had "sparkling-eyed" and "salt flood"):
  - der göttliche Dulder Odysseus: "the divine sufferer Odysseus"
  - der einfallsreiche Odysseus: "the resourceful Odysseus"
  - die funkeläugige Göttin: "the bright-eyed goddess"
  - Alkinoos’ heilige Stärke / die Kraft des Alkinoos: "the sacred might of Alcinous" / "the might of Alcinous"
  - der Phaiaken Führer ihr und Berater: "(you) leaders and counselors of the Phaeacians"
  - die Ruder so lieben: "who so love the oar"
  - Salzflut: "salt sea"
  - gefiederte Worte: "winged words"
  - Erdenerschüttrer / Erdbeweger: "earth-shaker" / "earth-mover"
  - Töter des Argos: "slayer of Argus"
  - der berühmte doppelte Lahmfuß: "the famed one, lame in both legs"
  - gab ihm drauf zur Antwort und sagte: "then gave him answer and said"
- **Watch the meaning:** "eben" can be the adjective "level" (8.260, "leveled the dancing ground"). Kythere is the goddess Cytherea, not the island Cythera. Present tense in the German stays present in the English.

## Tools (`review/`)

- `validate.py [NN ...]`: numbering, phrase bars against the German punctuation, character set, missing glottal stops, ɔɪ̯, unassimilated -en, long weak forms without a stress mark, `dɛm`, `pf` without a tie bar, spacing, em dashes. All books without arguments. Its weak-form check is a hint: a relative or demonstrative pronoun is legitimately long and unstressed. Besides the fused-mark verses above, these flags are correct and stay: 17.186 (a minus sign − used as a dash), 17.595 (imperative sieh `ziː`), 14.332 and 19.289 (`p` + `f` across the ab|fahr seam).
- `variants.py`: every German word that has more than one IPA form across the books, with counts and the verses of rare forms. Words that legitimately vary by context (damit, darum, einmal, weg/Weg, Knie, achaisch by meter) stay on the list.
- `align.py`: `rows()` yields `(book, verse, german, ipa, english)`; `pairs()` yields each German word with its IPA token (99% of verses align one to one).
- `dataio.py`: `set_ipa(book, {verse: ipa})` rewrites only the IPA field of those verses. Example: `python3 -c 'import sys;sys.path.insert(0,"review");from dataio import set_ipa;set_ipa(9,{12:"..."})'`.
- Print one data file side by side: `B=9 F=a python3 -c 'import json,os,importlib.util as u;b=int(os.environ["B"]);f=os.environ["F"];L=json.load(open("books.json"))[b-1]["lines"];s=u.spec_from_file_location("m",f"data/b{b:02d}_{f}.py");m=u.module_from_spec(s);s.loader.exec_module(m);[print(f"{n} DE {L[n-1]}\n  I {i}\n  E {e}") for n,i,e in m.PART]'`
- `canon.py` + `apply_canon.py`, `harmonize.py`: the canonical word forms of the November 2026 pass and the scripts that applied them across all books (`harmonize.py` also holds the ˌ rule). Rerunning them is safe; they change nothing once the data agrees. `apply_canon.py --dry` and `harmonize.py` without `--apply` only report.
- `BRIEF.md`: the brief given to each per-book reviewer in a review pass.
