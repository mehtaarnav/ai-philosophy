"""Deterministic structural lint; semantic and mathematical review is separate."""
from pathlib import Path
import re
import sys
root = Path(__file__).resolve().parents[1]
wiki = root / "wiki"
pages = sorted(wiki.glob("*.md"))
index = (wiki/"index.md").read_text(encoding="utf-8")
claims = (wiki/"claims.md").read_text(encoding="utf-8")
ids = re.findall(r"(?m)^## (C\d+)$", claims)
errors = []
if len(ids) != len(set(ids)):
    errors.append("duplicate claim IDs")
for page in pages:
    if page.name != "index.md" and f"]({page.name})" not in index:
        errors.append(f"unindexed page: {page.name}")
for page in pages + [root/"raw"/"README.md", root/"AGENTS.md"]:
    content = page.read_text(encoding="utf-8")
    for dest in re.findall(r"\]\(([^)\s]+)\)", content):
        if re.match(r"^[a-z]+:", dest) or dest.startswith("#"):
            continue
        path, _, anchor = dest.partition("#")
        target = (page.parent/path).resolve()
        if not target.exists():
            errors.append(f"{page.relative_to(root)}: broken link {dest}")
        if target == wiki/"claims.md" and anchor and anchor.upper() not in ids:
            errors.append(f"{page.relative_to(root)}: unknown claim anchor {dest}")
    if page.parent == wiki and page.name != "claims.md":
        for claim in re.findall(r"\bC\d{2,}\b", content):
            if claim not in ids:
                errors.append(f"{page.relative_to(root)}: unknown claim {claim}")
if errors:
    print("\n".join(sorted(set(errors))), file=sys.stderr)
    sys.exit(1)
print(f"PASS: {len(pages)} indexed wiki pages, {len(ids)} claim records; local links and claim references checked.")
