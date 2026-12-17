import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeApplyColorProof.gd'

PROOF_KEYS = ['unit_type_apply_color_heal_flash_lerp', 'unit_type_apply_color_no_heal_stale_c1', 'unit_type_apply_color_alpha_max_hit', 'unit_type_apply_color_alpha_heal_clamped', 'unit_type_apply_color_drown_mixcol_083', 'unit_type_apply_color_overlays_both', 'unit_type_apply_color_overlays_short_circuit', 'unit_type_apply_color_keys']

EXPECTED_EXPRS = ['    public void applyColor(Unit unit){', '        Draw.color();', '        if(healFlash){', '            Tmp.c1.set(Color.white).lerp(healColor, Mathf.clamp(unit.healTime - unit.hitTime));', '        Draw.mixcol(Tmp.c1, Math.max(unit.hitTime, !healFlash ? 0f : Mathf.clamp(unit.healTime)));', '        if(unit.drownTime > 0 && unit.lastDrownFloor != null){', '            Draw.mixcol(Tmp.c1.set(unit.lastDrownFloor.mapColor).mul(0.83f), unit.drownTime * 0.9f);', '        if(renderer != null && renderer.overlays != null){', '            renderer.overlays.checkApplySelection(unit);']

INPUT_SYMBOLS = ['source_unit_type_apply_color_state_input.heal_flash', 'source_unit_type_apply_color_state_input.heal_color', 'source_unit_type_apply_color_state_input.heal_time', 'source_unit_type_apply_color_state_input.hit_time', 'source_unit_type_apply_color_state_input.tmp_c1', 'source_unit_type_apply_color_state_input.drown_time', 'source_unit_type_apply_color_state_input.floor_present', 'source_unit_type_apply_color_state_input.map_color', 'source_unit_type_apply_color_state_input.renderer_present', 'source_unit_type_apply_color_state_input.overlays_present', 'source_unit_type_apply_color_state_result.ops', 'source_unit_type_apply_color_state_result.tmp_c1', 'source_unit_type_apply_color_state_result.mixcol_alpha', 'source_unit_type_apply_color_state_result.floor_checked', 'source_unit_type_apply_color_state_result.overlays_checked']


class C08UnitTypeApplyColorTests(unittest.TestCase):
    def test_c08_unit_type_apply_color_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.applyColor(Unit)', ledger['N2827']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2827']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_apply_color_state', ledger['N2827']['godot_owner'])
        self.assertIn('/root/C08UnitTypeApplyColorProof', ledger['N2827']['runtime_proof'])
        for name in ['test_c08_unit_type_apply_color_registration', 'test_all_c08_unit_type_apply_color_input_evidence_is_exact', 'test_unit_type_apply_color_state', 'test_reference_graph_and_actual_c08_unit_type_apply_color']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2827']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_apply_color_state'))
        self.assertTrue(ledger['N2827']['deferred_exprs'])

    def test_all_c08_unit_type_apply_color_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_apply_color_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2827']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_apply_color_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_apply_color_state(heal_flash: bool, heal_color: Color, heal_time: float, hit_time: float, tmp_c1: Color, drown_time: float, floor_present: bool, map_color: Color, renderer_present: bool, overlays_present: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_unit_type_apply_outline_color_state("),
            state.index("static func source_unit_type_apply_color_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_apply_color(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeApplyColorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_APPLY_COLOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
