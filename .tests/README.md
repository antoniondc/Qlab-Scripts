# QLab CI

**Build and distribution** runs for pushes to master and ci/validate-qlab-versions, relevant pull requests, version tags matching `v[0-9]*` and manual runs. The two reusable checks can also be run independently from Actions once on the default branch.

- **QLab project integrity** inspects the committed templates, checks Recall targets for each declared major version, checks script identifiers within each source collection and compares minimum Utilities requirements. Download the JSON catalog from the script-inventory artifact.
- **Code quality and tests** runs two independent jobs with a 20-minute limit each. Ubuntu checks Python, Bash, ShellCheck errors and JSON. macOS checks Zsh, property lists and localization keys and runs the Python and JavaScript suites. The Waveform helper is rebuilt for Intel in the disposable checkout.
- **Validate AppleScript** runs independently on every push to master and on matching pull requests. Tag builds require this check before creating a release. Logic Pro and VLC scripts are skipped when those apps are unavailable.

After quality and integrity checks pass, the build produces the QLab-packages artifact for 14 days. It contains a full distribution, Manager, Remote, Logger, Exchange, V4 and V5 script archives, a separate experimental V3 archive, inventory.json and SHA256SUMS.txt. The inventory covers all versions. The full package excludes V3. Remote targets the build machine architecture. Logger ships with its installer. App signatures are ad hoc, without notarization.

A version tag push additionally creates a **draft** GitHub Release with generated notes and verified assets. Review the assets and publish manually. No release is created for a branch push, pull request or manual run. Test on a rehearsal Mac before deployment.

## Download cache

GitHub Actions caches original archives under the runner temporary directory, outside the checkout. Keys include OS, architecture and the hash of the file defining the pinned downloads. QLab 5 shares a key across validation, tests and packaging. The other groups cover QLab 3, QLab 4, ShellCheck for Linux x64, FFmpeg and FFprobe for Intel Macs, and the two Exchange Python installers.

The local verified-cache action restores each group and saves newly downloaded archives immediately after checksum verification, before tests or builds. A subsequent test failure does not discard an already saved cache. Each file is checked against its pinned SHA-256 before extraction. The tool installer uses the ShellCheck GitHub release and the macOS builds from evermeet.cx. The Python runtime checks the python.org packages independently. For a persistent bad cache, delete its entry in Actions → Caches and rerun. No Homebrew setup is required.

## Remote startup and test failures

The Remote listener binds a numeric IPv4 address without waiting for reverse DNS. The supervisor waits up to 15 seconds locally. The Remote test step sets QLAB_REMOTE_START_TIMEOUT to 45 seconds. The accepted range is 1–120 seconds. The 20-minute job limit is unchanged.

On startup failure the supervisor reports the startup stages and traceback locations from engine.log to stderr. This keeps diagnostics visible after the tests delete their temporary homes. Workspace details and access files are not uploaded.

Run a single suite with `bash .tests/test_tools.sh remote`, replacing `remote` with `logger`, `exchange`, `utilities` or `compare` as needed. Without arguments all suites run, even after a failure. In Actions each suite has its own step. A failed test keeps the job red and blocks distribution.

## Local checks

Run from the repository root on macOS with command line developer tools, Python, Node, ShellCheck, FFmpeg and QLab 5 installed at /Applications/QLab.app.

```sh
python3 .tests/quality.py
python3 .tests/catalog.py /tmp/qlab-inventory.json
bash .githooks/pre-commit
bash .tests/test_tools.sh
python3 -B .tests/run_qlab_ci.py all
bash .tests/package.sh "$(mktemp -d)/packages"
```

Packaging uses the working copies of tracked files in a temporary tree. It downloads the pinned Python packages for Exchange. The AppleScript check downloads verified QLab archives. Neither command installs QLab locally. The hosted setup helper is restricted to GitHub-hosted runners.

Exchange tests for 5.0, V3 and the six conversion directions require files under Tools/QLabExchange/Modelos locais. They run when the corresponding templates exist. Keep these private files out of Git and release archives. The optional Set Level banner test applies only to sources containing that JavaScript handler.
