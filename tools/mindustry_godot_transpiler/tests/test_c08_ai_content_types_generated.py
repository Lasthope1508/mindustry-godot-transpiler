import json
import shutil
import socket
import subprocess
import tempfile
import unittest
from pathlib import Path

from mindustry_port.emitter import _method_body_lines, _script_text, emit_gdscript_classes

ROOT = Path(__file__).resolve().parents[3]
GENERATED = ROOT / 'godot-mindustry/src/generated'
ROWS = [('UnitCommand', 'unit_command', 3, 'unitCommand'), ('UnitStance', 'unit_stance', 5, 'unitStance')]
PROOF_KEYS = ['command_exact_value', 'stance_exact_value', 'command_is_string', 'stance_is_string', 'canonical_helper_agreement', 'repeat_calls', 'sibling_values_distinct', 'fresh_instances_agree']


def emit_pinned(root):
    source = root / 'sources'
    for cls, _, _, _ in ROWS:
        path = source / 'mindustry/ai' / (cls + '.java')
        path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / 'mindustry-upstream/core/src/mindustry/ai' / (cls + '.java'), path)
    output = root / 'generated/classes'
    result = emit_gdscript_classes(source, output)
    return output, result


class C08AiContentTypesGeneratedTests(unittest.TestCase):
    def test_checked_in_wrappers_delegate_to_existing_helpers(self):
        for cls, suffix, index, _ in ROWS:
            with self.subTest(cls=cls):
                text = (GENERATED / 'classes/mindustry/ai' / (cls + '.gd')).read_text(encoding='utf8')
                expected = '\treturn source_' + suffix + '_state.source_' + suffix + '_get_content_type_state()["content_type"]'
                self.assertIn('func java_method_getContentType_' + str(index) + '(_args: Array = []) -> Variant:\n' + expected, text)
                self.assertIn('const source_' + suffix + '_state := preload("res://src/game/Source' + cls + 'State.gd")', text)

    def test_complete_pinned_regeneration_is_deterministic_and_matches_checked_in(self):
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            a, ra = emit_pinned(Path(first))
            b, rb = emit_pinned(Path(second))
            self.assertEqual(ra['emitted_file_count'], 2)
            self.assertEqual(ra['failures'], [])
            self.assertEqual(ra['files'], rb['files'])
            for cls, _, _, _ in ROWS:
                rel = Path('mindustry/ai') / (cls + '.gd')
                self.assertEqual((a / rel).read_bytes(), (b / rel).read_bytes())
                self.assertEqual((a / rel).read_text(encoding='utf8'), (GENERATED / 'classes' / rel).read_text(encoding='utf8'))

    def test_emitter_routes_exact_no_parameter_signatures(self):
        for cls, suffix, _, _ in ROWS:
            with self.subTest(cls=cls):
                actual = _method_body_lines({'path': 'mindustry/ai/' + cls + '.java'}, {'name': cls}, {'name': 'getContentType', 'parameters': [], 'return_type': 'ContentType'}, 0)
                self.assertEqual(actual, ['\treturn source_' + suffix + '_state.source_' + suffix + '_get_content_type_state()["content_type"]'])

    def test_exact_route_guards_preserve_other_paths_classes_and_overloads(self):
        for cls, suffix, _, _ in ROWS:
            java = {'path': 'mindustry/ai/' + cls + '.java'}
            entry = {'name': cls}
            method = {'name': 'getContentType', 'parameters': [], 'return_type': 'ContentType'}
            cases = [(dict(java, path='mindustry/other/' + cls + '.java'), entry, method), (java, {'name': 'Other'}, method), (java, entry, dict(method, parameters=[{'name': 'id', 'type': 'int'}])), (java, entry, dict(method, name='localized')), (java, entry, dict(method, return_type='String'))]
            for jf, te, me in cases:
                with self.subTest(cls=cls, java=jf, entry=te, method=me):
                    self.assertEqual(_method_body_lines(jf, te, me, 0), ['\treturn null'])
            for jf, te in [(dict(java, path='mindustry/other/' + cls + '.java'), entry), (java, {'name': 'Other'})]:
                minimal = dict(jf, package='mindustry.ai')
                self.assertNotIn('Source' + cls + 'State.gd', _script_text(minimal, te))
        self.assertEqual(_method_body_lines({'path': 'mindustry/world/Block.java'}, {'name': 'Block'}, {'name': 'getContentType', 'parameters': [], 'return_type': 'ContentType'}, 0), ['\treturn source_block_metadata_state.content_type_state()'])

    def test_public_emitter_uses_parsed_index_for_minimal_source(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            for cls, _, _, enum in ROWS:
                path = root / 'sources/mindustry/ai' / (cls + '.java')
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text('package mindustry.ai;\npublic class ' + cls + '{\n public ContentType getContentType(){ return ContentType.' + enum + '; }\n}\n', encoding='utf8')
            out = root / 'generated/classes'
            emit_gdscript_classes(root / 'sources', out)
            for cls, suffix, _, _ in ROWS:
                text = (out / 'mindustry/ai' / (cls + '.gd')).read_text(encoding='utf8')
                self.assertIn('func java_method_getContentType_0(_args: Array = []) -> Variant:\n\treturn source_' + suffix + '_state.source_' + suffix + '_get_content_type_state()["content_type"]', text)

    def test_generated_metadata_reuses_n3007_without_new_method_credit(self):
        ledger = json.loads((GENERATED / 'source_slice_ledger.json').read_text(encoding='utf8'))['slices']
        symbols = json.loads((GENERATED / 'source_symbol_registry.json').read_text(encoding='utf8'))['symbols']
        contracts = json.loads((GENERATED / 'source_api_contracts.json').read_text(encoding='utf8'))['contracts']
        self.assertTrue('N3008' in ledger, 'Generated delegate integration is unregistered')
        entry = ledger['N3008']
        self.assertEqual(entry['integration_of'], 'N3007')
        self.assertEqual(entry['source_method_credit'], 0)
        self.assertEqual(entry['generated_return_type'], 'String')
        self.assertEqual(entry['generated_owner'].split('; '), [cls + '.java_method_getContentType_' + str(index) for cls, _, index, _ in ROWS])
        for cls, suffix, index, enum in ROWS:
            symbol = 'source_' + suffix + '_get_content_type.generated_delegate'
            self.assertIn(symbol, entry['source_symbols'])
            value = symbols[symbol]
            canonical = 'Source' + cls + 'State.source_' + suffix + '_get_content_type_state'
            self.assertEqual(value['godot_owner'], canonical)
            self.assertEqual(value['generated_owner'], cls + '.java_method_getContentType_' + str(index))
            self.assertEqual(value['generated_return_type'], 'String')
            self.assertEqual(value['java_expr'], 'return ContentType.' + enum + ';')
            self.assertEqual(contracts[canonical]['source_slice'], 'N3007')
            self.assertEqual(contracts[canonical]['return_type'], 'Dictionary')
            self.assertEqual(contracts[canonical]['params'], [])

    def test_reference_graph_and_actual_generated_ai_content_types(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot, 'Actual Godot executable required')
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 7777))
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AiContentTypesGeneratedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        values = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_AI_CONTENT_TYPES_GENERATED_PROOF ')]
        self.assertEqual(len(values), 1, output)
        self.assertTrue(values[0]['matches'], values[0])
        for key in PROOF_KEYS:
            self.assertTrue(values[0][key], values[0])


if __name__ == '__main__':
    unittest.main()
