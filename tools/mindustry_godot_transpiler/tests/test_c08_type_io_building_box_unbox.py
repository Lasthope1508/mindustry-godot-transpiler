import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOBuildingBoxUnboxProof.gd'

PROOF_KEYS = ['returns_building', 'returns_null_when_missing', 'minus_one_pos_looked_up', 'ops_world_build_only', 'pos_value_in_ops', 'token_unchanged', 'zero_pos_looked_up', 'packed_pos_preserved']

EXPECTED_EXPRS = ['        public Building unbox(){', '            return world.build(pos);']

INPUT_SYMBOLS = ['source_type_io_building_box_unbox_state_input.pos', 'source_type_io_building_box_unbox_state_input.building', 'source_type_io_building_box_unbox_state_result.ops', 'source_type_io_building_box_unbox_state_result.result']


class C08TypeIoBuildingBoxUnboxTests(unittest.TestCase):
    def test_c08_type_io_building_box_unbox_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.BuildingBox.unbox()', ledger['N2819']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2819']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_building_box_unbox_state', ledger['N2819']['godot_owner'])
        self.assertIn('/root/C08TypeIOBuildingBoxUnboxProof', ledger['N2819']['runtime_proof'])
        for name in ['test_c08_type_io_building_box_unbox_registration', 'test_all_c08_type_io_building_box_unbox_input_evidence_is_exact', 'test_type_io_building_box_unbox_state', 'test_reference_graph_and_actual_c08_type_io_building_box_unbox']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2819']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTypeIOState.source_type_io_building_box_unbox_state'))
        self.assertTrue(ledger['N2819']['deferred_exprs'])

    def test_all_c08_type_io_building_box_unbox_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_building_box_unbox_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2819']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_building_box_unbox_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_type_io_building_box_unbox_state(', state)
        self.assertLess(state.index('static func source_type_io_read_string_data_state('), state.index('static func source_type_io_building_box_unbox_state('))
        self.assertLess(state.index('static func source_type_io_building_box_unbox_state('), state.index('static func source_building_box_to_string_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_building_box_unbox(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOBuildingBoxUnboxProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_BUILDING_BOX_UNBOX_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
