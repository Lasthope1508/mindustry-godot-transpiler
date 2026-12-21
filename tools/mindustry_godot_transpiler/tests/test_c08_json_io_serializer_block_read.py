import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceJsonIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08JsonIOSerializerBlockReadProof.gd'

PROOF_KEYS = ['happy_result', 'happy_no_fallback', 'miss_fallback_result', 'miss_ops_order', 'fallback_default_empty', 'double_miss_air', 'as_string_called_twice_on_miss', 'completed_true']

EXPECTED_EXPRS = ['            public Block read(Json json, JsonValue jsonData, Class type){', '                Block block = Vars.content.getByName(ContentType.block, jsonData.asString());', '                if(block == null) block = Vars.content.getByName(ContentType.block, SaveVersion.fallback.get(jsonData.asString(), ""));', '                return block == null ? Blocks.air : block;']

INPUT_SYMBOLS = ['source_json_io_serializer_block_read_state_input.as_string', 'source_json_io_serializer_block_read_state_input.lookup_result', 'source_json_io_serializer_block_read_state_input.fallback_result', 'source_json_io_serializer_block_read_state_input.fallback_lookup_result', 'source_json_io_serializer_block_read_state_input.air_result', 'source_json_io_serializer_block_read_state_input.type', 'source_json_io_serializer_block_read_state_result.ops', 'source_json_io_serializer_block_read_state_result.result', 'source_json_io_serializer_block_read_state_result.completed', 'source_json_io_serializer_block_read_state_result.fallback_evaluated', 'source_json_io_serializer_block_read_state_result.as_string_calls']


class C08JsonIoSerializerBlockReadTests(unittest.TestCase):
    def test_c08_json_io_serializer_block_read_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('JsonIO.read(Json,JsonValue,Class)', ledger['N2869']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2869']['source_symbols'])
        self.assertIn('SourceJsonIOState.source_json_io_serializer_block_read_state', ledger['N2869']['godot_owner'])
        self.assertIn('/root/C08JsonIOSerializerBlockReadProof', ledger['N2869']['runtime_proof'])
        for name in ['test_c08_json_io_serializer_block_read_registration', 'test_all_c08_json_io_serializer_block_read_input_evidence_is_exact', 'test_json_io_serializer_block_read_state', 'test_reference_graph_and_actual_c08_json_io_serializer_block_read']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2869']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceJsonIOState.source_json_io_serializer_block_read_state'))
        self.assertTrue(ledger['N2869']['deferred_exprs'])

    def test_all_c08_json_io_serializer_block_read_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceJsonIOState.source_json_io_serializer_block_read_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/JsonIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2869']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_json_io_serializer_block_read_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_json_io_serializer_block_write_state('), state_text.index('static func source_json_io_serializer_block_read_state('))
        self.assertLess(state_text.index('static func source_json_io_serializer_block_read_state('), state_text.index('static func source_json_io_serializer_planet_write_state('))
        self.assertIn('static func source_json_io_serializer_block_read_state(as_string: Variant, lookup_result: Variant, fallback_result: Variant, fallback_lookup_result: Variant, air_result: Variant, type: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_json_io_serializer_block_read(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08JsonIOSerializerBlockReadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_JSON_IO_SERIALIZER_BLOCK_READ_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
