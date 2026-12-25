"""Offline checks. Only the pure ID selector runs, never the QLab scripts."""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "Scripts"

def source(path):
    raw = path.read_bytes()
    return raw.decode("utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf8")

class WorkspaceTests(unittest.TestCase):
    def test_entry_points(self):
        for path in SCRIPTS.rglob("*.applescript"):
            with self.subTest(path=path):
                code = source(path)
                self.assertNotRegex(code, r"(?i)\b(?:(?:front|back) workspace|(?:workspace|document) 1)\b|53535")
                package = path.relative_to(SCRIPTS).parts[0]
                if package == "Recall Script":
                    self.assertIn("set qsExpectedID of qsAction to qsKey", code)
                    self.assertIn("bindWorkspace(qsMajor of qsAction, QS_TARGET_ID", code)
                elif package in ("V4", "V5"):
                    self.assertIn("property qsMajor : " + package[1], code)
                    self.assertIn("bindWorkspace(qsMajor, qsExpectedID, qsPicker)", code)
                    self.assertIn("if qsBoundID is missing value then return", code)
                    self.assertNotIn("com.figure53.qlab." + ("4" if package == "V5" else "5"), code.lower())

    def test_recall_targets(self):
        for path in (SCRIPTS / "Recall Script").glob("*.applescript"):
            action = re.search(r'set qsAction to getScriptFromLibrary\("([^"]+)"\)', source(path))[1]
            rel = Path(*action.split(":")).with_suffix(".applescript")
            targets = [root / rel for root in (SCRIPTS, SCRIPTS/"V4", SCRIPTS/"V5") if (root / rel).is_file()]
            self.assertTrue(targets, action)
            for target in targets:
                for prop in ("qsMajor", "qsPicker", "qsExpectedID"):
                    self.assertIn("property " + prop, source(target), action)

    def test_autosave(self):
        for path in SCRIPTS.rglob("document.wflow"):
            code = source(path)
            self.assertNotIn("document 1", code)
            self.assertIn("unique id is backupID", code)

    def test_recall_dispatch(self):
        # Execute only the dispatch statements with two in-memory script objects.
        actions = set()
        for path in (SCRIPTS / "Recall Script").glob("*.applescript"):
            code = source(path).splitlines()
            first = next(i for i, line in enumerate(code) if line.startswith("set qsKey to "))
            actions.add("\n".join(code[first:first+4]))
        self.assertEqual(len(actions), 1)
        dispatch = actions.pop()
        self.assertEqual(dispatch.splitlines()[-1], "run qsAction")
        self.assertNotRegex(dispatch, r"(?i)application|shell|load script")
        mock = '''
script utils
    on bindWorkspace(majorVersion, requestedID, allowPicker)
        if majorVersion is not 5 or allowPicker then error "Wrong package"
        return requestedID
    end bindWorkspace
end script
script qsAction
    property qsMajor : 5
    property qsPicker : false
    property qsExpectedID : ""
    on run
        return qsExpectedID
    end run
end script
set QS_TARGET_ID to "project-A"
'''
        result = subprocess.run(["osascript", "-"], input=mock + dispatch, text=True,
                                check=True, stdout=subprocess.PIPE)
        self.assertEqual(result.stdout.strip(), "project-A")

    def test_selector(self):
        code = source(SCRIPTS / "Applescript Utilities.applescript")
        selector = re.search(r"on checkedWorkspaceID\(.*?end checkedWorkspaceID", code, re.S).group()
        checks = '''
if my checkedWorkspaceID({"A"}, "") is not "A" then error "Single"
if my checkedWorkspaceID({"B", "A"}, "A") is not "A" then error "Reordered"
repeat with example in {{{}, ""}, {{"A", "B"}, ""}, {{"B"}, "A"}, {{"A", "A"}, "A"}, {{""}, ""}, {{missing value}, ""}}
    set rejected to false
    try
        my checkedWorkspaceID(item 1 of example, item 2 of example)
    on error
        set rejected to true
    end try
    if not rejected then error "Accepted invalid workspace"
end repeat
'''
        subprocess.run(["osascript", "-"], input=selector + "\n" + checks, text=True, check=True)

if __name__ == "__main__":
    unittest.main()
