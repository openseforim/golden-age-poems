"""Print the Hebrew of every Bible verse cited in the English and the notes (Tanakh in corpora/sefaria)."""
import json,re,sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
R=Path(__file__).resolve().parents[1]; T=R.parent/"corpora"/"sefaria"
B={"Hab":"Habakkuk","Job":"Job","Prov":"Proverbs","Song":"Song of Songs","Exod":"Exodus","Jer":"Jeremiah","Ps":"Psalms","Isa":"Isaiah","Gen":"Genesis","Lam":"Lamentations","1 Chr":"I Chronicles","1 Kgs":"I Kings","1 Sam":"I Samuel","Deut":"Deuteronomy","2 Sam":"II Samuel","Josh":"Joshua","Zech":"Zechariah","Lev":"Leviticus","2 Kgs":"II Kings","Num":"Numbers","Ezek":"Ezekiel","Mic":"Micah","Joel":"Joel","Eccl":"Ecclesiastes","Zeph":"Zephaniah","Dan":"Daniel","Jonah":"Jonah","Judg":"Judges","2 Chr":"II Chronicles","Amos":"Amos","Hos":"Hosea","Esth":"Esther","Nah":"Nahum","Isaiah":"Isaiah","Jeremiah":"Jeremiah","Genesis":"Genesis","1 Kings":"I Kings","Ruth":"Ruth"}
files={}
def verse(b,c,v):
    n=B[b]
    if n not in files:
        f=[p for p in T.rglob(n+".json") if "comment" not in str(p).lower() and "targum" not in str(p).lower()][0]; files[n]=json.loads(f.read_text(encoding="utf-8"))["text"]
    s=files[n][c-1][v-1]; s=re.sub(r"</?(big|small|b|i|span)[^>]*>","",s); s=re.sub(r"<[^>]+>|&nbsp;|\{.\}"," ",s).replace("\u05be"," ")
    return re.sub("[\u0591-\u05c7]","",s)
seen=set()
for p in range(1,6):
    for i,l in enumerate((R/"data"/f"part-0{p}.en.txt").read_text(encoding="utf-8").splitlines(),1):
        for br in re.findall(r"\[(?:cf\. )?([^\]]+)\]",l):
            book=None
            for x in br.split(";"):
                if re.match(r"\s*(Mishnah|Yoma)",x): print("RABBINIC",x); continue
                m=re.match(r"\s*(?:((?:\d )?[A-Z][a-z]+) )?(\d+):(\d+)",x); book=m[1] or book
                print(f"{p}:{i} {book} {m[2]}:{m[3]} | {re.sub(r'\[.*?\]','',l)[:60]} | {verse(book,int(m[2]),int(m[3]))[:170]}")
for b,c,v in(("Job",40,20),("Gen",31,36),("Isa",7,3),("Jer",30,13)): print("note",b,c,v,verse(b,c,v)[:140])
