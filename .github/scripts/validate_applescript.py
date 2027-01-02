"""Run from the repository root on macOS with --version 3/4/5 and --app /path/to/QLab.app."""
import argparse
import plistlib
import re
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from pathlib import Path


EXTERNAL = re.compile(r'\bapplication\s+"(Logic Pro X|VLC)"', re.I)


def readonly_pattern(contents, version):
    info = plistlib.loads((contents / "Info.plist").read_bytes())
    if info["CFBundleIdentifier"].lower() != f"com.figure53.qlab.{version}":
        raise ValueError(f"Expected QLab {version} at {contents.parent}")
    print("QLab", info["CFBundleShortVersionString"], flush=True)
    dictionary = ET.parse(contents / "Resources/QLab.sdef")
    names = [p.attrib["name"] for p in dictionary.iter("property")
             if p.get("access") == "r" and p.get("name", "").startswith("q ")]
    if not names:
        raise ValueError("No read-only q properties found in QLab.sdef")
    terms = "|".join(map(re.escape, names))
    return re.compile(rf"^\s*set\s+({terms})\s+of\s+.+?\s+to\s+", re.I)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--version", choices="345", default="5")
    parser.add_argument("--app", type=Path, default=Path("/Applications/QLab.app"))
    args = parser.parse_args()
    passed, failed, skipped, _ = validate(args.version, args.app)
    return int(bool(failed) or (not passed and bool(skipped)))


def validate(version, app):
    app = app.resolve(strict=True)
    readonly = readonly_pattern(app / "Contents", version)
    # Bind legacy references in temporary copies to avoid picking another installed QLab.
    target = re.compile(rf'\bapplication\s+(?:id\s+"com\.figure53\.qlab\.{version}"|"QLab")', re.I)
    probe = f'using terms from application "{app}"\nget q name of first cue of front workspace\nend using terms from'
    files = sorted(Path(f"Scripts/V{version}").rglob("*.applescript"))
    if version == "4":
        files.append(Path("Scripts/V4/Files/AutoSave.app/Contents/document.wflow"))
    if not files and version != "3":
        raise ValueError(f"No V{version} scripts found")
    failed = skipped = warnings = 0
    with tempfile.TemporaryDirectory() as folder:
        subprocess.run(["osacompile", "-o", f"{folder}/probe.scpt", "-e", probe],
                       check=True, timeout=30)
        print(f"QLab {version} dictionary probe passed")
        if not files:
            print("::notice::No V3 scripts found. Only the dictionary probe ran.")
            return 0, 0, 0, 0
        for index, path in enumerate(files):
            if path.suffix == ".wflow":
                workflow = plistlib.loads(path.read_bytes())
                source = workflow["actions"][0]["action"]["ActionParameters"]["source"]
                if not source.strip():
                    raise ValueError(f"Missing AppleScript in {path}")
            else:
                source = path.read_text(encoding="utf-8-sig")
            dependency = EXTERNAL.search(source)
            if dependency and not Path("/Applications", dependency[1] + ".app").exists() and not (
                    dependency[1] == "Logic Pro X" and Path("/Applications/Logic Pro.app").exists()):
                print(f"Skipped {path} (requires {dependency[1]})")
                skipped += 1
                continue
            for number, line in enumerate(source.splitlines(), 1):
                match = readonly.match(line)
                if match:
                    print(f"::warning file={path},line={number}::Possible write to read-only QLab property {match[1]}")
                    warnings += 1
            copy = Path(folder) / "source.applescript"
            copy.write_text(target.sub(lambda _: f'application "{app}"', source), encoding="utf-8")
            try:
                result = subprocess.run(
                    ["osacompile", "-o", f"{folder}/{index}.scpt", str(copy)],
                    timeout=30, capture_output=True, text=True)
            except subprocess.TimeoutExpired:
                print(f"Timeout compiling {path}")
                failed += 1
                continue
            if result.returncode:
                print(result.stderr.strip().replace(str(copy), str(path)))
                failed += 1
    passed = len(files) - failed - skipped
    print(f"{passed} compiled, {failed} failed, {skipped} skipped, {warnings} warnings")
    return passed, failed, skipped, warnings


if __name__ == "__main__":
    raise SystemExit(main())
