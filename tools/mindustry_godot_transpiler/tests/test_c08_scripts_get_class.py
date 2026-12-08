import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS_STATE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsGetClassProof.gd'

PROOF_KEYS = [
    "scripts_get_class_null_returns_null",
    "scripts_get_class_present_returns_name",
    "scripts_get_class_present_other_name",
    "scripts_get_class_null_type_is_nil",
    "scripts_get_class_present_returns_string",
    "scripts_get_class_ignores_name_when_absent",
    "scripts_get_class_result_has_key",
    "scripts_get_class_result_size_one",
]

EXPECTED_EXPRS = [
    "    public Class<?> getClass(Object object){",
    "        return object == null ? null : object.getClass();",
    "public class Scripts implements Disposable{",
]

INPUT_SYMBOLS = [
    "source_scripts_get_class_state_input.object_present",
    "source_scripts_get_class_state_input.class_name_value",
    "source_scripts_get_class_state_result.class",
]


class C08ScriptsGetClassTests(unittest.TestCase):
    def test_c08_scripts_get_class_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Scripts.getClass(Object) (core/src/mindustry/mod/Scripts.java) is one of the thirteen
        # bundled methods of N2631 (batch C8-31,
        # C8-29 SLOT-A13, Tier A,
        # draft section 1 -- the whole mod singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2631 ports DataAssetCache.has(String), DataPatcher.getAddedContent(), DataPatcher.isPatched(Object), Mod.getConfigFolder(), Mod.getConfig(), Mods.getConfig(Mod), Scripts.getClass(Object), Scripts.newFloats(int), ContentAsset.getData(), PatchAsset.getData(), DataAssetType.create(), DataAssetType.localized(), ImageAsset.isGenerated()):
        #     public Class<?> getClass(Object object){
        #         return object == null ? null : object.getClass();
        # The N2631 ledger entry is shared by all thirteen bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629/N2630).
        self.assertIn(
            'Scripts.getClass(Object)',
            ledger['N2631']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2631']['source_symbols'])
        self.assertIn(
            'SourceScriptsState.source_scripts_get_class_state',
            ledger['N2631']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ScriptsGetClassProof',
            ledger['N2631']['runtime_proof'],
        )
        for name in [
        "test_c08_scripts_get_class_registration",
        "test_all_c08_scripts_get_class_input_evidence_is_exact",
        "test_scripts_get_class_state",
        "test_reference_graph_and_actual_c08_scripts_get_class",
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2631']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_get_class_state'))
        self.assertTrue(ledger['N2631']['deferred_exprs'])

    def test_all_c08_scripts_get_class_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_get_class_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2631']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_get_class_state(self):
        state = SCRIPTS_STATE.read_text(encoding='utf-8')
        # Scripts.getClass(Object) (core/src/mindustry/mod/Scripts.java)
        # Reflection: the frame hands the effective class name precomputed (the GenerateFilter.simpleName precedent); `class_name` is a GDScript keyword, so the parameter is `class_name_value`.
        for line in [
        "static func source_scripts_get_class_state(object_present: bool, class_name_value: String) -> Dictionary:",
        "\treturn {\"class\": class_name_value if object_present else null}",
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: Scripts.getClass(Object) sits after static func source_scripts_new_floats_state(capacity: int) -> Dictionary:
        self.assertLess(
            state.index("static func source_scripts_new_floats_state(capacity: int) -> Dictionary:"),
            state.index("static func source_scripts_get_class_state(object_present: bool, class_name_value: String) -> Dictionary:"),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_scripts_get_class(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsGetClassProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_GET_CLASS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
