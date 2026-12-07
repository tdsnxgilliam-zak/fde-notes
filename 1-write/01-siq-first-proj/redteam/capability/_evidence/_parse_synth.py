"""Parse the three synthesis tables into JSON for the HTML report."""
import json
import re
from pathlib import Path

CAP = Path(__file__).resolve().parent.parent
REPO = Path(r"C:\Users\T145269D\dev\digital_it")
VC = (REPO / "MyCTO Venture Components and Data Exposure.html").read_text(encoding="utf-8")

COLS = ["id", "component", "html", "status", "agree", "fit", "pct", "size", "hours", "builder", "eu", "conf",
        "exists", "missing", "dissent"]

arr = VC[VC.index("const C = ["):VC.index("];", VC.index("const C = ["))]
rows = [json.loads(l.strip().rstrip(",")) for l in arr.splitlines() if l.strip().startswith('["')]
by_zone = {}
for r in rows:
    by_zone.setdefault(r[0], []).append(r[1])
ch = [n for n in by_zone["Channels"] if "Live meeting" not in n] + [n for n in by_zone["Channels"] if "Live meeting" in n]
order = {"G1": ch + by_zone["AI Core"], "G2": by_zone["Context Engine"] + by_zone["Integration"],
         "G3": by_zone["Governance"] + by_zone["External"]}
id2name = {f"{g}-{i + 1:02d}": n for g, names in order.items() for i, n in enumerate(names)}

out = {"components": {}, "aitems": {}, "problems": []}
for f in sorted(CAP.glob("00[1-3]-synthesis-g*.md")):
    for line in f.read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\| (G\d-\d\d|A\d) \|", line)
        if not m:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split(" | ")]
        if len(cells) != len(COLS):
            out["problems"].append(f"{f.name}: {m.group(1)} has {len(cells)} cells")
            cells = (cells + [""] * len(COLS))[:len(COLS)]
        d = dict(zip(COLS, cells))
        d["group"] = f.name[:3]
        if d["id"].startswith("A"):
            out["aitems"][d["id"]] = d
        else:
            d["html_name"] = id2name.get(d["id"], "?")
            if d["html_name"] == "?":
                out["problems"].append(f"unmapped {d['id']}")
            out["components"][d["id"]] = d

(CAP / "_evidence" / "_synth.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
print(len(out["components"]), "components;", len(out["aitems"]), "A-items; problems:", out["problems"])
for k, d in out["components"].items():
    print(k, "|", d["component"], "=>", d["html_name"], "|", d["html"], "->", d["status"], d["agree"])
