"""Build the reader: docs/part-NN.html, docs/index.html, docs/work.json.

Usage: py -3.13 -I scripts/build_site.py [--show NN | --check NN]     (see oskit.play in the build kit)
The poets are the "acts" and the poems the "scenes" of the kit's verse builder. Its own here: each poem links to its own work on
Project Ben-Yehuda, the scan images are our own copies in docs/scans
(make_scans.py; a page without a copy is shown from archive.org, if the print is there), and the labels name the poem.
"""
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import play  # noqa: E402


def scan_img(year, page):
    """The image of a printed page: our own copy, or the one at archive.org until there is a copy."""
    own = f"scans/{year}-p{page:03d}.jpg"
    if (ROOT / "docs" / own).exists():
        return own
    sid, off, _ = C.PRINTS[year]
    if not sid:      # no address to show it from: make_scans.py makes the copy
        return own
    return f"https://archive.org/download/{sid}/page/n{page + off}_w900.jpg"


def print_link(year):
    """The address of a print, the address of one of its pages, and the name of the site."""
    if year in C.PRINT_LINKS:
        return C.PRINT_LINKS[year]
    book = f"https://archive.org/details/{C.PRINTS[year][0]}"
    return book, book + "/page/n{n}/mode/1up", "archive.org"


def scan_pages():
    """The names of all pages that the reader shows ("1906-p031"), read from the built pages."""
    found = set()
    for f in sorted((ROOT / "docs").glob("part-*.html")):
        for img in re.findall(r'data-scan-img="([^"]+)"', f.read_text(encoding="utf-8")):
            if m := re.fullmatch(r"scans/(\d{4}-p\d{3})\.jpg", img):
                found.add(m[1])
            else:
                sid, n = re.search(r"/download/([^/]+)/page/n(\d+)_", img).groups()
                year = next(y for y, v in C.PRINTS.items() if v[0] == sid)
                found.add(f"{year}-p{int(n) - C.PRINTS[year][1]:03d}")
    return sorted(found)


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
            t = re.sub(r'\s*<a class="by[^>]*/BY#ch[a-z][^>]*>.*?</a>', "", t)   # a piece that Ben-Yehuda lacks, typed by us: its key is a word ("zabara-145")
            t = t.replace("<h2>Uncertain renderings</h2>", "<h2>Notes</h2>")   # most of them explain a word play
            t = t.replace("this scene on Project Ben-Yehuda", "this poem on Project Ben-Yehuda")
            t = re.sub(r' data-scan-img="scans/p(\d+)\.jpg"', lambda m: (
                f' data-scan-img="{scan_img(1906, int(m[1]))}"'), t)
            years = sorted({C.SCANS.get(k, 1906) for k in C.POEMS if k[0] == num})
            t = t.replace("{prints}", " or ".join(f"{y} ({C.PRINTS[y][2]})" for y in years).replace(" or ", ", ", max(0, len(years) - 2)))
            links = " · ".join(f'<a href="{print_link(y)[0]}">The print of {y} at {print_link(y)[2]} ↗</a>' for y in years)
            t, k = re.subn(r'(<p class="srclink">).*?</p>', lambda m: m[1] + links + "</p>", t)
            assert k == 1
            t = self.lasting_ids(num, t)
            # the scan label stands before the Hebrew of the row, as in the other readers (owner, 29-Dec-2026)
            t = re.sub(r'(<p class="he"[^>]*>)((?:(?!</p>).)+?)(<a class="pg"[^>]*>[^<]*</a>)', r"\1\3 \2", t)
            f.write_text(t, encoding="utf-8")
        return n

    @staticmethod
    def own_scan(year, b):
        """The page links of a poem that is not in the print of 1906 lead to the scan of its own print."""
        if year == 1906:
            return b
        address = html.escape(print_link(year)[1])

        def link(m):
            to = address.format(n=int(m[1]) + C.PRINTS[year][1], page=m[1])
            return (f'<a class="pg" href="{to}" '
                    f'data-scan-img="{scan_img(year, int(m[1]))}" data-scan-label="p. {m[1]}" '
                    f'title="page {m[1]} of the print of {year}: show the scan">')
        return re.sub(r'<a class="pg" [^>]*data-scan-label="p\. (\d+)"[^>]*>', link, b)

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
            b = self.own_scan(C.SCANS.get(poems[i], 1906), b)

            def row(m):
                nonlocal k
                k += 1
                return f'<div class="row" id="p{by}-{k}"{m[1]}<a class="ln" href="#p{by}-{k}">{k}</a>'
            b = re.sub(r'<div class="row" id="h\d+"', f'<div class="row" id="p{by}"', b)
            b = re.sub(r'<div class="row" id="l\d+"([^>]*>)<a class="ln" href="#l\d+">\d+</a>', row, b)
            name, start, step = C.ACROSTICS.get(poems[i], ("", 0, 1))
            if name and b.startswith("verse"):
                at = -1

                def mark(m):
                    nonlocal at
                    at += 1
                    letter, rest = divmod(at - start, step)
                    if rest or not 0 <= letter < len(name):
                        return m[0]
                    if m[2][0] != name[letter]:
                        sys.exit(f"acrostic of {by}: row {at + 1} begins with {m[2]}")
                    return f'{m[1]}<b class="acrostic">{m[2]}</b>'
                b = re.sub(r'(<p class="he"[^>]*>(?:<a class="pg"[^>]*>[^<]*</a> )?)([\u05d0-\u05ea][\u0591-\u05c7]*)', mark, b)
            name, places = C.ACROSTICS_IN.get(poems[i], ("", []))
            if name and b.startswith("verse"):
                at = -1

                def mark_in(m):
                    nonlocal at
                    at += 1
                    words = re.split(r"(\s+)", m[2])
                    for letter, (row, word) in zip(name, places):
                        if row == at:
                            w = words[2 * word]
                            if w[0] != letter:
                                sys.exit(f"acrostic of {by}: row {row + 1}, word {word + 1} is {w}")
                            words[2 * word] = re.sub(r"^([\u05d0-\u05ea][\u0591-\u05c7]*)", r'<b class="acrostic">\1</b>', w)
                    return m[1] + "".join(words) + m[3]
                b = re.sub(r'(<p class="he"[^>]*>(?:<a class="pg"[^>]*>[^<]*</a> )?)([\u05d0-\u05ea][^<]*)(<)', mark_in, b)
            out.append(b)
        return '<section class="blk '.join(out)

    def index_page(self):
        super().index_page()
        f = self.docs / "index.html"
        t = f.read_text(encoding="utf-8")
        assert t.count("<article>") == 1
        # under each poet the links to the poems (the shared look of the contents list, one step in)
        he = {(b["act"], b["scene"]): b["lines"][0] for b in json.loads((self.data / "he_all.json").read_text(encoding="utf-8")) if b["kind"] == "scene"}
        for num in C.PARTS:
            page = f"part-{num:02d}.html"
            li = "\n".join(f'<li><a href="{page}#p{C.BY_ANCHORS[k]}"><span class="t">{html.escape(C.POEMS[k])}</span> '
                           f'<span class="he" lang="he" dir="rtl">{html.escape(he[k])}</span></a></li>' for k in sorted(C.POEMS) if k[0] == num)
            t, n = re.subn(rf'(<li><a href="{page}">.*?</a>)</li>', lambda m: f'{m[1]}\n<ol class="ch poems">\n{li}\n</ol></li>', t)
            assert n == 1, page
        # al-Ḥarizi: his pieces are in our Taḥkemoni
        name, name_he, text, gates = C.HARIZI
        links = " · ".join(f'<a href="/tahkemoni/gate-{g}.html">gate {int(g)}, {what}</a>' for g, what in gates)
        note = f'<p class="elsewhere"><b>{name}</b> <span class="he" lang="he" dir="rtl">{name_he}</span>. {text}{links}.</p>\n'
        at = t.index("About " + C.PLAN.split("About ")[1][:12])
        at = t.rindex("<p", 0, at)
        t = t[:at] + note + t[at:]
        f.write_text(t.replace("<article>", f"<article>\n<h2>Before you read</h2>\n<p>{C.BEFORE}</p>"), encoding="utf-8")


B = Builder(ROOT, C)

if __name__ == "__main__":
    B.run()
