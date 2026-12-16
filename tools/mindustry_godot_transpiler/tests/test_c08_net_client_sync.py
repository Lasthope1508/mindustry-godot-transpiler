import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientSyncProof.gd'

PROOF_KEYS = ['ns_client_snapshot_args', 'ns_dead_uses_player_pos', 'ns_no_unit_not_dead_npe', 'ns_last_sent_post_increment', 'ns_ping_poll', 'ns_plans_empty_null', 'ns_plans_chunked_75', 'ns_group_pre_increment_truncate']

EXPECTED_EXPRS = ['    void sync(){', '        if(playerSyncTime.poll()){', '            int uid = dead || unit == null ? -1 : unit.id;', '            Call.clientSnapshot(', '            Call.ping(Time.millis());', '            int id = ++player.lastPreviewPlanGroup;', '            plansOut.truncate(maxPlayerPreviewPlans);', '                final int chunkSize = 900 / 12;', '                Call.clientPlanSnapshot(id, null);', '                        Call.clientPlanSnapshot(id, cb);']

INPUT_SYMBOLS = ['source_net_client_sync_state_input.state', 'source_net_client_sync_state_input.player', 'source_net_client_sync_state_input.unit', 'source_net_client_sync_state_input.camera', 'source_net_client_sync_state_input.plans', 'source_net_client_sync_state_input.player_sync_poll', 'source_net_client_sync_state_input.ping_poll', 'source_net_client_sync_state_input.plan_sync_poll', 'source_net_client_sync_state_input.now_millis', 'source_net_client_sync_state_input.max_player_preview_plans', 'source_net_client_sync_state_result.ops', 'source_net_client_sync_state_result.state', 'source_net_client_sync_state_result.throws', 'source_net_client_sync_state_result.error']


class NetClientSyncTests(unittest.TestCase):
    def test_c08_net_client_sync_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.sync()', ledger['N2814']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2814']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_sync_state', ledger['N2814']['godot_owner'])
        self.assertIn('/root/C08NetClientSyncProof', ledger['N2814']['runtime_proof'])
        for name in ['test_c08_net_client_sync_registration', 'test_all_c08_net_client_sync_input_evidence_is_exact', 'test_net_client_sync_state', 'test_reference_graph_and_actual_c08_net_client_sync']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2814']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_sync_state'))
        self.assertTrue(ledger['N2814']['deferred_exprs'])

    def test_all_c08_net_client_sync_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_sync_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2814']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_sync_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_add_removed_entity_state('), state_text.index('static func source_net_client_sync_state('))
        self.assertLess(state_text.index('static func source_net_client_sync_state('), state_text.index('static func source_net_client_get_usid_state('))
        self.assertIn('static func source_net_client_sync_state(state: Dictionary, player: Dictionary, unit: Variant, camera: Dictionary, plans: Array, player_sync_poll: bool, ping_poll: bool, plan_sync_poll: bool, now_millis: int, max_player_preview_plans: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_sync(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientSyncProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_SYNC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
