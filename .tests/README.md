# QLab CI

**Build & Release** runs on relevant master pushes, matching pull requests and manual previews. Manual previews build all four components. The final summary shows each job result, selected tests, QLab versions, planned ZIP reuse and draft tag. Links to independent workflows reflect their status when the summary runs. Pull requests select components using the merge diff. Only pushes to master can modify the managed draft. No workflow sets a custom job timeout.

- **Repository Integrity** verifies templates, Recall targets, script IDs and Utilities requirements. Download the script-inventory artifact for all versions. The shared helpers must be present. The executable bit and SHA-256 of Tools/Shared/r128x-cli are checked against the approved binary in catalog.py. Update the digest only after verifying a replacement. Keep the five experimental scripts under .dev/ outside distribution.
- **Code Quality & Tests** checks Python, Bash, ShellCheck and JSON on Linux. On macOS it checks Zsh, property lists and translations and selects Manager, Remote, Logger, Exchange, Utilities and Compare suites by changed inputs.
- **AppleScript Validation** runs through Build & Release when scripts or shared checks change. Changes under Scripts/V3, V4 or V5 select only those dictionaries on one Intel runner. Shared Recalls and Utilities select all three. It supports independent manual runs by QLab version. Logic Pro and VLC scripts are skipped when the apps are unavailable.
- **Website Deployment** builds Astro on pull requests touching the site, V4, V5 or the Pages workflow. Deployment runs on master pushes and manual dispatches. Missing EN/PT counterparts and potentially private image metadata fail the build. Newer English edits, different external links and glossary mismatches prompt review. These checks cannot identify personal information visible inside a screenshot or confirm translation accuracy.
- **Documentation Validation** checks repository-relative inline Markdown links outside the Astro content tree. Missing script descriptions, versions and stale catalog mappings appear in the job summary. Lychee checks external HTTP links on Tuesdays and manual runs. Astro checks internal site links and anchors during the Pages build.
- **Security Analysis** runs CodeQL for Python, JavaScript/TypeScript and Actions on master, pull requests, weekly and on manual dispatch. Enable code scanning in the repository if required. Dependabot checks Actions and the site pnpm project weekly. Gitleaks scans the checked-out tree with redaction. Sensitive filenames are checked separately. Pull requests use dependency review and the site audit blocks high and critical findings. Runtime downloads pinned in scripts still require manual review.
- **Actions Storage Cleanup** runs on Sundays for master. Manual runs preview by default. The apply input enables deletion. For each known artifact name (release-plan, QLab-packages, script-inventory), it keeps the newest three and only selects older copies over 14 days old. For each verified cache family, OS and architecture it preserves the newest entry and all entries accessed within five days. Native GitHub expiration still applies. The job has no permission to change Releases.

## Comparing releases

Run `python3 -B .github/scripts/regression.py v2.2.1` to compare local sources with a known tag. CI uses the highest published semantic version also used by Build & Release. Each script is matched within its QLab version by SCRIPT_ID, then by path. Without stable IDs, renames may appear as removal and addition. A missing or reduced version blocks distribution. Changing a script ID blocks distribution. Removing a script, reducing compatibility or changing executable code without increasing its version produces a warning. Compatibility expansion is informational. The comparison ignores comments, layout and literal documentation fields while keeping global defaults, dependency checks and quoted strings. The comparison never runs code from a previous release.

For local bilingual checks, install Pillow 13.0.0 in a Python environment and run `python3 tools/review-docs.py` from `site/` with Git history available. Review shared terms in `site/tools/glossary.json`.

## Publishing

Use conventional commits for changes in Scripts, Tools or Templates. A breaking marker (! or BREAKING CHANGE) increments major, feat increments minor, and fix or an unclassified change increments patch. Routine ci, docs, test, style, chore and build commits do not increment the version. Release notes group performance, fixes, features, breaking changes, tools, script versions and documentation. Documentation accompanies code changes without triggering its own increment. The highest increment since the highest published vX.Y.Z tag wins, including releases marked as prereleases. Without a matching release we start at v2.2.0 and count changes after 9045fa2. Documentation alone never starts a release.

The workflow owns the draft identified by the qlab-managed-draft-v1 HTML comment. Keep this marker. The draft title, notes, target and proposed tag are regenerated. Review the latest green build, commit and checksums before clicking Publish release in GitHub. Publication creates the tag. Do not push a tag beforehand or publish while an update is running. A failed upload may leave an incomplete draft. Re-run the workflow before publishing. Other drafts and published assets are left untouched.

