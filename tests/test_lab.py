import json, unittest
from pathlib import Path
from lab import *
from demo import run
DATA=json.loads(Path("examples/fictional_input.json").read_text())
class TestLab(unittest.TestCase):
    def test_plan(self):
        p=daily_plan(DATA["tasks"],DATA["today"],50)
        self.assertEqual([x["id"] for x in p["selected"]],["T1","T3"])
        self.assertEqual(p["minutes_remaining"],5)
    def test_zero_budget(self):self.assertEqual(daily_plan(DATA["tasks"],DATA["today"],0)["selected"],[])
    def test_demo(self):
        before=json.dumps(DATA,sort_keys=True)
        self.assertIsNotNone(run(DATA))
        self.assertEqual(json.dumps(DATA,sort_keys=True),before)
