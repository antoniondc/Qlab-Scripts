"""Run the actual serializer in isolation, without launching QLab."""
import json
import subprocess
import unittest
from workspace_binding import SCRIPTS, source


class ExpirationTests(unittest.TestCase):
    def test_config(self):
        code = source(SCRIPTS / "V5/Tools/Cue Expiration/Update Cue Expiration.applescript")
        encoder = code[code.index("on encodeConfig("):code.index("end encodeConfig") + len("end encodeConfig")]
        for rows in ([], [["A", "B", "L"]], [["A", "B", "L"], ["C", "B", "M"]]):
            with self.subTest(rows=rows):
                literal = json.dumps(rows).replace("[", "{").replace("]", "}")
                script = f'return encodeConfig("W", {literal})\n{encoder}'
                output = subprocess.check_output(["osascript", "-e", script], text=True)
                self.assertEqual(json.loads(output), {
                    "version": "1.0", "enabled": True, "workspaceID": "W",
                    "dependencies": [dict(cueID=a, targetID=b, cueListID=c) for a,b,c in rows],
                })


if __name__ == "__main__":
    unittest.main()
