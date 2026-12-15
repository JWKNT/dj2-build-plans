"""Compare coordinate and material reports across published plans."""
from collections import Counter
from pathlib import Path
import json
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parent

def report(key, *opts):
    command = [sys.executable, str(ROOT/'lookup.py'), key, '0','0','0', *opts]
    return list(map(json.loads, subprocess.check_output(command, text=True).splitlines()))

class Counts(unittest.TestCase):
    def compare(self, key, *opts):
        def state(row):
            return row['id'],row['meta'],tuple(sorted(row['properties'].items()))
        by_position=Counter(state(r) for r in report(key,*opts))
        aggregate=Counter()
        for row in report(key,*opts,'--materials'):
            self.assertNotIn('xyz',row)
            aggregate[state(row)]+=row['count']
        self.assertEqual(by_position,aggregate)

    def test_all(self):
        for project in json.loads((ROOT/'index.json').read_text())['projects']:
            key=project['id']
            self.compare(key)
            if project.get('handoff'):
                self.compare(key,'--handoff')
            plan=ROOT/project['plan']
            if plan.with_name('progress.json').is_file():
                self.compare(key,'--remaining')
                for phase in json.loads(plan.read_text())['phases']:
                    self.compare(key,'--phase',phase,'--remaining')

if __name__=='__main__':
    unittest.main()
