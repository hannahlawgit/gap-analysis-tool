import json
import sys
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from check_top import check, load_rows


class ReleaseTest(unittest.TestCase):
    def setUp(self):
        self.catalog = ROOT / 'examples/catalog'
        self.hit, = json.loads((ROOT / 'examples/demo-hits.json').read_text(encoding='utf-8'))

    def validate(self, records, tables=('A-foreign',)):
        return check(records, tables, self.catalog)

    def test_demo_record(self):
        self.assertTrue(self.validate([self.hit])[0]['ok'])

    def test_wrong_metadata_is_rejected(self):
        for key, value in [('catalog_id', '1111-1111'), ('grade', 'A2'),
                           ('journal', self.hit['journal'] + ' Plus'), ('row', '900'),
                           ('article_source', '')]:
            with self.subTest(key=key):
                self.assertFalse(self.validate([dict(self.hit, **{key: value})])[0]['ok'])

    def test_outside_selected_table(self):
        self.assertFalse(self.validate([self.hit], ('A-zh',))[0]['ok'])

    def test_family_not_a_journal(self):
        row = next(r for r in load_rows('A-foreign', self.catalog) if r['kind'] == 'family')
        hit = dict(self.hit, row=row['row'], journal=row['title'], catalog_id=row['catalog_id'])
        self.assertFalse(self.validate([hit])[0]['ok'])

    def test_empty_and_invalid_inputs(self):
        self.assertEqual(self.validate([]), [])
        with self.assertRaises(ValueError):
            self.validate(self.hit)

    def test_native_codex_role_schema(self):
        names = set()
        for file in (ROOT / '.codex/agents').glob('*.toml'):
            with file.open('rb') as stream:
                role = tomllib.load(stream)
            self.assertEqual(set(role), {'name', 'description', 'developer_instructions'})
            self.assertEqual(role['name'], file.stem)
            self.assertIn('docs/PROTOCOL.md', role['developer_instructions'])
            names.add(role['name'])
        self.assertEqual(names, {'gap-extractor', 'gap-verifier', 'gap-scout'})
        skill = ROOT / '.agents/skills/gap-analysis/SKILL.md'
        self.assertIn('name: gap-analysis\n', skill.read_text(encoding='utf-8-sig'))


if __name__ == '__main__':
    unittest.main()
