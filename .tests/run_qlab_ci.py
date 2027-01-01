"""Prepare pinned QLab releases sequentially on one macOS runner."""
import argparse
import os
import subprocess
import tempfile
import time
import traceback
from pathlib import Path

from validate_applescript import validate

ARCHIVES = {
    "3": ("3.2.15.zip", "c0354ebd4fc1cb4c6ec3690bd4a6ed712ca5752c21b03d924418793952490af2"),
    "4": ("4.7.zip", "c6b614236c3488829450de10970782536e1885c852f5fc0898393ce3ef4bbfe3"),
    "5": ("5.6.5.dmg", "a3792122a4ae927a6f9280a0960293fc716548a7dd015fc59711ccbe30eca23d"),
}


def prepare(folder, archive, sha):
    url = f"https://downloads.qlab.app/downloads/archive/QLab-{archive}"
    package = folder / archive
    subprocess.run(["curl", "-fsSL", "--retry", "2", "--max-time", "120",
                    url, "-o", package], check=True)
    subprocess.run(["shasum", "-a", "256", "-c", "-"], cwd=folder,
                   input=f"{sha}  {archive}\n", text=True, check=True)
    app = folder / "QLab.app"
    if package.suffix == ".zip":
        subprocess.run(["ditto", "-xk", package, folder], check=True)
    else:
        mount = folder / "image"
        subprocess.run(["hdiutil", "attach", "-readonly", "-nobrowse",
                        "-mountpoint", mount, package], check=True)
        try:
            subprocess.run(["ditto", mount / "QLab.app", app], check=True)
        finally:
            subprocess.run(["hdiutil", "detach", mount], check=True)
    return app


def report(row):
    print(row, flush=True)
    if os.getenv("GITHUB_STEP_SUMMARY"):
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
            print(row, file=summary)


def run(selection):
    report("## AppleScript validation\n")
    report("| QLab | Result | Compiled | Failed | Skipped | Warnings | Setup | Compilation |")
    report("|---|---|---:|---:|---:|---:|---:|---:|")
    failed = False
    for major, (archive, sha) in ARCHIVES.items():
        if selection not in ("all", major):
            continue
        release = Path(archive).stem
        print(f"::group::QLab {release}", flush=True)
        start = time.monotonic()
        ready = None
        counts = "— | — | — | —"
        try:
            with tempfile.TemporaryDirectory() as directory:
                app = prepare(Path(directory), archive, sha)
                ready = time.monotonic()
                result = validate(major, app)
                passed, errors, skipped, warnings = result
                counts = " | ".join(map(str, result))
                if errors or (skipped and not passed):
                    status = "Failed"
                    failed = True
                elif not passed:
                    status = "Dictionary only"
                else:
                    status = "Passed with skips" if skipped else "Passed"
        except Exception:
            failed = True
            status = "Setup failed" if ready is None else "Validation failed"
            traceback.print_exc()
            print(f"::error::QLab {release}: {status}")
        end = time.monotonic()
        setup = (ready or end) - start
        duration = "—" if ready is None else f"{end - ready:.1f}s"
        print("::endgroup::")
        report(f"| {release} | {status} | {counts} | {setup:.1f}s | {duration} |")
    return int(failed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("version", choices=["all", *ARCHIVES], default="all", nargs="?")
    raise SystemExit(run(parser.parse_args().version))
