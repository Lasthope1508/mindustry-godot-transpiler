import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeCellColorProof.gd'

PROOF_KEYS = ['full_health_team_color', 'zero_health_half_absin', 'clamp_above_one', 'clamp_below_zero', 'scl_floor_and_scale', 'absin_time_variation', 'alpha_lerp', 'nan_healthf_propagates']

EXPECTED_EXPRS = ['    public Color cellColor(Unit unit){', '        float f = Mathf.clamp(unit.healthf());', '        return Tmp.c1.set(Color.black).lerp(unit.team.color, f + Mathf.absin(Time.time, Math.max(f * 5f, 1f), 1f - f));']

INPUT_SYMBOLS = ['source_unit_type_cell_color_state_input.healthf', 'source_unit_type_cell_color_state_input.team_color', 'source_unit_type_cell_color_state_input.time', 'source_unit_type_cell_color_state_result.color', 'source_unit_type_cell_color_state_result.f', 'source_unit_type_cell_color_state_result.amount', 'source_unit_type_cell_color_state_result.scl']


class C08UnitTypeCellColorTests(unittest.TestCase):
    def test_c08_unit_type_cell_color_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.cellColor(Unit)', ledger['N2842']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2842']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_cell_color_state', ledger['N2842']['godot_owner'])
        self.assertIn('/root/C08UnitTypeCellColorProof', ledger['N2842']['runtime_proof'])
        for name in ['test_c08_unit_type_cell_color_registration', 'test_all_c08_unit_type_cell_color_input_evidence_is_exact', 'test_unit_type_cell_color_state', 'test_reference_graph_and_actual_c08_unit_type_cell_color']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2842']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_cell_color_state'))
        self.assertTrue(ledger['N2842']['deferred_exprs'])

    def test_all_c08_unit_type_cell_color_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_cell_color_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2842']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_cell_color_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_cell_color_state(', state)
        self.assertLess(state.index('static func source_unit_type_apply_color_state('), state.index('static func source_unit_type_cell_color_state('))
        self.assertLess(state.index('static func source_unit_type_cell_color_state('), state.index('static func generated_create_controller_bridge_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_cell_color(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeCellColorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_CELL_COLOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