The release contains Manager (internal version from Info.plist), Remote (Intel), Exchange, Logger, inventory.json, build-manifest.json and SHA256SUMS.txt. GitHub supplies source archives after publication. No separate script ZIPs are built. Signatures are ad hoc without Apple notarization.

Each component is fingerprinted from the Git index including packaging instructions and shared dependencies. A matching ZIP from the draft or latest matching published release must pass SHA-256 verification before reuse. Missing or corrupt packages are rebuilt. The QLab-packages artifact contains only newly built ZIPs and is retained for 14 days. The release-plan artifact holds the plan and verified reused ZIPs. For a local incremental build pass component names after the destination, e.g. bash .github/scripts/package.sh /tmp/qlab-build logger exchange.

The release job inspects ZIPs before changing the draft, including reused packages. The manifest records bundle versions and declared macOS minimums when available, plus individual Mach-O deployment targets. Manager and Exchange launchers and native helpers must contain Intel and Apple Silicon slices. Remote targets Intel. ExchangeUI requires macOS 13 and is separate from the fallback launcher. Logger is checked as an installer. These static checks complement signing verification during packaging and cannot establish runtime compatibility on every macOS version.

## Download cache

GitHub Actions caches original archives under the runner temporary directory, outside the checkout. Keys include OS, architecture and the hash of the file defining the pinned downloads. QLab 5 shares a key across validation, tests and packaging. The other groups cover QLab 3, QLab 4, ShellCheck for Linux x64, FFmpeg and FFprobe for Intel Macs, and the two Exchange Python installers.

The local verified-cache action restores each group and saves newly downloaded archives immediately after checksum verification, before tests or builds. A subsequent test failure does not discard an already saved cache. Each file is checked against its pinned SHA-256 before extraction. The tool installer uses the ShellCheck GitHub release and the macOS builds from evermeet.cx. The Python runtime checks the python.org packages independently. For a persistent bad cache, delete its entry in Actions → Caches and rerun. No Homebrew setup is required.

## Remote startup and test failures

The Remote listener binds a numeric IPv4 address without waiting for reverse DNS. The supervisor waits up to 15 seconds locally. The Remote test step sets QLAB_REMOTE_START_TIMEOUT to 45 seconds. The accepted range is 1–120 seconds.

On startup failure the supervisor reports the startup stages and traceback locations from engine.log to stderr. This keeps diagnostics visible after the tests delete their temporary homes. Workspace details and access files are not uploaded.

Run a single suite with `bash .github/scripts/test_tools.sh remote`, replacing `remote` with `manager`, `logger`, `exchange`, `utilities` or `compare` as needed. Without arguments all suites run, even after a failure. In Actions each suite has its own step. A failed test keeps the job red and blocks distribution.

## Local checks

Run from the repository root on macOS with command line developer tools, Python, Node, ShellCheck, FFmpeg and QLab 5 installed at /Applications/QLab.app.

```sh
python3 .github/scripts/quality.py
python3 -B -m unittest discover -s .tests
python3 .github/scripts/sensitive.py
python3 .github/scripts/docs.py
python3 .github/scripts/catalog.py /tmp/qlab-inventory.json
bash .githooks/pre-commit
bash .github/scripts/test_tools.sh
python3 -B .github/scripts/run_qlab_ci.py all
bash .github/scripts/package.sh "$(mktemp -d)/packages"
```

Packaging uses the working copies of tracked files in a temporary tree. It downloads the pinned Python packages for Exchange. The AppleScript check downloads verified QLab archives. Neither command installs QLab locally. The hosted setup helper is restricted to GitHub-hosted runners.

Exchange tests for 5.0, V3 and the six conversion directions require files under Tools/QLabExchange/Modelos locais. They run when the corresponding templates exist. Keep these private files out of Git and release archives. The optional Set Level banner test applies only to sources containing that JavaScript handler.

## Test locations

Application tests live under `.tests/apps/<app>`. Utility and Compare tests live under `.tests/applescript`. CI entry points live in `.github/scripts`. Test-only changes select the relevant suite without adding test files to the application fingerprints.

The Utilities suite also runs the workspace, Add Cue and configuration tests through `test_script_settings.py`. They compile Utilities in a temporary directory and exercise isolated handlers with simulated workspace data. Recall target validation lives in `test_source_catalog.py`. AutoSave checks cover the QLab 4 Recall, standalone script and Automator workspace selector. AppleScript Validation also compiles the embedded Automator source against QLab 4 without running the backup.
