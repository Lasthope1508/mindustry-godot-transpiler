import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsRotateProof.gd'

PROOF_KEYS = ['schematics_rotate_zero_identity', 'schematics_rotate_positive_chain', 'schematics_rotate_negative_sign', 'schematics_rotate_abs_count', 'schematics_rotate_int_min_no_loop', 'schematics_rotate_final_identity', 'schematics_rotate_ops_order', 'schematics_rotate_keys']

EXPECTED_EXPRS = ['    public static Schematic rotate(Schematic input, int times){', '        if(times == 0) return input;', '', '        boolean sign = times > 0;', '        for(int i = 0; i < Math.abs(times); i++){', '            input = rotated(input, sign);', '        }', '        return input;']

INPUT_SYMBOLS = ['source_schematics_rotate_state_input.input', 'source_schematics_rotate_state_input.times', 'source_schematics_rotate_state_input.rotated_results', 'source_schematics_rotate_state_result.schematic', 'source_schematics_rotate_state_result.ops', 'source_schematics_rotate_state_result.sign', 'source_schematics_rotate_state_result.rotations']


class C08SchematicsRotateTests(unittest.TestCase):
    def test_c08_schematics_rotate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.rotate(Schematic, int)', ledger['N2826']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2826']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_rotate_state', ledger['N2826']['godot_owner'])
        self.assertIn('/root/C08SchematicsRotateProof', ledger['N2826']['runtime_proof'])
        for name in ['test_c08_schematics_rotate_registration', 'test_all_c08_schematics_rotate_input_evidence_is_exact', 'test_schematics_rotate_state', 'test_reference_graph_and_actual_c08_schematics_rotate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2826']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_rotate_state'))
        self.assertTrue(ledger['N2826']['deferred_exprs'])

    def test_all_c08_schematics_rotate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_rotate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2826']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_rotate_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_rotate_state(input: Variant, times: int, rotated_results: Array) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_schematics_map_config_state("),
            state.index("static func source_schematics_rotate_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_rotate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsRotateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_ROTATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
