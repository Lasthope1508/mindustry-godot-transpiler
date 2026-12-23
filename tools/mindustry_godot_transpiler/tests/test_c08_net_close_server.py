import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetCloseServerProof.gd'

PROOF_KEYS = ['kick_each_first', 'kick_reason_server_close', 'provider_close_last', 'fields_cleared', 'empty_still_closes', 'order_preserved', 'kicked_count', 'single_connection']

EXPECTED_EXPRS = ['        for(NetConnection con : getConnections()){', '            Call.kick(con, KickReason.serverClose);', '        provider.closeServer();']

INPUT_SYMBOLS = ['source_net_close_server_state_input.connections', 'source_net_close_server_state_result.ops', 'source_net_close_server_state_result.server', 'source_net_close_server_state_result.active', 'source_net_close_server_state_result.kicked_count']


class C08NetCloseServerTests(unittest.TestCase):
    def test_c08_net_close_server_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Net.closeServer()', ledger['N2897']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2897']['source_symbols'])
        self.assertIn('SourceNetState.source_net_close_server_state', ledger['N2897']['godot_owner'])
        self.assertIn('/root/C08NetCloseServerProof', ledger['N2897']['runtime_proof'])
        for name in ['test_c08_net_close_server_registration', 'test_all_c08_net_close_server_input_evidence_is_exact', 'test_net_close_server_state', 'test_reference_graph_and_actual_c08_net_close_server']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2897']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_close_server_state'))
        self.assertTrue(ledger['N2897']['deferred_exprs'])
        self.assertTrue(any('N2893' in d for d in ledger['N2897']['deferred_exprs']))

    def test_all_c08_net_close_server_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_close_server_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2897']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_close_server_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_close_server_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_close_server(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetCloseServerProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLOSE_SERVER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
