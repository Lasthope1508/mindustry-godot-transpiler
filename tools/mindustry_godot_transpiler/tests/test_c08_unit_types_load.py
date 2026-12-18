import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UnitTypesLoadProof.gd'

PROOF_KEYS = ['full_count_order', 'region_counts', 'type_counts', 'name_mismatch', 'mid_pins', 'last_pins', 'throw_first_leg', 'throw_last_leg']

EXPECTED_EXPRS = ['    public static void load(){', '        dagger = new UnitType("dagger"){{', '        mace = new UnitType("mace"){{', '        corvus = new UnitType("corvus"){{', '        alpha = new UnitType("alpha"){{', '        stell = new TankUnitType("stell"){{', '        merui = new ErekirUnitType("merui"){{', '        renale = new NeoplasmUnitType("renale"){{', '        evoke = new ErekirUnitType("evoke"){{', '        block = new UnitType("block"){{', '        assemblyDrone = new ErekirUnitType("assembly-drone"){{']

INPUT_SYMBOLS = ['source_unit_types_load_state_input.throw_at', 'source_unit_types_load_state_input.error', 'source_unit_types_load_state_result.assignments', 'source_unit_types_load_state_result.content_names', 'source_unit_types_load_state_result.types', 'source_unit_types_load_state_result.regions', 'source_unit_types_load_state_result.throws', 'source_unit_types_load_state_result.error', 'source_unit_types_load_state_result.completed']


class C08UnitTypesLoadTests(unittest.TestCase):
    def test_c08_unit_types_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('UnitTypes.load()', ledger['N2847']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2847']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_unit_types_load_state', ledger['N2847']['godot_owner'])
        self.assertIn('/root/C08UnitTypesLoadProof', ledger['N2847']['runtime_proof'])
        for name in ['test_c08_unit_types_load_registration', 'test_all_c08_unit_types_load_input_evidence_is_exact', 'test_unit_types_load_state', 'test_reference_graph_and_actual_c08_unit_types_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2847']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_types_load_state'))
        self.assertTrue(ledger['N2847']['deferred_exprs'])

    def test_all_c08_unit_types_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_unit_types_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/UnitTypes.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2847']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_unit_types_load_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_unit_types_load_state(', state)
        self.assertLess(state.index('static func source_sector_presets_load_state('), state.index('static func source_unit_types_load_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_unit_types_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UnitTypesLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_UNIT_TYPES_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
