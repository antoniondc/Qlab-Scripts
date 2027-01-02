"""Review translated guides and published media without logging private metadata."""
from collections import defaultdict
import json
import os
from pathlib import Path
import re
import subprocess
import xml.etree.ElementTree as ET

from PIL import Image, ExifTags


def metadata(path):
    if path.suffix == ".svg":
        root = ET.parse(path).getroot()
        return [ET.tostring(node, encoding="unicode") for node in root.iter()
                if node.tag.split("}")[-1] in {"metadata", "desc", "creator", "author"}]
    if path.suffix in {".mp4", ".json"}:
        return []
    with Image.open(path) as img:
        exif = img.getexif()
        fields = [exif, exif.get_ifd(ExifTags.IFD.Exif)]
        values = [f"{ExifTags.TAGS.get(k, k)}={v}" for field in fields for k, v in field.items()]
        if img.format == "PNG":
            values.extend(f"{key}={value}" for key, value in img.text.items())
        if img.format == "GIF":
            img.seek(img.n_frames - 1)
        for key in ("comment", "xmp"):
            if key in img.info:
                values.append(str(img.info[key]))
        return values


PRIVATE = re.compile(
    r"GPSInfo|GPSLatitude|GPSLongitude|GPSPosition|SerialNumber|OwnerName|CameraOwner|"
    r"\b(?:artist|author|creator|by-line|location|latitude|longitude)\b|"
    r"(?:/Users/|/home/|[A-Z]:\\Users\\)|[\w.+-]+@[\w.-]+\.\w+", re.I)


def history():
    log = subprocess.check_output(["git", "log", "--format=%ct", "--name-only", "--relative",
                                   "--", "src/docs/en", "src/docs/pt"], text=True)
    dates = {}
    for line in log.splitlines():
        if line.isdigit():
            timestamp = int(line)
        elif line.endswith(".md"):
            dates.setdefault(line, timestamp)
    return dates


def review():
    terms = json.loads(Path("tools/glossary.json").read_text())
    dates = history()
    report = defaultdict(list)
    en, pt = (Path("src/docs") / lang for lang in ("en", "pt"))
    for name in sorted({p.name for folder in (en, pt) for p in folder.glob("*.md")}):
        if not all((root / name).is_file() for root in (en, pt)):
            report["Missing translation"].append(name)
            continue
        if dates.get(str(en / name), 0) > dates.get(str(pt / name), 0):
            report["English updated more recently"].append(name)
        texts = [re.sub(r"```.*?```|`[^`]*`", "", (root / name).read_text(), flags=re.S)
                 for root in (en, pt)]
        links = [set(re.findall(r'https?://[^\s)>"\]]+', text)) for text in texts]
        if links[0] != links[1]:
            report["External links differ"].append(name)
        prose = [re.sub(r"\]\([^)]+\)", "]", text) for text in texts]
        missing = [key for key, translation in terms.items()
                   if re.search(r"\b" + re.escape(key) + r"s?\b", prose[0], re.I)
                   and not re.search(r"\b" + re.escape(translation) + r"s?\b", prose[1], re.I)]
        if missing:
            report["Review terminology"].append(name + " (" + ", ".join(missing) + ")")
    for path in sorted(Path("public/images").iterdir()):
        if any(PRIVATE.search(field) for field in metadata(path)):
            report["Potentially private metadata"].append(path.name)
    lines = ["### Bilingual guides and image privacy", ""]
    for label, names in report.items():
        level = "error" if label in {"Missing translation", "Potentially private metadata"} else "warning"
        print(f"::{level}::{label} — {len(names)} files")
        lines.append(f"- {label} ({len(names)}) — " + ", ".join(names))
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as stream:
            print("\n".join(lines) if report else "Bilingual guides and image metadata passed.", file=stream)
    else:
        print("\n".join(lines))
    if report.get("Missing translation") or report.get("Potentially private metadata"):
        raise SystemExit(1)


if __name__ == "__main__":
    review()
