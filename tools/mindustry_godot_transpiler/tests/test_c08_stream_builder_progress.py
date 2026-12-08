import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StreamBuilderProgressProof.gd'

PROOF_KEYS = [
    'progress_half',
    'progress_full',
    'progress_zero',
    'progress_returns_one_key_envelope',
    'progress_result_has_progress_key',
    'progress_deterministic',
    'progress_stateless_across_calls',
    'progress_output_is_float',
]

EXPECTED_EXPRS = [
    '        public float progress(){',
    '            return (float)received / total;',
    '    public static class StreamBuilder{',
]


class C08StreamBuilderProgressTests(unittest.TestCase):
    def test_c08_stream_builder_progress_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Streamable.StreamBuilder.progress() (Streamable.java:51-53) is one of
        # the ten bundled methods of N2617
        # (batch C8-28 SLOT-A2, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Streamable.StreamBuilder.progress()',
            ledger['N2617']['java_method'],
        )
        for symbol_name in [
                'source_stream_builder_progress_state_input.received',
                'source_stream_builder_progress_state_input.total',
                'source_stream_builder_progress_state_result.progress',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2617']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_stream_builder_progress_state',
            ledger['N2617']['godot_owner'],
        )
        self.assertIn(
            '/root/C08StreamBuilderProgressProof',
            ledger['N2617']['runtime_proof'],
        )
        for name in [
                'test_c08_stream_builder_progress_registration',
                'test_all_c08_stream_builder_progress_input_evidence_is_exact',
                'test_stream_builder_progress_state',
                'test_reference_graph_and_actual_c08_stream_builder_progress',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2617']['tests'])
        for symbol_name in [
                'source_stream_builder_progress_state_input.received',
                'source_stream_builder_progress_state_input.total',
                'source_stream_builder_progress_state_result.progress',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_stream_builder_progress_state'))
        self.assertTrue(ledger['N2617']['deferred_exprs'])

    def test_all_c08_stream_builder_progress_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_stream_builder_progress_state_input.received',
                'source_stream_builder_progress_state_input.total',
                'source_stream_builder_progress_state_result.progress',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_stream_builder_progress_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Streamable.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2617']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_stream_builder_progress_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # Streamable.StreamBuilder.progress() (Streamable.java:51-53):
        # the GD function follows the frame of the
        # C8-26 SLOT-A7 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_stream_builder_progress_state(received: int, total: int) -> Dictionary:', gd_state)
        self.assertIn('return {"progress": float(received) / total}', gd_state)
        self.assertLess(gd_state.index('static func source_streamable_incremental_state('), gd_state.index('static func source_stream_builder_progress_state('))
        self.assertLess(gd_state.index('static func source_stream_builder_progress_state('), gd_state.index('static func source_stream_builder_is_done_state('))

        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_stream_builder_progress(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StreamBuilderProgressProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STREAM_BUILDER_PROGRESS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
