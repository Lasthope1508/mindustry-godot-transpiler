import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectHandleOppositeProof.gd'

PROOF_KEYS = ['sh_opposites_added', 'sh_no_dup_add', 'sh_handler_stored', 'sh_handler_overwrite', 'sh_transition_no_reset', 'sh_boundary_reset', 'sh_below_reset', 'sh_zero_time_reset']

EXPECTED_EXPRS = ['    protected void handleOpposite(StatusEffect other){', '        opposites.add(other);', '        trans(other, (unit, result, time) -> {', '            result.time -= time * 0.5f;', '            if(result.time <= 0f){', '                result.time = time;', '                result.effect = other;']

INPUT_SYMBOLS = ['source_status_effect_handle_opposite_state_input.self_effect', 'source_status_effect_handle_opposite_state_input.other', 'source_status_effect_handle_opposite_state_input.opposites', 'source_status_effect_handle_opposite_state_input.transitions', 'source_status_effect_handle_opposite_state_input.result_time', 'source_status_effect_handle_opposite_state_input.time', 'source_status_effect_handle_opposite_state_result.opposites', 'source_status_effect_handle_opposite_state_result.transitions', 'source_status_effect_handle_opposite_state_result.ops', 'source_status_effect_handle_opposite_state_result.transition_time', 'source_status_effect_handle_opposite_state_result.transition_effect', 'source_status_effect_handle_opposite_state_result.transition_reset']


class StatusEffectHandleOppositeTests(unittest.TestCase):
    def test_c08_status_effect_handle_opposite_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('StatusEffect.handleOpposite(StatusEffect)', ledger['N2816']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2816']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_status_effect_handle_opposite_state', ledger['N2816']['godot_owner'])
        self.assertIn('/root/C08StatusEffectHandleOppositeProof', ledger['N2816']['runtime_proof'])
        for name in ['test_c08_status_effect_handle_opposite_registration', 'test_all_c08_status_effect_handle_opposite_input_evidence_is_exact', 'test_status_effect_handle_opposite_state', 'test_reference_graph_and_actual_c08_status_effect_handle_opposite']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2816']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_handle_opposite_state'))
        self.assertTrue(ledger['N2816']['deferred_exprs'])

    def test_all_c08_status_effect_handle_opposite_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_handle_opposite_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2816']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_handle_opposite_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_status_effect_opposite_state('), state_text.index('static func source_status_effect_handle_opposite_state('))
        self.assertLess(state_text.index('static func source_status_effect_handle_opposite_state('), state_text.index('static func source_unlockable_content_show_unlock_state('))
        self.assertIn('static func source_status_effect_handle_opposite_state(self_effect: Variant, other: Variant, opposites: Array, transitions: Dictionary, result_time: float, time: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_handle_opposite(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectHandleOppositeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_HANDLE_OPPOSITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
