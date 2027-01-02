import sys
from pathlib import Path
import struct
import unittest
from datetime import datetime, timezone

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '.github/scripts'))
import cleanup
import compatibility
import release
import sensitive


class Maintenance(unittest.TestCase):
    def test_notes(self):
        version, body = release.notes((2, 3, 1), [
            ("abc", "perf: faster", "", ["Tools/QLabLogger/engine.py"]),
            ("def", "Adjust cues", "", ["Scripts/V5/a.applescript", "Scripts/V4/b.applescript"]),
            ("123", "Improve guide", "", ["README.md"]),
        ])
        self.assertEqual(version, "v2.3.2")
        for text in ["Performance", "Tools", "QLab 5 scripts", "QLab 4 scripts", "Documentation"]:
            self.assertIn(text, body)
        self.assertIsNone(release.notes((1, 0, 0), [("abc", "Guide", "", ["README.md"])])[0])

    def test_macho(self):
        def binary(cpu):
            return struct.pack("<14I", 0xfeedfacf, cpu, 0, 2, 1, 24, 0, 0,
                               0x32, 24, 1, 13 << 16, 0, 0)
        x64, arm = compatibility.ARCH
        raw = struct.pack(">12I", 0xcafebabe, 2, x64, 0, 48, 56, 0, arm, 0, 104, 56, 0)
        fat = raw + binary(x64) + binary(arm)
        self.assertEqual(compatibility.targets(fat), {"x86_64": "13.0.0", "arm64": "13.0.0"})
        with self.assertRaises(ValueError):
            compatibility.targets(fat[:-1])

    def test_sensitive_paths(self):
        self.assertTrue(sensitive.sensitive("site/.env.production"))
        self.assertTrue(sensitive.sensitive("identity.p12"))
        self.assertFalse(sensitive.sensitive("site/.env.example"))

    def test_cleanup(self):
        now = datetime(2026, 1, 31, tzinfo=timezone.utc)
        old = "2026-01-01T00:00:00Z"
        artifacts = [dict(id=i, name="release-plan", created_at=old, expired=False,
                          workflow_run={"head_branch": "master"}) for i in range(4)]
        artifacts.append(dict(artifacts[0], id=5, name="unrelated"))
        self.assertEqual(list(cleanup.candidates(artifacts, "artifacts", now)), [0])
        prefix = "qlab5-macOS-X64-"
        cache = dict(key=prefix + "1"*64, created_at=old,
                     last_accessed_at=old, ref="refs/heads/master")
        caches = [dict(cache, id=i) for i in range(4)]
        caches[0]["last_accessed_at"] = now.isoformat()
        caches[1]["ref"] = "refs/pull/1/merge"
        self.assertEqual(list(cleanup.candidates(caches, "actions_caches", now)), [2])


if __name__ == "__main__":
    unittest.main()
