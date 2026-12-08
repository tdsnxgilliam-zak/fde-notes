"""Concatenate the blind requirements corpus into _evidence/pack.md (UTF-8)."""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJ = HERE.parents[1]  # 01-siq-first-proj
ROOT = HERE.parents[4]  # digital_it

# Excluded on purpose: CIS/Foundry gap analyses, red teams, 011 (A1-A9), meetings/004 (focus areas).
FILES = (
    sorted((ROOT / "sources").glob("*.md"))
    + sorted((ROOT / "notes").glob("*.md"))
    + sorted((PROJ / "problem-definition").glob("*.md"))
    + [p for p in sorted((PROJ / "meetings").glob("*.md")) if not p.name.startswith("004-")]
    + [PROJ / "mycto" / "platform" / "004-mycto-data-requirements.md"]
)
PLAT = re.compile(r"(?i)\bCIS\b|Foundry|Stellr|NDP-|\bA[1-9]\b")


def main() -> None:
    stats_only = "--stats" in sys.argv
    out = []
    for p in FILES:
        text = p.read_text(encoding="utf-8")
        rel = p.relative_to(ROOT).as_posix()
        print(f"{len(text):7d} chars {len(PLAT.findall(text)):4d} platHits  {rel}")
        out.append(f"\n\n<!-- ===== FILE: {rel} ===== -->\n\n{text}")
    if not stats_only:
        dest = HERE / "_evidence" / "pack.md"
        dest.parent.mkdir(exist_ok=True)
        dest.write_text("# Blind evidence pack (venture requirements only)\n" + "".join(out), encoding="utf-8")
        print(f"wrote {dest} ({sum(len(o) for o in out)} chars)")


if __name__ == "__main__":
    main()
