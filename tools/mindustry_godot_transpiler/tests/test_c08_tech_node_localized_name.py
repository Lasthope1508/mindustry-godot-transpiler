import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCETECHTREESTATE_STATE = ROOT / 'godot-mindustry/src/game/SourceTechTreeState.gd'
C08TECHNODELOCALIZEDNAMEPROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TechNodeLocalizedNameProof.gd'

PROOF_KEYS = [
    "localized_name_returns_localized",
    "localized_name_returns_fallback",
    "localized_name_result_is_string",
    "localized_name_returns_one_key_envelope",
    "localized_name_result_has_localized_name_key",
    "localized_name_deterministic",
    "localized_name_not_null",
    "localized_name_differs_from_name",
]

EXPECTED_EXPRS = [
    "        public String localizedName(){",
    "            return Core.bundle.get(\"techtree.\" + name, name);",
    "    public static class TechNode{",
]

INPUT_SYMBOLS = [
    "source_tech_node_localized_name_state_input.name",
    "source_tech_node_localized_name_state_input.localized",
    "source_tech_node_localized_name_state_result.localized_name",
]


class C08TechNodeLocalizedNameTests(unittest.TestCase):
    def test_c08_tech_node_localized_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TechTree.TechNode.localizedName() is one of the thirteen bundled methods of
        # N2628 (batch C8-30, C8-28 SLOT-A10, Tier A).
        self.assertIn(
            'TechTree.TechNode.localizedName()',
            ledger['N2628']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2628']['source_symbols'])
        self.assertIn(
            'SourceTechTreeState.source_tech_node_localized_name_state',
            ledger['N2628']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TechNodeLocalizedNameProof',
            ledger['N2628']['runtime_proof'],
        )
        for name in [
            'test_c08_tech_node_localized_name_registration',
            'test_all_c08_tech_node_localized_name_input_evidence_is_exact',
            'test_tech_node_localized_name_state',
            'test_reference_graph_and_actual_c08_tech_node_localized_name',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2628']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_localized_name_state'))
        self.assertTrue(ledger['N2628']['deferred_exprs'])

    def test_all_c08_tech_node_localized_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTechTreeState.source_tech_node_localized_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/content/TechTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2628']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_tech_node_localized_name_state(self):
        state = SOURCETECHTREESTATE_STATE.read_text(encoding='utf-8')
        #         public String localizedName(){
        #             return Core.bundle.get("techtree." + name, name);
        #         }
        self.assertIn('static func source_tech_node_localized_name_state(name: String, localized: String) -> Dictionary:', state)
        self.assertIn('return {"localized_name": localized}', state)
        self.assertLess(
            state.index('static func source_tech_tree_context_state('),
            state.index('static func source_tech_node_localized_name_state('),
        )
        proof = C08TECHNODELOCALIZEDNAMEPROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_tech_node_localized_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TechNodeLocalizedNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TECH_NODE_LOCALIZED_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
