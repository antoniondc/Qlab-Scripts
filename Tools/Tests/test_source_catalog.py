"""Check source relationships without opening QLab."""
from pathlib import Path
import re
import unittest

SCRIPTS = Path(__file__).resolve().parents[2] / "Scripts"


class SourceCatalog(unittest.TestCase):
    def test_recall_identity_and_targets(self):
        recalls = list((SCRIPTS / "Recall Script").glob("*.applescript"))
        self.assertTrue(recalls)
        ids = {}
        direct = {"Cue Expiration Stop", "Cue Expiration Status",
                  "Import scripts as cues or linked"}
        for path in recalls:
            with self.subTest(recall=path.name):
                text = path.read_text(encoding="utf-8")
                keys = re.findall(r'(?im)^\s*property\s+SCRIPT_ID\s*:\s*"([^"]+)"', text)
                self.assertEqual(len(keys), 1)
                self.assertNotIn(keys[0], ids, ids.get(keys[0]))
                ids[keys[0]] = path
                targets = re.findall(r'(?im)^[ \t]*(?!--)[^\n]*?runRecall\("([^"]+)"', text)
                if path.stem not in direct:
                    self.assertTrue(targets)
                for target in targets:
                    source = Path(*target.split(":")).with_suffix(".applescript")
                    if target == "Tools:Update Cue Expiration.scpt":
                        source = Path("Tools/Cue Expiration") / source.name
                    self.assertTrue(any((SCRIPTS / version / source).is_file()
                                        for version in ("V4", "V5")), target)

    def test_runtime_sources(self):
        for version in ("V4", "V5"):
            self.assertTrue(list((SCRIPTS / version).rglob("*.applescript")))
        for helper in ("exp-engine.pl", "exp-monitor.pl"):
            self.assertTrue((SCRIPTS / "V5" / "Tools" / "Cue Expiration" / helper).is_file())
        for path in SCRIPTS.rglob("*.applescript"):
            self.assertTrue(path.read_text(encoding="utf-8").strip(), path)

    def test_heading_positions(self):
        import subprocess
        code = (SCRIPTS / "V5/Tools/Add Section Heading.applescript").read_text()
        handler = code[code.index("on headingPlan("):code.index("end headingPlan")]
        checks = """
end headingPlan
if my headingPlan("before") is not {true, false} then error "before"
if my headingPlan("after") is not {false, true} then error "after"
if my headingPlan("") is not {false, true} then error "empty"
if my headingPlan("section") is not {true, true} then error "section"
if my headingPlan(missing value) is not {true, true} then error "missing"
"""
        subprocess.run(["osascript", "-"], input=handler + checks, text=True, check=True)
