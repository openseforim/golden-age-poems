"""Make data/he_all.json from the Ben-Yehuda texts in source/ (fetch_source.py). One row is one half-line of verse.

Rule: the text is that of Project Ben-Yehuda, compared word by word with the scan of a print (that of 1906; SCANS in config.py names the others). Where the print has
another word, the print is followed (EDITS) and a numbered note (data/ed_notes.*.json) gives the reading of Ben-Yehuda.
Spelling and vowels stay as on Ben-Yehuda. act = the poet, scene = the poem."""
import json,re,sys,unicodedata
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT=Path(__file__).resolve().parents[1]
N=lambda s:unicodedata.normalize("NFC",s)
ACTS=(1,2,3,4,5)   # the poets, in the order of PARTS in config.py
# (act, scene): Ben-Yehuda id, Hebrew heading, printed page, rows, (row index, page) for a page that starts inside the poem
POEMS={(1,1):(7629,"הים ביני",32,30,None),(1,2):(22877,"איה צבי",33,10,None),(1,3):(6807,"ראה היום",34,20,(8,35)),
       (2,1):(18570,"מליצתי בדאגתי",36,20,None),(2,2):(18569,"ראה שמש",38,8,None),
       (3,1):(278,"באו שתו עמי",72,4,None),(3,2):(7588,"נפשי פדות מזרק",72,4,None),(3,3):(1204,"יפה תאר וכוס יין",74,4,None),
       (4,1):(8882,"יום שעשעתיהו",93,4,None),(4,2):(8785,"יפה נוף",95,10,None),(4,3):(8939,"בך אעיר זמרות",99,10,None),
       (1,4):(25974,"הנה ימי הקר",32,12,(4,33)),
       (4,4):(8822,"מה לך צביה",92,76,(54,93)),(4,5):(8828,"עפרה תכבס",51,4,None),(4,6):(8780,"לבי במזרח",179,6,None),
       (4,7):(5366,"ציון הלא תשאלי",179,68,(44,180)),(4,8):(8782,"התרדף נערות",180,78,(28,181)),(4,9):(8741,"הבא מבול",183,14,None),
       (5,1):(3784,"למי אנוס",208,20,None),(5,2):(5380,"גלגל ומזלות",208,8,(4,209)),(5,3):(3337,"אשכים לבית השר",209,8,None)}
# (poem, wrong, right, note number or None for a typing fault or a spelling of the print)
EDITS=[((1,1),"וּבֵינֶיךָ","וּבֵינֶךָ",None),((1,1),"בֹּוֹאִי","בּוֹאִי",None),((1,1),"וְהַקֶּבֶר","וּבַקֶּבֶר",1),
 ((1,1),"וְעַד בּוֹא יוֹם","וְעַד יוֹם בּוֹא",2),
 ((1,2),"דּוֹדִי עֲלֵה כַּסֵּה","דּוֹד יַעֲלֶה כִּסָּה",3),((1,2),"וָסִיס","וּלְסִיס",4),((1,2),"כְמוֹ שׁוֹשַׁנָּה","בְמוֹ שׁוֹשַׁנָּה",5),
 ((1,3),"עֲשֵׂה לִי תַאֲוַת","עֲשֵׂה נָא תַאֲוַת",6),
 ((2,1),"עֲלֵי־יוֹם הָאֲסִיפָה","עֲלֵיהֶם הָאֲסוּפָה",7),((2,1),"וְנַפְשׁוֹ הַחֲרוּצָה","וְנַפְשִׁי הַחֲרוּצָה",8),
 ((2,1),"בְּהִתְקַצֵּף","לְהִתְקַצֵּף",9),((2,1),"וְיָמוּת","הֲיָמוּת",10),((2,1),"נִכְאָב אֲשֶׁר נַפְשׁוֹ נְגוּפָה","נִכְאָב וְיִנָּגֵף נְגוּפָה",10),
 ((1,4),"כְּדִמְעָתִי","כְּדִמְעֹתַי",11),
 ((4,4),"מַעֲשֵׁה יְדֵי אִישׁ","מַעֲשֵׂה יַד אִישׁ",12),((4,4),"אֶמְהֲלָה","אֶמְהֲרָה",13),
 ((4,4),"עָשּׁ","עָשׁ",None),((4,4),"זְמַן חֶלְקֵי","זְמָן חֶלְקִי",None),((4,4),"שְׂפָתַיִּךְ חֲגוֹר","שְׂפָתַיִךְ חֲגוֹר",None),
 ((4,4),"קֹוֵלְך","קוֹלֵךְ",None),((4,4),"אִשֵּׁך וְגַם","אִשֵּׁךְ וְגַם",None),((4,4),"קְּוֻצּוֹתָיִךְ","קְוֻצּוֹתָיִךְ",None),
 ((4,7),"כְּטַל–","כְּטַל\u05be",None),((4,7),"שְׁבוּתֵך –","שְׁבוּתֵךְ –",None),((4,7),"בְּמָקוֹם אֲשֶר","בְּמָקוֹם אֲשֶׁר",None),
 ((4,8),"וְשָׁמַיִם עֲדָיִים","וְשָׁמַיִם עֲדֵי\u05beיָם",14),((4,8),"עֲלֵי לַיִל","עֲדֵי לַיִל",14),((4,8),"שְנֵיהֶם","שְׁנֵיהֶם",None)]
