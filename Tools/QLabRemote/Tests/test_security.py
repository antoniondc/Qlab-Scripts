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

    def test_launch_binds_only_validated_host(self):
        with tempfile.TemporaryDirectory() as folder:
            subprocess.run([sys.executable, '-B', '-c', """
from unittest.mock import Mock, patch
import engine

defaults = engine.settings()
assert defaults['backup'] == defaults['workspace'] == ''
assert defaults['auto_ip'] is True
for host, backup, allowed in [
    ('127.0.0.1', '', True), ('192.168.1.4', '192.168.1.5', True),
    ('', '', False), ('0.0.0.0', '', False), ('', '192.168.1.5', False),
    ('192.168.1.4', '192.168.1.4', False), ('192.168.1.4', '127.0.0.1', False),
]:
    config = dict(defaults, host=host, backup=backup, port='8795', auto_ip=False)
    engine.save(engine.config, config)
    with patch.multiple(engine, active=lambda: False, legacy=lambda: None), patch.object(engine.socket, 'socket') as sock:
        bind = sock.return_value.__enter__.return_value.bind
        bind.side_effect = StopIteration
        try:
            engine.launch(Mock(action='start'))
        except (ValueError, StopIteration):
            pass
        if allowed:
            bind.assert_called_once_with((host, 8795))
        else:
            sock.assert_not_called()
"""], env=dict(os.environ, HOME=folder), check=True)
