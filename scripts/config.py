"""Settings of the Golden Age poems reader, used by build_site.py."""

SLUG = "golden-age-poems"
TITLE_HE = "שער השיר"
SCAN_ID = "newhebrewschoolo00brod"
BY_ID = "BY"          # each poem has its own number: build_site.py puts it into the link
# (poet, poem) -> the work on Project Ben-Yehuda
BY_ANCHORS = {(1, 1): 7629, (1, 2): 22877, (1, 3): 6807, (2, 1): 18570, (2, 2): 18569, (3, 1): 278, (3, 2): 7588,
              (3, 3): 1204, (4, 1): 8882, (4, 2): 8785, (4, 3): 8939,
              (1, 4): 25974, (4, 4): 8822, (4, 5): 8828, (4, 6): 8780, (4, 7): 5366, (4, 8): 8782, (4, 9): 8741,
              (5, 1): 3784, (5, 2): 5380, (5, 3): 3337,
              (1, 5): 6710, (1, 6): 39163, (1, 7): 39457, (2, 3): 23410, (2, 4): 23409, (3, 4): 3980, (3, 5): 2641, (3, 6): 32000,
              (4, 10): 8838, (4, 11): 9038, (5, 4): 27898,
              (1, 8): 6877, (2, 5): 7835, (2, 6): 18574, (3, 7): 6809, (5, 5): 27924,
              (1, 9): 7107, (1, 10): 39089, (1, 11): 5937, (1, 12): 39165, (2, 7): 4016, (4, 12): 8952, (4, 13): 8746, (6, 1): 352}
POEMS = {(1, 1): "At his brother's grave", (1, 2): "The stammering beloved", (1, 3): "On the battlefield",
         (2, 1): "The despair of a sixteen-year-old", (2, 2): "Sunset, on the death of Yekutiel",
         (3, 1): "Autumn wine", (3, 2): "The burning cup", (3, 3): "What heals",
         (4, 1): "The trickster", (4, 2): "Longing for Zion", (4, 3): "Drinking song",
         (1, 4): "Winter is over", (4, 4): "To the departing beloved", (4, 5): "Ophra's washing", (4, 6): "My heart is in the east",
         (4, 7): "Ode to Zion", (4, 8): "After fifty, on the sea", (4, 9): "Has a flood come?",
         (5, 1): "The flies", (5, 2): "Born without luck", (5, 3): "At the lord's house",
         (1, 5): "A message of victory to his son", (1, 6): "The books of later men", (1, 7): "The mind and the spheres",
         (2, 3): "Sunrise", (2, 4): "The starry sky", (3, 4): "The moon at midnight", (3, 5): "The dancer", (3, 6): "In the shade of the myrtle",
         (4, 10): "Greeting to the beloved", (4, 11): "For a wedding", (5, 4): "Lament for the communities of Spain and North Africa",
         (1, 8): "Shirah: the victory over Almería", (2, 5): "On leaving Saragossa", (2, 6): "When my wine runs out",
         (3, 7): "The garden's coat of many colors", (5, 5): "The song of chess",
         (1, 9): "Gold and clay", (1, 10): "Wisdom and wealth", (1, 11): "Rain", (1, 12): "Three to speak to gently", (2, 7): "To Yekutiel",
         (4, 12): "On the voyage to Zion", (4, 13): "Storm at sea", (6, 1): "To Ḥasdai ibn Shaprut"}
# The prints: archive.org id (None: the print is elsewhere, see PRINT_LINKS), image number minus printed page, editor. A poem that is not in SCANS is in the print of 1906.
PRINTS = {1906: ("newhebrewschoolo00brod", 15, "Brody and Albrecht"), 1922: ("anthologiahebrai00brod", 27, "Brody and Wiener"),
          1928: ("selectedpoemsofj00juda", 95, "Brody and Salaman"), 1894: ("poems00ibne", 25, "Kahana"),
          1839: (None, 14, "Dukes"), 1879: (None, 10, "Harkavy"), 1924: (None, 18, "Bialik and Ravnitzky")}
# year -> the address of the book, the address of a page ({n} = page + the number above), where it is
PRINT_LINKS = {1839: ("https://books.google.com/books?id=VOlOAAAAcAAJ", "https://books.google.com/books?id=VOlOAAAAcAAJ&pg=PA{page}", "Google Books"),
               1879: ("https://hebrewbooks.org/38053", "https://hebrewbooks.org/pdfpager.aspx?req=38053&pgnum={n}", "HebrewBooks"),
               1924: ("https://www.nli.org.il/en/books/NNL_ALEPH990010892660205171/NLI", "https://www.nli.org.il/en/books/NNL_ALEPH990010892660205171/NLI",
                      "the National Library of Israel")}
SCANS = {(4, 5): 1928, (4, 6): 1922, (4, 7): 1922, (4, 8): 1922, (4, 9): 1922, (5, 1): 1922, (5, 2): 1922, (5, 3): 1922,
         (1, 8): 1879, (2, 5): 1924, (2, 6): 1924, (3, 7): 1839, (5, 5): 1894}
