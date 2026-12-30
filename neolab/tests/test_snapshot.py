"""Offline consistency checks for the v1 snapshot. Does not verify external claims."""
import json
import unittest
from collections import Counter
from pathlib import Path


def read(name):
    path = Path(__file__).resolve().parents[1] / 'data' / (name + '.json')
    return json.loads(path.read_text(encoding='utf-8'))


class SnapshotTests(unittest.TestCase):
    def test_leaderboard(self):
        companies, scoring, meta = map(read, ['companies', 'scoring', 'meta'])
        self.assertEqual(len(companies), 26)
        self.assertEqual([c['rank'] for c in companies], list(range(1, 27)))
        self.assertEqual(len(scoring), 26)
        self.assertEqual({c['id'] for c in companies}, set(scoring))
        maxima = {d['k']: d['max'] for d in meta['rubric']}
        self.assertEqual(maxima, {'t': 25, 'o': 35, 'r': 25})
        for c in companies:
            with self.subTest(company=c['id']):
                self.assertIn(c['track'], {t['id'] for t in meta['tracks']})
                self.assertIn(c['verdict'], {v['id'] for v in meta['verdicts']})
                self.assertIn(c['tech']['grade'], meta['grades'])
                self.assertTrue(c['sources'])
                for key, limit in maxima.items():
                    self.assertTrue(scoring[c['id']][key].strip())
                    self.assertTrue(0 <= c['tech'][key] <= limit)
                points = sum(c['tech'][key] for key in maxima)
                self.assertEqual(c['total'], round(points * 100 / sum(maxima.values())))
                self.assertEqual(c['techRank'], 1 + sum(x['total'] > c['total'] for x in companies))
                if c['val'] is None:
                    self.assertEqual(c['valStatus'], '未披露')
                else:
                    self.assertIn(c['valStatus'], meta['valuation']['statuses'])

    def test_cross_references(self):
        ids = {c['id'] for c in read('companies')}
        refs = read('references')
        self.assertTrue({x['id'] for x in refs['openModels']} <= ids)
        self.assertTrue({x['id'] for x in refs['ai4ai']['rows']} <= ids)
        self.assertTrue({x['id'] for x in read('nodes') if x['type'] == 'lab'} <= ids)
        model_ids = {x['id'] for x in refs['llm']}
        for investor in refs['invStats']:
            self.assertTrue(set(investor['neoList']) <= ids)
            self.assertTrue(set(investor['llmList']) <= model_ids)

    def test_graph(self):
        nodes, links, logos = map(read, ['nodes', 'investments', 'logos'])
        by_id = {node['id']: node for node in nodes}
        self.assertEqual(len(nodes), len(by_id))
        self.assertEqual(Counter(n['type'] for n in nodes), {'lab': 22, 'capital': 52, 'model': 4})
        self.assertTrue(set(logos) <= by_id.keys())
        self.assertEqual(len(links), 153)
        self.assertEqual(len({(e['source'], e['target']) for e in links}), len(links))
        self.assertEqual(sum(e.get('status') == 'pending' for e in links), 2)
        for e in links:
            with self.subTest(investor=e['source'], target=e['target']):
                self.assertIn(by_id[e['source']]['type'], ('capital', 'model'))
                self.assertIn(by_id[e['target']]['type'], ('model', 'lab'))
                self.assertIn(e.get('status'), (None, 'reported', 'pending'))
                self.assertTrue(e['sourceName'] and e['url'].startswith(('https://', 'http://')))
                for term in e['terms']:
                    if term['amount'] is None:
                        self.assertIsNone(term['currency'])
                        continue
                    self.assertTrue(term['scope'])
                    self.assertIn(term['amount'].replace(' ', ''), e['detail'].replace(' ', ''))
                    self.assertIn(term['currency'], ('USD', 'CNY'))


if __name__ == '__main__':
    unittest.main()
