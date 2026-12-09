import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetIsServerProof.gd'

PROOF_KEYS = [
    'server_true_when_server_and_active',
    'server_false_when_not_active',
    'server_false_when_not_server',
    'server_is_bool',
    'server_returns_one_key_envelope',
    'server_result_has_server_key',
    'server_deterministic',
    'server_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public boolean server(){',
    '        return server && active;',
    'public class Net{',
]


class C08NetServerTests(unittest.TestCase):
    def test_c08_net_server_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Net.server() (Net.java:397-398) is one of
        # the eight bundled methods of N2614
        # (batch C8-27 SLOT-A4, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Net.server()',
            ledger['N2614']['java_method'],
        )
        for symbol_name in [
                'source_net_server_state_input.server',
                'source_net_server_state_input.active',
                'source_net_server_state_result.server',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2614']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_net_server_state',
            ledger['N2614']['godot_owner'],
        )
        self.assertIn(
            '/root/C08NetIsServerProof',
            ledger['N2614']['runtime_proof'],
        )
        for name in [
                'test_c08_net_server_registration',
                'test_all_c08_net_server_input_evidence_is_exact',
                'test_net_server_state',
                'test_reference_graph_and_actual_c08_net_server',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2614']['tests'])
        for symbol_name in [
                'source_net_server_state_input.server',
                'source_net_server_state_input.active',
                'source_net_server_state_result.server',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_state'))
        self.assertTrue(ledger['N2614']['deferred_exprs'])

    def test_all_c08_net_server_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_net_server_state_input.server',
                'source_net_server_state_input.active',
                'source_net_server_state_result.server',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_server_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Net.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2614']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_server_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # Net.server() (Net.java:397-398):
        # the GD function follows the frame of the
        # C8-27 SLOT-A4 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_net_server_state(server: bool, active: bool) -> Dictionary:', gd_state)
        self.assertIn('return {"server": server and active}', gd_state)
        self.assertLess(gd_state.index('static func source_net_active_state'), gd_state.index('static func source_net_server_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_server(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetIsServerProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_IS_SERVER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
