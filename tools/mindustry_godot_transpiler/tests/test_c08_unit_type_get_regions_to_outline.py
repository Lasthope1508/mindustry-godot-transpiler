import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceUnitTypeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypeGetRegionsToOutlineProof.gd'

PROOF_KEYS = ['weapon_parts_first', 'own_parts_last', 'existing_out_kept', 'empty_weapons', 'empty_parts', 'counts', 'order_preserved', 'out_identity']

EXPECTED_EXPRS = ['    public void getRegionsToOutline(Seq<TextureRegion> out){', '        for(Weapon weapon : weapons){', '            for(var part : weapon.parts){', '                part.getOutlines(out);', '        for(var part : parts){']

INPUT_SYMBOLS = ['source_unit_type_get_regions_to_outline_state_input.weapons', 'source_unit_type_get_regions_to_outline_state_input.parts', 'source_unit_type_get_regions_to_outline_state_input.out', 'source_unit_type_get_regions_to_outline_state_result.out', 'source_unit_type_get_regions_to_outline_state_result.weapon_part_count', 'source_unit_type_get_regions_to_outline_state_result.part_count']


class C08UnitTypeGetRegionsToOutlineTests(unittest.TestCase):
    def test_c08_unit_type_get_regions_to_outline_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitType.getRegionsToOutline(Seq<TextureRegion>)', ledger['N2848']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2848']['source_symbols'])
        self.assertIn('SourceUnitTypeState.source_unit_type_get_regions_to_outline_state', ledger['N2848']['godot_owner'])
        self.assertIn('/root/C08UnitTypeGetRegionsToOutlineProof', ledger['N2848']['runtime_proof'])
        for name in ['test_c08_unit_type_get_regions_to_outline_registration', 'test_all_c08_unit_type_get_regions_to_outline_input_evidence_is_exact', 'test_unit_type_get_regions_to_outline_state', 'test_reference_graph_and_actual_c08_unit_type_get_regions_to_outline']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2848']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_regions_to_outline_state'))
        self.assertTrue(ledger['N2848']['deferred_exprs'])

    def test_all_c08_unit_type_get_regions_to_outline_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUnitTypeState.source_unit_type_get_regions_to_outline_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/UnitType.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2848']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_type_get_regions_to_outline_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_type_get_regions_to_outline_state(', state)
        self.assertLess(state.index('static func source_unit_type_load_state('), state.index('static func source_unit_type_get_regions_to_outline_state('))
        self.assertLess(state.index('static func source_unit_type_get_regions_to_outline_state('), state.index('static func generated_create_controller_bridge_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_type_get_regions_to_outline(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypeGetRegionsToOutlineProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPE_GET_REGIONS_TO_OUTLINE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
