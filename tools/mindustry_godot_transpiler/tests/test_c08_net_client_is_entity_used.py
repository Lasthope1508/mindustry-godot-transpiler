import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientIsEntityUsedProof.gd'

PROOF_KEYS = [
    'is_used_true_when_present',
    'is_used_false_when_absent',
    'is_used_false_when_empty',
    'is_used_is_bool',
    'is_used_returns_one_key_envelope',
    'is_used_result_has_is_used_key',
    'is_used_deterministic',
    'is_used_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public boolean isEntityUsed(int id){',
    '        return removed.contains(id);',
    'public class NetClient implements ApplicationListener{',
]


class C08NetClientIsEntityUsedTests(unittest.TestCase):
    def test_c08_net_client_is_entity_used_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # NetClient.isEntityUsed(int) (NetClient.java:738-739) is one of
        # the thirteen bundled methods of N2612
        # (batch C8-27 SLOT-A2, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'NetClient.isEntityUsed(int)',
            ledger['N2612']['java_method'],
        )
        for symbol_name in [
            'source_net_client_is_entity_used_state_input.removed_ids',
            'source_net_client_is_entity_used_state_input.id',
            'source_net_client_is_entity_used_state_result.is_used',
        ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2612']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_net_client_is_entity_used_state',
            ledger['N2612']['godot_owner'],
        )
        self.assertIn(
            '/root/C08NetClientIsEntityUsedProof',
            ledger['N2612']['runtime_proof'],
        )
        for name in [
            'test_c08_net_client_is_entity_used_registration',
            'test_all_c08_net_client_is_entity_used_input_evidence_is_exact',
            'test_net_client_is_entity_used_state',
            'test_reference_graph_and_actual_c08_net_client_is_entity_used',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2612']['tests'])
        for symbol_name in [
            'source_net_client_is_entity_used_state_input.removed_ids',
            'source_net_client_is_entity_used_state_input.id',
            'source_net_client_is_entity_used_state_result.is_used',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_is_entity_used_state'))
        self.assertTrue(ledger['N2612']['deferred_exprs'])

    def test_all_c08_net_client_is_entity_used_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_net_client_is_entity_used_state_input.removed_ids',
            'source_net_client_is_entity_used_state_input.id',
            'source_net_client_is_entity_used_state_result.is_used',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_is_entity_used_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2612']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_is_entity_used_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # NetClient.isEntityUsed(int) (NetClient.java:738-739):
        # the GD function follows the frame of the
        # C8-27 SLOT-A2 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_net_client_is_entity_used_state(removed_ids: Array, id: int) -> Dictionary:', gd_state)
        self.assertIn('return {"is_used": removed_ids.has(id)}', gd_state)
        self.assertLess(gd_state.index('static func source_net_client_get_ping_state'), gd_state.index('static func source_net_client_is_entity_used_state'))
        self.assertLess(gd_state.index('static func source_net_client_is_entity_used_state'), gd_state.index('static func source_net_server_votes_required_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_is_entity_used(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientIsEntityUsedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_IS_ENTITY_USED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
