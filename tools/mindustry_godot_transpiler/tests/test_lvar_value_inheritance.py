"""Separate proof-only cohort: no production subclass or method credit."""
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'
FIXTURES = PROJECT / 'tools/runtime_proofs/lvar_value_witnesses'
sys.path.insert(0, str(Path(__file__).resolve().parent))


class LVarValueInheritanceTests(unittest.TestCase):
    def test_changed_witness_is_rejected_without_trusting_its_new_digest(self):
        from lvar_value_witness_cohorts import render_witness_cohort
        with tempfile.TemporaryDirectory() as temporary:
            project = Path(temporary)
            shutil.copytree(FIXTURES, project / 'tools/runtime_proofs/lvar_value_witnesses')
            destination = project / 'src/generated/classes/mindustry/logic/LVar.gd'
            destination.parent.mkdir(parents=True)
            shutil.copyfile(PROJECT / 'src/generated/classes/mindustry/logic/LVar.gd', destination)
            witness = project / 'tools/runtime_proofs/lvar_value_witnesses/Parent.gd'
            text = witness.read_text(encoding='utf8')
            witness.write_text(text.replace('func java_invoke_num__', 'func java_method_num_4'), encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'unreviewed witness source: Parent'):
                render_witness_cohort(project, ROOT / 'mindustry-upstream/core/src/mindustry/logic/LVar.java')

    def test_witness_cohort_is_separate_pinned_source_with_own_declarations(self):
        from lvar_value_witness_cohorts import render_witness_cohort
        expected = render_witness_cohort(PROJECT, ROOT / 'mindustry-upstream/core/src/mindustry/logic/LVar.java')
        self.assertEqual((FIXTURES / 'Cohort.gd').read_text(encoding='utf8'), expected)

    def test_admitted_virtual_super_and_actual_refusal_propagation(self):
        proof = FIXTURES / 'InheritanceProof.gd'
        self.assertTrue(proof.is_file(), 'admitted inheritance proof not implemented')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'actual engine required; do not skip')
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(('127.0.0.1', 7777)), 0, 'TCP 7777 owned')
        with tempfile.TemporaryDirectory(prefix='lvar-inheritance-') as temporary:
            target = Path(temporary)
            shutil.copytree(PROJECT / 'src/runtime', target / 'src/runtime')
            shutil.copytree(FIXTURES, target / 'tools/runtime_proofs/lvar_value_witnesses')
            for relative in ['src/generated/classes/mindustry/logic/LVar.gd',
                             'src/generated/value_dispatch/LVarValueCohort.gd']:
                destination = target / relative
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(PROJECT / relative, destination)
            (target / 'project.godot').write_text('config_version=5\n', encoding='utf8')
            result = subprocess.run([engine, '--headless', '--path', str(target), '--script',
                                     'tools/runtime_proofs/lvar_value_witnesses/InheritanceProof.gd'],
                                    capture_output=True, text=True, encoding='utf8', timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn('ERROR:', result.stdout + result.stderr)
        print(result.stdout, end='')
        payloads = [json.loads(line.split(' ', 1)[1]) for line in result.stdout.splitlines()
                    if line.startswith('LVAR_VALUE_INHERITANCE ')]
        self.assertEqual(len(payloads), 1)
        self.assertEqual(payloads[0]['version'], '4.6.2.stable.official.71f334935')
        self.assertEqual(set(payloads[0]['matches']), {
            'virtual_same_instance', 'parent_super_base_once', 'grandchild_immediate_parent',
            'grandchild_same_receiver', 'parent_throw_same_completion', 'parent_throw_same_throwable',
            'grandchild_throw_stops', 'no_override_inherits', 'obj_only_admitted',
            'obj_enrollment_does_not_grant_num', 'production_rejects_witness',
            'refusal_same_two_callers', 'refusal_stops_right_and_tail', 'refusal_avoids_source_catch',
            'throw_same_two_callers', 'throw_uses_source_catch', 'normal_callers_continue',
            'changed_leaf_source_refused', 'changed_parent_source_refused',
            'wrong_ancestry_refused', 'unknown_grandchild_refused', 'malformed_result_refused'})
        self.assertTrue(all(value is True for value in payloads[0]['matches'].values()), payloads)


if __name__ == '__main__':
    unittest.main()
