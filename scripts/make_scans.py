"""Our own copies of the scan pages: docs/scans/1906-p031.jpg (grey, straight, 900 px wide; the picture steps of oskit.scans).

    py -3.13 -I scripts/make_scans.py [1906-p031 ...]        (default: every page that the built reader shows; build first)

Source: the images of the whole books (archive.org, ..._jp2.zip) in openseforim-scans/scans/golden-age-poems/. In the three files the
image of a page comes one later than its number in archive.org's viewer (seen on 1906 p. 31, 1922 p. 179, 1928 p. 51).
In the print of 1906 pp. 76-77 were photographed twice, so from p. 76 on it comes three later. A page that has a copy
already is left alone. Look at the page number of each new image. After new pages: build again, and the reader uses the copies.
"""
import io
import sys
import zipfile
from pathlib import Path

from oskit import scans
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import build_site  # noqa: E402
import config as C  # noqa: E402

SOURCE = ROOT.parent / "openseforim-scans" / "scans" / "golden-age-poems"
BOOKS = {1906: "brody-albrecht-1906_jp2.zip", 1922: "brody-wiener-1922_jp2.zip", 1928: "halevi-salaman-1928_jp2.zip"}


class Source:
    def __len__(self):
        return 0

    def open(self, name):
        year, page = int(name[:4]), int(name[6:])
        with zipfile.ZipFile(SOURCE / BOOKS[year]) as z:
            images = sorted(n for n in z.namelist() if n.endswith(".jp2"))
            shift = 3 if year == 1906 and page >= 76 else 1
            return Image.open(io.BytesIO(z.read(images[page + C.PRINTS[year][1] + shift])))


if __name__ == "__main__":
    pages = sys.argv[1:] or build_site.scan_pages()
    sys.exit(1 if scans.make(Source(), ROOT / "docs" / "scans", pages, "{page}.jpg") else 0)
