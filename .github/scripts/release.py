"""Plan incremental builds and maintain a single unpublished release."""
from fnmatch import fnmatchcase
import hashlib
import json
import os
import io
import struct
import zipfile
from pathlib import Path
import re
import subprocess
import sys

import compatibility

ROOT = Path("packages")
MARK = "<!-- qlab-managed-draft-v1 -->"
BASE = "9045fa25d343dfaab854b80d48d5b8e0c504a0fa"
INPUTS = {
    "manager": ["Tools/QLab Advanced Scripts Manager /Source", "Tools/Shared",
                "Tools/QLabLogger/Native", ".github/scripts/run_qlab_ci.py", ".github/scripts/prepare_qlab5.py"],
    "exchange": ["Tools/QLabExchange", "Templates"],
    "remote": ["Tools/QLabRemote", ":(exclude)Tools/QLabRemote/QLab Remote.app/**"],
    "logger": ["Tools/QLabLogger", "Scripts/V*/Tools/Show Logger.applescript",
               "Scripts/Recall Script/Show Logger - *.applescript"],
}
FILES = {"manager": "QLab-Manager.zip", "exchange": "QLab-Exchange.zip",
         "remote": "QLab-Remote-x86_64.zip", "logger": "QLab-Logger.zip"}
MANIFEST = "build-manifest.json"


def git(*args):
    return subprocess.check_output(["git", *args]).decode().strip()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def fingerprint(component):
    return digest(subprocess.check_output([
        "git", "ls-files", "-sz", "--", ".github/scripts/package.sh",
        ".github/workflows/build-distribution.yml", *INPUTS[component]]))


def api(path, method="GET", **fields):
    cmd = ["gh", "api", "repos/{owner}/{repo}/" + path, "-X", method]
    if fields:
        cmd += ["--input", "-"]
    raw = subprocess.check_output(cmd, input=json.dumps(fields).encode() if fields else None)
    return json.loads(raw) if raw else None


def releases():
    pages = json.loads(subprocess.check_output([
        "gh", "api", "repos/{owner}/{repo}/releases?per_page=100", "--paginate", "--slurp"]))
    items = [r for page in pages for r in page]
    drafts = [r for r in items if r["draft"] and MARK in (r["body"] or "")]
    if len(drafts) > 1:
        raise ValueError("Multiple managed drafts")
    # A published pre-release also reserves its exact vX.Y.Z tag.
    published = [(tuple(map(int, r["tag_name"][1:].split("."))), r) for r in items
                 if not r["draft"]
                 and re.fullmatch(r"v\d+\.\d+\.\d+", r["tag_name"])]
    version, last = max(published, default=((2, 2, 0), None))
    return version, last, drafts[0] if drafts else None


def notes(version, commits):
    groups = {name: [] for name in ("Breaking changes", "Features", "Fixes", "Performance",
              "QLab 5 scripts", "QLab 4 scripts", "QLab 3 scripts", "Tools", "Updates", "Documentation")}
    for sha, subject, body, *changed in commits:
        paths = changed[0] if changed else []
        docs = paths and all(p.endswith(".md") or p.startswith(".docs/") for p in paths)
        areas = [label for prefix, label in (("Scripts/V5/", "QLab 5 scripts"),
                 ("Scripts/V4/", "QLab 4 scripts"), ("Scripts/V3/", "QLab 3 scripts"),
                 ("Tools/", "Tools"))
                 if any(p.startswith(prefix) for p in paths)]
        kind = subject.split(":", 1)[0].split("(")[0].rstrip("!")
        if docs:
            group = "Documentation"
        elif re.match(r"^[\w-]+(?:\([^)]*\))?!:", subject) or re.search(
                r"^BREAKING[ -]CHANGE:", body, re.M):
            group = "Breaking changes"
        elif kind == "feat":
            group = "Features"
        elif kind in {"fix", "perf", "docs"}:
            group = {"fix": "Fixes", "perf": "Performance", "docs": "Documentation"}[kind]
        elif kind in {"ci", "test", "style", "chore", "build"} and ":" in subject:
            continue
        else:
            group = areas[0] if areas else "Updates"
        labels = ", ".join(dict.fromkeys(a for a in areas if a != group))
        prefix = f"**{labels}** " if labels else ""
        groups[group].append(f"- {prefix}{subject} ({sha})")
    major, minor, patch = version
    if groups["Breaking changes"]:
        new = (major + 1, 0, 0)
    elif groups["Features"]:
        new = (major, minor + 1, 0)
    elif any(lines for key, lines in groups.items() if key != "Documentation"):
        new = (major, minor, patch + 1)
    else:
        return None, ""
    body = MARK + "\nAd-hoc signed builds without Apple notarization. Remote requires Intel.\n"
    for group, lines in groups.items():
        if lines:
            body += "\n## " + group + "\n" + "\n".join(lines) + "\n"
    return "v" + ".".join(map(str, new)), body


def download(asset):
    return subprocess.check_output(["gh", "api", "-H", "Accept: application/octet-stream",
                                    f"repos/{{owner}}/{{repo}}/releases/assets/{asset['id']}"])


