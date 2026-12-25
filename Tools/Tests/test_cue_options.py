"""Only isolated AppleScript handlers are executed here."""
from pathlib import Path
from subprocess import run
import unittest

SCRIPTS = Path(__file__).resolve().parents[2] / 'Scripts'


class CueOptions(unittest.TestCase):
    def check(self, action, handler, checks):
        for major in ('V4','V5'):
            src=next((SCRIPTS/major).rglob(action+'.applescript')).read_text()
            start=src.index('on '+handler+'(')
            end=src.index('end '+handler,start)+len('end '+handler)
            run(['osascript','-'], input=src[start:end]+'\n'+checks,text=True,check=True)

    def test_fades(self):
        self.check('Add Cue','fadeTitle','''
if my fadeTitle("Q001 - AÇÃO - *Deixa*", "001", -120, true) is not "Q001 - FadeOut and Stop - AÇÃO - *Deixa*" then error "fade out"
if my fadeTitle("Q001 - FadeOut and Stop - AÇÃO - *Deixa*", "001", 0, false) is not "Q001 - FadeIn - AÇÃO - *Deixa*" then error "fade in"
''')

    def test_placement(self):
        self.check('Move to Cut List','restorePlacement','''
if my restorePlacement({"A","B","C"}, "C", "A", "1") is not 3 then error "next"
if my restorePlacement({"B","A","C"}, "D", "A", "1") is not 3 then error "previous"
if my restorePlacement({"B","C"}, "D", "A", "2") is not 2 then error "index"
if my restorePlacement({}, missing value, missing value, missing value) is not 1 then error "empty"
''')

    def test_levels(self):
        self.check('Set Level','parseLevel','''
if my parseLevel("!-10",true) is not {-10,false} then error "absolute"
if my parseLevel("@-10",false) is not {-10,true} then error "relative"
if my parseLevel("-6",true) is not {-6,true} then error "default"
''')

    def test_numbers(self):
        self.check('QLab Multi Toggle','numberTokens','''
if my numberTokens("021, 022,Teste3,Q93,AMB_399") is not {"021","022","Teste3","Q93","AMB_399"} then error "numbers"
''')
