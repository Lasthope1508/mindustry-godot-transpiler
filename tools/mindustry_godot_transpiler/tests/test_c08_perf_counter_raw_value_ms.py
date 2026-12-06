import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PERF_COUNTER_STATE = ROOT / 'godot-mindustry/src/game/SourcePerfCounterState.gd'
RAW_VALUE_MS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PerfCounterRawValueMsProof.gd'

PROOF_KEYS = [
    'raw_value_ms_divides_by_million',
    'raw_value_ms_zero_is_zero',
    'raw_value_ms_result_is_float',
    'raw_value_ms_returns_one_key_envelope',
    'raw_value_ms_envelope_value',
    'raw_value_ms_fractional_value',
    'raw_value_ms_large_value',
    'raw_value_ms_deterministic',
]

EXPECTED_EXPRS = [
    '    public float rawValueMs(){',
    '        return mean.rawMean() / Time.nanosPerMilli;',
    '    }',
]


class C08PerfCounterRawValueMsTests(unittest.TestCase):
    def test_c08_perf_counter_raw_value_ms_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PerfCounter.rawValueMs() (PerfCounter.java:49-51)
        # is the first of the three bundled methods of
        # N2600 (C8-24 BACKUP-E, the PerfCounter +
        # World trio): a pure accessor, `return
        # mean.rawMean() / Time.nanosPerMilli;` --
        # the frame passes only the precomputed float
        # mean (WindowedMean.rawMean(), arc
        # WindowedMean.java:87), never a live
        # WindowedMean object. Time.nanosPerMilli =
        # 1000000 (arc Time.java:19). This slice is
        # CLEAN -- its body is 0-hit in the ledger,
        # no twin-register, no deferred reserves it.
        # The N2600 ledger entry is shared by all
        # three bundled methods, so this test asserts
        # its own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596/N2597/N2598/
        # N2599).
        self.assertIn(
            'PerfCounter.rawValueMs()',
            ledger['N2600']['java_method'],
        )
        self.assertIn(
            'source_perf_counter_raw_value_ms_state_input.raw_mean_ns',
            ledger['N2600']['source_symbols'],
        )
        self.assertIn(
            'source_perf_counter_raw_value_ms_state_result.raw_value_ms',
            ledger['N2600']['source_symbols'],
        )
        self.assertIn(
            'SourcePerfCounterState.source_perf_counter_raw_value_ms_state',
            ledger['N2600']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PerfCounterRawValueMsProof',
            ledger['N2600']['runtime_proof'],
        )
        for name in [
            'test_c08_perf_counter_raw_value_ms_registration',
            'test_all_c08_perf_counter_raw_value_ms_input_evidence_is_exact',
            'test_perf_counter_raw_value_ms_state',
            'test_reference_graph_and_actual_c08_perf_counter_raw_value_ms',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2600']['tests'])
        for symbol_name in [
            'source_perf_counter_raw_value_ms_state_input.raw_mean_ns',
            'source_perf_counter_raw_value_ms_state_result.raw_value_ms',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/PerfCounter.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourcePerfCounterState.source_perf_counter_raw_value_ms_state'))
        self.assertTrue(ledger['N2600']['deferred_exprs'])

    def test_all_c08_perf_counter_raw_value_ms_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_perf_counter_raw_value_ms_state_input.raw_mean_ns',
            'source_perf_counter_raw_value_ms_state_result.raw_value_ms',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePerfCounterState.source_perf_counter_raw_value_ms_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/PerfCounter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2600']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_perf_counter_raw_value_ms_state(self):
        perf_counter_state = PERF_COUNTER_STATE.read_text(encoding='utf-8')
        # PerfCounter.rawValueMs() (PerfCounter.java:49-51):
        # a pure accessor -- `return mean.rawMean() /
        # Time.nanosPerMilli;` -- the GD function
        # takes the precomputed float `raw_mean_ns`
        # and divides by 1000000.0 (Time.nanosPerMilli
        # = 1000000, arc Time.java:19). TRAP: mean
        # is a FIELD of the PerfCounter enum
        # (PerfCounter.java:26, `private WindowedMean
        # mean = new WindowedMean(meanWindow);`) --
        # no WindowedMean object is ever passed.
        # TRAP: the divisor is a float literal
        # 1000000.0 so the result stays float --
        # never divide by the int 1000000.
        self.assertIn('static func source_perf_counter_raw_value_ms_state(raw_mean_ns: float) -> Dictionary:', perf_counter_state)
        self.assertIn('return {"raw_value_ms": raw_mean_ns / 1000000.0}', perf_counter_state)
        # Java order in PerfCounter.java: rawValueMs()
        # (49) comes BEFORE rawValueNs() (53), so
        # the GD function lives before
        # source_perf_counter_raw_value_ns_state
        # (N2600 E2), pinned by assertLess.
        self.assertLess(
            perf_counter_state.index('static func source_perf_counter_raw_value_ms_state('),
            perf_counter_state.index('static func source_perf_counter_raw_value_ns_state('),
        )
        proof = RAW_VALUE_MS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_perf_counter_raw_value_ms(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PerfCounterRawValueMsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PERF_COUNTER_RAW_VALUE_MS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