def reuse(wanted, sources):
    missing = set(wanted)
    decisions = dict.fromkeys(wanted, "No matching release manifest")
    failures = (KeyError, ValueError, TypeError, subprocess.CalledProcessError,
                struct.error, zipfile.BadZipFile)
    for source in sources:
        if not source or not missing:
            continue
        assets = {a["name"]: a for a in source["assets"]}
        if MANIFEST not in assets:
            continue
        try:
            data = json.loads(download(assets[MANIFEST]))["components"]
        except failures:
            for key in missing:
                decisions[key] = "Manifest unavailable or invalid"
            continue
        for key in sorted(missing):
            try:
                entry = data[key]
                name = entry["asset"]
                if entry["source"] != wanted[key]:
                    decisions[key] = "Build inputs changed"
                    continue
                valid = (re.fullmatch(r"QLab-Manager-[0-9.]+\.zip", name)
                         if key == "manager" else name == FILES[key])
                if not valid or name not in assets:
                    decisions[key] = "Expected asset missing"
                    continue
                raw = download(assets[name])
                if digest(raw) != entry["sha256"]:
                    decisions[key] = "SHA-256 mismatch"
                    continue
                if "compatibility" in entry:
                    actual = compatibility.inspect(key, io.BytesIO(raw))
                    if actual != entry["compatibility"] or (
                        key == "manager" and name != f"QLab-Manager-{actual['version']}.zip"
                    ):
                        decisions[key] = "Inconsistent compatibility metadata"
                        continue
                (ROOT / FILES[key]).write_bytes(raw)
                missing.remove(key)
                origin = "draft" if source.get("draft") else "published release"
                decisions[key] = f"Verified SHA-256 from {origin}"
            except failures:
                decisions[key] = "Asset or manifest entry unavailable"
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as stream:
            print("### Component build plan\n", file=stream)
            print("| Component | Action | Reason |\n|---|---|---|", file=stream)
            for key, reason in decisions.items():
                action = "Build" if key in missing else "Reuse"
                print(f"| {key.title()} | {action} | {reason} |", file=stream)
    return sorted(missing)


def output(**values):
    with open(os.environ["GITHUB_OUTPUT"], "a") as stream:
        for key, value in values.items():
            encoded = value if isinstance(value, str) else json.dumps(value, separators=(",", ":"))
            print(key + "=" + encoded, file=stream)


def selected_versions(changed):
    versions = set()
    for path in changed:
        match = re.match(r"Scripts/V([345])/", path)
        if match:
            versions.add(match[1])
        elif path.startswith(("Scripts/", ".github/actions/verified-cache/")) or path in {
            ".github/", ".github/scripts/run_qlab_ci.py", ".github/scripts/validate_applescript.py",
            ".github/scripts/dependencies.py", ".github/workflows/validate-applescript.yml",
        }:
            return "345"
    return "".join(sorted(versions))


def affects_component(path, inputs):
    if path.endswith(".md"):
        return False
    for root in inputs:
        if root.startswith(":(exclude)") and path.startswith(root[len(":(exclude)"):].rstrip("*")):
            return False
    return any(fnmatchcase(path, root) or path.startswith(root + "/") for root in inputs)


def selection(changed):
    full = any(p in {".github/", ".github/scripts/package.sh",
                     ".github/workflows/build-distribution.yml"} for p in changed)
    builds = [key for key, paths in INPUTS.items() if full or any(
        affects_component(path, paths) for path in changed)]
    suites = [key for key in INPUTS if key in builds or any(
        p.startswith(f".tests/apps/{key}/") for p in changed)]
    scripts = bool(selected_versions(changed))
    if any(p in {".github/scripts/test_tools.sh", ".github/workflows/code-quality.yml"} for p in changed):
        suites = list(INPUTS)
    if scripts or "manager" in suites:
        suites.extend(["utilities", "compare"])
    else:
        tests = {p for p in changed if p.startswith(".tests/applescript/")}
        compare = {p for p in tests if p.startswith(".tests/applescript/Compare/")}
        if tests - compare:
            suites.append("utilities")
        if compare:
            suites.append("compare")
    return builds, suites, scripts


