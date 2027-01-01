"""Limit cleanup to old Actions outputs with a more recent replacement."""
from datetime import datetime, timedelta, timezone
import json
import os
import re
import subprocess

ARTIFACTS = {"QLab-packages", "release-plan", "script-inventory"}
CACHE = re.compile(r"(qlab[345]|python|media|shellcheck)-(macOS|Linux)-(X64|ARM64)-[0-9a-f]{64}")


def date(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def candidates(items, kind, now):
    groups = {}
    for item in items:
        if kind == "artifacts":
            if item["name"] not in ARTIFACTS or item["expired"]:
                continue
            if (item.get("workflow_run") or {}).get("head_branch") != "master":
                continue
            group = item["name"]
            accessed = item["created_at"]
        else:
            match = CACHE.fullmatch(item["key"])
            if not match or item["ref"] != "refs/heads/master":
                continue
            group = match.groups()
            accessed = item["last_accessed_at"]
        groups.setdefault(group, []).append((date(item["created_at"]), date(accessed), item["id"]))
    keep, days = (3, 14) if kind == "artifacts" else (1, 5)
    for entries in groups.values():
        for _, accessed, ident in sorted(entries, key=lambda row: (row[0], row[2]), reverse=True)[keep:]:
            if accessed < now - timedelta(days=days):
                yield ident


def query(path, method="GET"):
    cmd = ["gh", "api", "repos/{owner}/{repo}/actions/" + path, "-X", method]
    if method == "GET":
        cmd += ["--paginate", "--slurp"]
    result = subprocess.check_output(cmd)
    return json.loads(result) if result else []


def main():
    apply = os.getenv("APPLY") == "true"
    now = datetime.now(timezone.utc)
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as report:
        print("### Actions cleanup" if apply else "### Cleanup preview", file=report)
        for kind, route in [("artifacts", "artifacts"), ("actions_caches", "caches")]:
            items = [i for page in query(route + "?per_page=100") for i in page[kind]]
            ids = list(candidates(items, kind, now))
            print(f"- {route}: {len(ids)} eligible. IDs {ids}", file=report)
            if apply:
                for ident in ids:
                    query(f"{route}/{int(ident)}", "DELETE")


if __name__ == "__main__":
    main()
