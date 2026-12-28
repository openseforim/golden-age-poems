# Secular Hebrew Poems of Medieval Spain

An [Open Seforim](https://openseforim.org/) reader: famous worldly poems of the Hebrew Golden Age, Hebrew and English line by line.
Since 28-Dec-2026: 11 poems by Samuel ha-Nagid, Solomon ibn Gabirol, Moses ibn Ezra and Judah Halevi. In progress.

- **Hebrew:** Project Ben-Yehuda, compared word by word with the print of 1906 (Brody and Albrecht); where the print has another word, the print is
  followed and a note gives Ben-Yehuda's reading. Sources: `RESEARCH.md`.
- **Build:** `py -3.13 -I scripts/extract_hebrew.py`, then `py -3.13 -I scripts/build_site.py` (kit module `oskit.play`: poet = act, poem = scene).
  Preview: `py -3.13 scripts/serve_preview.py`, then http://localhost:8783/golden-age-poems/index.html
- **Checks:** `--check NN` (counts, note calls); `scripts/show_refs.py` prints every cited verse beside its line.
- **Add a poem:** `scripts/fetch_source.py <Ben-Yehuda id>`, then a line in POEMS and the EDITS of `extract_hebrew.py`, in `config.py`, and the English.
- **Licence:** texts and translation CC BY-SA 4.0. Translation by Claude (Anthropic), directed and reviewed by Ezra Brand.