def plan():
    event = os.environ["GITHUB_EVENT_NAME"]
    push = event == "push"
    ROOT.mkdir(exist_ok=True)
    wanted = {k: fingerprint(k) for k in INPUTS}
    version, last, draft = releases() if push else (None, None, None)
    tag, body = None, ""
    if push:
        base = last["tag_name"] if last else BASE
        git("merge-base", "--is-ancestor", base, "HEAD")
        history = git("log", "--no-merges", "--name-only", "--format=%x1e%h%x00%s%x00%b%x00",
                      base + "..HEAD", "--", "Scripts", "Templates", "Tools",
                      ".docs", "README.md", "CHANGELOG.md")
        commits = []
        for record in history.split("\x1e"):
            if record.strip():
                sha, subject, message, paths = record.split("\0", 3)
                commits.append((sha.strip(), subject, message, paths.strip().splitlines()))
        tag, body = notes(version, commits)
    before = os.getenv("BEFORE") or (draft or {}).get("target_commitish")
    if push and not before and not draft and last:
        before = git("rev-parse", last["tag_name"] + "^{commit}")
    if event == "pull_request":
        before = "HEAD^1"
    if not before or event == "workflow_dispatch" or not re.fullmatch(
            r"[a-f0-9]{40}|HEAD\^1", before) or set(before) == {"0"}:
        changed = [".github/"]
    else:
        try:
            changed = git("diff", "--no-renames", "--name-only", before, "HEAD").splitlines()
        except subprocess.CalledProcessError:
            changed = [".github/"]
    builds, suites, scripts = selection(changed)
    missing = reuse(wanted, [draft, last]) if tag else builds
    if draft and not tag:
        raise ValueError("Managed draft has no qualifying changes. Review before publishing.")
    if tag and git("tag", "--list", tag):
        raise ValueError("Reserved tag before build: " + tag)
    versions = selected_versions(changed)
    if tag and not draft and not last:
        versions = "345"
        scripts = True
        suites = list(INPUTS) + ["utilities", "compare"]
    Path("plan.json").write_text(json.dumps(dict(tag=tag, body=body, wanted=wanted,
        draft=draft and draft["id"], last=last and last["id"], sha=git("rev-parse", "HEAD"))))
    output(build=missing, suites=suites, apple=scripts, versions=versions, release=bool(tag), tag=tag or "")


def upload(draft, path):
    from urllib.request import Request, urlopen
    url = "https://uploads.github.com/repos/" + os.environ["GITHUB_REPOSITORY"]
    url += f"/releases/{draft['id']}/assets?name={path.name}"
    request = Request(url, data=path.read_bytes(), headers={
        "Authorization": "Bearer " + os.environ["GH_TOKEN"],
        "Content-Type": "application/octet-stream",
    })
    with urlopen(request, timeout=180) as response:
        return json.load(response)


def sync():
    plan_data = json.loads(Path("plan.json").read_text())
    sha = plan_data["sha"]
    if sha != os.environ["GITHUB_SHA"]:
        raise ValueError("Unexpected plan commit")
    latest = api("git/ref/heads/master")["object"]["sha"]
    if latest != sha and git("diff", "--name-only", sha, latest, "--", "Tools", "Scripts",
                             "Templates", ".github/scripts", ".github/workflows"):
        print("Superseded by another push")
        return
    _, last, draft = releases()
    if (last and last["id"]) != plan_data["last"] or (draft and draft["id"]) != plan_data["draft"]:
        raise ValueError("Release changed during build. Re-run the workflow.")
    tag = plan_data["tag"]
    if git("tag", "--list", tag):
        raise ValueError("Tag already exists: " + tag)
    components = {}
    for key, name in FILES.items():
        file = ROOT / name
        subprocess.run(["unzip", "-tq", file], check=True)
        metadata = compatibility.inspect(key, file)
        if key == "manager":
            version = metadata["version"]
            if not re.fullmatch(r"\d+(?:\.\d+)+", version):
                raise ValueError("Invalid Manager version")
            name = f"QLab-Manager-{version}.zip"
            file = file.rename(ROOT / name)
        components[key] = dict(source=plan_data["wanted"][key], asset=name, compatibility=metadata,
                               sha256=digest(file.read_bytes()))
    (ROOT / MANIFEST).write_text(json.dumps(dict(commit=sha, version=tag, components=components),
                                            indent=2) + "\n")
    names = sorted([v["asset"] for v in components.values()] + [MANIFEST, "inventory.json"])
    sums = "SHA256SUMS.txt"
    (ROOT / sums).write_text("".join(digest((ROOT / n).read_bytes()) + "  " + n + "\n" for n in names))
    fields = dict(tag_name=tag, target_commitish=sha, name="QLab Scripts " + tag,
                  body=plan_data["body"], draft=True)
    if not draft:
        draft = api("releases", "POST", **fields)
    endpoint = "releases/" + str(draft["id"])
    existing = {a["name"]: a for a in draft["assets"]}
    for name in names + [sums]:
        path = ROOT / name
        old = existing.get(name)
        checksum = "sha256:" + digest(path.read_bytes())
        if old and old.get("digest") == checksum:
            continue
        if not api(endpoint)["draft"]:
            raise ValueError("Already published")
        if old:
            api("releases/assets/" + str(old["id"]), "DELETE")
        uploaded = upload(draft, path)
        if uploaded.get("digest") != checksum:
            raise ValueError("Upload integrity error: " + name)
    if not api(endpoint)["draft"]:
        raise ValueError("Already published")
    for name, old in existing.items():
        if name not in names and re.fullmatch(r"QLab-Manager-[0-9.]+\.zip", name):
            if not api(endpoint)["draft"]:
                raise ValueError("Already published")
            api("releases/assets/" + str(old["id"]), "DELETE")
    if not api(endpoint)["draft"]:
        raise ValueError("Already published")
    del fields["draft"]
    print(api(endpoint, "PATCH", **fields)["html_url"])


if __name__ == "__main__":
    os.environ["GH_REPO"] = os.environ["GITHUB_REPOSITORY"]
    {"plan": plan, "sync": sync}[sys.argv[1]]()
