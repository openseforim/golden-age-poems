"""Build the reader: docs/part-NN.html, docs/index.html, docs/work.json.

Usage: py -3.13 -I scripts/build_site.py [--show NN | --check NN]     (see oskit.play in the build kit)
The poets are the "acts" and the poems the "scenes" of the kit's verse builder. Its own here: each poem links to its own work on
Project Ben-Yehuda, the scan images come from archive.org, and the labels name the poem.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import play  # noqa: E402


class Builder(play.Builder):
    rows = {}

    def verse_label(self, h, n, page):
        k = (h["act"], h["scene"])
        first = self.rows.setdefault(k, n)
        return f"{C.POEMS[k]}, row {n - first + 1} (p. {page})"

    def block_label(self, h, kind, page):
        return f"{C.POEMS.get((h['act'], h['scene']), C.PARTS[h['act']][0])} (p. {page})"

    def part_page(self, num, *args, **kw):
        keep, C.TITLE_HE = C.TITLE_HE, C.POETS_HE[num]
        try:
            n = super().part_page(num, *args, **kw)
        finally:
            C.TITLE_HE = keep
        f = self.docs / f"part-{num:02d}.html"
        if kw.get("write", True) and f.exists():
            t = f.read_text(encoding="utf-8")
            t = re.sub(r"benyehuda\.org/read/BY#ch(\d+)", r"benyehuda.org/read/\1", t)
            t = t.replace("<h2>Uncertain renderings</h2>", "<h2>Notes</h2>")   # most of them explain a word play
            t = t.replace("this scene on Project Ben-Yehuda", "this poem on Project Ben-Yehuda")
            t = re.sub(r' data-scan-img="scans/p(\d+)\.jpg"', lambda m: (
                f' data-scan-img="https://archive.org/download/{C.SCAN_ID}/page/n{int(m[1]) + C.PDF_OFFSET}_w900.jpg"'), t)
            f.write_text(self.lasting_ids(num, t), encoding="utf-8")
        return n

    def lasting_ids(self, num, t):
        """The ID of a row names its poem by the number of Project Ben-Yehuda ("p8785-3" = row 3 of work 8785; "p8785" its title), so
        that a poem added later moves no ID. The rows of each poem count from 1. The letters of an acrostic are marked here too."""
        poems = [k for k in sorted(C.POEMS) if k[0] == num]
        head, *blocks = t.split('<section class="blk ')
        out, i = [head], -1
        for b in blocks:
            if b.startswith("scene"):
                i += 1
            by, k = C.BY_ANCHORS[poems[i]], 0

            def row(m):
                nonlocal k
                k += 1
                return f'<div class="row" id="p{by}-{k}"{m[1]}<a class="ln" href="#p{by}-{k}">{k}</a>'
            b = re.sub(r'<div class="row" id="h\d+"', f'<div class="row" id="p{by}"', b)
            b = re.sub(r'<div class="row" id="l\d+"([^>]*>)<a class="ln" href="#l\d+">\d+</a>', row, b)
            name = C.ACROSTICS.get(poems[i])
            if name and b.startswith("verse"):
                step, at = k // len(name), -1

                def mark(m):
                    nonlocal at
                    at += 1
                    if at % step:
                        return m[0]
                    if m[2][0] != name[at // step]:
                        sys.exit(f"acrostic of {by}: row {at + 1} begins with {m[2]}")
                    return f'{m[1]}<b class="acrostic">{m[2]}</b>'
                b = re.sub(r'(<p class="he"[^>]*>)([\u05d0-\u05ea][\u0591-\u05c7]*)', mark, b)
            out.append(b)
        return '<section class="blk '.join(out)

    def index_page(self):
        super().index_page()
        f = self.docs / "index.html"
        t = f.read_text(encoding="utf-8")
        assert t.count("<article>") == 1
        f.write_text(t.replace("<article>", f"<article>\n<h2>Before you read</h2>\n<p>{C.BEFORE}</p>"), encoding="utf-8")


B = Builder(ROOT, C)

if __name__ == "__main__":
    B.run()
