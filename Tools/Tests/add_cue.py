"""Run only the pure placement handler and Utilities defaults, without QLab."""
import subprocess
import unittest
from workspace_binding import SCRIPTS, source


def handler(code, name):
    start = code.index("on " + name + "(")
    return code[start:code.index("end " + name, start)] + "end " + name + "\n"


def check(script):
    subprocess.run(["osascript", "-"], input=script, text=True, check=True)


class AddCueTests(unittest.TestCase):
    def test_positions(self):
        for version in ["V4", "V5"]:
            code = source(SCRIPTS / version / "Cue/Add Cue.applescript")
            check(handler(code, "placementPlan") + '''
repeat with n in {1, 3}
    set k to contents of n
    repeat with pos in {"before", "after", "default"}
        set steps to placementPlan(contents of pos, k)
        if (count steps) is not k then error "count"
        repeat with i from 1 to k
            set expectedStep to {i as integer, contents of pos, ""}
            if (item i of steps) is not expectedStep then error ("anchor " & (item i of steps as text) & " vs " & (expectedStep as text))
        end repeat
    end repeat
    if placementPlan("first", k) is not {{1, "before", ""}} then error "first"
    if placementPlan("last", k) is not {{k, "after", ""}} then error "last"
    if placementPlan("section", k) is not {{1, "before", " (START)"}, {k, "after", " (END)"}} then error "section"
end repeat
if placementPlan("section", 0) is not {} then error "empty"
try
    placementPlan("typo", 1)
on error
    return
end try
error "invalid mode accepted"
''')

    def test_presets(self):
        utils = source(SCRIPTS / "Applescript Utilities.applescript")
        declarations = "\n".join(x for x in utils.splitlines() if x.startswith("global "))
        defaults = declarations + "\n" + handler(utils, "initEditOnly") + handler(utils, "initGlobals")
        for name, expected in [
            ("Add Cue - Group", '{"group", "default", "", true, "do_not_continue"}'),
            ("Add Cue - Memo", '{"memo", "default", "", false, "do_not_continue"}'),
            ("Add Section Heading", '{"memo", "last", "==== New Section ====", true, "continue"}'),
        ]:
            recall = source(SCRIPTS / "Recall Script" / (name + ".applescript"))
            self.assertIn('"Cue:Add Cue.scpt"', recall)
            settings = "\n".join(x for x in recall.split("set utils to")[0].splitlines() if x.startswith("set "))
            check(defaults + "\n" + settings + '''
set SKIP_IF_LIST_EXISTS to false
initGlobals()
if SKIP_IF_LIST_EXISTS then error "override lost"
if {CUE_TYPE, CUE_POSITION, CUE_NAME, CUE_NAME_POPUP, SET_CUE_CONTINUE} is not ''' + expected + ' then error "wrong preset"')


if __name__ == "__main__":
    unittest.main()
