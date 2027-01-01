"""Populate a single cache group without installing or running its contents."""
import argparse
import os
from pathlib import Path

from dependencies import TOOLS, download
from run_qlab_ci import ARCHIVES


def prefetch(group):
    root = Path(os.environ["RUNNER_TEMP"])
    if group in TOOLS:
        for url, sha in TOOLS[group].values():
            download(url, sha, group, root)
    else:
        archive, sha = ARCHIVES[group[-1]]
        download(f"https://downloads.qlab.app/downloads/archive/QLab-{archive}", sha, group, root)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("group", choices=[*TOOLS, *("qlab" + v for v in ARCHIVES)])
    prefetch(parser.parse_args().group)
