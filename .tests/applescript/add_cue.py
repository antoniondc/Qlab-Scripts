"""Check Add Cue presets with an isolated copy of Utilities and no QLab events."""
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

from workspace_binding import SCRIPTS, source


class UtilitiesCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.library = Path(tmp.name) / "Utilities.scpt"
        subprocess.run(["osacompile", "-o", cls.library,
                        SCRIPTS / "Applescript Utilities.applescript"], check=True)

    def check_config(self, version, keys, statements):
        script = f"""
global QS_CONTEXT, WORKSPACE_DEFAULTS, {keys}
on run argv
    set u to load script POSIX file (item 1 of argv)
    set u's libraryMajor to {version}
    set QS_CONTEXT to {{"app", "test"}}
    set WORKSPACE_DEFAULTS to {{"test", {{}}}}
    {statements}
end run
"""
        result = subprocess.run(["osascript", "-", self.library], input=script,
                                text=True, capture_output=True)
        self.assertEqual(result.returncode, 0, result.stderr)


class AddCueTests(UtilitiesCase):
    def test_group_placement(self):
        for version, guard, anchor in [
            (4, "if firstParentID is not newGroupID then", "before (cue id firstID of sourceContainer)"),
            (5, "if not firstWasGrouped then", "before firstCue"),
        ]:
            with self.subTest(version=version):
                code = source(SCRIPTS / f"V{version}/Cue/Add Cue.applescript")
                block = code.split(guard, 1)[1]
                self.assertIn(anchor, block.split("end if", 1)[0])
                self.assertRegex(block, r"(?m)^\s*move .* to end of newGroup$")

    def test_presets(self):
        for version in (4, 5):
            for kind, popup in [("Group", "true"), ("Memo", "false")]:
                with self.subTest(version=version, kind=kind):
                    recall = source(SCRIPTS / f"Recall Script/Add Cue - {kind}.applescript")
                    self.assertIn('runRecall("Cue:Add Cue.scpt")', recall)
                    settings = re.findall(r'(?m)^set (?:CUE_TYPE|GROUP_POPUP) to (?:"\w+"|true|false)', recall)
                    self.check_config(version, "CUE_TYPE, GROUP_POPUP, SET_CUE_CONTINUE, SKIP_IF_LIST_EXISTS",
                                      "\n".join(settings) + f"""
set SKIP_IF_LIST_EXISTS to false
u's initCueConfig()
if SKIP_IF_LIST_EXISTS then error "override lost"
if CUE_TYPE is not "{kind.lower()}" or GROUP_POPUP is not {popup} then error "preset"
if SET_CUE_CONTINUE is not "do_not_continue" then error "continue"
""")

    def test_section_heading(self):
        recall = source(SCRIPTS / "Recall Script/Add Section Heading.applescript")
        self.assertIn('runRecall("Tools:Add Section Heading.scpt")', recall)
        for version in (4, 5):
            code = source(SCRIPTS / f"V{version}/Tools/Add Section Heading.applescript")
            plan = re.search(r"(?ms)^on headingPlan\(placement\).*?^end headingPlan$", code).group()
            subprocess.run(["osascript", "-"], input=plan + """
if my headingPlan("section") is not {true,true} then error "section"
if my headingPlan("before") is not {true,false} then error "before"
if my headingPlan("after") is not {false,true} then error "after"
try
    my headingPlan("typo")
on error
    return
end try
error "invalid placement accepted"
""", text=True, check=True)
            self.check_config(version, "SECTION_NAME, HEADING_POSITION, MEMO_AUTO_CONTINUE", """
u's initHeadingConfig()
if SECTION_NAME is not "==== New Section ====" then error "title"
if HEADING_POSITION is not "section" or MEMO_AUTO_CONTINUE then error "heading defaults"
""")


if __name__ == "__main__":
    unittest.main()
