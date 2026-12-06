"""Actual BuildPlan getters: source guard, receiver dispatch and preservation."""
import hashlib
import json
import re
import shutil
import socket
import subprocess
import tempfile
import unittest
from pathlib import Path

from tests.test_c08_build_plan_generated_position import emit, GENERATED, PLAN, JAVA_PLAN, FLAGS as POSITION_FLAGS

BASELINE = '5fd2bd44fccec3d39bff22ddb6a25a9ce625ef02552783bf098ed1d91c1621c9'
FLAGS = POSITION_FLAGS | {axis + suffix for axis in ['x', 'y'] for suffix in [
    '_override_float_value', '_override_once_same_receiver', '_opposite_axis_inherited',
    '_override_live_mutation', '_override_instances_independent']}


class C08BuildPlanGeneratedGetxyTests(unittest.TestCase):
    def test_exact_single_virtual_call_and_float_abi(self):
        with tempfile.TemporaryDirectory() as temporary:
            output, result = emit(Path(temporary))
            self.assertEqual(result['failures'], [])
            plan = (output / PLAN).read_text(encoding='utf8')
            for axis, index, target in [('X', 15, 'drawx_9'), ('Y', 16, 'drawy_10')]:
                expected = ('func java_method_get' + axis + '_' + str(index) + '(_args: Array = []) -> float:\n'
                            '\tassert(_args.size() == 0, "BuildPlan getter requires zero source arguments")\n'
                            '\treturn self.java_method_' + target + '()\n\n')
                self.assertIn(expected, plan)

    def test_source_body_and_signature_drift_rejected(self):
        source = JAVA_PLAN.read_text(encoding='utf8')
        for old, new in [('return drawx();', 'return drawy();'), ('return drawy();', 'return drawx();'),
                         ('return drawx();', 'return x*8;'), ('public float getX()', 'public static float getX()'),
                         ('public float getY()', 'public double getY()'), ('public float getX()', 'public final float getX()'),
                         ('public float getY()', 'public float getY(int value)')]:
            with self.subTest(new=new), tempfile.TemporaryDirectory() as temporary:
                self.assertIn(old, source)
                with self.assertRaisesRegex(ValueError, 'BuildPlan receiver route'):
                    emit(Path(temporary), plan=source.replace(old, new, 1))
                self.assertFalse((Path(temporary) / 'classes' / PLAN).exists())

    def test_regeneration_and_unrelated_bytes_preserved(self):
        current = (GENERATED / 'classes' / PLAN).read_text(encoding='utf8')
        with tempfile.TemporaryDirectory() as temporary:
            output, _ = emit(Path(temporary))
            self.assertEqual((output / PLAN).read_text(encoding='utf8'), current)
        for axis, index in [('X', 15), ('Y', 16)]:
            name = 'java_method_get' + axis + '_' + str(index)
            current, count = re.subn(r'(?ms)^func ' + name + r'\([^\n]*\n.*?(?=^func |\Z)',
                                    'func ' + name + '(_args: Array = []) -> Variant:\n\treturn null\n\n', current, count=1)
            self.assertEqual(count, 1)
        self.assertEqual(hashlib.sha256(current.encode()).hexdigest(), BASELINE)

    def test_native_fixtures_override_one_axis_only(self):
        source = (GENERATED.parents[1] / 'tools/runtime_proofs/C08BuildPlanGeneratedGetxyProof.gd').read_text(encoding='utf8')
        for fixture, target, opposite in [('XOnlyPlan', 'drawx_9', 'drawy_10'), ('YOnlyPlan', 'drawy_10', 'drawx_9')]:
            body = re.search(r'(?ms)^class ' + fixture + r':\n(.*?)(?=^class |^var )', source).group(1)
            self.assertIn('func java_method_' + target, body)
            self.assertNotIn('func java_method_' + opposite, body)
            self.assertNotIn('func java_method_get', body)
        self.assertIn('xp.calls == 1 and xp.observed == xp.get_instance_id()', source)
        self.assertIn('yp.calls == 1 and yp.observed == yp.get_instance_id()', source)

    def test_registration_credits_only_two_getters(self):
        ledger = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        row = ledger['N3013']
        self.assertEqual(row['source_method_credit'], 2)
        self.assertEqual(row['generated_owners'], ['BuildPlan.java_method_getX_15', 'BuildPlan.java_method_getY_16'])
        registry = json.loads((GENERATED / 'source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        for axis in ['x', 'y']:
            self.assertEqual(registry['source_build_plan_get' + axis + '.generated_receiver']['source_slice'], 'N3013')
        self.assertEqual(ledger['N3012']['source_method_credit'], 2)

    def test_reference_graph_and_actual_generated_getxy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 7777))
        result = subprocess.run([godot, '--headless', '--path', str(GENERATED.parents[1]), '--scene',
                                 'tools/runtime_proofs/C08BuildPlanGeneratedGetxyProof.tscn', '--quit-after', '300'],
                                capture_output=True, text=True, encoding='utf8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        rows = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines()
                if line.startswith('C_08_BUILD_PLAN_GENERATED_GETXY_PROOF ')]
        self.assertEqual(len(rows), 1, output)
        self.assertEqual(set(rows[0]), FLAGS)
        self.assertTrue(all(value is True for value in rows[0].values()), rows[0])


if __name__ == '__main__':
    unittest.main()
