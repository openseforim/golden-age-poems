# Secular Hebrew Poems of Medieval Spain

An [Open Seforim](https://openseforim.org/) reader: famous worldly poems of the Hebrew Golden Age, Hebrew and English line by line.
Since 28-Dec-2026: 37 poems by Samuel ha-Nagid, Solomon ibn Gabirol, Moses ibn Ezra, Judah Halevi and Abraham ibn Ezra. In progress.

- **Hebrew:** Project Ben-Yehuda, compared word by word with a free print (1839, 1879, 1894, 1906, 1922, 1924 or 1928; `PRINTS` and `SCANS` in `scripts/config.py`); where the print has another word, the print is
  followed and a note gives Ben-Yehuda's reading. Sources: `RESEARCH.md`.
- **Build:** `py -3.13 -I scripts/extract_hebrew.py`, then `py -3.13 -I scripts/build_site.py` (kit module `oskit.play`: poet = act, poem = scene).
  Preview: `py -3.13 scripts/serve_preview.py`, then http://localhost:8783/golden-age-poems/index.html
- **Checks:** `--check NN` (counts, note calls); `scripts/show_refs.py` prints every cited verse beside its line.
- **Scan pages:** our own copies are in `docs/scans/` (51 pages, 900 px wide), made by `scripts/make_scans.py` from the whole books. For a new poem: build, run it, look at the page numbers, build again. A page with no copy yet is shown from archive.org.
- **State, scans on disk and plan:** the open GitHub issues of this repository.
- **Add a poem:** `scripts/fetch_source.py <Ben-Yehuda id>`, then a line in POEMS and the EDITS of `extract_hebrew.py`, in `config.py` (also `SCANS`, if the print is not that of 1906), and the English.
  Put it after the poems that the part has: then no published note number moves.
- **Licence:** texts and translation CC BY-SA 4.0. Translation by Claude (Anthropic), directed and reviewed by Ezra Brand.
