import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetConnectionKickFullProof.gd'

PROOF_KEYS = ['already_kicked_noop', 'log_reason_newline_replaced', 'log_reason_kick_type_name', 'null_reason_null_type_npe', 'handle_kicked_only_positive_duration', 'call_kick_type_vs_reason', 'disconnect_before_save', 'kicked_set_last']

EXPECTED_EXPRS = ['    private void kick(String reason, @Nullable KickReason kickType, long kickDuration){', '        if(kicked) return;', '        Log.info("Kicking connection @ / @; Reason: @", address, uuid, reason == null ? kickType.name() : reason.replace("\\n", " "));', '        if(kickDuration > 0){', '            netServer.admins.handleKicked(uuid, address, kickDuration);', '        if(reason == null){', '            Call.kick(this, kickType);', '            Call.kick(this, reason);', '        kickDisconnect();', '        netServer.admins.save();', '        kicked = true;']

INPUT_SYMBOLS = ['source_net_connection_kick_full_state_input.kicked', 'source_net_connection_kick_full_state_input.address', 'source_net_connection_kick_full_state_input.uuid', 'source_net_connection_kick_full_state_input.reason', 'source_net_connection_kick_full_state_input.kick_type', 'source_net_connection_kick_full_state_input.kick_duration', 'source_net_connection_kick_full_state_result.ops', 'source_net_connection_kick_full_state_result.kicked', 'source_net_connection_kick_full_state_result.log_reason', 'source_net_connection_kick_full_state_result.error']


class C08NetConnectionKickFullTests(unittest.TestCase):
    def test_c08_net_connection_kick_full_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetConnection.kick(String, KickReason, long)', ledger['N2901']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2901']['source_symbols'])
        self.assertIn('SourceNetState.source_net_connection_kick_full_state', ledger['N2901']['godot_owner'])
        self.assertIn('/root/C08NetConnectionKickFullProof', ledger['N2901']['runtime_proof'])
        for name in ['test_c08_net_connection_kick_full_registration', 'test_all_c08_net_connection_kick_full_input_evidence_is_exact', 'test_net_connection_kick_full_state', 'test_reference_graph_and_actual_c08_net_connection_kick_full']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2901']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_connection_kick_full_state'))
        self.assertTrue(ledger['N2901']['deferred_exprs'])
        self.assertTrue(any('N2694' in d for d in ledger['N2901']['deferred_exprs']))

    def test_all_c08_net_connection_kick_full_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_connection_kick_full_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetConnection.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2901']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_connection_kick_full_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_connection_kick_full_state(', state)
        self.assertLess(state.index('static func source_net_connection_kick_message_duration_state('), state.index('static func source_net_connection_kick_full_state('))
        self.assertLess(state.index('static func source_net_connection_kick_full_state('), state.index('static func source_net_connection_kick_disconnect_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_connection_kick_full(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetConnectionKickFullProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CONNECTION_KICK_FULL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
