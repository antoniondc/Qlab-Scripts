"""Cache only verified downloads. Extract executable tools outside the cache."""
import argparse
import hashlib
import os
from pathlib import Path
import subprocess
import tempfile

TOOLS = {
    "shellcheck": {
        "shellcheck": (
            "https://github.com/koalaman/shellcheck/releases/download/v0.10.0/"
            "shellcheck-v0.10.0.linux.x86_64.tar.xz",
            "6c881ab0698e4e6ea235245f22832860544f17ba386442fe7e9d629f8cbedf87",
        ),
    },
    "media": {
        "ffmpeg": ("https://evermeet.cx/ffmpeg/ffmpeg-7.1.1.zip",
                   "8d7917c1cebd7a29e68c0a0a6cc4ecc3fe05c7fffed958636c7018b319afdda4"),
        "ffprobe": ("https://evermeet.cx/ffmpeg/ffprobe-7.1.1.zip",
                    "5a0a77d5e0c689f7b577788e286dd46b2c6120babd14301cce7a79fcfd3f7d28"),
    },
}


def digest(path):
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            sha.update(chunk)
    return sha.hexdigest()


def download(url, sha, group, fallback):
    runner = os.getenv("RUNNER_TEMP")
    directory = Path(runner) / "archives" / group if runner else fallback
    directory.mkdir(parents=True, exist_ok=True)
    archive = directory / url.rsplit("/", 1)[1]
    if archive.is_file() and digest(archive) == sha:
        print(f"Verified cached {archive.name}", flush=True)
        return archive
    if archive.exists():
        print(f"::warning::Invalid checksum for {archive.name}. Downloading again.")
    with tempfile.TemporaryDirectory(dir=directory) as tmp:
        partial = Path(tmp) / "download"
        subprocess.run(["curl", "-fsSL", "--retry", "2", "--max-time", "180",
                        url, "-o", partial], check=True)
        if digest(partial) != sha:
            raise ValueError(f"SHA-256 mismatch for {archive.name}")
        partial.replace(archive)
    print(f"Verified download {archive.name}", flush=True)
    return archive


def install(group):
    root = Path(os.environ["RUNNER_TEMP"])
    dest = Path(tempfile.mkdtemp(dir=root))
    for name, (url, sha) in TOOLS[group].items():
        archive = download(url, sha, group, root)
        if group == "shellcheck":
            command = ["tar", "-xOf", archive, "shellcheck-v0.10.0/shellcheck"]
        else:
            command = ["unzip", "-p", archive, name]
        binary = dest / name
        with binary.open("wb") as output:
            subprocess.run(command, stdout=output, check=True)
        binary.chmod(0o755)
        subprocess.run([binary, "--version" if group == "shellcheck" else "-version"],
                       check=True)
    with open(os.environ["GITHUB_PATH"], "a") as paths:
        print(dest, file=paths)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("group", choices=TOOLS)
    install(parser.parse_args().group)
