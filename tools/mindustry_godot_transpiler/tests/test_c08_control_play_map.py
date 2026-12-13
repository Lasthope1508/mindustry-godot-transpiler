import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameHeadlessState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ControlPlayMapProof.gd'

PROOF_KEYS = ['control_play_map_delegate', 'control_play_map_map_identity', 'control_play_map_rules_identity', 'control_play_map_playtest_false', 'control_play_map_null_map', 'control_play_map_null_rules', 'control_play_map_shape', 'control_play_map_playtest_bool']

EXPECTED_EXPRS = ['    public void playMap(Map map, Rules rules){', '        playMap(map, rules, false);']

INPUT_SYMBOLS = ['source_control_play_map_input.map', 'source_control_play_map_input.rules', 'source_control_play_map_result.delegate', 'source_control_play_map_result.map', 'source_control_play_map_result.rules', 'source_control_play_map_result.playtest']


class C08ControlPlayMapTests(unittest.TestCase):
    def test_c08_control_play_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Control.playMap(Map, Rules)', ledger['N2737']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2737']['source_symbols'])
        self.assertIn('SourceGameHeadlessState.source_control_play_map_state', ledger['N2737']['godot_owner'])
        self.assertIn('/root/C08ControlPlayMapProof', ledger['N2737']['runtime_proof'])
        for name in ['test_c08_control_play_map_registration', 'test_all_c08_control_play_map_input_evidence_is_exact', 'test_control_play_map_state', 'test_reference_graph_and_actual_c08_control_play_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2737']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_map_state'))
        self.assertTrue(ledger['N2737']['deferred_exprs'])

    def test_all_c08_control_play_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameHeadlessState.source_control_play_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Control.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2737']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_control_play_map_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_control_play_map_state('), state_text.index('static func source_control_play_sector_single_state('))
        self.assertIn('static func source_control_play_map_state(map: Variant, rules: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_control_play_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ControlPlayMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTROL_PLAY_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
