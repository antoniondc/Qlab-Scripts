"""Reject common private filenames without printing file contents."""
from pathlib import Path
import subprocess


def sensitive(filename):
    name = Path(filename).name.lower()
    if name in {".env.example", ".env.sample", ".env.template"}:
        return False
    return (name in {".env", ".netrc", "id_rsa", "id_ed25519", "id_ecdsa", ".git-credentials"}
            or name.startswith(".env.") or name.endswith((".p12", ".pfx", ".key", ".keychain-db")))


if __name__ == "__main__":
    files = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")
    blocked = [f for f in files if sensitive(f)]
    if blocked:
        raise SystemExit("Sensitive paths in Git: " + repr(blocked))
