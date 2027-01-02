from pathlib import Path
import os
import subprocess
import sys
import tempfile
import unittest

from access import media_target


class RemoteSecurity(unittest.TestCase):
    def test_media_folder(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            media = root / 'Audio'
            media.mkdir()
            original = str(media / 'old.wav')
            target = media / 'New take ã.wav'
            target.touch()
            outside = root / 'other.wav'
            outside.touch()
            link = media / 'linked.wav'
            link.symlink_to(outside)
            self.assertEqual(media_target(original, str(target)), str(target))
            for requested in [outside, link, media, media / '..' / outside.name,
                              media / 'missing.wav', target.name]:
                with self.subTest(requested=requested), self.assertRaises(ValueError):
                    media_target(original, str(requested))
            for current in ['', None, 'relative.wav', '/old.wav']:
                with self.assertRaises(ValueError):
                    media_target(current, str(target))

    def test_listener(self):
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run([sys.executable, '-B', '-c', """
from engine import private_address, validate
for host in ('127.0.0.1', '192.168.1.4'):
    assert private_address(host) == host
    validate(dict(host=host, backup='', port=8795, backup_port=8795))
for host in ('0.0.0.0', '', '::', '0', 0, '8.8.8.8', 'localhost'):
    try:
        private_address(host)
    except ValueError:
        continue
    raise AssertionError(host)
"""], env=dict(os.environ, HOME=folder), check=True)
