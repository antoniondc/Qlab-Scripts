"""Offline checks. Run the selector and dispatcher with no live workspace."""
import plistlib
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "Scripts"

def source(path):
    raw = path.read_bytes()
    encoding = "utf-16" if raw.startswith((b"\xff\xfe", b"\xfe\xff")) else "utf-8-sig"
    return raw.decode(encoding).replace("\r\n", "\n").replace("\r", "\n")

class WorkspaceTests(unittest.TestCase):
    def test_entry_points(self):
        for major in (3, 4, 5):
            paths = list((SCRIPTS / f"V{major}").rglob("*.applescript"))
            self.assertTrue(paths)
            for path in paths:
                with self.subTest(path=path):
                    code = source(path)
                    if path.stem == "Audio Convert":
                        self.assertIn('runRecall("Cue:Inspector:Audio Level:Media Convert.scpt")', code)
                        continue
                    if path.stem == "Cue Expiration Monitor":
                        self.assertIn("count (every workspace whose unique id is wsKey)", code)
                        self.assertIn("set ws to first workspace whose unique id is wsKey", code)
                        continue
                    match = re.search(
                        r"(?m)^\s*set (\w+) to \w+'s begin(?:Execution|Action)\((\w+),", code)
                    self.assertIsNotNone(match)
                    ctx, version = match.groups()
                    if version == "startupMajor":
                        self.assertIn(f"property startupMajor : {major}", code)
                    else:
                        self.assertEqual(version, str(major))
                    guard = code[match.end():].split("\n", 1)[1].lstrip()
                    prefix = f"if {ctx} is missing value then"
                    self.assertTrue(guard.startswith(prefix))
                    body = guard[len(prefix):].split("end if", 1)[0].strip()
                    if guard[len(prefix):].startswith("\n"):
                        self.assertRegex(body, r"(?:^|\n)\s*return$")
                    else:
                        self.assertEqual(body.splitlines()[0], "return")
                    for line in code.splitlines():
                        if "front workspace" in line.lower():
                            self.assertIn('if (unique id of front workspace) is not workspaceID then error', line)
                            self.assertIn(f"set workspaceID to item 2 of {ctx}", code)
                    self.assertNotRegex(code, r"(?i)\b(?:workspace 1|document 1)\b")

    def test_startup_v3_paths(self):
        code = source(SCRIPTS / "V3/Tools/Startup Scripts.applescript")
        major = re.search(r"(?m)^property startupMajor : \d+$", code).group()
        folder = re.search(r'(?m)^property LIBRARY_FOLDER : ".*"$', code).group()
        resolver = re.search(r"(?ms)^on resolveLibraryPath\(relativePath\).*?^end resolveLibraryPath$", code).group()
        # Use simulated files. Never launch a cue or read the installed library.
        checks = """
on fileExists(p)
    return true
end fileExists
on checkedFile(p)
    return p
end checkedFile
set baseDir to (POSIX path of (path to home folder)) & "Library/Script Libraries/Qlab/"
repeat with rel in {"Tools/Example.scpt", "V3/Tools/Example.scpt"}
    if my resolveLibraryPath(contents of rel) is not (baseDir & "V3/Tools/Example.scpt") then error "Wrong library"
end repeat
if my resolveLibraryPath("Recall Script/Test.scpt") is not (baseDir & "Recall Script/Test.scpt") then error "Recall"
repeat with rel in {"V4/Tools/Test.scpt", "V5/Tools/Test.scpt"}
    try
        my resolveLibraryPath(contents of rel)
        error "Accepted incompatible script"
    on error msg
        if msg is not "Wrong QLab version." then error msg
    end try
end repeat
"""
        subprocess.run(["osascript", "-"], input="\n".join([major, folder, resolver, checks]),
                       text=True, check=True)

    def test_autosave_app(self):
        path = SCRIPTS / "V4/Files/AutoSave.app/Contents/document.wflow"
        workflow = plistlib.loads(path.read_bytes())
        code = workflow["actions"][0]["action"]["ActionParameters"]["source"]
        self.assertIn('tell application id "com.figure53.QLab.4"', code)
        self.assertNotRegex(code, r"(?i)com\.figure53\.qlab\.5|document 1|front workspace")
        self.assertIn("set backupID to my backupWorkspaceID(unique id of every workspace)", code)
        self.assertIn("save (first workspace whose unique id is backupID)", code)
        self.assertLess(code.index("if wsPOSIX is missing value"), code.index("save (first workspace"))
        selector = re.search(r"(?ms)^on backupWorkspaceID\(workspaceIDs\).*?^end backupWorkspaceID$", code).group()
        checks = """
if my backupWorkspaceID({"A"}) is not "A" then error "Wrong ID"
repeat with ids in {{}, {"A", "B"}, {"A", "A"}, {""}, {missing value}}
    set rejected to false
    try
        my backupWorkspaceID(contents of ids)
    on error
        set rejected to true
    end try
    if not rejected then error "Ambiguous or missing ID accepted"
end repeat
"""
        subprocess.run(["osascript", "-"], input=selector + checks, text=True, check=True)

    def test_autosave(self):
        # Recall loads the compiled script, not the separate Automator app.
        recall = source(SCRIPTS / "Recall Script/AutoSave.applescript")
        self.assertIn('runRecallForVersion("Files:AutoSave.scpt", 4, "AutoSave")', recall)
        code = source(SCRIPTS / "V4/Files/AutoSave.applescript")
        self.assertIn("set QS_WORKSPACE to item 3 of QS_CONTEXT", code)
        self.assertRegex(code, r"set theDoc to QS_WORKSPACE\s+save theDoc\b")
        self.assertIn("set wsPOSIX to path of theDoc", code)

    def test_recall_dispatch(self):
        # Exercise the real dispatcher, substituting only its external dependencies.
        utils = source(SCRIPTS / "Applescript Utilities.applescript")
        dispatch = re.search(r"(?ms)^on runRecall\(relativeSubPath\).*?^end runRecall$", utils).group()
        self.assertNotRegex(dispatch, r"(?i)\b(?:tell application|do shell script|load script)\b")
        mock = """
property libraryMajor : missing value
property calls : {}
property activeWindow : true
property validContext : true
property claimed : true
property finished : 0
on getWorkspaceContext(v)
    return {"app5", "A", "ref-A"}
end getWorkspaceContext
on multipleWorkspaces(ctx)
    return true
end multipleWorkspaces
on isWorkspaceFrontmost(ctx)
    return activeWindow
end isWorkspaceFrontmost
on dispatchStamp()
    return 1
end dispatchStamp
on dispatchRecord(rel, stamp, state)
    return claimed
end dispatchRecord
on finishDispatch(rel)
    set finished to finished + 1
end finishDispatch
on getScriptFromLibrary(rel)
    return libraryMajor & rel
end getScriptFromLibrary
on validateWorkspaceContext(ctx)
    return validContext
end validateWorkspaceContext
on runLinked(targetScript, ctx)
    set end of calls to {targetScript, ctx}
end runLinked
"""
        checks = """
set rel to "Cue:Add Cue.scpt"
my runRecall(rel)
if calls is not {{"5Cue:Add Cue.scpt", {"app5", "A", "ref-A"}}} then error "wrong target"
set activeWindow to false
my runRecall(rel)
set activeWindow to true
set claimed to false
my runRecall(rel)
set claimed to true
set validContext to false
try
    my runRecall(rel)
    error "closed workspace accepted"
on error msg
    if msg is not "Workspace closed" then error msg
end try
if (count calls) is not 1 or finished is not 2 then error "dispatch or cleanup"
"""
        subprocess.run(["osascript", "-"], input=mock + dispatch + checks, text=True, check=True)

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
