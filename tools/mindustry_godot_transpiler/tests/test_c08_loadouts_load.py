import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LoadoutsLoadProof.gd'

PROOF_KEYS = ['loadouts_load_four_ops_order', 'loadouts_load_base64_exact_shard', 'loadouts_load_assignments_identity', 'loadouts_load_fail_mid_partial', 'loadouts_load_fail_first', 'loadouts_load_no_fail_throws_false', 'loadouts_load_repeat', 'loadouts_load_result_shape']

EXPECTED_EXPRS = ['    public static void load(){', '        basicShard = Schematics.readBase64("bXNjaAF4nGNgZmBmZmDJS8xNZZDJKCkpKLbS16/MLy0p1UtK1XcNi/Q3cKwwyqkyYOBOSS1OLsosKMnMz2NgYGDLSUxKzSlmYIqOZWTgSs4vStUtzkgsSgFKMYIQkAAAhSEXTA==");', '        basicFoundation = Schematics.readBase64("bXNjaAF4nGNgYWBhZmDJS8xNZWBNSk3MK2bgTkktTi7KLCjJzM9jYGBgy0lMSs0pZmCKjmVk4E/OL0rVTcsvzUtJhMozghCQAACx6RHB");', '        basicNucleus = Schematics.readBase64("bXNjaAF4nA3CwQ2AIBAEwAXFjxRBA1ZkfCDcgwh3BiTG7iUzMDATZvaFYGOK7pPuLpYXa6QWarqfJAxVsGR/Um7Q+6Fgg1TauIdMvQFQgB7wAza8E4M=");', '        basicBastion = Schematics.readBase64("bXNjaAF4nGNgYWBhZmDJS8xNZWBNzMsEUtwpqcXJRZkFJZn5eQyClfmlCin5Cnn5JQqpFZnFJVwMbDmJSak5xQxM0bGMDDzJ+UWpukmJxWDVDAyMIAQkACMdFqE=");']

INPUT_SYMBOLS = ['source_loadouts_load_state_input.basic_shard', 'source_loadouts_load_state_input.basic_foundation', 'source_loadouts_load_state_input.basic_nucleus', 'source_loadouts_load_state_input.basic_bastion', 'source_loadouts_load_state_input.fail_at', 'source_loadouts_load_state_result.ops', 'source_loadouts_load_state_result.assignments', 'source_loadouts_load_state_result.throws']


class C08LoadoutsLoadTests(unittest.TestCase):
    def test_c08_loadouts_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Loadouts.load()', ledger['N2802']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2802']['source_symbols'])
        self.assertIn('SourceTechTreeState.source_loadouts_load_state', ledger['N2802']['godot_owner'])
        self.assertIn('/root/C08LoadoutsLoadProof', ledger['N2802']['runtime_proof'])
        for name in ['test_c08_loadouts_load_registration', 'test_all_c08_loadouts_load_input_evidence_is_exact', 'test_loadouts_load_state', 'test_reference_graph_and_actual_c08_loadouts_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2802']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTechTreeState.source_loadouts_load_state'))
        self.assertTrue(ledger['N2802']['deferred_exprs'])

    def test_all_c08_loadouts_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_loadouts_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/Loadouts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2802']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_loadouts_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_loadouts_load_state(basic_shard: Variant, basic_foundation: Variant, basic_nucleus: Variant, basic_bastion: Variant, fail_at: int) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_erekir_tech_tree_rebalance_bullet_state('),
            state.index('static func source_loadouts_load_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_loadouts_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LoadoutsLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOADOUTS_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
