"""Exercise the actual Utilities resolver in temporary Library folders."""
from pathlib import Path
import subprocess
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[2] / "Scripts"
UTILS = (SCRIPTS / "Applescript Utilities.applescript").read_text(encoding="utf-16")


class SharedLibrary(unittest.TestCase):
    def test_library_paths(self):
        start = UTILS.index("on versionedLibraryFile(")
        resolver = UTILS[start:UTILS.index("end versionedLibraryFile", start) + len("end versionedLibraryFile")]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "Script Libraries/Qlab"
            root.mkdir(parents=True)
            (root / "Test.scpt").touch()
            resolver = resolver.replace(
                "{path to library folder from user domain, path to library folder from local domain}",
                '{(POSIX file "' + tmp + '/" as alias)}')
            code = 'use framework "Foundation"\nuse scripting additions\n' + resolver + """
on run argv
    try
        return POSIX path of (my versionedLibraryFile(item 1 of argv, item 2 of argv))
    on error msg
        return msg
    end try
end run
"""
            def resolve(v, name="Test.scpt"):
                return subprocess.run(["osascript", "-", name, str(v)], input=code, text=True,
                                      capture_output=True, check=True).stdout.strip()

            self.assertIn("Missing QLab 3", resolve(3))
            for v in (3, 4, 5):
                if v == 4:
                    self.assertEqual(resolve(4), str((root / "Test.scpt").resolve()))
                folder = root / f"V{v}"
                folder.mkdir()
                self.assertIn(f"Missing QLab {v}", resolve(v))
                (folder / "Test.scpt").touch()
            for v in (3, 4, 5):
                self.assertEqual(resolve(v), str((root / f"V{v}/Test.scpt").resolve()))
                self.assertIn("version-neutral", resolve(3, f"V{v}:Test.scpt"))

    def test_autosave(self):
        recall = (SCRIPTS / "Recall Script/AutoSave.applescript").read_text()
        body = recall[recall.index("if utils's qlabIdentifier"):recall.index("on loadQLabUtilities")]
        for major in (3, 4, 5):
            code = f"""
script utils
    on qlabIdentifier(v)
        return "com.figure53.QLab.{major}"
    end qlabIdentifier
    on runRecallForVersion(rel, v, title)
        if v is not {major} then return "blocked"
        return v
    end runRecallForVersion
end script
""" + body
            result = subprocess.run(["osascript", "-"], input=code, capture_output=True,
                                    text=True, check=True)
            self.assertEqual(result.stdout.strip(), "blocked" if major == 5 else str(major))
