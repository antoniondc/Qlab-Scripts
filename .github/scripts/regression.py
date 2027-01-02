"""Compare supported AppleScript sources to a published tag without executing old code."""
from collections import Counter
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

from catalog import decode, prop, version
from release import releases


# Only literal metadata is excluded. Unknown properties, global defaults and
# requireLibraryVersion calls remain part of the executable fingerprint.
METADATA = re.compile(
    r'(?i)^property (SCRIPT_ID|SCRIPT_DESCRIPTION|SCRIPT_AUTHOR|URL|DEPENDENCIES|'
    r'QLAB_COMPATIBILITY|SCRIPT_VERSION) : ("(?:[^"\\]|\\.)*")$')
TOKEN = re.compile(
    r'"(?:[^"\\]|\\.)*"|\|(?:[^|\\]|\\.)*\||--[^\n]*|#[^\n]*|\(\*|'
    r'\n|[^\S\n]+|\w+|<=|>=|!=|/=|<>|.', re.S)


def executable(text):
    """Keep statement boundaries and quoted contents, including comment delimiters."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines, parts = [], []
    depth = 0
    pos = 0
    while pos < len(text):
        if depth:
            if text.startswith("(*", pos):
                depth += 1
                pos += 2
            elif text.startswith("*)", pos):
                depth -= 1
                pos += 2
            else:
                pos += 1
            continue
        match = TOKEN.match(text, pos)
        token = match[0]
        pos = match.end()
        if token == "(*":
            depth = 1
        elif token == "\n":
            if parts and parts[-1] == "¬":
                parts.pop()
                continue
            if parts:
                lines.append(" ".join(parts))
                parts = []
        elif token in ('"', '|'):
            return text  # Unknown syntax: prefer a warning over a missed change.
        elif not token.isspace() and not token.startswith(("--", "#")):
            parts.append(token)
    if depth:
        return text
    if parts:
        lines.append(" ".join(parts))
    return "\n".join(line for line in lines if not METADATA.fullmatch(line))


def record(path, raw):
    text = decode(raw)
    major = Path(path).parts[1]
    compat = prop(text, "QLAB_COMPATIBILITY")
    return dict(identity=(major, prop(text, "SCRIPT_ID")), version=prop(text, "SCRIPT_VERSION"),
                majors=set(re.findall("[345]", re.sub(r"\.\d+", "", compat))),
                digest=hashlib.sha256(executable(text).encode()).digest())


def snapshot(tag=None):
    if tag:
        data = subprocess.check_output(["git", "ls-tree", "-rz", f"refs/tags/{tag}", "--", "Scripts"])
        entries = [entry.split(b"\t", 1) for entry in data.split(b"\0") if entry.endswith(b".applescript")]
        ids = [info.split()[2] for info, _ in entries]
        blobs = subprocess.check_output(["git", "cat-file", "--batch"], input=b"\n".join(ids) + b"\n")
        result = {}
        start = 0
        for _, path in entries:
            end = blobs.index(b"\n", start)
            size = int(blobs[start:end].split()[2])
            result[path.decode()] = record(path.decode(), blobs[end+1:end+1+size])
            start = end + 2 + size
        return result
    return {str(p): record(str(p), p.read_bytes()) for p in Path("Scripts").rglob("*.applescript")}


def compare(old, current):
    changes = []
    by_id = {item["identity"]: path for path, item in current.items() if item["identity"][1]}
    matched = set()
    for path, prev in old.items():
        name = by_id.get(prev["identity"], path)
        if name not in current:
            changes.append(("warning", "Removed", path))
            continue
        new = current[name]
        matched.add(name)
        if path != name:
            changes.append(("info", "Renamed", f"{path} → {name}"))
        if prev["identity"] != new["identity"]:
            changes.append(("error", "SCRIPT_ID changed", name))
        if prev["majors"] - new["majors"]:
            changes.append(("warning", "QLab compatibility reduced", name))
        if new["majors"] - prev["majors"]:
            changes.append(("info", "QLab compatibility expanded", name))
        if prev["version"]:
            if not new["version"] or version(new["version"]) < version(prev["version"]):
                changes.append(("error", "Version reduced or removed", name))
            elif prev["version"] == new["version"] and prev["digest"] != new["digest"]:
                changes.append(("warning", "Executable change without version bump", name))
    for name in sorted(current.keys() - matched):
        changes.append(("info", "Added", name))
    return changes


def main():
    if len(sys.argv) > 1:
        tag = sys.argv[1]
    else:
        last = releases()[1]
        if not last:
            print("::notice::No published version available for comparison")
            return
        tag = last["tag_name"]
    changes = compare(snapshot(tag), snapshot())
    totals = Counter(level for level, _, _ in changes)
    lines = [f"### Script compatibility against {tag}", "",
             f"{totals['error']} errors · {totals['warning']} warnings · {totals['info']} inventory changes", ""]
    for level, reason, name in changes:
        safe = name.replace("\n", " ").replace("\r", " ")
        lines.append(f"- {reason} — `{safe}`")
        prefix = "::error::" if level == "error" else ""
        print(prefix + reason + " — " + safe.replace("%", "%25"))
    if totals["warning"]:
        print(f"::warning::{totals['warning']} script warnings. See compatibility summary.")
    print(lines[2])
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as stream:
            print("\n".join(lines), file=stream)
    if totals["error"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
