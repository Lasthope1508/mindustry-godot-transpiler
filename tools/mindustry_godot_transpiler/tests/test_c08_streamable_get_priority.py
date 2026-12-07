import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
GET_PRIORITY_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StreamableGetPriorityProof.gd'

PROOF_KEYS = [
    'streamable_get_priority_returns_2',
    'streamable_get_priority_returns_int',
    'streamable_get_priority_is_int_not_float',
    'streamable_get_priority_returns_one_key_envelope',
    'streamable_get_priority_result_has_priority_key',
    'streamable_get_priority_deterministic',
    'streamable_get_priority_stateless_across_calls',
    'streamable_get_priority_not_null',
]

EXPECTED_EXPRS = [
    '    public int getPriority(){',
    '        return priorityHigh;',
    'public class Streamable extends Packet{',
]


class C08StreamableGetPriorityTests(unittest.TestCase):
    def test_c08_streamable_get_priority_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Streamable.getPriority() (Streamable.java:
        # 13-15) is the third of the five bundled
        # methods of N2602 (C8-25 SLOT-B, the net
        # packet family):
        #     public int getPriority(){
        #         return priorityHigh;
        #     }
        # on `public class Streamable extends Packet`
        # (Streamable.java:9), with `priorityHigh = 2`
        # (Packet.java:20, public static final int).
        # It OVERRIDES Packet.getPriority() (B2 of
        # this bundle): the decl line is shared but
        # the return differs -- decl-share, not a
        # twin (the pair decides). The GD function
        # takes no params and returns the int 2. The
        # N2602 ledger entry is shared by all five
        # bundled methods ("; " separator precedent).
        self.assertIn(
            'Streamable.getPriority()',
            ledger['N2602']['java_method'],
        )
        self.assertIn(
            'source_streamable_get_priority_state_result.priority',
            ledger['N2602']['source_symbols'],
        )
        self.assertIn(
            'SourceNetState.source_streamable_get_priority_state',
            ledger['N2602']['godot_owner'],
        )
        self.assertIn(
            '/root/C08StreamableGetPriorityProof',
            ledger['N2602']['runtime_proof'],
        )
        for name in [
            'test_c08_streamable_get_priority_registration',
            'test_all_c08_streamable_get_priority_input_evidence_is_exact',
            'test_streamable_get_priority_state',
            'test_reference_graph_and_actual_c08_streamable_get_priority',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2602']['tests'])
        for symbol_name in [
            'source_streamable_get_priority_state_result.priority',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_streamable_get_priority_state'))
        self.assertTrue(ledger['N2602']['deferred_exprs'])

    def test_all_c08_streamable_get_priority_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_streamable_get_priority_state_result.priority',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_streamable_get_priority_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Streamable.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2602']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_streamable_get_priority_state(self):
        net_state = NET_STATE.read_text(encoding='utf-8')
        # Streamable.getPriority() (Streamable.java:
        # 13-15) returns the constant priorityHigh = 2
        # (Packet.java:20) -- NOT the base class's
        # priorityNormal = 1. The GD function is
        # zero-param and the result is a real int.
        self.assertIn('static func source_streamable_get_priority_state() -> Dictionary:', net_state)
        self.assertIn('return {"priority": 2}', net_state)
        # Placement: after both Packet functions;
        # within Streamable, Java order getPriority
        # (13) -> allow (18) -> incremental (23).
        self.assertLess(
            net_state.index('static func source_packet_get_priority_state('),
            net_state.index('static func source_streamable_get_priority_state('),
        )
        self.assertLess(
            net_state.index('static func source_streamable_get_priority_state('),
            net_state.index('static func source_streamable_allow_state('),
        )
        # The proof drives the pure function with no
        # inputs (no live tick, no game state): the
        # constant is exactly 2, a real int (never a
        # float), in a one-key envelope, deterministic
        # across calls, never null.
        proof = GET_PRIORITY_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_streamable_get_priority(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StreamableGetPriorityProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STREAMABLE_GET_PRIORITY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
