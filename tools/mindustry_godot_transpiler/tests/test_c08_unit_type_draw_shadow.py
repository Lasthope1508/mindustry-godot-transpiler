import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeDrawShadowProof.gd'

PROOF_KEYS = ['e_formula_clamped', 'dest_snap_when_negative_alpha', 'approach_delta_toward_dest', 'floor_null_keeps_alpha', 'can_shadow_false_dest_zero', 'color_alpha_pal_shadow', 'rect_throw_skips_reset', 'unit_null_explodes_elevation']

EXPECTED_EXPRS = ['    public void drawShadow(Unit unit){', '        float e = Mathf.clamp(unit.elevation, shadowElevation, 1f) * shadowElevationScl * (1f - unit.drownTime);', '        float x = unit.x + shadowTX * e, y = unit.y + shadowTY * e;', '        Floor floor = world.floorWorld(x, y);', '        float dest = floor.canShadow ? 1f : 0f;', '        unit.shadowAlpha = unit.shadowAlpha < 0 ? dest : Mathf.approachDelta(unit.shadowAlpha, dest, 0.11f);', '        Draw.color(Pal.shadow, Pal.shadow.a * unit.shadowAlpha);', '        Draw.rect(shadowRegion, unit.x + shadowTX * e, unit.y + shadowTY * e, unit.rotation - 90);']

INPUT_SYMBOLS = ['source_unit_type_draw_shadow_state_input.unit_null', 'source_unit_type_draw_shadow_state_input.elevation', 'source_unit_type_draw_shadow_state_input.shadow_elevation', 'source_unit_type_draw_shadow_state_input.shadow_elevation_scl', 'source_unit_type_draw_shadow_state_input.drown_time', 'source_unit_type_draw_shadow_state_input.unit_x', 'source_unit_type_draw_shadow_state_input.unit_y', 'source_unit_type_draw_shadow_state_input.floor_null', 'source_unit_type_draw_shadow_state_input.floor_can_shadow', 'source_unit_type_draw_shadow_state_input.shadow_alpha', 'source_unit_type_draw_shadow_state_input.time_delta', 'source_unit_type_draw_shadow_state_input.shadow_region', 'source_unit_type_draw_shadow_state_input.unit_rotation', 'source_unit_type_draw_shadow_state_input.rect_throws', 'source_unit_type_draw_shadow_state_result.ops', 'source_unit_type_draw_shadow_state_result.e', 'source_unit_type_draw_shadow_state_result.x', 'source_unit_type_draw_shadow_state_result.y', 'source_unit_type_draw_shadow_state_result.dest', 'source_unit_type_draw_shadow_state_result.shadow_alpha', 'source_unit_type_draw_shadow_state_result.color_alpha', 'source_unit_type_draw_shadow_state_result.rect_angle', 'source_unit_type_draw_shadow_state_result.reset_called', 'source_unit_type_draw_shadow_state_result.thrown_error', 'source_unit_type_draw_shadow_state_result.thrown_stage']


class C08UnitTypeDrawShadowTests(unittest.TestCase):
    def test_c08_unit_type_draw_shadow_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.drawShadow(Unit)', ledger['N2957']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2957']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_draw_shadow_state', ledger['N2957']['godot_owner'])
        self.assertIn('/root/C08UnitTypeDrawShadowProof', ledger['N2957']['runtime_proof'])
        for name in ['test_c08_unit_type_draw_shadow_registration', 'test_all_c08_unit_type_draw_shadow_input_evidence_is_exact', 'test_unit_type_draw_shadow_state', 'test_reference_graph_and_actual_c08_unit_type_draw_shadow']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2957']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_shadow_state'))
        self.assertTrue(ledger['N2957']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2957']['deferred_exprs']))

    def test_all_c08_unit_type_draw_shadow_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_shadow_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2957']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_draw_shadow_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_draw_shadow_state(', state)
        self.assertLess(state.index('static func source_unit_type_draw_shield_state('), state.index('static func source_unit_type_draw_shadow_state('))
        self.assertLess(state.index('static func source_unit_type_draw_shadow_state('), state.index('static func source_unit_type_draw_soft_shadow_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_draw_shadow(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeDrawShadowProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_DRAW_SHADOW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
