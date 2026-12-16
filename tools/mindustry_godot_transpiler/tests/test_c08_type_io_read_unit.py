import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadUnitProof.gd'

PROOF_KEYS = ['type_zero_null_no_lookup', 'type_two_unit_lookup', 'type_two_missing_unit_null', 'type_one_control_block_unit', 'type_one_non_control_null', 'type_one_no_building_null', 'unknown_type_null_no_lookup', 'id_read_before_type_check']

EXPECTED_EXPRS = ['    public static Unit readUnit(Reads read){', '        int id = read.i();', '        if(type == 0) return null;', '        if(type == 2){ //standard unit', '            return Groups.unit.getByID(id);', '        }else if(type == 1){ //block', '            Building tile = world.build(id);', '            return tile instanceof ControlBlock cont ? cont.unit() : null;']

INPUT_SYMBOLS = ['source_type_io_read_unit_state_input.type_byte', 'source_type_io_read_unit_state_input.id', 'source_type_io_read_unit_state_input.unit', 'source_type_io_read_unit_state_input.building', 'source_type_io_read_unit_state_input.is_control_block', 'source_type_io_read_unit_state_input.tile_unit', 'source_type_io_read_unit_state_result.ops', 'source_type_io_read_unit_state_result.result', 'source_type_io_read_unit_state_result.unit_lookup_checked', 'source_type_io_read_unit_state_result.building_checked']


class C08TypeIoReadUnitTests(unittest.TestCase):
    def test_c08_type_io_read_unit_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.readUnit(Reads)', ledger['N2818']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2818']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_read_unit_state', ledger['N2818']['godot_owner'])
        self.assertIn('/root/C08TypeIOReadUnitProof', ledger['N2818']['runtime_proof'])
        for name in ['test_c08_type_io_read_unit_registration', 'test_all_c08_type_io_read_unit_input_evidence_is_exact', 'test_type_io_read_unit_state', 'test_reference_graph_and_actual_c08_type_io_read_unit']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2818']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_unit_state'))
        self.assertTrue(ledger['N2818']['deferred_exprs'])

    def test_all_c08_type_io_read_unit_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_unit_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2818']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_unit_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_type_io_read_unit_state(', state)
        self.assertLess(state.index('static func source_type_io_write_unit_state('), state.index('static func source_type_io_read_unit_state('))
        self.assertLess(state.index('static func source_type_io_read_unit_state('), state.index('static func source_type_io_write_command_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_unit(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadUnitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_UNIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
