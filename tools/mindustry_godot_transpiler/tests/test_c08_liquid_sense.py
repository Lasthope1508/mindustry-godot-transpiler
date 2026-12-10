import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LiquidSenseProof.gd'

PROOF_KEYS = ['liquid_sense_color_bits', 'liquid_sense_id', 'liquid_sense_other_nan', 'liquid_sense_name_nan', 'liquid_sense_empty_sensor_nan', 'liquid_sense_color_exact', 'liquid_sense_returns_float', 'liquid_sense_returns_one_key_envelope']

EXPECTED_EXPRS = ['    public double sense(LAccess sensor){', '        if(sensor == LAccess.color) return color.toDoubleBits();', '        if(sensor == LAccess.id) return getLogicId();', '        return Double.NaN;', 'public class Liquid extends UnlockableContent implements Senseable{']

INPUT_SYMBOLS = ['source_liquid_sense_input.sensor', 'source_liquid_sense_input.color_double_bits', 'source_liquid_sense_input.logic_id', 'source_liquid_sense_result.sense']


class C08LiquidSenseTests(unittest.TestCase):
    def test_c08_liquid_sense_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Liquid.sense(LAccess)', ledger['N2674']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2674']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_liquid_sense_state', ledger['N2674']['godot_owner'])
        self.assertIn('/root/C08LiquidSenseProof', ledger['N2674']['runtime_proof'])
        for name in ['test_c08_liquid_sense_registration', 'test_all_c08_liquid_sense_input_evidence_is_exact', 'test_liquid_sense_state', 'test_reference_graph_and_actual_c08_liquid_sense']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2674']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_sense_state'))
        self.assertTrue(ledger['N2674']['deferred_exprs'])

    def test_all_c08_liquid_sense_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_liquid_sense_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Liquid.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2674']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_liquid_sense_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_item_get_all_ores_state'), state_text.index('static func source_liquid_sense_state'))
        self.assertLess(state_text.index('static func source_liquid_sense_state'), state_text.index('static func source_liquid_to_string_state'))
        self.assertIn('static func source_liquid_sense_state(sensor: String, color_double_bits: float, logic_id: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_liquid_sense(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LiquidSenseProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LIQUID_SENSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
