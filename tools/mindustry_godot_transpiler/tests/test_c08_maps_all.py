import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsAllProof.gd'

PROOF_KEYS = ['all_returns_every_map', 'all_preserves_order', 'all_empty_stays_empty', 'all_returns_array', 'all_returns_one_key_envelope', 'all_deterministic', 'all_stateless_across_calls', 'all_result_has_maps_key']

EXPECTED_EXPRS = ['    public Seq<Map> all(){', '        return maps;', 'public class Maps{']

INPUT_SYMBOLS = ['source_maps_all_input.maps', 'source_maps_all_result.maps']


class C08MapsAllTests(unittest.TestCase):
    def test_c08_maps_all_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.all()', ledger['N2671']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2671']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_all_state', ledger['N2671']['godot_owner'])
        self.assertIn('/root/C08MapsAllProof', ledger['N2671']['runtime_proof'])
        for name in ['test_c08_maps_all_registration', 'test_all_c08_maps_all_input_evidence_is_exact', 'test_maps_all_state', 'test_reference_graph_and_actual_c08_maps_all']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2671']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_all_state'))
        self.assertTrue(ledger['N2671']['deferred_exprs'])

    def test_all_c08_maps_all_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_all_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2671']['exact_exprs'], expr)

    def test_maps_all_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_maps_get_shuffle_mode_state'), state_text.index('static func source_maps_all_state'))
        self.assertLess(state_text.index('static func source_maps_all_state'), state_text.index('static func source_maps_custom_maps_state'))
        self.assertIn('static func source_maps_all_state(maps: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_all(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsAllProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_ALL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
