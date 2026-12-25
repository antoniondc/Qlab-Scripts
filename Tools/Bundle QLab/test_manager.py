import unittest
from unittest.mock import patch
from manager import *


class BundleTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.doc = self.root/'Show.qlab5'
        self.doc.touch()
        self.a = self.root/'Audio'/'música.wav'
        self.b = self.root/'Video'/'sub'/'música.mov'
        for p in (self.a,self.b):
            p.parent.mkdir(parents=True)
            p.write_bytes(b'abc')
        self.rel = self.b.relative_to(self.root)

    def read(self, op, v, doc):
        return json.dumps([['1','Audio','cue',str(self.a if doc == self.doc else self.b)]])

    def test_clean(self):
        files, unused, missing, blocked = scan(self.doc,0,self.read)
        self.assertEqual(unused,[self.rel])
        self.assertEqual(len(duplicates(self.root,files)),1)
        batch = quarantine(self.root,unused,files,'review')
        self.assertFalse(self.b.exists())
        self.assertTrue(self.a.exists())
        self.assertEqual(restore(self.root,batch),1)
        self.assertEqual(self.b.read_bytes(), b'abc')
        self.assertEqual(restore(self.root,batch),0)

    def test_conflict(self):
        batch = quarantine(self.root,[self.rel],inventory(self.root),'review')
        self.b.write_bytes(b'new')
        self.assertEqual(restore(self.root,batch),0)
        self.assertEqual(self.b.read_bytes(),b'new')
        self.assertEqual((batch/self.rel).read_bytes(),b'abc')

    @patch('manager.osa',return_value='true')
    def test_scope(self,mock):
        backup = self.root/'Backups'/'old.qlab4'
        backup.parent.mkdir()
        backup.touch()
        self.assertEqual(scan(self.doc,1,self.read)[1],[self.rel])
        self.assertFalse(scan(self.doc,2,self.read)[1])
        (self.root/'old.qlab4').touch()
        self.assertFalse(scan(self.doc,1,self.read)[1])
        mock.return_value='false'
        self.assertTrue(scan(self.doc,1,self.read)[3])
        self.a.unlink()
        self.assertTrue(scan(self.doc,0,self.read)[2])

    def test_links(self):
        (self.root/'Audio'/'link.wav').symlink_to(self.a)
        self.assertEqual(len(inventory(self.root)),2)
        with self.assertRaises(ValueError):
            safe_path(self.root,Path('Audio/../file'))
