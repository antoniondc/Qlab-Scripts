"""Check tracked sources only. Run from the repository root on macOS."""
import json
import subprocess
from pathlib import Path

files = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
bash_files = []
keys = {}
for name in filter(None, files):
    path = Path(name)
    ext = path.suffix
    if ext == ".py":
        compile(path.read_bytes(), name, "exec")
    elif ext == ".json":
        json.loads(path.read_text(encoding="utf-8-sig"))
    elif ext in (".strings", ".plist"):
        subprocess.run(["plutil", "-lint", "-s", name], check=True)
        if ext == ".strings":
            values = json.loads(subprocess.check_output(["plutil", "-convert", "json", "-o", "-", name]))
            group = (path.parents[1], path.name)
            expected = keys.setdefault(group, set(values))
            if set(values) != expected:
                raise ValueError(f"{name}: localization keys differ: {expected ^ set(values)}")
    elif ext in (".sh", ".command") or name == "Tools/QLabRemote/remote":
        shell = "zsh" if b"zsh" in path.read_bytes().splitlines()[0] else "bash"
        subprocess.run([shell, "-n", name], check=True)
        if shell == "bash":
            bash_files.append(name)

subprocess.run(["shellcheck", "-s", "bash", "-S", "error", *bash_files], check=True)
print("Python, JSON, shell, plist and localization checks passed")
