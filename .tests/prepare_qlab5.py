"""Provision the fixed Manager build path on a disposable GitHub-hosted Mac."""
import os
import subprocess
import tempfile
from pathlib import Path

from run_qlab_ci import ARCHIVES, prepare

if os.environ.get("QLAB_RUNNER") != "github-hosted":
    raise SystemExit("Local builds require QLab 5 at /Applications/QLab.app")
target = Path("/Applications/QLab.app")
if target.exists() or target.is_symlink():
    raise SystemExit(f"Refusing to overwrite {target}")
with tempfile.TemporaryDirectory() as folder:
    app = prepare(Path(folder), *ARCHIVES["5"])
    subprocess.run(["sudo", "ditto", app, target], check=True)
    subprocess.run(["codesign", "--verify", str(target)], check=True)
