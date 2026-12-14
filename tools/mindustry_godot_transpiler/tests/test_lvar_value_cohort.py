"""Closed production cohort must be derived from guarded upstream emission."""
import copy
import importlib.util
import json
from pathlib import Path
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'
JAVA = ROOT / 'mindustry-upstream/core/src/mindustry/logic/LVar.java'
RESOURCE = 'src/generated/classes/mindustry/logic/LVar.gd'


class LVarValueCohortTests(unittest.TestCase):
    def test_crlf_checkout_keeps_identical_source_cohort(self):
        api = self.api()
        expected = api.build_lvar_value_cohort(PROJECT, JAVA)
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            target = project / RESOURCE
            target.parent.mkdir(parents=True)
            normalized = (PROJECT / RESOURCE).read_bytes().replace(b'\r\n', b'\n')
            for raw in [normalized, normalized.replace(b'\n', b'\r\n')]:
                with self.subTest(crlf=b'\r\n' in raw):
                    target.write_bytes(raw)
                    self.assertEqual(api.build_lvar_value_cohort(project, JAVA), expected)

    def api(self):
        self.assertIsNotNone(importlib.util.find_spec('mindustry_port.value_cohorts'),
                             'source-backed cohort compiler missing')
        from mindustry_port import value_cohorts
        return value_cohorts

    def test_base_has_independent_per_method_enrollment(self):
        api = self.api()
        manifest = api.build_lvar_value_cohort(PROJECT, JAVA)
        self.assertEqual(set(manifest), {'schema_version', 'source_class', 'methods'})
        self.assertEqual(set(manifest['methods']), {'mindustry.logic.LVar.obj()', 'mindustry.logic.LVar.num()'})
        for descriptor, entries in manifest['methods'].items():
            self.assertEqual(len(entries), 1)
            self.assertEqual(entries[0]['resource'], 'res://' + RESOURCE)
            self.assertIsNone(entries[0]['parent'])
            self.assertEqual(entries[0]['declaration_mode'], 'own_source_body')
            self.assertEqual(entries[0]['canonical'], 'java_invoke_' + descriptor.split('.')[-1][:-2] + '__')
        self.assertEqual(api.validate_lvar_value_cohort(PROJECT, JAVA, manifest), [])

    def test_manifest_cannot_grant_unknown_child_or_cross_method_admission(self):
        api = self.api()
        baseline = api.build_lvar_value_cohort(PROJECT, JAVA)
        for mutation in ['child', 'parent', 'digest', 'canonical', 'method', 'extra', 'missing', 'bool_schema']:
            data = copy.deepcopy(baseline)
            entry = data['methods']['mindustry.logic.LVar.obj()'][0]
            if mutation == 'child': entry['resource'] = 'res://tools/runtime_proofs/Unknown.gd'
            elif mutation == 'method': data['methods']['mindustry.logic.LVar.numi()'] = [entry]
            elif mutation == 'extra': entry['allow_inherited'] = True
            elif mutation == 'missing': del data['methods']['mindustry.logic.LVar.num()']
            elif mutation == 'bool_schema': data['schema_version'] = True
            else: entry[mutation] = 'forged'
            with self.subTest(mutation=mutation):
                self.assertTrue(api.validate_lvar_value_cohort(PROJECT, JAVA, data))

    def test_self_consistent_changed_body_cannot_become_authority(self):
        api = self.api()
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            target = project / RESOURCE
            target.parent.mkdir(parents=True)
            text = (PROJECT / RESOURCE).read_text(encoding='utf8')
            target.write_text(text.replace('normal_value(objval if isobj else null)', 'normal_value(null)'), encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'guarded upstream emission'):
                api.build_lvar_value_cohort(project, JAVA)

    def test_comments_and_inherited_methods_do_not_supply_own_body(self):
        api = self.api()
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            target = project / RESOURCE
            target.parent.mkdir(parents=True)
            target.write_text('extends RefCounted\n# func java_invoke_obj__(_args: Array = []) -> Variant:\n', encoding='utf8')
            with self.assertRaises(ValueError):
                api.build_lvar_value_cohort(project, JAVA)

    def test_upstream_change_cannot_regenerate_a_new_unapproved_contract(self):
        api = self.api()
        with tempfile.TemporaryDirectory() as temporary:
            java = Path(temporary) / 'LVar.java'
            java.write_text(JAVA.read_text(encoding='utf8').replace('return isobj ? objval : null;', 'return null;'), encoding='utf8')
            self.assertNotEqual(java.read_bytes(), JAVA.read_bytes())
            with self.assertRaises(ValueError):
                api.build_lvar_value_cohort(PROJECT, java)

    def test_checked_in_cohort_is_exact_compiler_output(self):
        api = self.api()
        manifest = api.build_lvar_value_cohort(PROJECT, JAVA)
        actual = PROJECT / 'src/generated/value_dispatch/LVarValueCohort.gd'
        self.assertTrue(actual.is_file(), 'compiled cohort artifact missing')
        self.assertEqual(actual.read_text(encoding='utf8'), api.render_lvar_value_cohort(manifest))


if __name__ == '__main__':
    unittest.main()
