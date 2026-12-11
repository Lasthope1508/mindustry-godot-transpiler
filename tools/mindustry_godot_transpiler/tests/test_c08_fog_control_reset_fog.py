import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlResetFogProof.gd'

PROOF_KEYS = ['reset_fog_present_null', 'reset_fog_present_flag', 'reset_fog_absent_null', 'reset_fog_absent_flag', 'reset_fog_input_unmutated', 'reset_fog_two_keys', 'reset_fog_idempotent', 'reset_fog_empty_dict']

EXPECTED_EXPRS = ['    public void resetFog(){', '        fog = null;', 'public final class FogControl implements CustomChunk{']

INPUT_SYMBOLS = ['source_fog_control_reset_fog_input.fog', 'source_fog_control_reset_fog_input.fog_present', 'source_fog_control_reset_fog_result.fog', 'source_fog_control_reset_fog_result.fog_present']


class C08FogControlResetFogTests(unittest.TestCase):
    def test_c08_fog_control_reset_fog_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.resetFog()', ledger['N2692']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2692']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_reset_fog_state', ledger['N2692']['godot_owner'])
        self.assertIn('/root/C08FogControlResetFogProof', ledger['N2692']['runtime_proof'])
        for name in ['test_c08_fog_control_reset_fog_registration', 'test_all_c08_fog_control_reset_fog_input_evidence_is_exact', 'test_fog_control_reset_fog_state', 'test_reference_graph_and_actual_c08_fog_control_reset_fog']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2692']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_reset_fog_state'))
        self.assertTrue(ledger['N2692']['deferred_exprs'])

    def test_all_c08_fog_control_reset_fog_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_reset_fog_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2692']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_reset_fog_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_fog_control_is_visible_tile_state('), state_text.index('static func source_fog_control_reset_fog_state('))
        self.assertIn('static func source_fog_control_reset_fog_state(fog: Dictionary, fog_present: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_reset_fog(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlResetFogProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_RESET_FOG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
