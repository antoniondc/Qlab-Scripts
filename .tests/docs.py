"""Check repository-relative inline links and images in tracked Markdown."""
from pathlib import Path
import os
import re
import subprocess
from urllib.parse import unquote, urlsplit

tracked = set(subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0"))
targets = tracked | {str(d) for f in tracked for d in Path(f).parents}
errors = []
for file in sorted(tracked):
    if file.startswith("site/src/") or not file.lower().endswith(".md"):
        continue
    fenced = False
    for number, line in enumerate(Path(file).read_text().splitlines(), 1):
        if line.lstrip().startswith(("```", "~~~")):
            fenced = not fenced
        if fenced:
            continue
        for link in re.findall(r"\]\((<[^>]+>|[^)\s]+)\)", line):
            url = urlsplit(link.strip("<>"))
            if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                continue
            path = Path(file).parent / unquote(url.path)
            if os.path.normpath(path) not in targets:
                errors.append(f"{file}:{number} missing {link}")
if errors:
    raise SystemExit("\n".join(errors))
print("Local Markdown links passed")
