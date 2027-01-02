"""Exercise option resolution without opening a workspace or starting playback."""
import re
import unittest
from add_cue import handler, check
from workspace_binding import SCRIPTS, source


class OptionTests(unittest.TestCase):
    def test_removed_declarations(self):
        retired = set("""
            GROUP_CUE_NUMBER FADE_TIME LOOP_COUNT FORCE_INFINITE_LOOP
            ORIGINAL_CUE_LIST_NAME TEMPLATE_POPUP USER_MODE SEARCH_TERM
            FADE_TARGET_VOLUME FADE_SOURCE_VOLUME VOLUME_PERCENT
        """.split())
        for file in SCRIPTS.rglob("*.applescript"):
            for line in source(file).splitlines():
                code = line.partition("--")[0].strip()
                if code.lower().startswith("global "):
                    self.assertFalse(retired.intersection(re.findall(r"\w+", code.upper())), file)

    def test_options(self):
        cases = [
            ("Loop Cue", "PlayCount", "PLAY_COUNT", 1, "FORCE_INFINITE_LOOP", "true", 0),
            ("Random Repeat Cue", "PlayCount", "PLAY_COUNT", 0, "LOOP_COUNT", 5, 5),
            ("Shuffles child cues inside a Group", "TargetNumber", "TARGET_CUE_NUMBER",
             '"FOLD001"', "GROUP_CUE_NUMBER", '"G2"', '"G2"'),
            ("Media player control", "FadeDuration", "FADE_DURATION", 3, "FADE_TIME", 30, 30),
            ("Add Cue", "FadeDuration", "FADE_DURATION", 6, None, None, None),
            ("Create Line Check Cues", "FadeDuration", "FADE_DURATION", 6, None, None, None),
        ]
        for version in ["V4", "V5"]:
            for name, option, key, default, old, value, expected in cases:
                with self.subTest(version=version, name=name):
                    code = source(next((SCRIPTS / version).rglob(name + ".applescript")))
                    fn = "resolved" + option
                    code = "\n".join(code.splitlines())
                    script = f"global {key}\n" + handler(code, fn)
                    if old:
                        start = code.index("-- Compatibilidade com Recalls antigos")
                        read_old = code[start:code.index("end try", start)+7]
                        self.assertIn("my " + fn + "(legacyOption)", code)
                        script += read_old + "\n"
                    call = fn + ("(legacyOption)" if old else "()")
                    script += f'if {call} is not {default} then error "default"\n'
                    if old:
                        script += f'set {old} to {value}\n{read_old}\nif {call} is not {expected} then error "legacy"\n'
                    new = '"G3"' if option == "TargetNumber" else 4
                    winner = 0 if old == "FORCE_INFINITE_LOOP" else new
                    script += f'set {key} to {new}\nif {call} is not {winner} then error "priority"\n'
                    if option == "PlayCount":
                        if old == "FORCE_INFINITE_LOOP":
                            script += "set FORCE_INFINITE_LOOP to false\n" + read_old + "\n"
                        script += f'''
set {key} to 0
if {call} is not 0 then error "infinite"
set {key} to -1
try
    {call}
on error
    return
end try
error "negative count accepted"
'''
                    check(script)


if __name__ == "__main__":
    unittest.main()
