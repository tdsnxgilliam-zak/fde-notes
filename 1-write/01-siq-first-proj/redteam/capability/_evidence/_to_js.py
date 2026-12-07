"""Emit the validation data as compact JS literals for the HTML report."""
import json
import re
from pathlib import Path

CAP = Path(__file__).resolve().parent.parent
d = json.loads((CAP / "_evidence" / "_synth.json").read_text(encoding="utf-8"))


def clean(s):
    s = re.sub(r"[`*]", "", s).replace("->", "→").strip()
    return "" if s == "-" else s


def split_status(s):
    m = re.match(r"^(.*?)\s*\((.*)\)\s*$", s)
    return (m.group(1), m.group(2)) if m else (s, "")


def row(v, with_name):
    st, q = split_status(clean(v["status"]))
    rec = {"id": v["id"], "st": st, "q": q, "ag": v["agree"], "fit": v["fit"],
           "pct": clean(v["pct"]), "size": v["size"], "hrs": clean(v["hours"]).replace("h", ""),
           "bld": clean(v["builder"]), "eu": v["eu"], "conf": v["conf"], "ex": clean(v["exists"]),
           "mi": clean(v["missing"]), "dis": clean(v["dissent"])}
    if with_name:
        rec["was"] = clean(v["html"])
    return rec


comp = {v["html_name"]: row(v, True) for v in d["components"].values()}
ait = {k: row(v, False) for k, v in d["aitems"].items()}
js = ("const V = " + json.dumps(comp, ensure_ascii=False, indent=0).replace("\n", "") + ";\n"
      + "const VA = " + json.dumps(ait, ensure_ascii=False, indent=0).replace("\n", "") + ";\n")
js = js.replace('},"', '},\n "')
(CAP / "_evidence" / "_v.js").write_text(js, encoding="utf-8")
print(len(js), "chars;", len(comp), "components;", len(ait), "A-items")
print(sorted({(r["st"], r["q"]) for r in list(comp.values()) + list(ait.values())}))
