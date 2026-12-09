import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientIsConnectingProof.gd'

PROOF_KEYS = [
    'is_connecting_true',
    'is_connecting_false',
    'is_connecting_is_bool',
    'is_connecting_not_null',
    'is_connecting_returns_one_key_envelope',
    'is_connecting_result_has_is_connecting_key',
    'is_connecting_deterministic',
    'is_connecting_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public boolean isConnecting(){',
    '        return connecting;',
    'public class NetClient implements ApplicationListener{',
]


class C08NetClientIsConnectingTests(unittest.TestCase):
    def test_c08_net_client_is_connecting_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # NetClient.isConnecting() (NetClient.java:675-676) is one of
        # the thirteen bundled methods of N2612
        # (batch C8-27 SLOT-A2, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'NetClient.isConnecting()',
            ledger['N2612']['java_method'],
        )
        for symbol_name in [
            'source_net_client_is_connecting_state_input.connecting',
            'source_net_client_is_connecting_state_result.is_connecting',
        ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2612']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_net_client_is_connecting_state',
            ledger['N2612']['godot_owner'],
        )
        self.assertIn(
            '/root/C08NetClientIsConnectingProof',
            ledger['N2612']['runtime_proof'],
        )
        for name in [
            'test_c08_net_client_is_connecting_registration',
            'test_all_c08_net_client_is_connecting_input_evidence_is_exact',
            'test_net_client_is_connecting_state',
            'test_reference_graph_and_actual_c08_net_client_is_connecting',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2612']['tests'])
        for symbol_name in [
            'source_net_client_is_connecting_state_input.connecting',
            'source_net_client_is_connecting_state_result.is_connecting',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_is_connecting_state'))
        self.assertTrue(ledger['N2612']['deferred_exprs'])

    def test_all_c08_net_client_is_connecting_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_net_client_is_connecting_state_input.connecting',
            'source_net_client_is_connecting_state_result.is_connecting',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_is_connecting_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2612']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_is_connecting_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # NetClient.isConnecting() (NetClient.java:675-676):
        # the GD function follows the frame of the
        # C8-27 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_net_client_is_connecting_state(connecting: bool) -> Dictionary:', gd_state)
        self.assertIn('return {"is_connecting": connecting}', gd_state)
        self.assertLess(gd_state.index('static func source_streamable_incremental_state'), gd_state.index('static func source_net_client_is_connecting_state'))
        self.assertLess(gd_state.index('static func source_net_client_is_connecting_state'), gd_state.index('static func source_net_client_get_ping_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_is_connecting(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientIsConnectingProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_IS_CONNECTING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
