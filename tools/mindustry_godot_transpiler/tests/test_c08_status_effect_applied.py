import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StatusEffectAppliedProof.gd'

PROOF_KEYS = ['status_applied_fires_fresh', 'status_applied_extend_blocked', 'status_applied_extend_allowed', 'status_applied_parent_unit', 'status_applied_parent_null', 'status_applied_position_rotation', 'status_applied_time_ignored', 'status_applied_color_kept']

EXPECTED_EXPRS = ['    public void applied(Unit unit, float time, boolean extend){', '        if(!extend || applyExtend) applyEffect.at(unit.x, unit.y, 0, applyColor, parentizeApplyEffect ? unit : null);', '    }']

INPUT_SYMBOLS = ['source_status_effect_applied_state_input.effect', 'source_status_effect_applied_state_input.unit', 'source_status_effect_applied_state_input.time', 'source_status_effect_applied_state_input.extend', 'source_status_effect_applied_state_result.ops', 'source_status_effect_applied_state_result.applied']


class C08StatusEffectAppliedTests(unittest.TestCase):
    def test_c08_status_effect_applied_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('StatusEffect.applied(Unit, float, boolean)', ledger['N2782']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2782']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_status_effect_applied_state', ledger['N2782']['godot_owner'])
        self.assertIn('/root/C08StatusEffectAppliedProof', ledger['N2782']['runtime_proof'])
        for name in ['test_c08_status_effect_applied_registration', 'test_all_c08_status_effect_applied_input_evidence_is_exact', 'test_status_effect_applied_state', 'test_reference_graph_and_actual_c08_status_effect_applied']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2782']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_applied_state'))
        self.assertTrue(ledger['N2782']['deferred_exprs'])

    def test_all_c08_status_effect_applied_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_status_effect_applied_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/StatusEffect.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2782']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_status_effect_applied_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_status_effect_applied_state(effect: Dictionary, unit: Dictionary, time: float, extend: bool) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_status_effect_reacts_with_state('),
            state.index('static func source_status_effect_applied_state('),
        )
        self.assertLess(
            state.index('static func source_status_effect_applied_state('),
            state.index('static func source_status_effect_create_icons_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_status_effect_applied(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StatusEffectAppliedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STATUS_EFFECT_APPLIED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
