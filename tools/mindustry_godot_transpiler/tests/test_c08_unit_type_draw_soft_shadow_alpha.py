import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeDrawSoftShadowAlphaProof.gd'

PROOF_KEYS = ['xy_rotation_alpha_forwarded', 'alpha_above_one_unclamped', 'alpha_negative_unclamped', 'rotation_not_minus_90', 'alpha_not_scaled_point_four', 'unit_null_throws_at_x', 'unit_null_alpha_not_read', 'delegate_throw_after_forward']

EXPECTED_EXPRS = ['    public void drawSoftShadow(Unit unit, float alpha){', '        drawSoftShadow(unit.x, unit.y, unit.rotation, alpha);']

INPUT_SYMBOLS = ['source_unit_type_draw_soft_shadow_alpha_state_input.unit_null', 'source_unit_type_draw_soft_shadow_alpha_state_input.unit_x', 'source_unit_type_draw_soft_shadow_alpha_state_input.unit_y', 'source_unit_type_draw_soft_shadow_alpha_state_input.unit_rotation', 'source_unit_type_draw_soft_shadow_alpha_state_input.alpha', 'source_unit_type_draw_soft_shadow_alpha_state_input.delegate_throws', 'source_unit_type_draw_soft_shadow_alpha_state_result.ops', 'source_unit_type_draw_soft_shadow_alpha_state_result.alpha_forwarded', 'source_unit_type_draw_soft_shadow_alpha_state_result.rotation_forwarded', 'source_unit_type_draw_soft_shadow_alpha_state_result.thrown_error', 'source_unit_type_draw_soft_shadow_alpha_state_result.thrown_stage']


class C08UnitTypeDrawSoftShadowAlphaTests(unittest.TestCase):
    def test_c08_unit_type_draw_soft_shadow_alpha_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.drawSoftShadow(Unit,float)', ledger['N2921']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2921']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_draw_soft_shadow_alpha_state', ledger['N2921']['godot_owner'])
        self.assertIn('/root/C08UnitTypeDrawSoftShadowAlphaProof', ledger['N2921']['runtime_proof'])
        for name in ['test_c08_unit_type_draw_soft_shadow_alpha_registration', 'test_all_c08_unit_type_draw_soft_shadow_alpha_input_evidence_is_exact', 'test_unit_type_draw_soft_shadow_alpha_state', 'test_reference_graph_and_actual_c08_unit_type_draw_soft_shadow_alpha']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2921']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_soft_shadow_alpha_state'))
        self.assertTrue(ledger['N2921']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2921']['deferred_exprs']))

    def test_all_c08_unit_type_draw_soft_shadow_alpha_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_soft_shadow_alpha_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2921']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_draw_soft_shadow_alpha_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_draw_soft_shadow_alpha_state(', state)
        self.assertLess(state.index('static func source_unit_type_draw_soft_shadow_state('), state.index('static func source_unit_type_draw_soft_shadow_alpha_state('))
        self.assertLess(state.index('static func source_unit_type_draw_soft_shadow_alpha_state('), state.index('static func generated_create_controller_bridge_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_draw_soft_shadow_alpha(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeDrawSoftShadowAlphaProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_DRAW_SOFT_SHADOW_ALPHA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
