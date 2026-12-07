import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
ALLOW_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StreamableAllowProof.gd'

PROOF_KEYS = [
    'streamable_allow_server_true_returns_false',
    'streamable_allow_server_false_returns_true',
    'streamable_allow_result_is_bool',
    'streamable_allow_is_bool_not_int',
    'streamable_allow_returns_one_key_envelope',
    'streamable_allow_deterministic',
    'streamable_allow_negates_input',
    'streamable_allow_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean allow(boolean server){',
    '        return !server;',
    'public class Streamable extends Packet{',
]


class C08StreamableAllowTests(unittest.TestCase):
    def test_c08_streamable_allow_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Streamable.allow(boolean) (Streamable.java:
        # 18-20) is the fourth of the five bundled
        # methods of N2602 (C8-25 SLOT-B, the net
        # packet family):
        #     public boolean allow(boolean server){
        #         return !server;
        #     }
        # on `public class Streamable extends Packet`
        # (Streamable.java:9). It OVERRIDES
        # Packet.allow (B1 of this bundle): the decl
        # line is shared but the return differs --
        # decl-share, not a twin (the pair decides).
        # Unlike the base, this body READS the
        # parameter, so the frame carries one real
        # bool input (server) and the result is its
        # negation. The N2602 ledger entry is shared
        # by all five bundled methods ("; "
        # separator precedent).
        self.assertIn(
            'Streamable.allow(boolean)',
            ledger['N2602']['java_method'],
        )
        self.assertIn(
            'source_streamable_allow_state_input.server',
            ledger['N2602']['source_symbols'],
        )
        self.assertIn(
            'source_streamable_allow_state_result.allow',
            ledger['N2602']['source_symbols'],
        )
        self.assertIn(
            'SourceNetState.source_streamable_allow_state',
            ledger['N2602']['godot_owner'],
        )
        self.assertIn(
            '/root/C08StreamableAllowProof',
            ledger['N2602']['runtime_proof'],
        )
        for name in [
            'test_c08_streamable_allow_registration',
            'test_all_c08_streamable_allow_input_evidence_is_exact',
            'test_streamable_allow_state',
            'test_reference_graph_and_actual_c08_streamable_allow',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2602']['tests'])
        for symbol_name in [
            'source_streamable_allow_state_input.server',
            'source_streamable_allow_state_result.allow',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_streamable_allow_state'))
        self.assertTrue(ledger['N2602']['deferred_exprs'])

    def test_all_c08_streamable_allow_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_streamable_allow_state_input.server',
            'source_streamable_allow_state_result.allow',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_streamable_allow_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Streamable.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2602']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_streamable_allow_state(self):
        net_state = NET_STATE.read_text(encoding='utf-8')
        # Streamable.allow(boolean) (Streamable.java:
        # 18-20) returns the negation of its real
        # bool parameter -- only the client side may
        # receive a stream. The GD function takes the
        # bool and returns its negation as a real
        # bool.
        self.assertIn('static func source_streamable_allow_state(server: bool) -> Dictionary:', net_state)
        self.assertIn('return {"allow": not server}', net_state)
        # Placement: within Streamable, Java order
        # getPriority (13) -> allow (18) ->
        # incremental (23).
        self.assertLess(
            net_state.index('static func source_streamable_get_priority_state('),
            net_state.index('static func source_streamable_allow_state('),
        )
        self.assertLess(
            net_state.index('static func source_streamable_allow_state('),
            net_state.index('static func source_streamable_incremental_state('),
        )
        # The proof drives the pure function with
        # synthetic bool frames (no live tick, no
        # game state): both branches of the truth
        # table, the result a real bool (never int),
        # a one-key envelope, deterministic, never
        # null. Bool proofs use typeof checks (the
        # N2583 lesson: `bool != int` is a script
        # error in GDScript, never a comparison).
        proof = ALLOW_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_streamable_allow(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StreamableAllowProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STREAMABLE_ALLOW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
