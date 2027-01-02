"""Exercise cache hits, replacement and checksum failures without network access."""
import sys
from pathlib import Path
import hashlib
import os
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / '.github/scripts'))
from dependencies import download


@patch("builtins.print", new=lambda *args, **kwargs: None)
class DownloadTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        env = patch.dict(os.environ, RUNNER_TEMP=folder.name)
        env.start()
        self.addCleanup(env.stop)

    def fetch(self):
        return download("https://example.org/test.zip", hashlib.sha256(b"ok").hexdigest(),
                        "test", self.root)

    @patch("dependencies.subprocess.run")
    def test_reuse_and_repair(self, curl):
        curl.side_effect = lambda args, **kw: args[-1].write_bytes(b"ok")
        archive = self.fetch()
        self.assertEqual(self.fetch(), archive)
        self.assertEqual(curl.call_count, 1)
        archive.write_bytes(b"corrupt")
        self.assertEqual(self.fetch().read_bytes(), b"ok")
        self.assertEqual(curl.call_count, 2)

    @patch("dependencies.subprocess.run")
    def test_bad_download_never_cached(self, curl):
        curl.side_effect = lambda args, **kw: args[-1].write_bytes(b"corrupt")
        with self.assertRaisesRegex(ValueError, "SHA-256"):
            self.fetch()
        self.assertFalse((self.root / "archives/test/test.zip").exists())


if __name__ == "__main__":
    unittest.main()
