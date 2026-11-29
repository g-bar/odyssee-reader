# Per-book review brief

Give this to each reviewer in a review pass, one book per reviewer (book number N, files `data/bNN_*.py`). Run all commands from the project folder.

## Goal

The IPA must match, as closely as possible, how a trained German voice actor reads each verse aloud: educated Standard German, natural connected speech in the context of the sentence, keeping every syllable the hexameter text has.

## Read first

`odysee.md` in full except the English conventions (unless the pass covers English). Its rules, and the canonical forms in `review/canon.py` and `review/harmonize.py`, are binding. They are the floor, not the ceiling: check everything a careful listener would notice. If you think a rule itself is not what a trained speaker would say, do not apply your alternative (all books must stay consistent); list it in your report with 2-3 verse examples.

## What to check, every verse

Transcribe the German line yourself and compare it with the data.
- Every German word appears once, in order, with the right word, matching the spelling exactly (contractions, elisions, written-out "in das").
- Segments: vowel length and quality, ç vs x, devoicing, s voicing, r, tie bars, glottal stops, endings.
- Lexical stress: every word of two or more syllables marked (except the article ein-), compounds with ˌ, separable vs inseparable verbs, the later-stress words, Greek names.
- Sentence level, by function and focus in this line: der/die/den/dem article or pronoun; weak or strong forms of sie, du, mir, dir, wir, ihr, er, da, so, wie, zu, ja, ein ("one"); homographs (Weg/weg, Knie by meter, sieh/sie, da, das/dass, darum, damit).
- Stress marks on monosyllables follow natural accentuation; change them only when clearly wrong.
- Phrase bars.

## Mechanics

- Only change your book's `data/bNN_*.py`, and only the fields the pass covers. Never edit other books, `books.json`, `odysee.md`, the `review/` scripts or the build scripts. Do not build, commit or install anything.
- Print, edit and validate with the tools listed under Tools in `odysee.md` (`set_ipa` rewrites only the IPA field). `python3 review/validate.py N` must show only the accepted flags listed there.
- Work through the whole book in order, one file at a time.

## Report (final message, under 350 words)

1. Verses changed, out of total.
2. Main kinds of fixes, each with a count estimate and 1-2 examples (`verse: old -> new`).
3. Rule proposals, with verse examples (not applied).
4. Judgment calls another reviewer might decide differently.
5. Errors noticed in other books (not touched).

The coordinator collects proposals, decides once, adds each decision to `odysee.md` (and tells reviewers still working), and runs `review/variants.py` across all books at the end.
