import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GenerateInputSetProof.gd'

PROOF_KEYS = ['xy_set', 'block_floor_not_swapped', 'overlay_set', 'packed_data_set', 'width_height_preserved', 'buffer_preserved', 'null_block_allowed', 'input_state_not_mutated']

EXPECTED_EXPRS = ['        public void set(int x, int y, Block block, Block floor, Block overlay, long packedData){', '            this.floor = floor;', '            this.block = block;', '            this.overlay = overlay;', '            this.x = x;', '            this.y = y;', '            this.packedData = packedData;', '        public int x, y, width, height;', '        public Block floor, block, overlay;', '        public long packedData;', '    public static class GenerateInput{']

INPUT_SYMBOLS = ['source_generate_input_set_input.state', 'source_generate_input_set_input.x', 'source_generate_input_set_input.y', 'source_generate_input_set_input.block', 'source_generate_input_set_input.floor', 'source_generate_input_set_input.overlay', 'source_generate_input_set_input.packed_data', 'source_generate_input_set_result.state']


class C08GenerateInputSetTests(unittest.TestCase):
    def test_c08_generate_input_set_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GenerateFilter.GenerateInput.set(int, int, Block, Block, Block, long)', ledger['N2719']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2719']['source_symbols'])
        self.assertIn('SourceGenerateFilterState.source_generate_input_set_state', ledger['N2719']['godot_owner'])
        self.assertIn('/root/C08GenerateInputSetProof', ledger['N2719']['runtime_proof'])
        for name in ['test_c08_generate_input_set_registration', 'test_all_c08_generate_input_set_input_evidence_is_exact', 'test_generate_input_set_state', 'test_reference_graph_and_actual_c08_generate_input_set']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2719']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_input_set_state'))
        self.assertTrue(ledger['N2719']['deferred_exprs'])

    def test_all_c08_generate_input_set_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_input_set_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/GenerateFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2719']['exact_exprs'], expr)

    def test_generate_input_set_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_generate_input_set_state('), state_text.index('static func source_generate_input_tile_state('))
        self.assertIn('static func source_generate_input_set_state(state: Dictionary, x: int, y: int, block: Variant, floor: Variant, overlay: Variant, packed_data: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_generate_input_set(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GenerateInputSetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GENERATE_INPUT_SET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
