import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
INCREMENTAL_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StreamableIncrementalProof.gd'

PROOF_KEYS = [
    'streamable_incremental_returns_false',
    'streamable_incremental_result_is_bool',
    'streamable_incremental_is_bool_not_int',
    'streamable_incremental_returns_one_key_envelope',
    'streamable_incremental_result_has_incremental_key',
    'streamable_incremental_deterministic',
    'streamable_incremental_stateless_across_calls',
    'streamable_incremental_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean incremental(){',
    '        return false;',
    'public class Streamable extends Packet{',
]


class C08StreamableIncrementalTests(unittest.TestCase):
    def test_c08_streamable_incremental_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Streamable.incremental() (Streamable.java:
        # 23-25) is the fifth of the five bundled
        # methods of N2602 (C8-25 SLOT-B, the net
        # packet family):
        #     public boolean incremental(){
        #         return false;
        #     }
        # on `public class Streamable extends Packet`
        # (Streamable.java:9). A trivial-default
        # constant (streams are handled all at once
        # by default): the GD function takes no
        # params and returns the constant false as a
        # real bool. The N2602 ledger entry is
        # shared by all five bundled methods ("; "
        # separator precedent). NOT the inner
        # StreamBuilder class (Streamable.java:27+)
        # -- that is a C8-26 spare, not this slice.
        self.assertIn(
            'Streamable.incremental()',
            ledger['N2602']['java_method'],
        )
        self.assertIn(
            'source_streamable_incremental_state_result.incremental',
            ledger['N2602']['source_symbols'],
        )
        self.assertIn(
            'SourceNetState.source_streamable_incremental_state',
            ledger['N2602']['godot_owner'],
        )
        self.assertIn(
            '/root/C08StreamableIncrementalProof',
            ledger['N2602']['runtime_proof'],
        )
        for name in [
            'test_c08_streamable_incremental_registration',
            'test_all_c08_streamable_incremental_input_evidence_is_exact',
            'test_streamable_incremental_state',
            'test_reference_graph_and_actual_c08_streamable_incremental',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2602']['tests'])
        for symbol_name in [
            'source_streamable_incremental_state_result.incremental',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_streamable_incremental_state'))
        self.assertTrue(ledger['N2602']['deferred_exprs'])

    def test_all_c08_streamable_incremental_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_streamable_incremental_state_result.incremental',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_streamable_incremental_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Streamable.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2602']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_streamable_incremental_state(self):
        net_state = NET_STATE.read_text(encoding='utf-8')
        # Streamable.incremental() (Streamable.java:
        # 23-25) returns the constant false. The GD
        # function is zero-param and the result is a
        # real bool.
        self.assertIn('static func source_streamable_incremental_state() -> Dictionary:', net_state)
        self.assertIn('return {"incremental": false}', net_state)
        # Placement: last in the bundle -- within
        # Streamable, Java order getPriority (13) ->
        # allow (18) -> incremental (23).
        self.assertLess(
            net_state.index('static func source_streamable_allow_state('),
            net_state.index('static func source_streamable_incremental_state('),
        )
        # The proof drives the pure function with no
        # inputs (no live tick, no game state): the
        # constant is false, a real bool (never int),
        # in a one-key envelope, deterministic across
        # calls, never null.
        proof = INCREMENTAL_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_streamable_incremental(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StreamableIncrementalProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STREAMABLE_INCREMENTAL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
