import json
import shutil
import socket
import subprocess
import tempfile
import unittest
from pathlib import Path

from mindustry_port.emitter import _method_body_lines, emit_gdscript_classes

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
CLASS = Path('mindustry/entities/units/BuildPlan.gd')
SOURCE = ROOT / 'mindustry-upstream/core/src/mindustry/entities/units/BuildPlan.java'
FIELDS = ['x', 'y', 'rotation', 'block', 'breaking', 'config', 'progress', 'initialized', 'stuck', 'cachedValid', 'worldContext', 'animScale']


def emit(root, text=None):
    source = root / 'sources/mindustry/entities/units/BuildPlan.java'
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text(SOURCE.read_text(encoding='utf8') if text is None else text, encoding='utf8')
    output = root / 'generated/classes'
    return output, emit_gdscript_classes(root / 'sources', output)


class C08BuildPlanGeneratedCopyTests(unittest.TestCase):
    def test_complete_pinned_regeneration_matches_checked_in(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            first, result = emit(Path(a))
            second, again = emit(Path(b))
            self.assertEqual(result['failures'], [])
            self.assertEqual(result['emitted_file_count'], 1)
            self.assertEqual(result['files'], again['files'])
            self.assertEqual((first / CLASS).read_bytes(), (second / CLASS).read_bytes())
            self.assertEqual((first / CLASS).read_text(encoding='utf8'), (GENERATED / 'classes' / CLASS).read_text(encoding='utf8'))

    def test_generated_receiver_has_source_named_storage(self):
        text = (GENERATED / 'classes' / CLASS).read_text(encoding='utf8')
        actual = [line.split(':', 1)[0][4:] for line in text.splitlines() if line.startswith('var ')]
        self.assertEqual(actual, FIELDS)
        self.assertNotIn('func _init(', text, 'Parameterized constructor dispatch remains outside this slice')

    def test_copy_route_and_signature_guards(self):
        java = {'path': 'mindustry/entities/units/BuildPlan.java'}
        entry = {'name': 'BuildPlan'}
        method = {'name': 'copy', 'return_type': 'BuildPlan', 'parameters': []}
        body = '\n'.join(_method_body_lines(java, entry, method, 6))
        self.assertIn('source_build_plan_copy_state', body)
        self.assertIn('res://src/generated/classes/mindustry/entities/units/BuildPlan.gd', body)
        self.assertNotIn('get_script().new()', body)
        self.assertNotIn('planRotation', body)
        self.assertNotIn('java_method_set', body)
        for jf, te, me in [(dict(java, path='mindustry/other/BuildPlan.java'), entry, method), (java, {'name': 'Other'}, method), (java, entry, dict(method, parameters=[{'name': 'other', 'type': 'BuildPlan'}])), (java, entry, dict(method, return_type='Object')), (java, entry, dict(method, name='samePos')), (java, entry, dict(method, name='set'))]:
            with self.subTest(java=jf, entry=te, method=me):
                self.assertEqual(_method_body_lines(jf, te, me, 6), ['\treturn null'])

    def test_changed_source_initialization_or_copy_is_rejected(self):
        text = SOURCE.read_text(encoding='utf8')
        changes = [('worldContext = true', 'worldContext = false'), ('animScale = 0f', 'animScale = 1f'), ('copy.rotation = rotation;', 'copy.rotation = 0;'), ('public BuildPlan(){\n\n    }', 'public BuildPlan(){\n        worldContext = false;\n    }')]
        for old, new in changes:
            with self.subTest(change=old), tempfile.TemporaryDirectory() as temporary:
                self.assertIn(old, text)
                with self.assertRaisesRegex(ValueError, 'pinned twelve field declarations, empty constructor and exact nine-field copy body'):
                    emit(Path(temporary), text.replace(old, new, 1))

    def test_generated_registration_reuses_n3000(self):
        ledger = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertTrue('N3009' in ledger, 'Generated receiver integration not registered')
        entry = ledger['N3009']
        self.assertEqual(entry['integration_of'], 'N3000')
        self.assertEqual(entry['source_method_credit'], 0)
        self.assertEqual(entry['generated_return_type'], 'BuildPlan')
        self.assertEqual(entry['generated_fields'], FIELDS)
        self.assertEqual(entry['generated_owner'], 'BuildPlan.java_method_copy_6')
        schemas = json.loads((GENERATED / 'source_state_schema.json').read_text(encoding='utf8'))['schemas']
        self.assertEqual(list(schemas['source_build_plan_frame']['keys']), FIELDS)
        contracts = json.loads((GENERATED / 'source_api_contracts.json').read_text(encoding='utf8'))['contracts']
        self.assertEqual(contracts['SourceBuildPlanState.source_build_plan_copy_state']['source_slice'], 'N3000')
        self.assertEqual(contracts['SourceBuildPlanState.source_build_plan_copy_state']['return_type'], 'Dictionary')

    def test_reference_graph_and_actual_generated_receiver_copy(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot required')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 7777))
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BuildPlanGeneratedCopyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        rows = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BUILD_PLAN_GENERATED_COPY_PROOF ')]
        self.assertEqual(len(rows), 1, output)
        self.assertTrue(rows[0]['matches'], rows[0])
        self.assertTrue(all(value is True for value in rows[0].values()), rows[0])


if __name__ == '__main__':
    unittest.main()
