#!/usr/bin/env python3
"""Validate the progressive-disclosure structure without network or app dependencies."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
errors = []
skills = sorted(ROOT.glob("*/SKILL.md"))
if not skills:
    errors.append("No skills found")
for skill in skills:
    folder = skill.parent
    content = skill.read_text(encoding='utf-8')
    if len(content.splitlines()) >= 500:
        errors.append(f"{folder.name}: SKILL.md should be under 500 lines")
    if not re.match(r"^---\n",content) or not re.search(r"^name: "+re.escape(folder.name)+r"\s*$",content.split("---",2)[1],re.M):
        errors.append(f"{folder.name}: invalid name/frontmatter")
    links = re.findall(r"\]\((references/[^)#]+\.md)(?:#[^)]*)?\)",content)
    for link in links:
        if not (folder/link).is_file():
            errors.append(f"{folder.name}: broken reference {link}")
    for ref in (folder/"references").glob("guide-*.md"):
        if f"references/{ref.name}" not in links:
            errors.append(f"{folder.name}: no direct link to {ref.name}")
    for path in [skill,*folder.glob("references/*.md")]:
        active = False
        for i,line in enumerate(path.read_text(encoding='utf-8').splitlines(),1):
            marker=re.match(r"^\s*<!-- os:(.+?) -->\s*$",line)
            if marker:
                value=marker.group(1)
                if value=="end":
                    if not active: errors.append(f"{path.relative_to(ROOT)}:{i}: orphan OS end")
                    active=False
                else:
                    if active: errors.append(f"{path.relative_to(ROOT)}:{i}: nested OS block")
                    active=True
        if active: errors.append(f"{path.relative_to(ROOT)}: unclosed OS block")
if errors:
    print("\n".join(errors),file=sys.stderr)
    sys.exit(1)
print(f"Validated {len(skills)} skill entrypoints, direct reference files and OS block boundaries.")
