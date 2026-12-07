"""Build per-group local evidence packs (quotes only, no verdicts) for the capability red team."""
import re
from html.parser import HTMLParser
from pathlib import Path

REPO = Path(r"C:\Users\T145269D\dev\digital_it")
PROJ = REPO / r"fde-notes\1-write\01-siq-first-proj"
OUT = PROJ / r"redteam\capability\_evidence"
CBA = (REPO / "MyCTO CIS Build Assessment.html").read_text(encoding="utf-8")
VC = (REPO / "MyCTO Venture Components and Data Exposure.html").read_text(encoding="utf-8")
M011 = (PROJ / r"mycto\011-mycto-cis-build-validation-and-ownership.md").read_text(encoding="utf-8")


class Text(HTMLParser):
    BLOCK = {"p", "div", "section", "details", "summary", "h1", "h2", "h3", "h4", "ul", "ol", "table", "thead", "tbody", "dl"}

    def __init__(self):
        super().__init__()
        self.out = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1
        elif tag in ("h3", "h4"):
            self.out.append("\n\n#### " if tag == "h4" else "\n\n### ")
        elif tag == "dt":
            self.out.append("\n- **")
        elif tag == "dd":
            self.out.append(" ")
        elif tag == "li":
            self.out.append("\n  - ")
        elif tag == "tr":
            self.out.append("\n| ")
        elif tag in self.BLOCK:
            self.out.append("\n")

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip -= 1
        elif tag == "dt":
            self.out.append(":**")
        elif tag in ("td", "th"):
            self.out.append(" | ")
        elif tag == "summary":
            self.out.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(re.sub(r"\s+", " ", data))

    def text(self):
        t = "".join(self.out)
        t = re.sub(r"[ \t]+\n", "\n", t)
        return re.sub(r"\n{3,}", "\n\n", t).strip()


def to_text(html):
    p = Text()
    p.feed(html)
    return p.text()


def between(src, start, end):
    i = src.index(start)
    j = src.index(end, i + len(start))
    return src[i:j]


REGION_MARK = {
    "AI Core": ('<details class="region" id="r1"', "<!-- ===== REGION 2"),
    "Context Engine": ('<details class="region" id="r2"', "<!-- ===== REGION 3"),
    "Integration": ('<details class="region" id="r3"', "<!-- ===== REGION 4"),
    "Channels": ('<details class="region" id="r4"', "<!-- ===== REGION 5"),
    "Governance": ('<details class="region" id="r5"', "<!-- ===== REGION 6"),
    "External": ('<details class="region" id="r6"', '<section id="deps">'),
}


def region_html(name):
    s, e = REGION_MARK[name]
    return between(CBA, s, e)


def card_html(card_id):
    i = CBA.index(f'<details class="card" id="{card_id}"')
    j = CBA.index("</details>", i)
    return CBA[i:j + len("</details>")]


def md_section(src, heading):
    """Return a markdown section from `heading` up to the next heading of same or higher level."""
    level = len(heading) - len(heading.lstrip("#"))
    i = src.index(heading)
    rest = src[i + len(heading):]
    m = re.search(rf"\n#{{1,{level}}} ", rest)
    return src[i:i + len(heading) + (m.start() if m else len(rest))].strip()


def a_rows(ids):
    sec = md_section(M011, "## Capabilities to standardize with MyCTO")
    head = [l for l in sec.splitlines() if l.startswith("| ID") or l.startswith("|---")]
    rows = [l for l in sec.splitlines() if any(l.startswith(f"| **{a}**") for a in ids)]
    return "\n".join(head + rows)


def gap_rows(keywords):
    sec = md_section(M011, "## Platform architecture gaps and team boundaries")
    lines = sec.splitlines()
    head = [l for l in lines if l.startswith("| Shared capability") or (l.startswith("|---") and l.count("|") > 5)][:2]
    rows = [l for l in lines if l.startswith("| ") and any(k in l.split("|")[1] for k in keywords)]
    return "\n".join(head + rows)


def alloc_rows(names):
    sec = md_section(M011, "### Allocation by component and cross-cutting work")
    lines = sec.splitlines()
    head = lines[lines.index(next(l for l in lines if l.startswith("| Component or regional"))):][:2]
    rows = [l for l in lines if l.startswith("| ") and any(n.lower() in l.lower() for n in names)]
    return "\n".join(head + rows)


def claims(zones):
    arr = between(VC, "const C = [", "];")
    rows = [l.strip().rstrip(",") for l in arr.splitlines() if l.strip().startswith('["')]
    keep = [r for r in rows if any(r.startswith(f'["{z}"') for z in zones)]
    return "\n".join(keep)


