"""Exercise configuration precedence without opening a workspace or playing cues."""
import re
import unittest

from add_cue import UtilitiesCase
from workspace_binding import SCRIPTS, source


class OptionTests(UtilitiesCase):
    def test_options(self):
        cases = [
            ("Loop Cue", "Loop", "PLAY_COUNT", "1", "3", "0"),
            ("Loop Cue", "Loop", "FORCE_INFINITE_LOOP", "false", "true", "false"),
            ("Random Repeat Cue", "RandomRepeat", "TARGET_CUE_NUMBER", '"AMB999"', '"A1"', '"B2"'),
            ("Shuffles child cues inside a Group", "Shuffle", "GROUP_CUE_NUMBER", '"FOLD001"', '"G2"', '"G3"'),
            ("Media player control", "Media", "FADE_TIME", "3", "30", "4"),
            ("Add Cue", "Fade", "FADE_DURATION", "6", "12", "0"),
            ("Create Line Check Cues", "Fade", "FADE_DURATION", "6", "12", "4"),
        ]
        for version in (4, 5):
            for name, config, key, default, supplied, override in cases:
                with self.subTest(version=version, name=name, key=key):
                    code = source(next((SCRIPTS / f"V{version}").rglob(name + ".applescript")))
                    self.assertRegex(code, rf"(?m)^global [^\n]*\b{key}\b")
                    init = f"init{config}Config()"
                    self.assertIn("'s " + init, code)
                    for workspace, explicit, expected in [
                        ("other", "", default),
                        ("test", "", supplied),
                        ("test", f"set {key} to {override}", override),
                    ]:
                        with self.subTest(workspace=workspace, explicit=explicit):
                            self.check_config(version, key, f"""
set WORKSPACE_DEFAULTS to {{"{workspace}", {{{{"{key}", {supplied}}}}}}}
{explicit}
u's {init}
if {key} is not {expected} then error "unexpected {key}: " & ({key} as text)
""")

    def test_random_repeat_count(self):
        # Random Repeat owns LOOP_COUNT locally, independently of Loop Cue's PLAY_COUNT.
        for version in (4, 5):
            path = next((SCRIPTS / f"V{version}").rglob("Random Repeat Cue.applescript"))
            code = source(path)
            block = re.search(r"(?m)^try\s+set LOOP_COUNT to LOOP_COUNT\s+on error\s+set LOOP_COUNT to 0(?: --[^\n]*)?\s+end try$", code)
            self.assertIsNotNone(block)
            self.assertIn("if LOOP_COUNT is 0 then", code)
            self.assertIn("repeat with i from 1 to LOOP_COUNT", code)
            self.check_config(version, "LOOP_COUNT", f"""
{block.group()}
if LOOP_COUNT is not 0 then error "infinite default"
set LOOP_COUNT to 5
{block.group()}
if LOOP_COUNT is not 5 then error "explicit repeat count"
""")

    def test_invalid_workspace_type(self):
        self.check_config(5, "FADE_DURATION", """
set WORKSPACE_DEFAULTS to {"test", {{"FADE_DURATION", "invalid"}}}
try
    u's initFadeConfig()
    error "invalid duration accepted"
on error msg
    if msg is not "Invalid workspace default for FADE_DURATION" then error msg
end try
""")


if __name__ == "__main__":
    unittest.main()
