#!/usr/bin/env python3
"""Build the three ArtCraft Skills release ZIPs with the historical OS marker filter."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import argparse
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parent.parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--out", type=Path, required=True, help="Empty/new directory for release artifacts")
args = parser.parse_args()
out = args.out.resolve()
out.mkdir(parents=True, exist_ok=True)
version = "v" + json.loads((ROOT / "package.json").read_text(encoding="utf-8"))["version"]
skills = {p.parent.name for p in ROOT.glob("*/SKILL.md")}
paths = [Path(p) for p in subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).decode("utf-8").split("\0") if p]
paths = sorted(
    (p for p in paths if p == Path("AGENTS.md") or p.parts[0] in skills),
    key=Path.as_posix,  # ZIP names use case-sensitive POSIX ordering on every host.
)
assert len(skills) == 22 and all(Path(s, "SKILL.md") in paths for s in skills)
marker = re.compile(r"^\s*<!-- os:(.*?) -->\s*$")
def filtered(data: bytes, platform: str) -> bytes:
    lines = []
    active = None
    for line in data.decode("utf-8").splitlines(keepends=True):
        m = marker.match(line)
        if m:
            value = m.group(1)
            if value == "end":
                assert active is not None, "Orphan OS marker"
                active = None
            else:
                assert active is None, "Nested OS marker"
                active = platform in value.split()
        elif active is not False:
            lines.append(line)
    assert active is None, "Unclosed OS marker"
    return re.sub(r"\n{3,}", "\n\n", "".join(lines)).encode("utf-8")
checksums=[]
for platform in ("macos","windows","linux"):
    file=out/f"artcraft-skills-{version}-{platform}.zip"
    with ZipFile(file,"w",compression=ZIP_DEFLATED) as z:
        for path in paths:
            data=(ROOT/path).read_bytes()
            if path.suffix==".md":data=filtered(data,platform)
            z.writestr(path.as_posix(),data)
    with ZipFile(file) as z:
        assert z.testzip() is None
        assert z.namelist() == sorted(p.as_posix() for p in paths)
        for path in paths:
            data=(ROOT/path).read_bytes()
            expected=filtered(data,platform) if path.suffix==".md" else data
            assert z.read(path.as_posix())==expected
    sha=hashlib.sha256(file.read_bytes()).hexdigest()
    checksums.append(f"{sha}  {file.name}")
    print(f"{file.name}: {len(paths)} files, {file.stat().st_size:,} bytes, SHA-256 {sha}")
(out/"SHA256SUMS.txt").write_text("\n".join(checksums)+"\n",encoding="utf-8")
