import json
import shutil
import socket
import subprocess
import tempfile
import unittest
from pathlib import Path

from mindustry_port.emitter import emit_gdscript_classes

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
CLASS = Path('mindustry/entities/EntityGroup.gd')
SOURCE = ROOT / 'mindustry-upstream/core/src/mindustry/entities/EntityGroup.java'
FLAGS = {'typed_static_entrypoints', 'initial_zero', 'first_id_and_increment', 'primitive_return', 'aliases_share_counter', 'check_then_next', 'lower_equal_preserve', 'threshold_minus_one', 'threshold_resets', 'max_resets', 'min_increment', 'negative_increment', 'overflow_before_max', 'negative_check', 'check_max_minus_one_then_reset', 'derived_shares_base', 'base_after_derived', 'metadata_unchanged', 'counter_restored', 'registry_valid', 'one_headquarter_per_ssot', 'matches'}


def emit(root, text=None, relative='mindustry/entities/EntityGroup.java'):
    source = root / 'source' / relative
    source.parent.mkdir(parents=True)
    source.write_text(SOURCE.read_text(encoding='utf8') if text is None else text, encoding='utf8')
    output = root / 'classes'
    return output, emit_gdscript_classes(root / 'source', output)


class C08EntityGroupGeneratedStaticIdTests(unittest.TestCase):
    def test_pinned_regeneration_is_deterministic_and_matches_checked_in(self):
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            first, result = emit(Path(a))
            second, again = emit(Path(b))
            self.assertEqual(result['failures'], [])
            self.assertEqual(result['files'], again['files'])
            self.assertEqual((first / CLASS).read_bytes(), (second / CLASS).read_bytes())
            self.assertEqual((first / CLASS).read_text(encoding='utf8'), (GENERATED / 'classes' / CLASS).read_text(encoding='utf8'))

    def test_actual_class_static_authority_and_typed_entrypoints(self):
        text = (GENERATED / 'classes' / CLASS).read_text(encoding='utf8')
        self.assertIn('static var lastId: int = 0', text)
        self.assertIn('static func java_method_nextId_0(_args: Array = []) -> int:', text)
        self.assertIn('static func java_method_checkNextId_1(_args: Array = []) -> void:', text)
        self.assertEqual(text.count('static var lastId:'), 1)
        self.assertNotIn('\nvar lastId', text)
        self.assertNotIn('func _init(', text)
        self.assertNotIn('self.', text)
        self.assertEqual(text.count('load("res://src/generated/classes/mindustry/entities/EntityGroup.gd")'), 2)
        self.assertIn('source_entity_group_next_id_state(frame)', text)
        self.assertIn('source_entity_group_check_next_id_state(frame, _args[0])', text)
        self.assertEqual(text.count('base_script.lastId = frame["lastId"]'), 2)
        self.assertNotIn('static var frame', text)

    def test_unrelated_metadata_and_instance_stubs_are_preserved(self):
        text = (GENERATED / 'classes' / CLASS).read_text(encoding='utf8')
        values = {line.split(' := ', 1)[0][6:]: json.loads(line.split(' := ', 1)[1]) for line in text.splitlines() if line.startswith('const JAVA_')}
        self.assertEqual([len(c['parameters']) for c in values['JAVA_CONSTRUCTORS']], [3, 4])
        self.assertEqual(values['JAVA_METHODS'][0]['modifiers'], ['public', 'static'])
        self.assertEqual(values['JAVA_METHODS'][1]['return_type'], '')
        self.assertIn('func java_method_checkIDCollisions_2(_args: Array = []) -> Variant:\n\treturn null', text)
        self.assertNotIn('static func java_method_checkIDCollisions', text)

    def test_source_drift_is_rejected_before_emission(self):
        text = SOURCE.read_text(encoding='utf8')
        changes = [('private static int lastId = 0;', 'private static int lastId = 1;'), ('private static int lastId', 'private int lastId'), ('public static int nextId()', 'public int nextId()'), ('Integer.MAX_VALUE - 2', 'Integer.MAX_VALUE - 1'), ('return lastId++;', 'return ++lastId;'), ('id + 1', 'id + 2'), ('public static void checkNextId(int id)', 'public static int checkNextId(int id)'), ('public static void checkNextId(int id)', 'public static void checkNextId(long id)'), ('public class EntityGroup<T extends Entityc> implements Iterable<T>{', 'public class EntityGroup<T extends Entityc> implements Iterable<T>{ static { lastId = 9; }')]
        for old, new in changes:
            with self.subTest(change=new), tempfile.TemporaryDirectory() as temporary:
                self.assertIn(old, text)
                with self.assertRaisesRegex(ValueError, 'EntityGroup.*pinned'):
                    emit(Path(temporary), text.replace(old, new, 1))
                self.assertFalse((Path(temporary) / 'classes' / CLASS).exists())

    def test_comments_whitespace_and_exact_path_class_selection(self):
        text = SOURCE.read_text(encoding='utf8')
        modified = text.replace('return lastId++;', 'return /* } lastId = 9; */ lastId ++; // harmless comment')
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            first, _ = emit(Path(a))
            second, _ = emit(Path(b), modified)
            self.assertEqual((first / CLASS).read_bytes(), (second / CLASS).read_bytes())
        with tempfile.TemporaryDirectory() as temporary:
            output, _ = emit(Path(temporary), relative='other/EntityGroup.java')
            self.assertNotIn('static var lastId', (output / CLASS).read_text(encoding='utf8'))
        with tempfile.TemporaryDirectory() as temporary:
            output, _ = emit(Path(temporary), text.replace('EntityGroup', 'OtherGroup'))
            self.assertNotIn('static var lastId', (output / 'mindustry/entities/OtherGroup.gd').read_text(encoding='utf8'))

    def test_generated_registration_reuses_n3006_without_extra_method_credit(self):
        ledger = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        self.assertTrue('N3011' in ledger, 'Generated EntityGroup static integration not registered')
        self.assertEqual(ledger['N3011']['integration_of'], 'N3006')
        self.assertEqual(ledger['N3011']['source_method_credit'], 0)
        self.assertEqual(ledger['N3011']['generated_fields'], ['lastId'])
        self.assertEqual(ledger['N3011']['generated_owners'], ['EntityGroup.java_method_nextId_0', 'EntityGroup.java_method_checkNextId_1'])
        contracts = json.loads((GENERATED / 'source_api_contracts.json').read_text(encoding='utf8'))['contracts']
        self.assertEqual(contracts['SourceEntityGroupState.source_entity_group_next_id_state']['source_slice'], 'N3006')
        self.assertEqual(contracts['SourceEntityGroupState.source_entity_group_check_next_id_state']['return_type'], 'void')

    def test_reference_graph_and_actual_generated_static_id(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 7777))
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08EntityGroupGeneratedStaticIdProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        rows = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ENTITY_GROUP_GENERATED_STATIC_ID_PROOF ')]
        self.assertEqual(len(rows), 1, output)
        self.assertEqual(set(rows[0]), FLAGS)
        self.assertTrue(all(value is True for value in rows[0].values()), rows[0])


if __name__ == '__main__':
    unittest.main()