SCAN = "https://archive.org/details/newhebrewschoolo00brod/page/n{}/mode/1up"
PDF_OFFSET = 15       # image of the scan = printed page + 15 (checked on ten pages)
SCAN_TITLE = "page {page} of the print of 1906: show the scan"
SRC_LINK = ("https://archive.org/details/newhebrewschoolo00brod", "The print of 1906 at archive.org")
SKIP_EMPTY = True
PAGES, FIXES = {}, []  # the page starts are in data/he_all.json

PARTS = {
    1: ("Samuel ha-Nagid", "Twelve poems of the vizier and general of Granada (993–1056): at his brother's grave, "
        "a stammering beloved, a prayer on the battlefield, a spring feast, a victory message sent by dove, six epigrams, "
        "and the long song of victory over the army of Almería", (1, 1), (1, 12)),
    2: ("Solomon ibn Gabirol", "Seven poems (11th century): the despair of a sixteen-year-old, a sunset in mourning, the sunrise, the starry sky, "
        "the complaint on leaving Saragossa, a joke on a host who served water, and a song for his patron Yekutiel", (2, 1), (2, 7)),
    3: ("Moses ibn Ezra", "Seven short poems on wine, gardens and a dancer (Granada, about 1055 – after 1138), with \"The garden's coat of many colors\"",
        (3, 1), (3, 7)),
    4: ("Judah Halevi", "Thirteen poems (died 1141) of love, wine, a wedding, the longing for Zion and the voyage there, with \"My heart is in the east\", "
        "the \"Ode to Zion\" and \"Storm at sea\"", (4, 1), (4, 13)),
    5: ("Abraham ibn Ezra", "Five poems of the wandering scholar (12th century): the flies, his bad luck, a visit to a patron, the lament for the lost "
        "communities of Spain and North Africa, and the song of chess", (5, 1), (5, 5)),
    6: ("Dunash ben Labrat", "The oldest poet here (10th century), who brought the Arabic meters into Hebrew: his poem in praise of Ḥasdai ibn Shaprut, the Jewish "
        "statesman of Córdoba who brought a king and a queen of the Christian north to the caliph", (6, 1), (6, 1)),
}
POETS_HE = {1: "שמואל הנגיד", 2: "שלמה אבן גבירול", 3: "משה אבן עזרא", 4: "יהודה הלוי", 5: "אברהם אבן עזרא", 6: "דונש בן לברט"}   # above the title of each part
# How much is done. The plan: the secular pieces of the anthology of 1906 (by their titles about 70 of its 160 numbers) and 15 famous poems
# that it lacks (list: benyehuda-inventory/pre-1885/FAMOUS-SECULAR-POETRY.md). Here whole: nos. 3, 24, 25, 26, 27, 29, 32, 34, 35, 37, 38,
# 77, 78, 79, 80, 82, 83, 84, 86, 126 and 13 of the 15; of no. 28 (epigrams) six and of no. 62 (the Tarshish) six pieces, not counted.
# Not in the plan: the twelve pieces of al-Ḥarizi (nos. 149-160), all from the Taḥkemoni, which is complete on the site (owner, 29-Dec-2026).
DONE, ALL = 33, 74
HARIZI = ("Judah al-Ḥarizi", "יהודה אלחריזי", "His pieces in the anthology of 1906 are all from the <i>Taḥkemoni</i>. The whole book is on this site, in Hebrew and English: ",
          [("03", "the poets of Spain"), ("06", "the unhappy marriage"), ("08", "the letter with two meanings"), ("09", "poems made on the spot"), ("13", "soul, body and mind"),
           ("20", "the seven young women"), ("24", "the prayer leader of Mosul"), ("35", "the graves of Ezra and Ezekiel"), ("50", "epigrams")])
PLAN = f"About {round(100 * DONE / ALL)}% of the work is done, counted in poems: the secular pieces of the anthology of 1906 (without those of al-Ḥarizi, which are in our Taḥkemoni), and famous poems that it lacks."
# The first letters of the lines spell a name: marked in the Hebrew (bold, italic, underlined, as in the Tzitzat Novel Tzvi reader)
# (name, first row counted from 0, rows from one letter to the next)
ACROSTICS = {(4, 2): ("יהודה", 0, 2), (2, 6): ("שלמה", 2, 4), (4, 13): ("יהודה", 0, 14)}
# A name inside the rows, as the print shows it with larger letters: (name, [(row, word) of each letter, counted from 0])
ACROSTICS_IN = {(6, 1): ("דונש", [(0, 0), (0, 3), (1, 0), (1, 3)])}
BEFORE = """Wine, love, war, friendship, grief and the longing for Zion are the subjects of these poems, by Jewish poets of Spain from the
tenth to the twelfth century. Their meters and many of their images come from Arabic poetry, and many of their phrases from the Bible: the
references in gray brackets show the verses. The beloved is often a "gazelle" or a "fawn", and is often spoken of in the masculine. Many poems turn
on a word with two senses, which a note explains. One poem, the "Ode to Zion", was later taken into the dirges for the Ninth of Av."""

