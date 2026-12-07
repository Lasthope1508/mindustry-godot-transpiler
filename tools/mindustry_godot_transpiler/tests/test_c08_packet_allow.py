import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
ALLOW_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PacketAllowProof.gd'

PROOF_KEYS = [
    'packet_allow_returns_true',
    'packet_allow_result_is_bool',
    'packet_allow_is_bool_not_int',
    'packet_allow_returns_one_key_envelope',
    'packet_allow_result_has_allow_key',
    'packet_allow_deterministic',
    'packet_allow_stateless_across_calls',
    'packet_allow_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean allow(boolean server){',
    '        return true;',
    'public abstract class Packet{',
]


class C08PacketAllowTests(unittest.TestCase):
    def test_c08_packet_allow_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Packet.allow(boolean) (Packet.java:25-27) is
        # the first of the five bundled methods of
        # N2602 (C8-25 SLOT-B, the net packet family --
        # the first slice of the net cluster):
        #     public boolean allow(boolean server){
        #         return true;
        #     }
        # on `public abstract class Packet`
        # (Packet.java:7). The body ignores the
        # `server` parameter entirely, so the GD
        # function takes no params (the N2583
        # zero-param constant precedent). The N2602
        # ledger entry is shared by all five bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of N1800/N2585/N2599).
        self.assertIn(
            'Packet.allow(boolean)',
            ledger['N2602']['java_method'],
        )
        self.assertIn(
            'source_packet_allow_state_result.allow',
            ledger['N2602']['source_symbols'],
        )
        self.assertIn(
            'SourceNetState.source_packet_allow_state',
            ledger['N2602']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PacketAllowProof',
            ledger['N2602']['runtime_proof'],
        )
        for name in [
            'test_c08_packet_allow_registration',
            'test_all_c08_packet_allow_input_evidence_is_exact',
            'test_packet_allow_state',
            'test_reference_graph_and_actual_c08_packet_allow',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2602']['tests'])
        for symbol_name in [
            'source_packet_allow_state_result.allow',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_packet_allow_state'))
        self.assertTrue(ledger['N2602']['deferred_exprs'])

    def test_all_c08_packet_allow_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_packet_allow_state_result.allow',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_packet_allow_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Packet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2602']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_packet_allow_state(self):
        net_state = NET_STATE.read_text(encoding='utf-8')
        # Packet.allow(boolean) (Packet.java:25-27)
        # returns the constant true and never reads
        # its `server` parameter, so the GD function
        # is zero-param (the N2583 precedent) and the
        # result is a real bool.
        self.assertIn('static func source_packet_allow_state() -> Dictionary:', net_state)
        self.assertIn('return {"allow": true}', net_state)
        # Placement: Packet comes first (base class),
        # then Streamable; within Packet, Java order
        # allow (25) -> getPriority (35).
        self.assertLess(
            net_state.index('static func source_packet_allow_state('),
            net_state.index('static func source_packet_get_priority_state('),
        )
        self.assertLess(
            net_state.index('static func source_packet_allow_state('),
            net_state.index('static func source_streamable_get_priority_state('),
        )
        # The proof drives the pure function with no
        # inputs (no live tick, no game state): the
        # constant is true, a real bool (never int),
        # in a one-key envelope, deterministic across
        # calls, never null.
        proof = ALLOW_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_packet_allow(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PacketAllowProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PACKET_ALLOW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
