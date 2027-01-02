from pathlib import Path
import subprocess
import unittest


class ReportLinks(unittest.TestCase):
    def test_launcher_identifiers(self):
        html = ((Path(__file__).resolve().parents[3] / 'Tools/QLabLogger') / 'Web/report.html').read_text()
        helper = html[html.index('function loggerLink('):html.index('const workspaceLink=')]
        subprocess.run(['node', '-'], input=helper + """
const assert=require('node:assert/strict');
const recording='20261231-120000-123456-A1';
assert.equal(loggerLink('TEST-1'),'qlabshowlogger://open/TEST-1');
assert.equal(loggerLink('TEST-1',recording),'qlabshowlogger://note/TEST-1/'+recording);
for(const id of [undefined,null,[],['DEMO'],{},'','A/B','A%2FB','A?x','A'.repeat(101)]){
 assert.equal(loggerLink(id),'');
 assert.equal(loggerLink(id,recording),'');
}
for(const id of [undefined,null,[recording],recording+'#x',recording+'/a']){
 assert.equal(loggerLink('TEST-1',id),'');
}
""", text=True, check=True)
