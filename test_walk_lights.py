"""Check walk templates, arch lamps and the press skylight."""
import json
from pathlib import Path
import unittest
from test_tower_windows import structure

ROOT = Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / name / 'plan.json').read_text())


def grid(plan, offset=(0, 0, 0)):
    dx, dy, dz = offset
    palette = plan['palette']
    return {(x + dx, y + dy, z + dz): (palette[k]['id'], palette[k]['meta'])
            for x, y, z, k, phase in plan['blocks']}


class WalkLights(unittest.TestCase):
    def test_templates(self):
        for name, revision, count, lamps in [
            ('upper-crossing', 3, 116, set()),
            ('west-practice-court', 4, 160, {(0, 4, -3), (0, 4, 3)}),
            ('press-skylight', 3, 45, {(-1, 0, 2)}),
            ('wheel-walk', 4, 198, {(-1, 4, -13), (-1, 4, -17)}),
        ]:
            with self.subTest(name=name):
                p = load(name)
                self.assertEqual(p['revision'], revision)
                self.assertEqual(len(p['blocks']), count)
                expected = {(x, y, z): p['palette'][k] for x, y, z, k, phase in p['blocks']}
                self.assertEqual(len(expected), count)
                self.assertEqual({pos for pos, row in expected.items()
                                  if row['id'] == 'divinerpg:workshop_lamp'}, lamps)
                nbt = structure(ROOT / name / 'structure.nbt')
                self.assertEqual(nbt['entities'], [])
                lo, hi = p['bounds']
                self.assertEqual(nbt['size'], [b-a+1 for a, b in zip(lo, hi)])
                for block in nbt['blocks']:
                    row = expected.pop(tuple(a+b for a, b in zip(lo, block['pos'])))
                    self.assertEqual(nbt['palette'][block['state']],
                                     {'Name': row['id'], 'Properties': row['properties']})
                self.assertFalse(expected)

    def test_crossing_meets_lift_and_causeway(self):
        lane = grid(load('upper-crossing'), (-47, 0, 44))
        for name, count in [('harvest-causeway', 88), ('middle-hall-landing', 24)]:
            other = grid(load(name))
            shared = lane.keys() & other.keys()
            self.assertEqual(len(shared), count)
            for pos in shared:
                self.assertEqual(lane[pos], other[pos], (name, pos))
