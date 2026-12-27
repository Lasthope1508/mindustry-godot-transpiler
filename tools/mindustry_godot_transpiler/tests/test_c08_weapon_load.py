import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWeaponsCoreState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeaponLoadProof.gd'

PROOF_KEYS = ['four_finds_in_order_with_names', 'regions_assigned_from_finds', 'null_name_stringified_for_finds', 'find_throw_keeps_previous_regions', 'parts_shading_cleared_before_load', 'part_null_throws_midway', 'part_load_throw_shading_set_later_untouched', 'empty_parts_is_noop']

EXPECTED_EXPRS = ['    public void load(){', '        region = Core.atlas.find(name);', '        heatRegion = Core.atlas.find(name + "-heat");', '        cellRegion = Core.atlas.find(name + "-cell");', '        outlineRegion = Core.atlas.find(name + "-outline");', '        for(var part : parts){', '            part.turretShading = false;', '            part.load(name);']

INPUT_SYMBOLS = ['source_weapon_load_state_input.name', 'source_weapon_load_state_input.atlas_find_results', 'source_weapon_load_state_input.atlas_find_throw_index', 'source_weapon_load_state_input.current_region', 'source_weapon_load_state_input.current_heat_region', 'source_weapon_load_state_input.current_cell_region', 'source_weapon_load_state_input.current_outline_region', 'source_weapon_load_state_input.parts', 'source_weapon_load_state_input.part_load_throw_index', 'source_weapon_load_state_result.ops', 'source_weapon_load_state_result.region', 'source_weapon_load_state_result.heat_region', 'source_weapon_load_state_result.cell_region', 'source_weapon_load_state_result.outline_region', 'source_weapon_load_state_result.parts_state', 'source_weapon_load_state_result.thrown_error', 'source_weapon_load_state_result.thrown_stage', 'source_weapon_load_state_result.thrown_index']


class C08WeaponLoadTests(unittest.TestCase):
    def test_c08_weapon_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weapon.load()', ledger['N2917']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2917']['source_symbols'])
        self.assertIn('SourceWeaponsCoreState.source_weapon_load_state', ledger['N2917']['godot_owner'])
        self.assertIn('/root/C08WeaponLoadProof', ledger['N2917']['runtime_proof'])
        for name in ['test_c08_weapon_load_registration', 'test_all_c08_weapon_load_input_evidence_is_exact', 'test_weapon_load_state', 'test_reference_graph_and_actual_c08_weapon_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2917']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_load_state'))
        self.assertTrue(ledger['N2917']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2917']['deferred_exprs']))

    def test_all_c08_weapon_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWeaponsCoreState.source_weapon_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weapon.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2917']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weapon_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weapon_load_state(', state)
        self.assertLess(state.index('static func source_weapon_init_state('), state.index('static func source_weapon_load_state('))
        self.assertLess(state.index('static func source_weapon_load_state('), state.index('static func source_weapon_to_string_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weapon_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeaponLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEAPON_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
