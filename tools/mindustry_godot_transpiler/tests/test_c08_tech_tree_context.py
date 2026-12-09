import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TECH_TREE_STATE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechTreeContextProof.gd'

PROOF_KEYS = [
    'context_returns_node_when_present',
    'context_null_when_absent',
    'context_absent_is_nil',
    'context_node_fields_preserved',
    'context_returns_one_key_envelope',
    'context_result_has_context_key',
    'context_deterministic',
    'context_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public static @Nullable TechNode context(){',
    '        return context;',
    'public class TechTree{',
]


class C08TechTreeContextTests(unittest.TestCase):
    def test_c08_tech_tree_context_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TechTree.context() (TechTree.java:74-75) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'TechTree.context()',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_tech_tree_context_state_input.context_present',
            'source_tech_tree_context_state_input.context_node',
            'source_tech_tree_context_state_result.context',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceTechTreeState.source_tech_tree_context_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TechTreeContextProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_tech_tree_context_registration',
            'test_all_c08_tech_tree_context_input_evidence_is_exact',
            'test_tech_tree_context_state',
            'test_reference_graph_and_actual_c08_tech_tree_context',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_tech_tree_context_state_input.context_present',
            'source_tech_tree_context_state_input.context_node',
            'source_tech_tree_context_state_result.context',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_context_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_tech_tree_context_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_tech_tree_context_state_input.context_present',
            'source_tech_tree_context_state_input.context_node',
            'source_tech_tree_context_state_result.context',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_tree_context_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_tree_context_state(self):
        gd_state = TECH_TREE_STATE.read_text(encoding='utf-8')
        # TechTree.context() (TechTree.java:74-75):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out.
        self.assertIn('static func source_tech_tree_context_state(context_present: bool, context_node: Dictionary) -> Dictionary:', gd_state)
        self.assertIn('return {"context": context_node if context_present else null}', gd_state)
        self.assertIn('class_name SourceTechTreeState', gd_state)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_tree_context(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechTreeContextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_TREE_CONTEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
