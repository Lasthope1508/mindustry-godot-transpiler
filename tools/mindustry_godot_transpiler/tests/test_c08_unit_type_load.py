import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeLoadProof.gd'

PROOF_KEYS = ['super_parts_weapons_order', 'region_names', 'fallback_regions', 'tread_matrix', 'soft_shadow_square', 'soft_shadow_linear', 'soft_shadow_circle', 'wreck_segment_clip']

EXPECTED_EXPRS = ['        weapons.each(Weapon::load);', '        region = Core.atlas.find(name);', '        previewRegion = Core.atlas.find(name + "-preview", name);', '        if(treadRegion.found()){', '        cellRegion = Core.atlas.find(name + "-cell", Core.atlas.find("power-cell"));', '        clipSize = Math.max(region.width * 2f, clipSize);']

INPUT_SYMBOLS = ['source_unit_type_load_state_input.type_desc', 'source_unit_type_load_state_input.name', 'source_unit_type_load_state_result.ops', 'source_unit_type_load_state_result.regions', 'source_unit_type_load_state_result.clip_size', 'source_unit_type_load_state_result.settings_checked', 'source_unit_type_load_state_result.linear_checked']


class C08UnitTypeLoadTests(unittest.TestCase):
    def test_c08_unit_type_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.load()', ledger['N2848']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2848']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_load_state', ledger['N2848']['godot_owner'])
        self.assertIn('/root/C08UnitTypeLoadProof', ledger['N2848']['runtime_proof'])
        for name in ['test_c08_unit_type_load_registration', 'test_all_c08_unit_type_load_input_evidence_is_exact', 'test_unit_type_load_state', 'test_reference_graph_and_actual_c08_unit_type_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2848']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_load_state'))
        self.assertTrue(ledger['N2848']['deferred_exprs'])

    def test_all_c08_unit_type_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2848']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_load_state(', state)
        self.assertLess(state.index('static func source_unit_type_set_stats_state('), state.index('static func source_unit_type_load_state('))
        self.assertLess(state.index('static func source_unit_type_load_state('), state.index('static func source_unit_type_get_regions_to_outline_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
