"""Validate Utilities requirements and export the supported script inventory."""
import hashlib
import json
import os
import re
import sys
from pathlib import Path


def read(path):
    return decode(path.read_bytes())


def decode(raw):
    return raw.decode("utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig")


def prop(source, key):
    match = re.search(rf'(?im)^[ \t]*property\s+{key}\s*:\s*"([^"]+)"', source)
    return match[1] if match else ""


def version(value):
    return tuple(map(int, value.split(".")))


def check_targets(path, source, compatibility, majors):
    versions = {value.strip() for value in compatibility.split(",")}
    if not versions <= set(majors):
        raise ValueError(f"{path}: unsupported QLab versions {compatibility}")
    targets = re.findall(
        r'(?im)^[ \t]*(?!--)[^\n]*?runRecall(?:ForWorkspace|ForVersion|WithAlert)?\("([^"]+)"',
        source,
    )
    if not targets:
        raise ValueError(f"No Recall target in {path}")
    for major in versions:
        for target in targets:
            relative = Path(*target.split(":")).with_suffix(".applescript")
            if major != "3" and target in ("Tools:Update Cue Expiration.scpt",
                                            "Tools:Cue Expiration Control.scpt"):
                relative = Path("Tools/Cue Expiration") / relative.name
            script = Path("Scripts") / f"V{major}" / relative
            if not script.is_file():
                raise ValueError(f"{path}: missing {script}")


inventory = []
def build_inventory(root, majors):
    library = root / "Applescript Utilities.applescript"
    available = prop(read(library), "SCRIPT_VERSION")
    version(available)
    for folder in [root / "Recall Script", *(Path("Scripts") / f"V{m}" for m in majors)]:
        seen = {}
        paths = sorted(folder.rglob("*.applescript"))
        if not paths:
            raise ValueError(f"Missing scripts: {folder}")
        for path in paths:
            source = read(path)
            ident = prop(source, "SCRIPT_ID")
            compatibility = prop(source, "QLAB_COMPATIBILITY")
            if folder.name == "Recall Script":
                if not ident:
                    raise ValueError(f"Missing SCRIPT_ID: {path}")
                check_targets(path, source, compatibility, majors)
            if ident and ident in seen:
                raise ValueError(f"Duplicate {ident}: {path} and {seen[ident]}")
            seen[ident] = path
            if compatibility and folder.name.startswith("V") and not compatibility.startswith(folder.name[1]):
                raise ValueError(f"Invalid QLab version: {path}")
            requirements = re.findall(r'requireLibraryVersion\("([\d.]+)"\)', source, re.I)
            if any(version(v) > version(available) for v in requirements):
                raise ValueError(f"{path} needs newer Utilities than {available}")
            inventory.append(dict(path=str(path), id=ident, qlab=compatibility,
                                  version=prop(source, "SCRIPT_VERSION"), utilities=available))
        line = f"- {folder}: {len(paths)} scripts (Utilities {available})"
        print(line)
        if os.getenv("GITHUB_STEP_SUMMARY"):
            with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as summary:
                print(line, file=summary)


def check_shared(root):
    shared = root / "Tools/Shared"
    for name in ("ShowCuePicker.swift", "MediaTools.py", "ShowControl.py", "r128x-cli"):
        path = shared / name
        if shared.is_symlink() or path.is_symlink() or not path.is_file() or not path.stat().st_size:
            raise ValueError(f"Missing or invalid shared dependency: {path}")
    binary = shared / "r128x-cli"
    if not binary.stat().st_mode & 0o111:
        raise ValueError("r128x-cli must be executable")
    expected = "f050b698ca6bae592fa7d6abc7e5732ddddeca1b2bee3f317d11d1e93c877c96"
    if hashlib.sha256(binary.read_bytes()).hexdigest() != expected:
        raise ValueError("Unexpected r128x-cli checksum")
    for major in "345":
        folder = root / "Scripts" / f"V{major}"
        level = folder / "Cue/Inspector/Audio Level/Level Normalize/Level Normalize.applescript"
        if "Tools/Shared/r128x-cli" not in read(level) or any(folder.rglob("r128x-cli")):
            raise ValueError(f"Expected shared r128x-cli in V{major}")


if __name__ == "__main__":
    check_shared(Path("."))
    build_inventory(Path("Scripts"), "345")
    Path(sys.argv[1]).write_text(json.dumps(inventory, indent=2, ensure_ascii=False) + "\n")
