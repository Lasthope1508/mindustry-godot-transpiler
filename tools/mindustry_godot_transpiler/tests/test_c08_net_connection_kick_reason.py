import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetConnectionKickReasonProof.gd'

PROOF_KEYS = ['kick_reason_duration_kick', 'kick_reason_duration_banned', 'kick_reason_duration_vote', 'kick_reason_duration_gameover_zero', 'kick_reason_duration_recent_kick_zero', 'kick_reason_reason_null', 'kick_reason_type_passthrough', 'kick_reason_three_keys']

EXPECTED_EXPRS = ['    public void kick(KickReason reason){', '        kick(reason, (reason == KickReason.kick || reason == KickReason.banned || reason == KickReason.vote) ? 30 * 1000 : 0);', 'public abstract class NetConnection{']

INPUT_SYMBOLS = ['source_net_connection_kick_reason_input.reason', 'source_net_connection_kick_reason_result.reason', 'source_net_connection_kick_reason_result.kick_type', 'source_net_connection_kick_reason_result.duration']


class C08NetConnectionKickReasonTests(unittest.TestCase):
    def test_c08_net_connection_kick_reason_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetConnection.kick(KickReason)', ledger['N2694']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2694']['source_symbols'])
        self.assertIn('SourceNetState.source_net_connection_kick_reason_state', ledger['N2694']['godot_owner'])
        self.assertIn('/root/C08NetConnectionKickReasonProof', ledger['N2694']['runtime_proof'])
        for name in ['test_c08_net_connection_kick_reason_registration', 'test_all_c08_net_connection_kick_reason_input_evidence_is_exact', 'test_net_connection_kick_reason_state', 'test_reference_graph_and_actual_c08_net_connection_kick_reason']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2694']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_connection_kick_reason_state'))
        self.assertTrue(ledger['N2694']['deferred_exprs'])

    def test_all_c08_net_connection_kick_reason_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_connection_kick_reason_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetConnection.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2694']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_connection_kick_reason_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_net_connection_kick_reason_state(reason: String) -> Dictionary:', state_text)
        self.assertLess(state_text.index('source_net_connection_kick_state'), state_text.index('source_net_connection_kick_reason_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_connection_kick_reason(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetConnectionKickReasonProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CONNECTION_KICK_REASON_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
