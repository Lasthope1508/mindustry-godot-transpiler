"""Closed equals admission prerequisite; not full Structs.eq or ConditionOp."""
import importlib.util
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[3]
PROJECT = ROOT / 'godot-mindustry'


class JavaEqualsAdmissionTests(unittest.TestCase):
    def test_closed_invocation_api_is_registered_without_new_source_credit(self):
        symbols=json.loads((PROJECT/'src/generated/source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        key='java_equals_dispatch.generated_admission'
        self.assertTrue(key in symbols,'equals admission registration missing')
        self.assertEqual(symbols[key]['source_method_credit'],0)
        self.assertEqual(symbols[key]['production_enrolled_resources'],[
            'res://src/runtime/JavaObjectReference.gd',
            'res://src/runtime/java_references/DoubleReference.gd',
            'res://src/runtime/java_references/FloatReference.gd',
            'res://src/runtime/java_references/IntegerReference.gd',
            'res://src/runtime/java_references/LongReference.gd',
            'res://src/runtime/java_references/BooleanReference.gd',
            'res://src/runtime/java_references/StringReference.gd'])
        self.assertTrue(symbols[key]['pending_domains'])

    def api(self):
        self.assertIsNotNone(importlib.util.find_spec('mindustry_port.object_reference_cohorts'),
                             'trusted equals source cohort compiler missing')
        from mindustry_port import object_reference_cohorts
        return object_reference_cohorts

    def test_production_cohort_matches_independent_source_authority(self):
        api = self.api()
        self.assertEqual((PROJECT / 'src/generated/value_dispatch/JavaEqualsCohort.gd').read_text(encoding='utf8'),
                         api.render_equals_cohort(PROJECT))

    def test_changed_body_cannot_self_enroll_with_new_hash(self):
        api = self.api()
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary) / 'src/runtime/JavaObjectReference.gd'
            target.parent.mkdir(parents=True)
            text = (PROJECT / 'src/runtime/JavaObjectReference.gd').read_text(encoding='utf8')
            target.write_text(text.replace('is_same(self, obj)', 'true'), encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'reviewed source'):
                api.render_equals_cohort(Path(temporary))

    def test_lf_crlf_have_identical_authority(self):
        api = self.api()
        expected = api.render_equals_cohort(PROJECT)
        with tempfile.TemporaryDirectory() as temporary:
            target_project = Path(temporary) / 'godot-mindustry'
            fixture = 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_float_references'
            shutil.copytree(ROOT / fixture, Path(temporary) / fixture)
            scalar_fixture = 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_scalar_references'
            shutil.copytree(ROOT / scalar_fixture, Path(temporary) / scalar_fixture)
            string_fixture = 'tools/mindustry_godot_transpiler/fixtures/jdk17_selected_string_reference'
            shutil.copytree(ROOT / string_fixture, Path(temporary) / string_fixture)
            shutil.copytree(PROJECT / 'src/runtime/java_references', target_project / 'src/runtime/java_references')
            target = target_project / 'src/runtime/JavaObjectReference.gd'
            target.parent.mkdir(parents=True, exist_ok=True)
            raw = (PROJECT / 'src/runtime/JavaObjectReference.gd').read_bytes().replace(b'\r\n', b'\n')
            for source in [raw, raw.replace(b'\n', b'\r\n')]:
                target.write_bytes(source)
                self.assertEqual(api.render_equals_cohort(target_project), expected)

    def test_native_admission_checks_before_virtual_effects(self):
        proof = 'tools/runtime_proofs/JavaEqualsAdmissionProof.gd'
        self.assertTrue((PROJECT / 'src/runtime/JavaEqualsDispatch.gd').is_file(), 'equals invocation boundary missing')
        self.assertTrue((PROJECT / proof).is_file(), 'native equals admission proof missing')
        engine = os.environ.get('GODOT_BIN') or shutil.which('godot')
        self.assertTrue(engine, 'actual engine required; no skip')
        with socket.socket() as connection:
            self.assertNotEqual(connection.connect_ex(('127.0.0.1',7777)),0,'TCP7777 owned')
        with tempfile.TemporaryDirectory() as temporary:
            target = Path(temporary)
            shutil.copytree(PROJECT / 'src/runtime', target / 'src/runtime')
            resource = target / 'src/generated/value_dispatch/JavaEqualsCohort.gd'
            resource.parent.mkdir(parents=True)
            shutil.copyfile(PROJECT / 'src/generated/value_dispatch/JavaEqualsCohort.gd', resource)
            destination = target / proof
            destination.parent.mkdir(parents=True)
            shutil.copyfile(PROJECT / proof, destination)
            (target / 'project.godot').write_text('config_version=5\n',encoding='utf8')
            result = subprocess.run([engine,'--headless','--path',str(target),'--script',proof],
                                    capture_output=True,text=True,encoding='utf8',timeout=30)
        self.assertEqual(result.returncode,0,result.stdout+result.stderr)
        self.assertNotIn('ERROR:',result.stdout+result.stderr)
        print(result.stdout,end='')
        payloads = [json.loads(line.split(' ',1)[1]) for line in result.stdout.splitlines()
                    if line.startswith('JAVA_EQUALS_ADMISSION ')]
        self.assertEqual(len(payloads),1)
        self.assertEqual(payloads[0]['version'],'4.6.2.stable.official.71f334935')
        self.assertEqual(set(payloads[0]['matches']),{
            'same_reference_true','different_reference_false','null_argument_false',
            'null_receiver_source_npe','unknown_receiver_refused','legacy_child_refused',
            'unknown_canonical_refused','no_unknown_effects','scalar_argument_refused',
            'unknown_argument_refused','changed_source_refused','normal_bool_only',
            'void_refused','fake_carrier_refused','real_throw_preserved','fake_throw_refused',
            'refusal_preserved','completion_subclass_refused'})
        self.assertTrue(all(flag is True for flag in payloads[0]['matches'].values()),payloads)


if __name__ == '__main__':
    unittest.main()