def a_table_vc(ids):
    tbl = between(VC, "<th>ID</th><th>Shared capability</th>", "</table>")
    rows = re.findall(r"<tr>.*?</tr>", tbl, re.S)
    keep = [r for r in rows if any(f"<strong>{a}</strong>" in r for a in ids)]
    return to_text("<table>" + "".join(keep) + "</table>")


GROUPS = {
    "g1": {
        "title": "G1: Channels + AI Core",
        "zones": ["Channels", "AI Core"],
        "regions": ["Channels", "AI Core"],
        "extra_cards": [],
        "a": ["A2", "A5", "A7"],
        "gaps": ["Workload execution", "AI execution", "External ingress"],
        "m011": ["### 1 · AI Core", "### 4 · Channels"],
        "alloc": ["Router", "orchestrator", "Compute", "Shared LLM", "Onboarding", "Proactive", "Advisor", "Transact",
                  "Exception", "Teams", "Web portal", "Email", "Live meeting", "Ops /", "Channels"],
    },
    "g2": {
        "title": "G2: Context Engine + Integration",
        "zones": ["Context Engine", "Integration"],
        "regions": ["Context Engine", "Integration"],
        "extra_cards": ["c-ful"],
        "a": ["A4", "A6"],
        "gaps": ["Data lifecycle", "Supported downstream"],
        "m011": ["### 2 · Context Engine", "### 3 · Integration"],
        "alloc": ["Assembler", "Tenant profile", "memory", "Retrieval", "Q2C", "Graph", "Commerce adapter",
                  "manual fulfil", "Future connectors", "MCP", "Context Engine", "Integration"],
    },
    "g3": {
        "title": "G3: Governance + External",
        "zones": ["Governance", "External"],
        "regions": ["Governance", "External"],
        "extra_cards": ["c-elig", "c-quote", "c-ful", "c-bill"],
        "a": ["A1", "A3", "A8", "A9"],
        "gaps": ["End-customer identity", "Approval authority", "External ingress"],
        "m011": ["### 5 · Governance", "### 6 · External systems and contracts"],
        "alloc": ["Identity", "Consent", "Tenant isolation", "Vault", "Policy", "Audit", "Monitoring", "guardrails",
                  "Microsoft 365", "commerce and billing", "Vendors", "On-site", "Eligibility", "Billing", "Governance", "External"],
    },
}

SHARED_HEAD = """---
tags: [fde, mycto, redteam, evidence]
updated: 2026-12-07
---
"""


def build(gid, g):
    parts = [SHARED_HEAD, f"# Evidence pack {g['title']}",
             "Local extracts only, generated by `_build_packs.py`. No verdicts. Confluence ([C##]) and KB ([K##]) "
             "citations were captured by the 2026-11-30/12-01 assessment runs; the live pages could not be re-opened "
             "on 2026-12-07 (Atlassian MCP and CIS API KB MCP not connected; Confluence requires SSO).",
             "## 1. Claims under review (HTML `C` array rows)",
             "Columns: zone, component, runs on (CIS / Foundry), shared capability, capability status, venture layer, "
             "end-user-direct, reaches end user, must stay internal, refs.",
             "```js\n" + claims(g["zones"]) + "\n```",
             "## 2. Claims under review (HTML A-table rows)", a_table_vc(g["a"]),
             "## 3. 011 definitions of the A-items", a_rows(g["a"]),
             "## 4. 011 platform gaps (rows relevant to this group)", gap_rows(g["gaps"]),
             "## 5. 011 dispositions per component"]
    parts += [md_section(M011, h) for h in g["m011"]]
    parts += ["## 6. 011 ownership allocation (rows matching this group)", alloc_rows(g["alloc"]),
              "## 7. CIS Build Assessment region extracts (cards, existing coverage, feasibility, security, citations)"]
    for r in g["regions"]:
        parts.append(f"### Region: {r}\n\n" + to_text(region_html(r)))
    if g["extra_cards"]:
        parts.append("### Extra AI Core cards relevant to this group\n\n" +
                     "\n\n".join(to_text(card_html(c)) for c in g["extra_cards"]))
    (OUT / f"{gid}.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")


def build_common():
    parts = [SHARED_HEAD, "# Evidence pack: common (all groups)",
             "Decisions and open problems from the CIS Build Assessment, plus its full source list.",
             "## Decisions", to_text(between(CBA, '<section id="decisions">', '<section id="problems">')),
             "## Problems", to_text(between(CBA, '<section id="problems">', '<section id="regions">'))]
    (OUT / "common.md").write_text("\n\n".join(parts) + "\n", encoding="utf-8")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    for gid, g in GROUPS.items():
        build(gid, g)
    build_common()
    for f in sorted(OUT.glob("*.md")):
        print(f.name, f.stat().st_size, sum(1 for _ in f.open(encoding="utf-8")))
