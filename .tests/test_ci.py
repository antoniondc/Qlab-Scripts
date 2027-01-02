"""Regression coverage for CI selection, script comparison and shared resources."""
from pathlib import Path
import shutil
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".github/scripts"))
import catalog
import regression
import release
import run_qlab_ci


class SelectionTests(unittest.TestCase):
    def test_versions(self):
        for paths, expected in [
            (["Scripts/V3/Cue/a.applescript"], "3"),
            (["Scripts/V5/Cue/a", "Scripts/V4/Files/b"], "45"),
            (["Scripts/Recall Script/a"], "345"),
            (["Scripts/Applescript Utilities.applescript"], "345"),
            ([".github/scripts/validate_applescript.py"], "345"),
            ([".dev/QLab3/foo", "site/README.md"], ""),
        ]:
            with self.subTest(paths=paths):
                self.assertEqual(release.selected_versions(paths), expected)

    def test_components(self):
        self.assertEqual(release.selection([".github/workflows/cleanup.yml"]), ([], [], False))
        self.assertEqual(release.selection(["Tools/Shared/r128x-cli"])[0], ["manager"])
        self.assertEqual(release.selection(["Tools/QLabRemote/Engine/remote.py"])[0], ["remote"])
        self.assertEqual(release.selection(["Tools/QLabRemote/QLab Remote.app/Contents/data"])[0], [])
        self.assertEqual(release.selection([".tests/apps/logger/test_crash.py"]), ([], ["logger"], False))

    def test_multiple_dictionaries(self):
        with patch.object(run_qlab_ci, "prepare"), patch.object(
                run_qlab_ci, "validate", return_value=(1, 0, 0, 0)) as validate, patch.object(
                run_qlab_ci, "report"):
            self.assertEqual(run_qlab_ci.run("35"), 0)
            self.assertEqual([call.args[0] for call in validate.call_args_list], ["3", "5"])


class ComparisonTests(unittest.TestCase):
    def test_changes(self):
        item = dict(identity=("V4", "test"), version="1.1", majors={"4", "5"}, digest="old")
        old = {"a": item}
        self.assertEqual(regression.compare(old, old), [])
        self.assertEqual(regression.compare(old, {"b": item}), [("info", "Renamed", "a → b")])
        self.assertEqual(regression.compare(old, {})[0][1], "Removed")
        self.assertEqual(regression.compare({}, old)[0][1], "Added")
        for update, label in [
            (dict(version="1.0"), "Version reduced or removed"),
            (dict(identity=("V4", "new")), "SCRIPT_ID changed"),
            (dict(majors={"4"}), "QLab compatibility reduced"),
            (dict(digest="changed"), "Executable change without version bump"),
        ]:
            level, reason, _ = regression.compare(old, {"a": dict(item, **update)})[0]
            self.assertEqual(reason, label)
            self.assertEqual(level, "error" if "version" in update or "identity" in update else "warning")

    def test_shared_dependencies(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            shutil.copytree("Tools/Shared", root / "Tools/Shared")
            for path in Path("Scripts").glob("V*/**/Level Normalize.applescript"):
                (root / path.parent).mkdir(parents=True)
                shutil.copyfile(path, root / path)
            catalog.check_shared(root)
            binary = root / "Tools/Shared/r128x-cli"
            binary.chmod(0o644)
            with self.assertRaisesRegex(ValueError, "executable"):
                catalog.check_shared(root)
            binary.write_bytes(b"changed")
            binary.chmod(0o755)
            with self.assertRaisesRegex(ValueError, "checksum"):
                catalog.check_shared(root)


class ScriptVersionTests(unittest.TestCase):
    def changes(self, code, edited):
        path = "Scripts/V3/test.applescript"
        def snapshot(text):
            raw = ('property SCRIPT_VERSION : "1.0.0"\n' + text).encode()
            return {path: regression.record(path, raw)}
        return [change[:2] for change in regression.compare(snapshot(code), snapshot(edited))]

    def test_documentation_and_layout(self):
        original = 'property DEPENDENCIES : "Old"\nset valueA to 1'
        updated = ('-- Header\r\nproperty DEPENDENCIES : "New"\r\n'
                   'property SCRIPT_AUTHOR : "Example"\nproperty URL : "https://example.org"\n'
                   'property SCRIPT_DESCRIPTION : "Docs"\n(* outer (* nested *) end *)\n'
                   '  set   valueA to 1 -- comment\n')
        self.assertEqual(self.changes(original, updated), [])

    def test_strings_defaults_and_loader(self):
        for before, after in [
            ('set x to "a -- b"', 'set x to "a -- c"'),
            ('set x to "a  b"', 'set x to "a b"'),
            ('property ENABLED : true', 'property ENABLED : false'),
            ('set x to "Qlab3:"', 'set x to "Qlab:"'),
            ('requireLibraryVersion("1.9.0")', 'requireLibraryVersion("1.24.0")'),
            ('set x to 1', 'set x to 2'),
        ]:
            with self.subTest(before=before):
                self.assertEqual(self.changes(before, after), [
                    ("warning", "Executable change without version bump")])

    def test_metadata_policy(self):
        before = 'property QLAB_COMPATIBILITY : "4, 5"'
        after = 'property QLAB_COMPATIBILITY : "3, 4, 5"'
        self.assertEqual(self.changes(before, after), [("info", "QLab compatibility expanded")])
        self.assertEqual(self.changes(after, before), [("warning", "QLab compatibility reduced")])
        self.assertEqual(self.changes('property SCRIPT_ID : "a"', 'property SCRIPT_ID : "b"'),
                         [("error", "SCRIPT_ID changed")])

    def test_logger_package_inputs(self):
        for path in ("Scripts/V3/Tools/Show Logger.applescript", "Scripts/Recall Script/Show Logger - Start.applescript"):
            self.assertEqual(release.selection([path])[0], ["logger"])
