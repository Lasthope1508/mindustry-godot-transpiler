import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeDrawTrailProof.gd'

PROOF_KEYS = ['creates_trail_when_absent', 'existing_trail_not_recreated', 'team_color_fallback', 'explicit_color_skips_team', 'team_null_explodes_after_create', 'width_formula_elevation', 'width_no_elevation_factor_one', 'unit_null_explodes']

EXPECTED_EXPRS = ['    public void drawTrail(Unit unit){', '        if(unit.trail == null){', '            unit.trail = new Trail(trailLength);', '        Trail trail = unit.trail;', '        trail.draw(trailColor == null ? unit.team.color : trailColor, (engineSize + Mathf.absin(Time.time, 2f, engineSize / 4f) * (useEngineElevation ? unit.elevation : 1f)) * trailScl);']

INPUT_SYMBOLS = ['source_unit_type_draw_trail_state_input.unit_null', 'source_unit_type_draw_trail_state_input.trail_present', 'source_unit_type_draw_trail_state_input.trail_length', 'source_unit_type_draw_trail_state_input.trail_color', 'source_unit_type_draw_trail_state_input.team_null', 'source_unit_type_draw_trail_state_input.team_color', 'source_unit_type_draw_trail_state_input.engine_size', 'source_unit_type_draw_trail_state_input.time', 'source_unit_type_draw_trail_state_input.use_engine_elevation', 'source_unit_type_draw_trail_state_input.unit_elevation', 'source_unit_type_draw_trail_state_input.trail_scl', 'source_unit_type_draw_trail_state_input.draw_throws', 'source_unit_type_draw_trail_state_result.ops', 'source_unit_type_draw_trail_state_result.trail_created', 'source_unit_type_draw_trail_state_result.color_used', 'source_unit_type_draw_trail_state_result.width', 'source_unit_type_draw_trail_state_result.thrown_error', 'source_unit_type_draw_trail_state_result.thrown_stage']


class C08UnitTypeDrawTrailTests(unittest.TestCase):
    def test_c08_unit_type_draw_trail_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.drawTrail(Unit)', ledger['N2950']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2950']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_draw_trail_state', ledger['N2950']['godot_owner'])
        self.assertIn('/root/C08UnitTypeDrawTrailProof', ledger['N2950']['runtime_proof'])
        for name in ['test_c08_unit_type_draw_trail_registration', 'test_all_c08_unit_type_draw_trail_input_evidence_is_exact', 'test_unit_type_draw_trail_state', 'test_reference_graph_and_actual_c08_unit_type_draw_trail']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2950']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_trail_state'))
        self.assertTrue(ledger['N2950']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2950']['deferred_exprs']))

    def test_all_c08_unit_type_draw_trail_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_draw_trail_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2950']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_draw_trail_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_draw_trail_state(', state)
        self.assertLess(state.index('static func source_unit_type_draw_soft_shadow_alpha_state('), state.index('static func source_unit_type_draw_trail_state('))
        self.assertLess(state.index('static func source_unit_type_draw_trail_state('), state.index('static func source_unit_type_draw_cell_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_draw_trail(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeDrawTrailProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_DRAW_TRAIL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
