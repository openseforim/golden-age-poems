"""Fetch the vowelled texts of the pilot poems from the Ben-Yehuda public-domain dump (gh GraphQL) into source/."""
import csv,json,subprocess,sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT=Path(__file__).resolve().parents[1]
IDS=sys.argv[1:]
cat={r["ID"]:r for r in csv.DictReader(open(ROOT.parent/"benyehuda-inventory"/"dump"/"pseudocatalogue.csv",encoding="utf-8"))}
q='query{repository(owner:"projectbenyehuda",name:"public_domain_dump"){'+" ".join(f't{i}:object(expression:"HEAD:txt{cat[i]["path"]}.txt"){{... on Blob{{text}}}}' for i in IDS)+"}}"
p=subprocess.run(["gh","api","graphql","-f","query="+q],capture_output=True,stdin=subprocess.DEVNULL,timeout=60)
d=json.loads(p.stdout.decode("utf-8"))["data"]["repository"]
for i in IDS:
    t=d["t"+i]["text"]; (ROOT/"source"/f"by{i}.txt").write_text(t,encoding="utf-8")
    print("=====",i,cat[i]["authors"],"|",cat[i]["source_edition"]); print(t.split("את הטקסט")[0].strip())
