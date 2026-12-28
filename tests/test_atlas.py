import csv
from io import StringIO
import json
from pathlib import Path
import re
import tempfile
import unittest

import atlas
from audit_bridge import review


class Catalogue(unittest.TestCase):
    def setUp(self):
        self.topics, self.rows = atlas.load()
        self.graph = atlas.validate(self.topics, self.rows)

    def test_migration(self):
        old = (atlas.ROOT/'ARCHIVE.md').read_text(encoding='utf-8')
        old = old.split('## 5. How to')[0]
        projects = set(re.findall(r'github.com/zianyan233/([\w.-]+)',old))
        self.assertFalse(projects - {r['id'] for r in self.rows})
        dois = set(re.findall(r'10\.5281/zenodo\.\d+',old))
        self.assertFalse(dois - {'10.5281/zenodo.24940197'} - {d for r in self.rows for d in r['doi']})

    def test_duplicate_doi(self):
        self.rows[0]['doi'] = self.rows[1]['doi']
        with self.assertRaisesRegex(ValueError, 'duplicate'):
            atlas.validate(self.topics, self.rows)

    def test_path(self):
        self.rows[0]['pdf'] = '../private.pdf'
        with self.assertRaisesRegex(ValueError, 'PDF'):
            atlas.validate(self.topics, self.rows)

    def test_missing_node(self):
        self.graph['efx.nine'][1]['requires'].append('unknown')
        with self.assertRaisesRegex(ValueError, 'missing'):
            atlas.validate(self.topics, self.rows)

    def test_cycle(self):
        self.graph['efx.leaves'][1]['requires'] = ['efx.nine']
        with self.assertRaises(ValueError):
            atlas.validate(self.topics, self.rows)

    def test_impact(self):
        self.assertEqual(atlas.closure(self.graph,'efx.leaves',True), ['efx.nine','efx.tree'])
        self.assertIn('efx.leaves',atlas.closure(self.graph,'efx.nine'))
        self.assertEqual(atlas.effective(self.graph,'efx.nine'), 'conditional')

    def test_withdrawal(self):
        self.graph['efx.leaves'][1]['status']='withdrawn'
        self.assertEqual(atlas.effective(self.graph,'efx.nine'),'needs-review')
        self.assertEqual(atlas.effective(self.graph,'efx.reduce'),'source')
        self.assertEqual(atlas.effective(self.graph,'e23.bound'),'source')
        self.assertIn('Review required',atlas.render(self.topics,self.rows,self.graph)['division.md'])

    def test_render(self):
        v = atlas.render(self.topics,self.rows,self.graph)
        self.assertEqual(len(list(csv.DictReader(StringIO(v['catalog.csv'])))),len(self.rows))
        with tempfile.TemporaryDirectory() as tmp:
            atlas.build(Path(tmp),v)
            atlas.build(Path(tmp),v,True)
            (Path(tmp)/'browse/catalog.csv').write_bytes(b'')
            with self.assertRaisesRegex(ValueError, 'stale'):
                atlas.build(Path(tmp),v,True)

    def test_shared_source_is_not_proof(self):
        self.assertTrue(atlas.source_groups(self.rows))
        self.assertNotIn('efx.tree',atlas.closure(self.graph,'e23.bound'))

    def test_bindings(self):
        self.graph['efx.tree'][1].update(module='EFX.MainTheorem',declaration='EFX.efx_3_9_from_verified_tree')
        with self.assertRaisesRegex(ValueError,'ambiguous'):
            atlas.validate(self.topics,self.rows)


class Audit(unittest.TestCase):
    def setUp(self):
        try:
            import leanproofaudit
        except ModuleNotFoundError:
            self.skipTest('optional LeanProofAudit unavailable')
        topics, self.rows = atlas.load()
        self.graph = atlas.validate(topics,self.rows)
        self.slug = 'robbins-rank-dyadic-decision-series'
        self.data = dict(schema='leanproofaudit.snapshot/v1',lean_version='test-1',modules=['Key'],
                         declarations=[dict(name=c['declaration'], module='Key',kind='theorem',
                         visibility='public',universe_params=[],type_repr='typeA',value_repr=None,axioms=[])
                         for r,c in self.graph.values() if r['id']==self.slug])
        self.data["declarations"].sort(key=lambda item: item["name"])
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)/'a.json'
        self.base.write_text(json.dumps(self.data))

    def run_case(self):
        other = self.base.with_name('b.json')
        other.write_text(json.dumps(self.data))
        return review(self.rows,self.graph,self.slug,self.base,other,atlas.closure)

    def test_only_identical_structure(self):
        self.assertEqual(self.run_case()['result'],'pass')

    def test_propagation(self):
        next(d for d in self.data["declarations"] if d["name"]=="SparseRank.geom_exact")["type_repr"]='typeB'
        result=self.run_case()
        self.assertEqual(result['result'],'fail')
        self.assertEqual(result['direct'],['rank.geom-exact'])
        self.assertEqual(result['downstream'],['rank.all-depths','rank.rms-step','rank.work-step'])

    def test_disallowed(self):
        self.data['declarations'][0]['axioms']=['sorryAx']
        self.assertEqual(self.run_case()['result'],'fail')

    def test_wrong_toolchain(self):
        self.data['lean_version']='test-2'
        self.assertEqual(self.run_case()['result'],'indeterminate')

    def test_wrong_scope(self):
        self.data['declarations']=[]
        self.base.write_text(json.dumps(self.data))
        with self.assertRaisesRegex(ValueError,'baseline missing'):
            self.run_case()
