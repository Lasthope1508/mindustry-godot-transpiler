import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FogControlShouldWriteProof.gd'

PROOF_KEYS = ['should_write_all_true', 'should_write_fog_off', 'should_write_static_off', 'should_write_fog_null', 'should_write_only_fog', 'should_write_only_static', 'should_write_only_present', 'should_write_all_off']

EXPECTED_EXPRS = ['    public boolean shouldWrite(){', '        return state.rules.fog && state.rules.staticFog && fog != null;', 'public final class FogControl implements CustomChunk{']

INPUT_SYMBOLS = ['source_fog_control_should_write_input.rules_fog', 'source_fog_control_should_write_input.rules_static_fog', 'source_fog_control_should_write_input.fog_present', 'source_fog_control_should_write_result.should_write']


class C08FogControlShouldWriteTests(unittest.TestCase):
    def test_c08_fog_control_should_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FogControl.shouldWrite()', ledger['N2692']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2692']['source_symbols'])
        self.assertIn('SourceGameState.source_fog_control_should_write_state', ledger['N2692']['godot_owner'])
        self.assertIn('/root/C08FogControlShouldWriteProof', ledger['N2692']['runtime_proof'])
        for name in ['test_c08_fog_control_should_write_registration', 'test_all_c08_fog_control_should_write_input_evidence_is_exact', 'test_fog_control_should_write_state', 'test_reference_graph_and_actual_c08_fog_control_should_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2692']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_should_write_state'))
        self.assertTrue(ledger['N2692']['deferred_exprs'])

    def test_all_c08_fog_control_should_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_fog_control_should_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/FogControl.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2692']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_fog_control_should_write_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_fog_control_reset_fog_state('), state_text.index('static func source_fog_control_should_write_state('))
        self.assertIn('static func source_fog_control_should_write_state(rules_fog: bool, rules_static_fog: bool, fog_present: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_fog_control_should_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FogControlShouldWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FOG_CONTROL_SHOULD_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
