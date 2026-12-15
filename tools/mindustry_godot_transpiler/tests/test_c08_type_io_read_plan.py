import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadPlanProof.gd'

PROOF_KEYS = ['tile_null_no_more_reads', 'breaking_plan', 'place_with_config', 'config_read_but_discarded', 'has_config_byte_two_false', 'unpack_negative', 'type_zero_place', 'ops_order_exact']

EXPECTED_EXPRS = ['    public static BuildPlan readPlan(Reads read){', '        int position = read.i();', '        if(world.tile(position) == null){', '        if(type == 1){ //remove', '            current = new BuildPlan(Point2.x(position), Point2.y(position));', '            short block = read.s();', '            byte rotation = read.b();', '            boolean hasConfig = read.b() == 1;', '            Object config = readObjectSafe(read);', '            current = new BuildPlan(Point2.x(position), Point2.y(position), rotation, content.block(block));', '            if(hasConfig){', '                current.config = config;']

INPUT_SYMBOLS = ['source_type_io_read_plan_state_input.type_byte', 'source_type_io_read_plan_state_input.position', 'source_type_io_read_plan_state_input.tile_is_null', 'source_type_io_read_plan_state_input.block_id', 'source_type_io_read_plan_state_input.block', 'source_type_io_read_plan_state_input.rotation', 'source_type_io_read_plan_state_input.has_config_byte', 'source_type_io_read_plan_state_input.config', 'source_type_io_read_plan_state_result.ops', 'source_type_io_read_plan_state_result.plan', 'source_type_io_read_plan_state_result.is_null']


class C08TypeIoReadPlanTests(unittest.TestCase):
    def test_c08_type_io_read_plan_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.readPlan(Reads)', ledger['N2795']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2795']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_read_plan_state', ledger['N2795']['godot_owner'])
        self.assertIn('/root/C08TypeIOReadPlanProof', ledger['N2795']['runtime_proof'])
        for name in ['test_c08_type_io_read_plan_registration', 'test_all_c08_type_io_read_plan_input_evidence_is_exact', 'test_type_io_read_plan_state', 'test_reference_graph_and_actual_c08_type_io_read_plan']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2795']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_plan_state'))
        self.assertTrue(ledger['N2795']['deferred_exprs'])

    def test_all_c08_type_io_read_plan_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_plan_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2795']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_plan_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_type_io_read_plan_state(', state)
        self.assertLess(state.index('static func source_type_io_write_plan_state('), state.index('static func source_type_io_read_plan_state('))
        self.assertLess(state.index('static func source_type_io_read_plan_state('), state.index('static func source_type_io_write_plans_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_plan(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadPlanProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_PLAN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
