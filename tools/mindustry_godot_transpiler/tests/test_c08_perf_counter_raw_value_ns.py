import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
PERF_COUNTER_STATE = ROOT / 'godot-mindustry/src/game/SourcePerfCounterState.gd'
RAW_VALUE_NS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PerfCounterRawValueNsProof.gd'

PROOF_KEYS = [
    'raw_value_ns_truncates_fraction',
    'raw_value_ns_negative_truncates_toward_zero',
    'raw_value_ns_result_is_int',
    'raw_value_ns_returns_one_key_envelope',
    'raw_value_ns_envelope_value',
    'raw_value_ns_zero_is_zero',
    'raw_value_ns_small_value_truncates',
    'raw_value_ns_deterministic',
]

EXPECTED_EXPRS = [
    '    public long rawValueNs(){',
    '        return (long)mean.rawMean();',
    '    }',
]


class C08PerfCounterRawValueNsTests(unittest.TestCase):
    def test_c08_perf_counter_raw_value_ns_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PerfCounter.rawValueNs() (PerfCounter.java:53-55)
        # is the second of the three bundled methods
        # of N2600 (C8-24 BACKUP-E, the PerfCounter +
        # World trio): a pure accessor, `return
        # (long)mean.rawMean();` -- the frame passes
        # only the precomputed float mean
        # (WindowedMean.rawMean(), arc
        # WindowedMean.java:87), never a live
        # WindowedMean object. Java (long) TRUNCATES
        # toward zero -- GD int() has the same
        # semantics. This slice is CLEAN -- its body
        # is 0-hit in the ledger, no twin-register,
        # no deferred reserves it. The N2600 ledger
        # entry is shared by all three bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590/N2591/N2592/
        # N2593/N2594/N2595/N2596/N2597/N2598/
        # N2599).
        self.assertIn(
            'PerfCounter.rawValueNs()',
            ledger['N2600']['java_method'],
        )
        self.assertIn(
            'source_perf_counter_raw_value_ns_state_input.raw_mean_ns',
            ledger['N2600']['source_symbols'],
        )
        self.assertIn(
            'source_perf_counter_raw_value_ns_state_result.raw_value_ns',
            ledger['N2600']['source_symbols'],
        )
        self.assertIn(
            'SourcePerfCounterState.source_perf_counter_raw_value_ns_state',
            ledger['N2600']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PerfCounterRawValueNsProof',
            ledger['N2600']['runtime_proof'],
        )
        for name in [
            'test_c08_perf_counter_raw_value_ns_registration',
            'test_all_c08_perf_counter_raw_value_ns_input_evidence_is_exact',
            'test_perf_counter_raw_value_ns_state',
            'test_reference_graph_and_actual_c08_perf_counter_raw_value_ns',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2600']['tests'])
        for symbol_name in [
            'source_perf_counter_raw_value_ns_state_input.raw_mean_ns',
            'source_perf_counter_raw_value_ns_state_result.raw_value_ns',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertEqual(symbol['java_source'], 'core/src/mindustry/core/PerfCounter.java')
                self.assertTrue(symbol['godot_owner'].startswith('SourcePerfCounterState.source_perf_counter_raw_value_ns_state'))
        self.assertTrue(ledger['N2600']['deferred_exprs'])

    def test_all_c08_perf_counter_raw_value_ns_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_perf_counter_raw_value_ns_state_input.raw_mean_ns',
            'source_perf_counter_raw_value_ns_state_result.raw_value_ns',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePerfCounterState.source_perf_counter_raw_value_ns_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/PerfCounter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2600']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_perf_counter_raw_value_ns_state(self):
        perf_counter_state = PERF_COUNTER_STATE.read_text(encoding='utf-8')
        # PerfCounter.rawValueNs() (PerfCounter.java:53-55):
        # a pure accessor -- `return
        # (long)mean.rawMean();` -- the GD function
        # takes the precomputed float `raw_mean_ns`
        # and truncates with int(). TRAP: Java
        # (long) TRUNCATES toward zero, it does NOT
        # round and does NOT floor -- GD int() has
        # the same semantics, so never use round().
        # TRAP: mean is a FIELD of the PerfCounter
        # enum (PerfCounter.java:26, `private
        # WindowedMean mean = new
        # WindowedMean(meanWindow);`) -- no
        # WindowedMean object is ever passed.
        self.assertIn('static func source_perf_counter_raw_value_ns_state(raw_mean_ns: float) -> Dictionary:', perf_counter_state)
        self.assertIn('return {"raw_value_ns": int(raw_mean_ns)}', perf_counter_state)
        # Java order in PerfCounter.java: rawValueMs()
        # (49) comes BEFORE rawValueNs() (53), so
        # the GD function lives after
        # source_perf_counter_raw_value_ms_state
        # (N2600 E1), pinned by assertLess.
        self.assertLess(
            perf_counter_state.index('static func source_perf_counter_raw_value_ms_state('),
            perf_counter_state.index('static func source_perf_counter_raw_value_ns_state('),
        )
        proof = RAW_VALUE_NS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_perf_counter_raw_value_ns(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PerfCounterRawValueNsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PERF_COUNTER_RAW_VALUE_NS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
