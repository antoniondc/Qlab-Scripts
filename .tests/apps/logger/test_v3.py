"""QLab 3 OSC replies and on-disk runtime paths. No live workspace needed."""
import json
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import MagicMock, patch

import logger
import project
from wire import Stream, message


class QLab3Tests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        major = patch('logger.QLAB_MAJOR', 3)
        major.start()
        self.addCleanup(major.stop)

    def test_package(self):
        for version in (3, 4, 5):
            path = self.root / f'V{version}/Tools/Show Logger Runtime/logger.py'
            self.assertEqual(logger.runtime_major(path), version)
        self.assertEqual(logger.runtime_major(self.root/'Engine/logger.py'), 5)
        self.assertEqual(logger.Queries().SNAPSHOT, 0.25)

    def test_saved_project(self):
        saved = self.root/'Ensáio.cues'
        saved.touch()
        with patch('logger.subprocess.check_output', return_value=str(saved)) as command:
            self.assertEqual(logger.project_path('W'), saved)
            self.assertIn('com.figure53.QLab.3', command.call_args.args[0][-1])
            other = self.root/'Other.qlab5'
            other.touch()
            command.return_value = str(other)
            self.assertIsNone(logger.project_path('W'))
        folder = self.root/'Library/Application Support/QLab Show Logger/Sessions/W/Recordings'
        folder.mkdir(parents=True)
        db = sqlite3.connect(folder/'session.sqlite')
        self.addCleanup(db.close)
        db.execute('CREATE TABLE destination(workspace, project)')
        db.execute('INSERT INTO destination VALUES(?,?)', ('W',str(saved)))
        db.commit()
        with patch('project.Path.home',return_value=self.root):
            self.assertEqual(project.resolve('qlabshowlogger://open/W'), saved)

    def test_polling(self):
        def reply(method,data):
            address='/workspace/W/'+method
            return message('/reply'+address,json.dumps(dict(address=address,workspace_id='W',status='ok',data=data)))
        cue = dict(number='1',name='Music',uniqueID='A',type='Audio')
        sock = MagicMock()
        sock.recv.side_effect = [reply('connect','ok'),reply('thump','thump')] + [
            reply('runningOrPausedCues', active) for active in ([], [cue], [cue], [])] + [b'']
        log = MagicMock(ws='W')
        with patch('logger.socket.create_connection') as conn, patch.object(logger.Inputs,'poll',return_value=True):
            conn.return_value.__enter__.return_value = sock
            with self.assertRaises(EOFError):
                logger.monitor(log,'',logger.Inputs(None,None))
        sent = [list(Stream().feed(call.args[0]))[0][0] for call in sock.sendall.call_args_list]
        self.assertIn('/workspace/W/runningOrPausedCues', sent)
        self.assertNotIn('/workspace/W/listen', sent)
        events = [c.args for c in log.add.call_args_list if c.args[1].startswith('cue/')]
        self.assertEqual([item[1] for item in events], ['cue/start','cue/stop'])
        self.assertTrue(all(item[3]['estimated'] for item in events))
