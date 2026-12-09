import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATE_FILTER_STATE = ROOT / 'godot-mindustry/src/game/SourceGenerateFilterState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GenerateFilterSimpleNameProof.gd'

PROOF_KEYS = [
    'simple_name_strips_filter_and_lowercases',
    'simple_name_anonymous_uses_superclass',
    'simple_name_removes_every_filter_occurrence',
    'simple_name_without_filter_unchanged',
    'simple_name_is_string',
    'simple_name_returns_one_key_envelope',
    'simple_name_deterministic',
    'simple_name_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public String simpleName(){',
    '        Class c = getClass();',
    '        if(c.isAnonymousClass()) c = c.getSuperclass();',
    '        return c.getSimpleName().toLowerCase().replace("filter", "");',
    'public abstract class GenerateFilter implements Cloneable, Serializable{',
]


class C08GenerateFilterSimpleNameTests(unittest.TestCase):
    def test_c08_generate_filter_simple_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # GenerateFilter.simpleName() (GenerateFilter.java:76-79) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'GenerateFilter.simpleName()',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_generate_filter_simple_name_state_input.class_name_value',
            'source_generate_filter_simple_name_state_input.is_anonymous',
            'source_generate_filter_simple_name_state_input.superclass_name',
            'source_generate_filter_simple_name_state_result.simple_name',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceGenerateFilterState.source_generate_filter_simple_name_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08GenerateFilterSimpleNameProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_generate_filter_simple_name_registration',
            'test_all_c08_generate_filter_simple_name_input_evidence_is_exact',
            'test_generate_filter_simple_name_state',
            'test_reference_graph_and_actual_c08_generate_filter_simple_name',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_generate_filter_simple_name_state_input.class_name_value',
            'source_generate_filter_simple_name_state_input.is_anonymous',
            'source_generate_filter_simple_name_state_input.superclass_name',
            'source_generate_filter_simple_name_state_result.simple_name',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_simple_name_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_generate_filter_simple_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_generate_filter_simple_name_state_input.class_name_value',
            'source_generate_filter_simple_name_state_input.is_anonymous',
            'source_generate_filter_simple_name_state_input.superclass_name',
            'source_generate_filter_simple_name_state_result.simple_name',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGenerateFilterState.source_generate_filter_simple_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/filters/GenerateFilter.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_generate_filter_simple_name_state(self):
        gd_state = GENERATE_FILTER_STATE.read_text(encoding='utf-8')
        # GenerateFilter.simpleName() (GenerateFilter.java:76-79):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_generate_filter_simple_name_state(class_name_value: String, is_anonymous: bool, superclass_name: String) -> Dictionary:', gd_state)
        self.assertIn('return {"simple_name": (superclass_name if is_anonymous else class_name_value).to_lower().replace("filter", "")}', gd_state)
        self.assertLess(gd_state.index('static func source_generate_filter_simple_name_state('), gd_state.index('static func source_generate_filter_name_state('))
        self.assertLess(gd_state.index('static func source_generate_filter_simple_name_state('), gd_state.index('static func source_generate_filter_is_buffered_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_generate_filter_simple_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GenerateFilterSimpleNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GENERATE_FILTER_SIMPLE_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
