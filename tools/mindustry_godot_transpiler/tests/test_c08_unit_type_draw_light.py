import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeDrawLightProof.gd'

PROOF_KEYS = ['positive_radius_draws', 'zero_radius_no_op', 'negative_radius_no_op', 'nan_radius_no_op_null_unit', 'args_forwarded_verbatim', 'unit_null_explodes_inside_guard', 'light_throw_after_op', 'opacity_unclamped']

EXPECTED_EXPRS = ['    public void drawLight(Unit unit){', '        if(lightRadius > 0){', '            Drawf.light(unit.x, unit.y, lightRadius, lightColor, lightOpacity);']

INPUT_SYMBOLS = ['source_unit_type_draw_light_state_input.unit_null', 'source_unit_type_draw_light_state_input.light_radius', 'source_unit_type_draw_light_state_input.unit_x', 'source_unit_type_draw_light_state_input.unit_y', 'source_unit_type_draw_light_state_input.light_color', 'source_unit_type_draw_light_state_input.light_opacity', 'source_unit_type_draw_light_state_input.light_throws', 'source_unit_type_draw_light_state_result.ops', 'source_unit_type_draw_light_state_result.light_called', 'source_unit_type_draw_light_state_result.thrown_error', 'source_unit_type_draw_light_state_result.thrown_stage']


class C08UnitTypeDrawLightTests(unittest.TestCase):
    def test_c08_unit_type_draw_light_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.drawLight(Unit)', ledger['N2950']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2950']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_draw_light_state', ledger['N2950']['godot_owner'])
        self.assertIn('/root/C08UnitTypeDrawLightProof', ledger['N2950']['runtime_proof'])
        for name in ['test_c08_unit_type_draw_light_registration', 'test_all_c08_unit_type_draw_light_input_evidence_is_exact', 'test_unit_type_draw_light_state', 'test_reference_graph_and_actual_c08_unit_type_draw_light']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2950']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_light_state'))
        self.assertTrue(ledger['N2950']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2950']['deferred_exprs']))

    def test_all_c08_unit_type_draw_light_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_light_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2950']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_draw_light_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_draw_light_state(', state)
        self.assertLess(state.index('static func source_unit_type_draw_cell_state('), state.index('static func source_unit_type_draw_light_state('))
        self.assertLess(state.index('static func source_unit_type_draw_light_state('), state.index('static func generated_create_controller_bridge_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_draw_light(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeDrawLightProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_DRAW_LIGHT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
