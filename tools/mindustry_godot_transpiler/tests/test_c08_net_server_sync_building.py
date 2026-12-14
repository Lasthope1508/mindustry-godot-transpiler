import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerSyncBuildingProof.gd'

PROOF_KEYS = ['null_no_sync', 'null_no_ops', 'reset_first', 'write_pos_id', 'write_sync', 'snapshot_count_one', 'final_reset', 'build_identity']

EXPECTED_EXPRS = ['    public static void syncBuilding(Building build){', '        if(build == null) return;', '        netServer.syncStream.reset();', '        netServer.dataStreamWrites.i(build.pos());', '        netServer.dataStreamWrites.s(build.block.id);', '        build.writeSync(netServer.dataStreamWrites);', '        Call.blockSnapshot((short)1, netServer.syncStream.toByteArray());']

INPUT_SYMBOLS = ['source_net_server_sync_building_state_input.build', 'source_net_server_sync_building_state_input.build_pos', 'source_net_server_sync_building_state_input.block_id', 'source_net_server_sync_building_state_result.synced', 'source_net_server_sync_building_state_result.ops', 'source_net_server_sync_building_state_result.build']


class C08NetServerSyncBuildingTests(unittest.TestCase):
    def test_c08_net_server_sync_building_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.syncBuilding(Building)', ledger['N2770']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2770']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_sync_building_state', ledger['N2770']['godot_owner'])
        self.assertIn('/root/C08NetServerSyncBuildingProof', ledger['N2770']['runtime_proof'])
        for name in ['test_c08_net_server_sync_building_registration', 'test_all_c08_net_server_sync_building_input_evidence_is_exact', 'test_net_server_sync_building_state', 'test_reference_graph_and_actual_c08_net_server_sync_building']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2770']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_server_sync_building_state'))
        self.assertTrue(ledger['N2770']['deferred_exprs'])

    def test_all_c08_net_server_sync_building_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_sync_building_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2770']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_sync_building_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_server_sync_building_state(', state)
        self.assertLess(state.index("static func source_net_server_invalid_state("), state.index("static func source_net_server_sync_building_state("))
        self.assertLess(state.index("static func source_net_server_sync_building_state("), state.index("static func source_net_server_request_block_snapshot_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_sync_building(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerSyncBuildingProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_SYNC_BUILDING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
