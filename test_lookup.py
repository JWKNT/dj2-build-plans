"""Compare coordinate and material reports across published plans."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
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

    def test_assemblies(self):
        index = json.loads((ROOT/"index.json").read_text())
        for item in index["assemblies"]:
            key = item["id"]
            sources = json.loads((ROOT/item["sources"]).read_text())
            expected = {}
            def state(row):
                return row["id"], row["meta"], row["properties"]
            for slug in sources["projects"]:
                for row in report(slug):
                    xyz = tuple(row["xyz"])
                    self.assertNotIn(xyz, expected)
                    expected[xyz] = (slug, state(row))
            actual = report(key)
            self.assertEqual(len(actual), item["blocks"])
            self.assertEqual(len(actual), len(expected))
            self.assertEqual({tuple(r["xyz"]): (r["phase"], state(r)) for r in actual}, expected)
            self.assertFalse(report(key, "--remaining"))
            self.compare(key)
            reserved = report(key, "--reserved")
            points = {tuple(r["xyz"]) for r in reserved}
            self.assertEqual(len(reserved), len(points))
            self.assertFalse(points.intersection(expected))
            for path in sources["attachments"]:
                if path.endswith("/seating.json"):
                    actions = json.loads((ROOT/path).read_text())["actions"]
                    for action in actions:
                        self.assertIn(tuple(action["target"]), points)

    def test_power(self):
        projects = json.loads((ROOT/'index.json').read_text())['projects']
        route = json.loads((ROOT/'press-canopy/power.json').read_text())
        reserved = {tuple(row[:3]): row[3] for row in route['cells']}
        self.assertEqual(len(reserved), len(route['cells']))
        self.assertEqual(len(route['spans']), 8)
        self.assertEqual(len(route['mounts']), 4)
        self.assertEqual(route['mounts'][0], route['mount'])
        self.assertEqual(route['spans'][1]['end'], route['spans'][2]['start'])
        self.assertEqual(route['spans'][2]['end'], route['mounts'][1]['at'])
        for mount in route['mounts']:
            x, y, z = mount['at']
            self.assertEqual(reserved[x, y, z], 'MV relay')
            self.assertEqual(reserved[(x, y+1, z) if mount['face']=='down' else (x,y,z-1)], 'Relay support')
        self.assertEqual(route['spans'][0]['end'], route['spans'][1]['start'])
        self.assertEqual({tuple(l['end']) for l in route['spans'][3:5]}, {(0, 2, 5), (2, 2, 4)})
        for link in route['spans'][3:5]:
            self.assertEqual(link['start'], route['mounts'][1]['at'])
            self.assertEqual(link['coil'], 'immersiveengineering:wirecoil@7')
            self.assertEqual(reserved[tuple(link['end'])], 'Machine connector')
        for link in route['spans'][:3]:
            for side in ('start', 'end'):
                self.assertEqual(reserved[tuple(link[side])], 'MV relay')
        for mount in route['mounts'][2:]:
            self.assertEqual(mount['face'], 'south')
        path = [(-4,-3,10), (-4,-1,11), (-4,4,11), (-7,5,10)]
        self.assertEqual([tuple(m['at']) for m in route['mounts'][2:]], path[1:3])
        for link, a, b in zip(route['spans'][5:], path, path[1:]):
            self.assertEqual(tuple(link['start']), a)
            self.assertEqual(tuple(link['end']), b)
            self.assertEqual(link['coil'], 'immersiveengineering:wirecoil@7')
            self.assertEqual(reserved[a], 'MV relay')
            self.assertEqual(reserved[b], 'MV relay')
        for h in range(4):
            self.assertEqual(reserved[-4,h,11], 'Insulated MV riser')
        self.assertNotIn((-4,-1,8), reserved)
        for name in ('press-canopy', 'crusher-walk', 'crusher-truss', 'mill-stair'):
            item, = [p for p in projects if p['id'] == name]
            self.assertEqual(item['anchor'], route['anchor'])
            cells = report(name, '--reserved')
            self.assertEqual({tuple(r['xyz']): r['reason'] for r in cells}, reserved)
            self.assertTrue(set(reserved).isdisjoint(tuple(b['xyz']) for b in report(name)))

    def test_all(self):
        jobs=[]
        for project in json.loads((ROOT/'index.json').read_text())['projects']:
            key=project['id']
            jobs.append((key,))
            if project.get('handoff'):
                jobs.append((key,'--handoff'))
            plan=ROOT/project['plan']
            if plan.with_name('progress.json').is_file():
                jobs.append((key,'--remaining'))
                for phase in json.loads(plan.read_text())['phases']:
                    jobs.append((key,'--phase',phase,'--remaining'))
        # Each comparison only waits on its own lookup.py processes, so run a few side by side.
        with ThreadPoolExecutor(6) as pool:
            checked=list(pool.map(lambda job: self.compare(*job) or job, jobs))
        self.assertEqual(checked,jobs)

if __name__=='__main__':
    unittest.main()
