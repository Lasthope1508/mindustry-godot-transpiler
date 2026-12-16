import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientUpdateProof.gd'

PROOF_KEYS = ['nu_not_client_noop', 'nu_game_syncs', 'nu_snapshot_timeout_disconnects', 'nu_timeout_strict_greater', 'nu_zero_timestamp_never_times_out', 'nu_menu_not_connecting_disconnects', 'nu_connecting_data_timeout', 'nu_connecting_game_no_sync']

EXPECTED_EXPRS = ['        if(!net.client()) return;', '                if(lastSnapshotTimestamp > 0 && Time.timeSinceMillis(lastSnapshotTimestamp) > entitySnapshotTimeout){', '                    Log.err("Timed out after not received UDP snapshots.");', '                    ui.showErrorMessage("@disconnect.snapshottimeout");', '            timeoutTime += Time.delta;', '                Log.err("Failed to load data!");', '                ui.showErrorMessage("@disconnect.data");']

INPUT_SYMBOLS = ['source_net_client_update_state_input.state', 'source_net_client_update_state_input.net_client', 'source_net_client_update_state_input.is_game', 'source_net_client_update_state_input.connecting', 'source_net_client_update_state_input.now_millis', 'source_net_client_update_state_input.entity_snapshot_timeout', 'source_net_client_update_state_input.delta', 'source_net_client_update_state_input.data_timeout', 'source_net_client_update_state_result.ops', 'source_net_client_update_state_result.state']


class NetClientUpdateTests(unittest.TestCase):
    def test_c08_net_client_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.update()', ledger['N2814']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2814']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_update_state', ledger['N2814']['godot_owner'])
        self.assertIn('/root/C08NetClientUpdateProof', ledger['N2814']['runtime_proof'])
        for name in ['test_c08_net_client_update_registration', 'test_all_c08_net_client_update_input_evidence_is_exact', 'test_net_client_update_state', 'test_reference_graph_and_actual_c08_net_client_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2814']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_update_state'))
        self.assertTrue(ledger['N2814']['deferred_exprs'])

    def test_all_c08_net_client_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2814']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_update_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_state_snapshot_state('), state_text.index('static func source_net_client_update_state('))
        self.assertLess(state_text.index('static func source_net_client_update_state('), state_text.index('static func source_net_client_reset_timeout_state('))
        self.assertIn('static func source_net_client_update_state(state: Dictionary, net_client: bool, is_game: bool, connecting: bool, now_millis: int, entity_snapshot_timeout: int, delta: float, data_timeout: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
