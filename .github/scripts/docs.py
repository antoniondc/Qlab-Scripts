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


def script_report():
    import json
    metadata = json.loads(Path("site/src/data/scripts.json").read_text())
    overrides = {row["script"]: row["description"] for row in
                 json.loads(Path("site/src/data/descriptions.json").read_text())}
    titles = set()
    issues = []
    for file in sorted(tracked):
        if not file.startswith(("Scripts/", "Dev/QLab3/")) or not file.endswith(".applescript"):
            continue
        path = Path(file)
        data = path.read_bytes()
        source = data.decode("utf-16" if data.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig")
        properties = dict(re.findall(r'(?im)^\s*property\s+SCRIPT_(VERSION|DESCRIPTION)\s*:\s*"([^"]+)"', source))
        props = {k.upper(): v.strip() for k, v in properties.items()}
        if not props.get("VERSION"):
            issues.append(("Missing version", file))
        catalog = file.startswith(("Scripts/V4/", "Scripts/V5/"))
        if catalog:
            titles.add(path.stem)
        if not props.get("DESCRIPTION") and not (catalog and (overrides.get(path.stem) or "").strip()):
            issues.append(("Missing description", file))
    for title in sorted(set(metadata) | set(overrides)):
        if title not in titles:
            issues.append(("Catalog entry without a V4/V5 script", title))
        guide = "Media-Convert" if title == "Audio Convert" else metadata.get(title, {}).get("guide")
        if guide and f"site/src/docs/en/{guide}.md" not in tracked:
            issues.append(("Missing guide", guide))
    print(f"Script documentation findings: {len(issues)}")
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as stream:
            print(f"### Script documentation ({len(issues)} findings)\n", file=stream)
            for reason, name in issues:
                print(f"- {reason} · `{name}`", file=stream)
    else:
        for reason, name in issues:
            print(reason, name)


script_report()
