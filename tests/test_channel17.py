"""Integrity and navigation tests, not biological validation."""
import csv
import hashlib
import json
from pathlib import Path
import re
import unittest
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'studies/2026-11-28-channel17'

class Channel17Test(unittest.TestCase):
    def test_originals(self):
        receipt = json.loads((BASE/'evidence/local-processing.json').read_text())
        self.assertTrue(receipt['not_a_hierarchy_receipt'])
        self.assertEqual(len(receipt['originals']), 3)
        for record in receipt['originals']:
            path = BASE/record['path']
            self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), record['sha256'])
            self.assertEqual(path.read_bytes(), (ROOT/path.name).read_bytes())

    def test_frames(self):
        with (BASE/'evidence/frame-index.csv').open() as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 27)
        for i, row in enumerate(rows):
            self.assertEqual(int(row['source_frame_index']), 15*i)
            self.assertEqual(float(row['time_seconds']), .5*i)
            p = BASE/row['file']
            self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), row['sha256'])
            with Image.open(p) as im:
                self.assertEqual(im.size, (704,1280))

    def test_local_links(self):
        for p in (ROOT/'studies').rglob('*.md'):
            for target in re.findall(r'\]\(([^)]+)\)', p.read_text()):
                if '://' in target or target.startswith('#'):
                    continue
                target = target.split('#')[0]
                self.assertTrue((p.parent/target).exists(), f'{p}: {target}')

    def test_provider_failure_not_hidden(self):
        j = json.loads((BASE/'evidence/physiologist-launch.json').read_text())
        self.assertEqual(j['status'], 'FAILED_PROVIDER')
        self.assertFalse(j['model_response']['executed'])

if __name__ == '__main__':
    unittest.main()
