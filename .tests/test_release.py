import sys
from pathlib import Path
import json
import plistlib
import os
import tempfile
import unittest
from unittest.mock import patch
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '.github/scripts'))
import release as r


class ReleaseTests(unittest.TestCase):
    def test_incremental_selection(self):
        self.assertEqual(r.selection([".tests/apps/remote/test_engine.py"]), ([], ["remote"], False))
        self.assertEqual(r.selection([".tests/applescript/Compare/test_compare.py"]), ([], ["compare"], False))
        self.assertEqual(r.selection([".tests/test_release.py"]), ([], [], False))
        self.assertEqual(r.selection(["Tools/QLabLogger/Engine/logger.py"]), (["logger"], ["logger"], False))
        self.assertEqual(r.selection(["Scripts/V5/example.applescript"]), ([], ["utilities", "compare"], True))

    def test_versions(self):
        for messages, expected in [
            (["docs: help", "ci: checks"], None),
            (["fix(logger): timeout", "fix: typo"], "v2.2.2"),
            (["feat(remote): OSC", "fix: typo"], "v2.3.0"),
            (["feat!: protocol"], "v3.0.0"),
            (["legacy commit"], "v2.2.2"),
        ]:
            self.assertEqual(r.notes((2, 2, 1), [("a", s, "") for s in messages])[0], expected)
        self.assertEqual(r.notes((2, 2, 1), [("a", "fix: api", "BREAKING CHANGE: x")])[0], "v3.0.0")

    def test_published_prerelease_and_docs_only_push(self):
        published = dict(id=2, tag_name="v2.2.1", prerelease=True, draft=False)
        stable = dict(id=1, tag_name="v2.2.0", prerelease=False, draft=False)
        with patch.object(r.subprocess, "check_output", return_value=json.dumps([[stable, published]])):
            version, last, draft = r.releases()
        self.assertEqual(version, (2, 2, 1))
        self.assertEqual(last, published)
        self.assertIsNone(draft)
        self.assertEqual(r.notes(version, [("a", "fix: update", "")])[0], "v2.2.2")
        os.chdir(self.folder)
        def git(command, *args):
            if command == "log":
                self.assertIn("v2.2.1..HEAD", args)
                return "abc\0docs: add descriptions\0\0\nScripts/V5/Monitor.applescript"
            return {"diff": "Scripts/V5/Monitor.applescript", "merge-base": "", "rev-parse": "a" * 40}[command]
        with patch.dict(os.environ, GITHUB_EVENT_NAME="push", GITHUB_OUTPUT="outputs"), \
                patch.object(r, "releases", return_value=(version, last, draft)), \
                patch.object(r, "git", git), patch.object(r, "fingerprint", return_value="verified"):
            r.plan()
        self.assertIsNone(json.loads(Path("plan.json").read_text())["tag"])
        self.assertIn("build=[]", Path("outputs").read_text())
        self.assertIn("release=false", Path("outputs").read_text())

    def test_inputs(self):
        self.assertEqual(len({r.fingerprint(k) for k in r.INPUTS}), 4)

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.addCleanup(os.chdir, Path.cwd())

    def test_reuse(self):
        os.chdir(self.folder)
        r.ROOT.mkdir()
        data = {"components": {k: {"asset": r.FILES[k], "source": "v1", "sha256": r.digest(b"ok")} for k in r.FILES}}
        assets = [{"name": n} for n in [r.MANIFEST, *r.FILES.values()]]
        blobs = {r.MANIFEST: json.dumps(data), r.FILES["logger"]: b"ok",
                 r.FILES["exchange"]: b"bad", r.FILES["remote"]: b"ok"}
        with patch.dict(os.environ, GITHUB_STEP_SUMMARY="report"), \
                patch.object(r, "download", lambda a: blobs[a["name"]]):
            missing = r.reuse({**dict.fromkeys(r.FILES, "v1"), "manager": "v2"}, [{"assets": assets}])
        self.assertEqual(missing, ["exchange", "manager"])

        report = Path("report").read_text()
        self.assertIn("Exchange | Build | SHA-256 mismatch", report)
        self.assertIn("Manager | Build | Build inputs changed", report)

    def test_partial_draft(self):
        os.chdir(self.folder)
        r.ROOT.mkdir()
        manager = "QLab-Manager-0.1.28.zip"
        def source(draft, files):
            entries = {k: dict(asset=name, source="v1", sha256=r.digest(b"zip"))
                       for k, name in files.items()}
            assets = [dict(name=name, raw=b"zip") for name in files.values()]
            assets.append(dict(name=r.MANIFEST, raw=json.dumps(dict(components=entries))))
            return dict(draft=draft, assets=assets)

        draft = source(True, {"manager": manager, "remote": r.FILES["remote"]})
        last = source(False, {"exchange": r.FILES["exchange"]})
        with patch.dict(os.environ, GITHUB_STEP_SUMMARY="report"), \
                patch.object(r, "download", lambda a: a["raw"]):
            self.assertEqual(r.reuse(dict.fromkeys(r.FILES, "v1"), [draft, last]), ["logger"])
        self.assertEqual((r.ROOT / r.FILES["manager"]).read_bytes(), b"zip")
        self.assertIn("from draft", Path("report").read_text())
        self.assertIn("from published release", Path("report").read_text())

    def test_script_only(self):
        os.chdir(self.folder)
        def git(command, *args):
            return {"log": "abc\0fix: script\0\0", "diff": "Scripts/V5/Files/test.applescript",
                    "tag": "", "merge-base": "", "rev-parse": "b" * 40}[command]
        last = {"id": 1, "tag_name": "v2.2.1"}
        with patch.dict(os.environ, GITHUB_EVENT_NAME="push", GITHUB_OUTPUT="outputs"), \
                patch.object(r, "git", git), patch.object(r, "fingerprint", return_value="verified"), \
                patch.object(r, "releases", return_value=((2, 2, 1), last, None)), \
                patch.object(r, "reuse", return_value=[]):
            r.plan()
        values = dict(line.split("=", 1) for line in Path("outputs").read_text().splitlines())
        self.assertEqual(values["build"], "[]")
        self.assertEqual(values["apple"], "true")
        self.assertEqual(json.loads(values["suites"]), ["utilities", "compare"])
        self.assertEqual(json.loads(Path("plan.json").read_text())["tag"], "v2.2.2")

    def test_create_then_refresh(self):
        os.chdir(self.folder)
        r.ROOT.mkdir()
        for name in r.FILES.values():
            with zipfile.ZipFile(r.ROOT / name, "w") as z:
                z.writestr("test", "payload")
                if name == r.FILES["manager"]:
                    z.writestr("QLab Advanced Scripts Manager.app/Contents/Info.plist",
                               plistlib.dumps({"CFBundleShortVersionString": "0.1.28"}))
        (r.ROOT / "inventory.json").write_text("{}")
        draft = {"draft": True, "assets": [], "id": 7, "html_url": "mock"}
        calls = []

        def api(path, method="GET", **data):
            if method != "GET":
                if method == "POST":
                    self.assertTrue(data["draft"])
                else:
                    self.assertNotIn("draft", data)
                calls.append(method)
            return {"object": {"sha": "head"}} if path.startswith("git/") else draft

        def upload(_, path):
            asset = {"name": path.name, "digest": "sha256:" + r.digest(path.read_bytes())}
            draft["assets"].append(asset)
            return asset

        for existing in [None, draft]:
            if existing:
                (r.ROOT / "QLab-Manager-0.1.28.zip").rename(r.ROOT / r.FILES["manager"])
            Path("plan.json").write_text(json.dumps(dict(sha="head", last=None, tag="v2.2.1",
                body=r.MARK, draft=existing and 7, wanted=dict.fromkeys(r.FILES, "v1"))))
            with patch.object(r.compatibility, "inspect", return_value={"version": "0.1.28"}), \
                    patch.dict(os.environ, GITHUB_SHA="head"), patch.object(r, "api", api), \
                    patch.object(r, "git", return_value=""), patch.object(r, "upload", upload), \
                    patch.object(r, "releases", return_value=((2, 2, 0), None, existing)):
                r.sync()
        self.assertEqual(calls, ["POST", "PATCH", "PATCH"])
        self.assertEqual(len(draft["assets"]), 7)


if __name__ == "__main__":
    unittest.main()
