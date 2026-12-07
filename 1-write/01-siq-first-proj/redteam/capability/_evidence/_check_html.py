"""Syntax-check the report's inline script and recompute key counts."""
import json
import re
import subprocess
import tempfile
from pathlib import Path

html = Path(r"C:\Users\T145269D\dev\digital_it\MyCTO Venture Components and Data Exposure.html").read_text(encoding="utf-8")
js = re.search(r"<script>(.*)</script>", html, re.S).group(1)
tmp = Path(tempfile.gettempdir()) / "vc_check.js"
tmp.write_text(js, encoding="utf-8")
r = subprocess.run(["node", "--check", str(tmp)], capture_output=True, text=True)
print("node --check:", r.returncode, r.stderr[:500])

data = js[js.index("const C = ["):js.index("C.forEach(r=>{const v=V[r[1]]")]
probe = data + """
C.forEach(r=>{const v=V[r[1]];r.v=v;r.was=r[4];if(v)r[4]=v.st;});
const miss=C.filter(r=>!r.v).map(r=>r[1]);
const cnt={};C.forEach(r=>cnt[r[4]]=(cnt[r[4]]||0)+1);
console.log(JSON.stringify({missing:miss,counts:cnt,changed:C.filter(r=>r.was!==r[4]).length,aitems:Object.keys(VA).length}));
"""
tmp.write_text(probe, encoding="utf-8")
r = subprocess.run(["node", str(tmp)], capture_output=True, text=True)
print(r.stdout, r.stderr[:500])
