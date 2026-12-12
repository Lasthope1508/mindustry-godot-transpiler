import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GenerateInputBeginProof.gd'

PROOF_KEYS = ['begin_sets_width', 'begin_sets_height', 'begin_sets_buffer', 'begin_preserves_xy', 'begin_preserves_fields', 'begin_input_not_mutated', 'begin_null_buffer', 'begin_result_size']

EXPECTED_EXPRS = ['        public void begin(int width, int height, TileProvider buffer){', '            this.buffer = buffer;', '            this.width = width;', '            this.height = height;']

INPUT_SYMBOLS = ['source_generate_input_begin_input.state', 'source_generate_input_begin_input.width', 'source_generate_input_begin_input.height', 'source_generate_input_begin_input.buffer', 'source_generate_input_begin_result.state']


class C08GenerateInputBeginTests(unittest.TestCase):
    def test_c08_generate_input_begin_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GenerateFilter.GenerateInput.begin(int, int, TileProvider)', ledger['N2728']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2728']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_generate_input_begin_state', ledger['N2728']['godot_owner'])
        self.assertIn('/root/C08GenerateInputBeginProof', ledger['N2728']['runtime_proof'])
        for name in ['test_c08_generate_input_begin_registration', 'test_all_c08_generate_input_begin_input_evidence_is_exact', 'test_generate_input_begin_state', 'test_reference_graph_and_actual_c08_generate_input_begin']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2728']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_input_begin_state'))
        self.assertTrue(ledger['N2728']['deferred_exprs'])

    def test_all_c08_generate_input_begin_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_input_begin_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/GenerateFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2728']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_generate_input_begin_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_generate_input_set_tile_state('), state_text.index('static func source_generate_input_begin_state('))
        self.assertLess(state_text.index('static func source_generate_input_begin_state('), state_text.index('static func source_generate_input_tile_state('))
        self.assertIn('static func source_generate_input_begin_state(state: Dictionary, width: int, height: int, buffer: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_generate_input_begin(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GenerateInputBeginProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GENERATE_INPUT_BEGIN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