ABOUT = """From the tenth to the thirteenth century the Hebrew poets of Spain wrote, beside their poems for the synagogue, a poetry of
this world: wine, love, friendship, war and grief. They took its meters and many of its images from Arabic, and its words
from the Bible. The reader now has forty-five of these poems, by six poets."""

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Typed text: <a href="https://benyehuda.org">Project Ben-Yehuda</a></b> (public domain), with vowels. Each poem has a link to its
page there.</li>
<li><b>Prints and scans.</b> Most poems: H. Brody and K. Albrecht, <i>Sha'ar ha-Shir. The New-Hebrew School of Poets of the Spanish-Arabian Epoch</i>
(Leipzig, London and New York, 1906), at <a href="https://archive.org/details/newhebrewschoolo00brod">archive.org</a>. Four poems of Judah
Halevi and the three humorous ones of Abraham ibn Ezra: H. Brody and M. Wiener, <i>Anthologia Hebraica</i> (Leipzig, 1922), at
<a href="https://archive.org/details/anthologiahebrai00brod">archive.org</a>. "Ophra's washing": <i>Selected Poems of Jehudah Halevi</i>, the Hebrew edited
by H. Brody, with a translation by Nina Salaman (Philadelphia, 1924, printed again in 1928), at
<a href="https://archive.org/details/selectedpoemsofj00juda">archive.org</a>. The song of victory of Samuel ha-Nagid: A. Harkavy, <i>Studien und Mittheilungen aus der
Kaiserlichen Oeffentlichen Bibliothek zu St. Petersburg</i>, part 1 (St. Petersburg and Leipzig, 1879), at <a href="https://hebrewbooks.org/38053">HebrewBooks</a>;
a leaf of its manuscript was lost, and eighteen lines of verse are given here from Project Ben-Yehuda only. Two poems of Solomon ibn Gabirol: the edition of H. N. Bialik and
Y. H. Ravnitzky, volume 1 (1924), at <a href="https://www.nli.org.il/en/books/NNL_ALEPH990010892660205171/NLI">the National Library of Israel</a>.
"The garden's coat of many colors": L. Dukes, <i>Moses ben Esra aus Granada</i> (Altona, 1839), at <a href="https://books.google.com/books?id=VOlOAAAAcAAJ">Google Books</a>.
"The song of chess": the poems of Abraham ibn Ezra, edited by D. Kahana (Warsaw, 1894), at <a href="https://archive.org/details/poems00ibne">archive.org</a>.</li>
<li><b>The two together.</b> The typed text was compared with the scan word by word. Where the print has another word, the print is followed,
and a small number leads to a note with the reading of Project Ben-Yehuda. Spelling and vowels are those of Project Ben-Yehuda, apart from a few typing faults.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> One row is half a line of verse, as the print sets it. In the strophic poems some rows are whole lines.</li>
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
        "title_he": TITLE_HE, "author": "Dunash ben Labrat, Samuel ha-Nagid, Solomon ibn Gabirol, Moses ibn Ezra, Judah Halevi, Abraham ibn Ezra", "source_lang": "Hebrew",
        "status_label": "In progress · 45 poems by 6 poets",
        "start": "part-01.html", "start_label": "Samuel ha-Nagid",
        "summary": "Wine, love, war and grief: famous worldly poems of the Hebrew Golden Age, with an English translation line by line.",
        "base_edition": {"label": "Brody and Albrecht, Sha'ar ha-Shir, 1906, and six other prints; text from Project Ben-Yehuda",
                         "scan_url": "https://archive.org/details/newhebrewschoolo00brod"},
        "method": "Line-aligned Hebrew and English; the typed Hebrew text compared with the scan.",
        "cite": "*Secular Hebrew Poems of Medieval Spain* (*Sha'ar ha-Shir*), Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/golden-age-poems/", "repo": "https://github.com/openseforim/golden-age-poems", "doi": "10.5281/zenodo.25727626",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}

SHORT = "Secular Hebrew Poems of Medieval Spain"
TITLE_HTML = "<i>Sha'ar ha-Shir</i>"
SUBTITLE = "Wine, love, war and grief: poems of the Hebrew Golden Age, with an English translation line by line"
BACKGROUND_BLURB = ""
ED_NOTE = "reading {n}"
ED_HEAD = "Readings of Project Ben-Yehuda"
PART_ABOUT = """{n} rows of verse; one row is half a line of verse, or a whole line in a strophic poem. A hyphen at the end of a Hebrew row marks a word that the meter divides. Hebrew text: Project Ben-Yehuda, compared with a print: that of {prints}.
A small number is the call of a note where the print has another word. References in <span class="ref">[gray brackets]</span>
are phrases of the Bible or the rabbis, each checked against the source. <a class="warn" href="#notes">⚠</a> marks a word play, an uncertain rendering or the
occasion of a poem. "p. 32" is the page of the print, with its scan."""
