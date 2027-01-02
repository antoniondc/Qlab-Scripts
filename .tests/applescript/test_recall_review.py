"""Exercise Manager row filtering without opening a workspace."""
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MANAGER = next((ROOT / "Tools").rglob("QLab Advanced Scripts Manager.applescript"))


class RecallReview(unittest.TestCase):
    def test_filters(self):
        source = MANAGER.read_text(encoding="utf16")
        handlers = source[source.index("on importRows()"):source.index("on saveProtection(")]
        fixture = """
property pendingUpdates : {{"", "New", "", "src", "A"}, {"uid", "Existing", "", "src", "B"}, {"", "Protected", "", "src", "C"}, {"uid2", "Protected", "", "src", "D"}}
property protectedRecalls : {"C","D"}
"""
        checks = """
set additions to my importRows()
set changes to my eligibleRows()
if (count additions) is not 1 or item 5 of item 1 of additions is not "A" then error "imports"
if (count changes) is not 1 or item 5 of item 1 of changes is not "B" then error "updates"
set protectedRecalls to {"A","B","C","D"}
if my importRows() is not {} or my eligibleRows() is not {} then error "protected"
set pendingUpdates to {}
if my importRows() is not {} or my eligibleRows() is not {} then error "empty"
"""
        subprocess.run(["osascript", "-"], input=fixture + handlers + checks, text=True, check=True)

    def test_autosave_scope(self):
        self.assertFalse(list((ROOT / "Scripts/V5").rglob("AutoSave*")))
        self.assertTrue((ROOT / "Scripts/V4/Files/AutoSave.applescript").exists())
