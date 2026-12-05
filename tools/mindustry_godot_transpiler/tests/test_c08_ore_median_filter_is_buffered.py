import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
FILTER_STATE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
IS_BUFFERED_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08OreMedianFilterIsBufferedProof.gd'

PROOF_KEYS = [
    'ore_median_filter_is_buffered_returns_true',
    'ore_median_filter_is_buffered_returns_one_key_envelope',
    'ore_median_filter_is_buffered_returns_bool',
    'ore_median_filter_is_buffered_deterministic',
    'ore_median_filter_is_buffered_stateless_across_calls',
    'ore_median_filter_is_buffered_result_has_is_buffered_key',
    'ore_median_filter_is_buffered_is_bool_not_int',
    'ore_median_filter_is_buffered_not_null',
]

EXPECTED_EXPRS = [
    '    public boolean isBuffered(){',
    '        return true;',
    'public class OreMedianFilter extends GenerateFilter{',
]


class C08OreMedianFilterIsBufferedTests(unittest.TestCase):
    def test_c08_ore_median_filter_is_buffered_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # OreMedianFilter.isBuffered() (OreMedianFilter.java:26-28) is the
        # fifth of the five bundled methods of
        # N2591 (C8-23 SLOT-A, the GenerateFilter
        # isBuffered family):
        #     public boolean isBuffered(){
        #         return true;
        #     }
        # A trivial-default constant: the base
        # returns false, the four overrides return
        # true. It takes no params, so no input
        # schema is upserted (the N2486/N2422
        # zero-param contract precedent). One new
        # result symbol: is_buffered. The N2591
        # ledger entry is shared by all five bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2587/N2589/N2590).
        self.assertIn(
            'OreMedianFilter.isBuffered()',
            ledger['N2591']['java_method'],
        )
        self.assertIn(
            'source_ore_median_filter_is_buffered_state_result.is_buffered',
            ledger['N2591']['source_symbols'],
        )
        self.assertIn(
            'SourceGenerateFilterState.source_ore_median_filter_is_buffered_state',
            ledger['N2591']['godot_owner'],
        )
        self.assertIn(
            '/root/C08OreMedianFilterIsBufferedProof',
            ledger['N2591']['runtime_proof'],
        )
        for name in [
            'test_c08_ore_median_filter_is_buffered_registration',
            'test_all_c08_ore_median_filter_is_buffered_input_evidence_is_exact',
            'test_ore_median_filter_is_buffered_state',
            'test_reference_graph_and_actual_c08_ore_median_filter_is_buffered',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2591']['tests'])
        for symbol_name in [
            'source_ore_median_filter_is_buffered_state_result.is_buffered',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_ore_median_filter_is_buffered_state'))
        self.assertTrue(ledger['N2591']['deferred_exprs'])

    def test_all_c08_ore_median_filter_is_buffered_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_ore_median_filter_is_buffered_state_result.is_buffered',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_ore_median_filter_is_buffered_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/OreMedianFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2591']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ore_median_filter_is_buffered_state(self):
        filter_state = FILTER_STATE.read_text(encoding='utf-8')
        # OreMedianFilter.isBuffered() (OreMedianFilter.java:26-28) returns
        # the CONSTANT true (a trivial-default).
        # It takes no params (the N2486/N2422
        # zero-param precedent). This slice ports
        # ONLY isBuffered(): it does NOT touch
        # isPost() (the C8-23 SLOT-B family) or
        # icon() (C11 presentation).
        self.assertIn('static func source_ore_median_filter_is_buffered_state() -> Dictionary:', filter_state)
        self.assertIn('return {"is_buffered": true}', filter_state)
        # Placement: base first, then subclasses
        # alphabetically -- GenerateFilter ->
        # BlendFilter -> DistortFilter ->
        # MedianFilter -> OreMedianFilter.
        self.assertLess(
            filter_state.index('static func source_generate_filter_is_buffered_state('),
            filter_state.index('static func source_blend_filter_is_buffered_state('),
        )
        self.assertLess(
            filter_state.index('static func source_blend_filter_is_buffered_state('),
            filter_state.index('static func source_distort_filter_is_buffered_state('),
        )
        self.assertLess(
            filter_state.index('static func source_distort_filter_is_buffered_state('),
            filter_state.index('static func source_median_filter_is_buffered_state('),
        )
        self.assertLess(
            filter_state.index('static func source_median_filter_is_buffered_state('),
            filter_state.index('static func source_ore_median_filter_is_buffered_state('),
        )
        # The proof calls the pure function with no
        # inputs (no live tick, no game state) and
        # pins the constant true as a real bool.
        proof = IS_BUFFERED_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ore_median_filter_is_buffered(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08OreMedianFilterIsBufferedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ORE_MEDIAN_FILTER_IS_BUFFERED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
