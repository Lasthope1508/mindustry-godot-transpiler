import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetServerDebugStatusClientUnreliableProof.gd'

PROOF_KEYS = ['unreliable_tag', 'all_flags', 'high_bits_ignored', 'single_flag', 'counters_kept', 'message_exact', 'matches_reliable_except_tag', 'zero_counters']

EXPECTED_EXPRS = ['    public static void debugStatusClientUnreliable(int value, int lastClientSnapshot, int snapshotsSent){', '        logClientStatus(false, value, lastClientSnapshot, snapshotsSent);']

INPUT_SYMBOLS = ['source_net_server_debug_status_client_unreliable_input.value', 'source_net_server_debug_status_client_unreliable_input.last_client_snapshot', 'source_net_server_debug_status_client_unreliable_input.snapshots_sent', 'source_net_server_debug_status_client_unreliable_result.reliable', 'source_net_server_debug_status_client_unreliable_result.tag', 'source_net_server_debug_status_client_unreliable_result.message']


class C08NetServerDebugStatusClientUnreliableTests(unittest.TestCase):
    def test_c08_net_server_debug_status_client_unreliable_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetServer.debugStatusClientUnreliable(int, int, int)', ledger['N2733']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2733']['source_symbols'])
        self.assertIn('SourceNetState.source_net_server_debug_status_client_unreliable_state', ledger['N2733']['godot_owner'])
        self.assertIn('/root/C08NetServerDebugStatusClientUnreliableProof', ledger['N2733']['runtime_proof'])
        for name in ['test_c08_net_server_debug_status_client_unreliable_registration', 'test_all_c08_net_server_debug_status_client_unreliable_input_evidence_is_exact', 'test_net_server_debug_status_client_unreliable_state', 'test_reference_graph_and_actual_c08_net_server_debug_status_client_unreliable']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2733']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_debug_status_client_unreliable_state'))
        self.assertTrue(ledger['N2733']['deferred_exprs'])

    def test_all_c08_net_server_debug_status_client_unreliable_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_debug_status_client_unreliable_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetServer.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2733']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_debug_status_client_unreliable_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_server_debug_status_client_state('), state_text.index('static func source_net_server_debug_status_client_unreliable_state('))
        self.assertLess(state_text.index('static func source_net_server_debug_status_client_unreliable_state('), state_text.index('static func source_net_server_log_client_status_state('))
        self.assertIn('static func source_net_server_debug_status_client_unreliable_state(value: int, last_client_snapshot: int, snapshots_sent: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server_debug_status_client_unreliable(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetServerDebugStatusClientUnreliableProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_SERVER_DEBUG_STATUS_CLIENT_UNRELIABLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
