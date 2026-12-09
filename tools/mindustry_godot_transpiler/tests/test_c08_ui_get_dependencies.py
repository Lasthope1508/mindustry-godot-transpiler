import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SOURCEUISTATE_STATE = ROOT / 'godot-mindustry/src/game/SourceUIState.gd'
C08UIGETDEPENDENCIESPROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08UIGetDependenciesProof.gd'

PROOF_KEYS = [
    "get_dependencies_returns_four",
    "get_dependencies_first_is_control",
    "get_dependencies_second_is_outline_font",
    "get_dependencies_third_is_default_font",
    "get_dependencies_fourth_is_mods",
    "get_dependencies_returns_one_key_envelope",
    "get_dependencies_result_has_dependencies_key",
    "get_dependencies_deterministic",
]

EXPECTED_EXPRS = [
    "    public Seq<AssetDescriptor> getDependencies(){",
    "        return Seq.with(new AssetDescriptor<>(Control.class), new AssetDescriptor<>(\"outline\", Font.class), new AssetDescriptor<>(\"default\", Font.class), new AssetDescriptor<>(Mods.class));",
    "public class UI implements ApplicationListener, Loadable{",
]

INPUT_SYMBOLS = [
    "source_ui_get_dependencies_state_result.dependencies",
]


class C08UIGetDependenciesTests(unittest.TestCase):
    def test_c08_ui_get_dependencies_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # UI.getDependencies() is one of the thirteen bundled methods of
        # N2628 (batch C8-30, C8-28 SLOT-A10, Tier A).
        self.assertIn(
            'UI.getDependencies()',
            ledger['N2628']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2628']['source_symbols'])
        self.assertIn(
            'SourceUIState.source_ui_get_dependencies_state',
            ledger['N2628']['godot_owner'],
        )
        self.assertIn(
            '/root/C08UIGetDependenciesProof',
            ledger['N2628']['runtime_proof'],
        )
        for name in [
            'test_c08_ui_get_dependencies_registration',
            'test_all_c08_ui_get_dependencies_input_evidence_is_exact',
            'test_ui_get_dependencies_state',
            'test_reference_graph_and_actual_c08_ui_get_dependencies',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2628']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_get_dependencies_state'))
        self.assertTrue(ledger['N2628']['deferred_exprs'])

    def test_all_c08_ui_get_dependencies_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceUIState.source_ui_get_dependencies_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/UI.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2628']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_ui_get_dependencies_state(self):
        state = SOURCEUISTATE_STATE.read_text(encoding='utf-8')
        #     public Seq<AssetDescriptor> getDependencies(){
        #         return Seq.with(new AssetDescriptor<>(Control.class), new AssetDescriptor<>("outline", Font.class), new AssetDescriptor<>("default", Font.class), new AssetDescriptor<>(Mods.class));
        #     }
        self.assertIn('static func source_ui_get_dependencies_state() -> Dictionary:', state)
        self.assertIn('return {"dependencies": ["Control", "outline:Font", "default:Font", "Mods"]}', state)
        self.assertLess(
            state.index('static func source_ui_get_dependencies_state('),
            state.index('static func source_ui_get_icon_state('),
        )
        proof = C08UIGETDEPENDENCIESPROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_ui_get_dependencies(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08UIGetDependenciesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08UI_GET_DEPENDENCIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
