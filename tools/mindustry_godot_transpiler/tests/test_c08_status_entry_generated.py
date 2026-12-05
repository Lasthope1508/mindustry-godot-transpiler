import json
import shutil
import socket
import subprocess
import tempfile
import unittest
from pathlib import Path

from mindustry_port.emitter import _method_body_lines, emit_gdscript_classes
from mindustry_port.java_ast import parse_java_file

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
CLASS = Path('mindustry/entities/units/StatusEntry.gd')
SOURCE = ROOT / 'mindustry-upstream/core/src/mindustry/entities/units/StatusEntry.java'
FIELDS = ['effect', 'time', 'damageTime', 'damageMultiplier', 'healthMultiplier', 'speedMultiplier', 'reloadMultiplier', 'buildSpeedMultiplier', 'dragMultiplier', 'armorOverride']


def emit(root, text=None, relative=None):
    source = root / 'sources' / (relative or 'mindustry/entities/units/StatusEntry.java')
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text(SOURCE.read_text(encoding='utf8') if text is None else text, encoding='utf8')
    output = root / 'generated/classes'
    return output, emit_gdscript_classes(root / 'sources', output)


class C08StatusEntryGeneratedTests(unittest.TestCase):
    def test_pinned_regeneration_is_deterministic_and_matches_checked_in(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            first, result = emit(Path(a))
            second, again = emit(Path(b))
            self.assertEqual(result['failures'], [])
            self.assertEqual(result['files'], again['files'])
            self.assertEqual(result['emitted_file_count'], 1)
            self.assertEqual((first / CLASS).read_bytes(), (second / CLASS).read_bytes())
            self.assertEqual((first / CLASS).read_text(encoding='utf8'), (GENERATED / 'classes' / CLASS).read_text(encoding='utf8'))

    def test_actual_properties_and_implicit_allocation(self):
        text = (GENERATED / 'classes' / CLASS).read_text(encoding='utf8')
        self.assertEqual([line.split(':', 1)[0][4:] for line in text.splitlines() if line.startswith('var ')], FIELDS)
        self.assertIn('const JAVA_CONSTRUCTORS := []', text)
        self.assertNotIn('func _init(', text)
        self.assertNotIn('java_constructor_', text)
        self.assertIn('source_status_entry_set_state', text)
        self.assertIn('\treturn self', text)

    def test_source_drift_is_rejected_before_emission(self):
        text = SOURCE.read_text(encoding='utf8')
        mutations = [
            ('damageMultiplier = 1f', 'damageMultiplier = 2f'),
            ('public float time;', 'public float time = 0f;'),
            ('armorOverride = -1f', 'armorOverride = 0f'),
            ('public StatusEffect effect;', 'public static StatusEffect effect;'),
            ('public float damageTime;', 'public double damageTime;'),
            ('this.time = time;', 'this.time = 0;'),
            ('this.effect = effect;\n        this.time = time;', 'this.time = time;\n        this.effect = effect;'),
            ('return this;', 'return null;'),
            ('public class StatusEntry{', 'public class StatusEntry extends Other{'),
            ('public class StatusEntry{', 'public class StatusEntry{ public StatusEntry(){}'),
            ('public class StatusEntry{', 'public class StatusEntry{ { time = 9f; }'),
            ('public class StatusEntry{', 'public class StatusEntry{ static { int x = 1; }'),
            ('public class StatusEntry{', 'public class StatusEntry{ public StatusEntry set(float time){return this;}'),
            ('public StatusEntry set(StatusEffect effect, float time)', 'public static StatusEntry set(StatusEffect effect, float time)'),
            ('public StatusEntry set(StatusEffect effect, float time)', 'public StatusEntry set(StatusEffect effect, double time)'),
        ]
        for old, new in mutations:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as temporary:
                self.assertIn(old, text)
                with self.assertRaisesRegex(ValueError, 'StatusEntry.*pinned'):
                    emit(Path(temporary), text.replace(old, new, 1))
                self.assertFalse((Path(temporary) / 'generated/classes' / CLASS).exists())

    def test_comments_and_whitespace_preserve_binding(self):
        text = SOURCE.read_text(encoding='utf8').replace('this.effect = effect;', 'this.effect /* } return null; */ = effect; // this.time = 0;')
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            first, _ = emit(Path(a))
            second, _ = emit(Path(b), text)
            self.assertEqual((first / CLASS).read_bytes(), (second / CLASS).read_bytes())

    def test_route_matches_exact_class_and_signature(self):
        java = parse_java_file(SOURCE, ROOT / 'mindustry-upstream/core/src')
        java['_source_text'] = SOURCE.read_text(encoding='utf8')
        entry = java['types'][0]
        method = entry['methods'][0]
        self.assertIn('source_status_entry_set_state', '\n'.join(_method_body_lines(java, entry, method, 7)))
        for jf, te, me in [(dict(java, path='other/StatusEntry.java'), entry, method), (java, dict(entry, name='Other'), method), (java, entry, dict(method, return_type='Object')), (java, entry, dict(method, parameters=[])), (java, entry, dict(method, name='other')), (java, entry, dict(method, modifiers=['public', 'static']))]:
            with self.subTest(path=jf['path'], method=me):
                self.assertEqual(_method_body_lines(jf, te, me, 7), ['\treturn null'])

    def test_registration_reuses_n3002_without_new_method_credit(self):
        ledger = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertTrue('N3010' in ledger, 'N3010 generated receiver integration not registered')
        item = ledger['N3010']
        self.assertEqual(item['integration_of'], 'N3002')
        self.assertEqual(item['source_method_credit'], 0)
        self.assertEqual(item['generated_fields'], FIELDS)
        self.assertEqual(item['generated_owner'], 'StatusEntry.java_method_set_0')
        self.assertEqual(item['generated_return_type'], 'StatusEntry')
        contracts = json.loads((GENERATED / 'source_api_contracts.json').read_text(encoding='utf8'))['contracts']
        self.assertEqual(contracts['SourceStatusEntryState.source_status_entry_set_state']['source_slice'], 'N3002')
        self.assertEqual(contracts['SourceStatusEntryState.source_status_entry_set_state']['return_type'], 'Dictionary')
        schemas = json.loads((GENERATED / 'source_state_schema.json').read_text(encoding='utf8'))['schemas']
        self.assertEqual(list(schemas['source_status_entry_frame']['keys']), FIELDS)

    def test_reference_graph_and_actual_generated_status_entry(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 7777))
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEntryGeneratedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        rows = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_ENTRY_GENERATED_PROOF ')]
        self.assertEqual(len(rows), 1, output)
        self.assertTrue(all(value is True for value in rows[0].values()), rows[0])


if __name__ == '__main__':
    unittest.main()
