import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadPlansQueueNetProof.gd'

PROOF_KEYS = ['minus_one_null', 'cap_twenty_ok', 'over_cap_throws_exact', 'plans_visited_order', 'zero_empty_queue', 'below_minus_one_empty', 'throw_before_read_plan', 'input_not_mutated']

EXPECTED_EXPRS = ['    public static Queue<BuildPlan> readPlansQueueNet(Reads read){', '        int used = read.i();', '        if(used == -1) return null;', '        if(used > maxSyncedPlans) throw new RuntimeException("Queue too long: " + used);', '        var out = new Queue<BuildPlan>();', '        for(int i = 0; i < used; i++){', '            out.add(readPlan(read));']

INPUT_SYMBOLS = ['source_type_io_read_plans_queue_net_state_input.used', 'source_type_io_read_plans_queue_net_state_input.plans', 'source_type_io_read_plans_queue_net_state_result.ops', 'source_type_io_read_plans_queue_net_state_result.result', 'source_type_io_read_plans_queue_net_state_result.is_null', 'source_type_io_read_plans_queue_net_state_result.error', 'source_type_io_read_plans_queue_net_state_result.throws']


class C08TypeIoReadPlansQueueNetTests(unittest.TestCase):
    def test_c08_type_io_read_plans_queue_net_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.readPlansQueueNet(Reads)', ledger['N2795']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2795']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_read_plans_queue_net_state', ledger['N2795']['godot_owner'])
        self.assertIn('/root/C08TypeIOReadPlansQueueNetProof', ledger['N2795']['runtime_proof'])
        for name in ['test_c08_type_io_read_plans_queue_net_registration', 'test_all_c08_type_io_read_plans_queue_net_input_evidence_is_exact', 'test_type_io_read_plans_queue_net_state', 'test_reference_graph_and_actual_c08_type_io_read_plans_queue_net']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2795']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_plans_queue_net_state'))
        self.assertTrue(ledger['N2795']['deferred_exprs'])

    def test_all_c08_type_io_read_plans_queue_net_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_plans_queue_net_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2795']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_plans_queue_net_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_type_io_read_plans_queue_net_state(', state)
        self.assertLess(state.index('static func source_type_io_write_plans_queue_net_state('), state.index('static func source_type_io_read_plans_queue_net_state('))
        self.assertLess(state.index('static func source_type_io_read_plans_queue_net_state('), state.index('static func source_type_io_read_plans_queue_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_plans_queue_net(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadPlansQueueNetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_PLANS_QUEUE_NET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