def rows(pid):
    t=N((ROOT/"source"/f"by{pid}.txt").read_text(encoding="utf-8")).replace("&nbsp;"," ")
    t=t.split("את הטקסט")[0]
    if pid==7629: t=t.split("בענין זה.")[1]
    if pid==6807: t=t[t.index(N("רְאֵה הַיּוֹם / בְּצָרָתִי")):]
    if pid==22877: t=t[t.index(N("אַיֵּה צְבִי")):t.index(N("צבי עלג – "))]
    if pid==18570: t=t[t.index(N("מְלִיצָתִי בְּדַאְגָתִי הֲדוּפָה")):t.index("זהו אחד")]
    if pid in(18569,1204,8882,8785,8939,7588,278,25974,8822,8828,8780,5366,8782,8741,3784,5380,3337):   # leave the title out: the poem begins after the last heading line
        L=[l.strip() for l in t.splitlines() if l.strip()]
        L=[l for l in L if "אבן-עזרא" not in l]
        t="\n".join(L[1:]) if pid not in() else t
    t=re.sub(r"[0-9]","",t)
    if pid==22877:
        x=" ".join(t.split()).replace("—"," "); parts=[p.strip() for p in re.split(r"//|[;.]",x)]
        x=re.sub(r"\s+"," ",x)
        # five lines; each is "half // half"; the ends are the rhymes
        ends=[N("וּלְבוֹנָה"),N("הַלְבָנָה"),N("בֹּאָנָה"),N("עָנָה"),N("שׁוֹשַׁנָּה")]; out=[]
        for e in ends:
            i=x.index(e)+len(e); a,b=x[:i].split("//"); out+=[a,b]; x=x[i:].lstrip(" .;")
        L=out
    elif pid==7629:
        L=[]
        for l in t.splitlines():
            if not l.strip(): continue
            f=[p.strip() for p in l.split("/")]
            assert len(f)==4,l
            L+=[" ".join(f[:2])," ".join(f[2:])]
    elif pid==6807:
        L=[" ".join(p.strip() for p in l.split("/")) for l in t.splitlines() if l.strip()]
    elif pid==278:
        L=[p for l in t.splitlines() if l.strip() for p in re.split(r"\s{2,}|(?<=\S) (?=עַל-קוֹל|גַּם-נֶ)",l.strip()) if p]
    elif pid==3337:
        L=[p for l in t.splitlines() if l.strip() for p in re.split(r"(?<=–)\s+(?=\S)|\s{2,}",l.strip()) if p]
    elif pid==25974:   # two of its six lines have no stroke between the halves
        L=[p for l in t.splitlines() if l.strip() for p in re.split("/|(?<="+N("בְּאַרְצֵנוּ,")+")|(?<="+N("וְשׁוֹשַׁנִּים,")+")",l)]
    elif pid in(1204,7588,5380):
        L=[p for l in t.splitlines() if l.strip() for p in l.split("/")]
    else: L=[l for l in t.splitlines() if l.strip()]
    o=[]
    for l in L:
        l=" ".join(l.split()); l=re.sub(r"(?<=[\u0590-\u05ff])- (?=[\u05d0-\u05ea])","",l)      # a word that the metre cuts in two
        l=re.sub(r"(?<=[\u0590-\u05ff])-(?=[\u05d0-\u05ea])","\u05be",l); l=re.sub(r"\s+([,.;:!?])",r"\1",l)
        l=re.sub(r"^[\s–—\-\"“”']+|[\s–—\-]+$","",l) if pid==22877 else l.strip(" ")
        o.append(l)
    return o
blocks=[]; used=set()
for a in ACTS:
    for (x,s),(pid,head,page,n,extra) in POEMS.items():
        if x!=a: continue
        L=rows(pid)
        if len(L)!=n: print("\n".join(L)); sys.exit(f"{pid}: {len(L)} rows, not {n}")
        calls=[]
        for k,(p,w,r,note) in enumerate(EDITS):
            if p!=(x,s): continue
            w,r=N(w),N(r); hit=[i for i,l in enumerate(L) if w in l]
            if len(hit)!=1: print("\n".join(L)); sys.exit(f"{pid}: edit {w} found {len(hit)} times")
            L[hit[0]]=L[hit[0]].replace(w,r); used.add(k)
            if note and [hit[0],note] not in calls and note not in [c for _,c in calls]: calls.append([hit[0],note])
        blocks.append({"kind":"scene","act":x,"scene":s,"lines":[head],"calls":[],"pages":[[0,page]]})
        b={"kind":"verse","act":x,"scene":s,"lines":L,"calls":calls}
        if extra: b["pages"]=[list(extra)]
        blocks.append(b)
assert len(used)==len(EDITS)
(ROOT/"data"/"he_all.json").write_text(json.dumps(blocks,ensure_ascii=False,indent=1),encoding="utf-8")
for b in blocks:
    print("---",b["kind"],b["act"],b["scene"],b["calls"]); print("\n".join(b["lines"]))
