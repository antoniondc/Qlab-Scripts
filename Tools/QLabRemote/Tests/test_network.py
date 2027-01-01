import io
import json
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import engine
from access import Access

class Network(unittest.TestCase):
    def test_startup_timeout(self):
        with patch.dict(engine.os.environ, clear=True):
            self.assertEqual(engine.startup_timeout(), 15)
            engine.os.environ['QLAB_REMOTE_START_TIMEOUT'] = '45'
            self.assertEqual(engine.startup_timeout(), 45)
            for invalid in ('0', '-1', '121', 'not-a-number'):
                engine.os.environ['QLAB_REMOTE_START_TIMEOUT'] = invalid
                with self.assertRaises(ValueError):
                    engine.startup_timeout()

    def test_slow_start_and_timeout_diagnostics(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(engine, 'log', Path(tmp)/'engine.log'), \
                patch.object(engine, 'state') as state, patch.object(engine.time, 'sleep'), \
                patch.object(engine.time, 'monotonic', side_effect=[0, 16, 0, 15]), \
                patch('sys.stderr', new_callable=io.StringIO) as errors:
            engine.log.write_text('Workspace ID private-id\nStartup: binding HTTP listener\nsecret\n')
            state.exists.side_effect = [False, True, False]
            running = SimpleNamespace(poll=lambda: None)
            engine.wait_for_session(running, 45)
            with self.assertRaisesRegex(SystemExit, 'Still starting after 15s'):
                engine.wait_for_session(running, 15)
            self.assertIn('Startup: binding HTTP listener', errors.getvalue())
            with self.assertRaisesRegex(SystemExit, 'exit 1') as failed:
                with patch.object(engine.time, 'monotonic', return_value=0):
                    engine.wait_for_session(SimpleNamespace(poll=lambda: 1), 45)
            for private in ('private-id', 'secret'):
                self.assertNotIn(private, errors.getvalue()+str(failed.exception))

    def test_private_interface(self):
        values=['interface: en1','lo0 en0 en1','192.168.0.69']
        with patch.object(engine.subprocess,'run',side_effect=lambda *a,**k:SimpleNamespace(stdout=values.pop(0))):
            self.assertEqual(engine.lan_address(),'192.168.0.69')

    def test_no_private_interface(self):
        values=['interface: utun0','lo0 utun0 en0','169.254.1.2']
        with patch.object(engine.subprocess,'run',side_effect=lambda *a,**k:SimpleNamespace(stdout=values.pop(0))):
            self.assertEqual(engine.lan_address(),'127.0.0.1')

    def test_open_only_on_start(self):
        with tempfile.TemporaryDirectory() as folder,patch.object(engine,'state',Path(folder)/'session.json'),patch.object(engine,'stop'),patch.object(engine,'active',return_value=True),patch.object(engine.subprocess,'run') as run:
            url='http://127.0.0.1:8795/'
            engine.state.write_text(json.dumps(dict(url=url)))
            engine.launch(SimpleNamespace(action='restart',no_open=False))
            run.assert_not_called()
            engine.launch(SimpleNamespace(action='start',no_open=False))
            run.assert_called_once_with(['/usr/bin/open',url+'login'],check=True)

    def test_password_prompt(self):
        for control,monitor in [('off','off'),('auto','off'),('off','auto'),('auto','auto')]:
            auth=Access(dict(controlMode=control,monitorMode=monitor))
            result=auth.login({},'ip',{})
            self.assertEqual(result['required'],control!='off' or monitor!='off')
