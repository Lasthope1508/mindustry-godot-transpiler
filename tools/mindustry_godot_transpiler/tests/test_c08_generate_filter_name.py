import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATE_FILTER_STATE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GenerateFilterNameProof.gd'

PROOF_KEYS = [
    'name_returns_localized_value',
    'name_passes_through_other_localized',
    'name_empty_localized_stays_empty',
    'name_is_string',
    'name_returns_one_key_envelope',
    'name_result_has_name_key',
    'name_deterministic',
    'name_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public String name(){',
    '        return Core.bundle.get("filter." + simpleName());',
    'public abstract class GenerateFilter implements Cloneable, Serializable{',
]


class C08GenerateFilterNameTests(unittest.TestCase):
    def test_c08_generate_filter_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # GenerateFilter.name() (GenerateFilter.java:83-84) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'GenerateFilter.name()',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_generate_filter_name_state_input.simple_name',
            'source_generate_filter_name_state_input.localized',
            'source_generate_filter_name_state_result.name',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_generate_filter_name_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08GenerateFilterNameProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_generate_filter_name_registration',
            'test_all_c08_generate_filter_name_input_evidence_is_exact',
            'test_generate_filter_name_state',
            'test_reference_graph_and_actual_c08_generate_filter_name',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_generate_filter_name_state_input.simple_name',
            'source_generate_filter_name_state_input.localized',
            'source_generate_filter_name_state_result.name',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_name_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_generate_filter_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_generate_filter_name_state_input.simple_name',
            'source_generate_filter_name_state_input.localized',
            'source_generate_filter_name_state_result.name',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/GenerateFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_generate_filter_name_state(self):
        gd_state = GENERATE_FILTER_STATE.read_text(encoding='utf-8')
        # GenerateFilter.name() (GenerateFilter.java:83-84):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_generate_filter_name_state(simple_name: String, localized: String) -> Dictionary:', gd_state)
        self.assertIn('return {"name": localized}', gd_state)
        self.assertLess(gd_state.index('static func source_generate_filter_simple_name_state('), gd_state.index('static func source_generate_filter_name_state('))
        self.assertLess(gd_state.index('static func source_generate_filter_name_state('), gd_state.index('static func source_generate_filter_is_buffered_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_generate_filter_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GenerateFilterNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GENERATE_FILTER_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
