"""Settings of the Golden Age poems reader, used by build_site.py."""

SLUG = "golden-age-poems"
TITLE_HE = "שער השיר"
SCAN_ID = "newhebrewschoolo00brod"
BY_ID = "BY"          # each poem has its own number: build_site.py puts it into the link
# (poet, poem) -> the work on Project Ben-Yehuda
BY_ANCHORS = {(1, 1): 7629, (1, 2): 22877, (1, 3): 6807, (2, 1): 18570, (2, 2): 18569, (3, 1): 278, (3, 2): 7588,
              (3, 3): 1204, (4, 1): 8882, (4, 2): 8785, (4, 3): 8939}
POEMS = {(1, 1): "At his brother's grave", (1, 2): "The stammering beloved", (1, 3): "On the battlefield",
         (2, 1): "The despair of a sixteen-year-old", (2, 2): "Sunset, on the death of Yekutiel",
         (3, 1): "Autumn wine", (3, 2): "The burning cup", (3, 3): "What heals",
         (4, 1): "The trickster", (4, 2): "Longing for Zion", (4, 3): "Drinking song"}
SCAN = "https://archive.org/details/newhebrewschoolo00brod/page/n{}/mode/1up"
PDF_OFFSET = 15       # image of the scan = printed page + 15 (checked on ten pages)
SCAN_TITLE = "page {page} of the print of 1906: show the scan"
SRC_LINK = ("https://archive.org/details/newhebrewschoolo00brod", "The print of 1906 at archive.org")
SKIP_EMPTY = True
PAGES, FIXES = {}, []  # the page starts are in data/he_all.json

PARTS = {
    1: ("Samuel ha-Nagid", "Three poems of the vizier and general of Granada (993–1056): at his brother's grave, "
        "a stammering beloved, and a prayer on the battlefield", (1, 1), (1, 3)),
    2: ("Solomon ibn Gabirol", "Two poems (11th century): the despair of a sixteen-year-old, and a sunset in mourning",
        (2, 1), (2, 2)),
    3: ("Moses ibn Ezra", "Three short poems on wine and gardens (Granada, about 1055 – after 1138), each built on a word with two senses",
        (3, 1), (3, 3)),
    4: ("Judah Halevi", "Three poems (died 1141): a kiss, the longing for Zion, and a drinking song", (4, 1), (4, 3)),
}
POETS_HE = {1: "שמואל הנגיד", 2: "שלמה אבן גבירול", 3: "משה אבן עזרא", 4: "יהודה הלוי"}   # above the title of each part
# How much is done: the secular pieces of the anthology (by their titles about 70 of its 160 numbers) that are here whole:
# nos. 25, 27, 29, 32, 35, 78, 82, 86; of no. 62 (the Tarshish) only three couplets, not counted.
DONE, ALL = 8, 70
PLAN = f"About {round(100 * DONE / ALL)}% of the work is done, counted in the secular pieces of the anthology."
# The first letters of the lines spell a name: marked in the Hebrew (bold, italic, underlined, as in the Tzitzat Novel Tzvi reader)
ACROSTICS = {(4, 2): "יהודה"}
BEFORE = """These poems were not written for the synagogue. They are about wine, love, war, friendship and grief, and they were written in Spain in the
eleventh and twelfth centuries. The poets took their meters and many of their images from Arabic poetry, but many of their
phrases from the Bible: the references in gray brackets show from where. The beloved is often a "gazelle" or a "fawn" and is spoken of in the
masculine. Many poems turn on a word with two senses, which a note explains."""

ABOUT = """From the tenth to the thirteenth century the Hebrew poets of Spain wrote, beside their poems for the synagogue, a poetry of
this world: wine, love, friendship, war and grief. They took its meters and many of its images from Arabic, and its words
from the Bible. The reader now has eleven of these poems, by four poets."""

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Typed text: <a href="https://benyehuda.org">Project Ben-Yehuda</a></b> (public domain), with vowels. Each poem has a link to its
page there.</li>
<li><b>Print and scan:</b> H. Brody and K. Albrecht, <i>Sha'ar ha-Shir. The New-Hebrew School of Poets of the Spanish-Arabian Epoch</i>
(Leipzig, London and New York, 1906), at <a href="https://archive.org/details/newhebrewschoolo00brod">archive.org</a>.</li>
<li><b>The two together.</b> The typed text was compared with the scan word by word. Where the print has another word, the print is followed,
and a small number leads to a note with the reading of Project Ben-Yehuda. Spelling and vowels are those of Project Ben-Yehuda, apart from two typing faults.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> One row is half a line of verse, as the print sets it.</li>
<li><b>Titles.</b> The medieval poems have no titles. Those here are ours, some of them after the edition of 1906.</li>
<li><b>English.</b> Natural and close, row for row; the meter and the rhyme are not kept. Word plays have a note.</li>
<li><b>Biblical phrases.</b> References in gray brackets identify them; many are from the notes of the edition of 1906, and each was
checked against the verse. Verse numbers are those of the Hebrew Bible.</li>
<li><b>Acrostics.</b> Letters in bold italics with a line under them spell a name, and a note says which.</li>
<li><b>Notes.</b> The mark ⚠ leads to a note on a word play, an uncertain rendering or the occasion of a poem.</li>
<li><b>Translator.</b> The translation is by Claude (Anthropic), directed and reviewed by Ezra Brand.</li>
</ul>"""

WORK = {"schema": 1, "slug": SLUG, "order": 40, "kind": "translation",
        "title": "*Sha'ar ha-Shir*", "short_title": "*Sha'ar ha-Shir*",
        "title_he": TITLE_HE, "author": "Samuel ha-Nagid, Solomon ibn Gabirol, Moses ibn Ezra, Judah Halevi", "source_lang": "Hebrew",
        "status_label": "In progress · 11 poems by 4 poets",
        "start": "part-01.html", "start_label": "Samuel ha-Nagid",
        "summary": "Wine, love, war and grief: famous worldly poems of the Hebrew Golden Age, with an English translation line by line.",
        "base_edition": {"label": "Brody and Albrecht, Sha'ar ha-Shir, 1906; text from Project Ben-Yehuda",
                         "scan_url": "https://archive.org/details/newhebrewschoolo00brod"},
        "method": "Line-aligned Hebrew and English; the typed Hebrew text compared with the scan.",
        "cite": "*Secular Hebrew Poems of Medieval Spain* (*Sha'ar ha-Shir*), Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/golden-age-poems/", "repo": "https://github.com/openseforim/golden-age-poems",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}

SHORT = "Secular Hebrew Poems of Medieval Spain"
TITLE_HTML = "<i>Sha'ar ha-Shir</i>"
SUBTITLE = "Wine, love, war and grief: poems of the Hebrew Golden Age, with an English translation line by line"
BACKGROUND_BLURB = ""
ED_NOTE = "reading {n}"
ED_HEAD = "Readings of Project Ben-Yehuda"
PART_ABOUT = """{n} rows of verse; one row is half a line. Hebrew text: Project Ben-Yehuda, compared with the print of 1906 (Brody and
Albrecht). A small number is the call of a note where the print has another word. References in <span class="ref">[gray brackets]</span>
are biblical phrases, each checked against the verse. <a class="warn" href="#notes">⚠</a> marks a word play, an uncertain rendering or the
occasion of a poem. "p. 32" is the page of the print, with its scan."""
