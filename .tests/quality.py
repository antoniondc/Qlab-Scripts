"""Check tracked sources only. Use portable on Linux, macos for native checks or all locally."""
import argparse
import json
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument("scope", nargs="?", choices=("all", "portable", "macos"), default="all")
scope = parser.parse_args().scope
files = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
bash_files = []
keys = {}
for name in filter(None, files):
    path = Path(name)
    ext = path.suffix
    if ext in (".sh", ".command") or name == "Tools/QLabRemote/remote":
        shell = "zsh" if b"zsh" in path.read_bytes().splitlines()[0] else "bash"
        shell_scope = "macos" if shell == "zsh" else "portable"
        if scope in ("all", shell_scope):
            subprocess.run([shell, "-n", name], check=True)
            if shell == "bash":
                bash_files.append(name)
    elif scope != "macos" and ext == ".py":
        compile(path.read_bytes(), name, "exec")
    elif scope != "macos" and ext == ".json":
        json.loads(path.read_text(encoding="utf-8-sig"))
    elif scope != "portable" and ext in (".strings", ".plist"):
        subprocess.run(["plutil", "-lint", "-s", name], check=True)
        if ext == ".strings":
            values = json.loads(subprocess.check_output(["plutil", "-convert", "json", "-o", "-", name]))
            group = (path.parents[1], path.name)
            expected = keys.setdefault(group, set(values))
            if set(values) != expected:
                raise ValueError(f"{name}: localization keys differ: {expected ^ set(values)}")

if bash_files:
    subprocess.run(["shellcheck", "-s", "bash", "-S", "error", *bash_files], check=True)
print(f"Quality checks passed ({scope})")
