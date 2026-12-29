import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeDrawShieldProof.gd'

PROOF_KEYS = ['light_op_formula', 'vertices_circle_precision', 'lerp_clamped_and_alpha_overwritten', 'unit_null_explodes_first', 'type_null_after_vertices', 'shield_color_null_keeps_tmp', 'hit_time_negative_clamps_zero', 'fill_light_throw_op_recorded']

EXPECTED_EXPRS = ['    public void drawShield(Unit unit){', '        float alpha = unit.shieldAlpha();', '        float radius = unit.hitSize() * 1.3f;', '        Fill.light(unit.x, unit.y, Lines.circleVertices(radius), radius,', '            Color.clear,', '            Tmp.c2.set(unit.type.shieldColor(unit)).lerp(Color.white, Mathf.clamp(unit.hitTime() / 2f)).a(0.7f * alpha)']

INPUT_SYMBOLS = ['source_unit_type_draw_shield_state_input.unit_null', 'source_unit_type_draw_shield_state_input.shield_alpha', 'source_unit_type_draw_shield_state_input.hit_size', 'source_unit_type_draw_shield_state_input.unit_x', 'source_unit_type_draw_shield_state_input.unit_y', 'source_unit_type_draw_shield_state_input.type_null', 'source_unit_type_draw_shield_state_input.shield_color_null', 'source_unit_type_draw_shield_state_input.shield_color', 'source_unit_type_draw_shield_state_input.hit_time', 'source_unit_type_draw_shield_state_input.tmp_c2_prior', 'source_unit_type_draw_shield_state_input.fill_light_throws', 'source_unit_type_draw_shield_state_result.ops', 'source_unit_type_draw_shield_state_result.radius', 'source_unit_type_draw_shield_state_result.vertices', 'source_unit_type_draw_shield_state_result.color', 'source_unit_type_draw_shield_state_result.tmp_c2', 'source_unit_type_draw_shield_state_result.thrown_error', 'source_unit_type_draw_shield_state_result.thrown_stage']


class C08UnitTypeDrawShieldTests(unittest.TestCase):
    def test_c08_unit_type_draw_shield_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.drawShield(Unit)', ledger['N2957']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2957']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_draw_shield_state', ledger['N2957']['godot_owner'])
        self.assertIn('/root/C08UnitTypeDrawShieldProof', ledger['N2957']['runtime_proof'])
        for name in ['test_c08_unit_type_draw_shield_registration', 'test_all_c08_unit_type_draw_shield_input_evidence_is_exact', 'test_unit_type_draw_shield_state', 'test_reference_graph_and_actual_c08_unit_type_draw_shield']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2957']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_shield_state'))
        self.assertTrue(ledger['N2957']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2957']['deferred_exprs']))

    def test_all_c08_unit_type_draw_shield_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_shield_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2957']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_draw_shield_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_draw_shield_state(', state)
        self.assertLess(state.index('static func source_unit_type_get_regions_to_outline_state('), state.index('static func source_unit_type_draw_shield_state('))
        self.assertLess(state.index('static func source_unit_type_draw_shield_state('), state.index('static func source_unit_type_draw_shadow_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_draw_shield(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeDrawShieldProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_DRAW_SHIELD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
