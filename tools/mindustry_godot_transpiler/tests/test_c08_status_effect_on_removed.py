import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectOnRemovedProof.gd'

PROOF_KEYS = ['seor_ops_empty', 'seor_unit_identity', 'seor_null_unit_ok', 'seor_unit_untouched', 'seor_repeat_empty', 'seor_no_error_key', 'seor_result_is_dictionary', 'seor_ops_size_zero']

EXPECTED_EXPRS = ['    public void onRemoved(Unit unit){', '    public void trans(StatusEffect effect, TransitionHandler handler){']

INPUT_SYMBOLS = ['source_status_effect_on_removed_state_input.unit', 'source_status_effect_on_removed_state_result.ops', 'source_status_effect_on_removed_state_result.unit']


class StatusEffectOnRemovedTests(unittest.TestCase):
    def test_c08_status_effect_on_removed_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('StatusEffect.onRemoved(Unit)', ledger['N2817']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2817']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_status_effect_on_removed_state', ledger['N2817']['godot_owner'])
        self.assertIn('/root/C08StatusEffectOnRemovedProof', ledger['N2817']['runtime_proof'])
        for name in ['test_c08_status_effect_on_removed_registration', 'test_all_c08_status_effect_on_removed_input_evidence_is_exact', 'test_status_effect_on_removed_state', 'test_reference_graph_and_actual_c08_status_effect_on_removed']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2817']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_on_removed_state'))
        self.assertTrue(ledger['N2817']['deferred_exprs'])

    def test_all_c08_status_effect_on_removed_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_on_removed_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2817']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_on_removed_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_status_effect_update_state('), state_text.index('static func source_status_effect_on_removed_state('))
        self.assertLess(state_text.index('static func source_status_effect_on_removed_state('), state_text.index('static func source_status_effect_opposite_state('))
        self.assertIn('static func source_status_effect_on_removed_state(unit: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_on_removed(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectOnRemovedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_ON_REMOVED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
