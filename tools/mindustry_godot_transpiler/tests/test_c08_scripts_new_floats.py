import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS_STATE = ROOT / 'godot-mindustry/src/game/SourceScriptsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ScriptsNewFloatsProof.gd'

PROOF_KEYS = [
    "scripts_new_floats_capacity_three_length",
    "scripts_new_floats_capacity_three_all_zero",
    "scripts_new_floats_elements_positive_zero",
    "scripts_new_floats_capacity_zero_empty",
    "scripts_new_floats_capacity_one_single_zero",
    "scripts_new_floats_returns_array",
    "scripts_new_floats_result_has_key",
    "scripts_new_floats_result_size_one",
]

EXPECTED_EXPRS = [
    "    public float[] newFloats(int capacity){",
    "        return new float[capacity];",
    "public class Scripts implements Disposable{",
]

INPUT_SYMBOLS = [
    "source_scripts_new_floats_state_input.capacity",
    "source_scripts_new_floats_state_result.floats",
]


class C08ScriptsNewFloatsTests(unittest.TestCase):
    def test_c08_scripts_new_floats_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Scripts.newFloats(int) (core/src/mindustry/mod/Scripts.java) is one of the thirteen
        # bundled methods of N2631 (batch C8-31,
        # C8-29 SLOT-A13, Tier A,
        # draft section 1 -- the whole mod singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2631 ports DataAssetCache.has(String), DataPatcher.getAddedContent(), DataPatcher.isPatched(Object), Mod.getConfigFolder(), Mod.getConfig(), Mods.getConfig(Mod), Scripts.getClass(Object), Scripts.newFloats(int), ContentAsset.getData(), PatchAsset.getData(), DataAssetType.create(), DataAssetType.localized(), ImageAsset.isGenerated()):
        #     public float[] newFloats(int capacity){
        #         return new float[capacity];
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
            'Scripts.newFloats(int)',
            ledger['N2631']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2631']['source_symbols'])
        self.assertIn(
            'SourceScriptsState.source_scripts_new_floats_state',
            ledger['N2631']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ScriptsNewFloatsProof',
            ledger['N2631']['runtime_proof'],
        )
        for name in [
        "test_c08_scripts_new_floats_registration",
        "test_all_c08_scripts_new_floats_input_evidence_is_exact",
        "test_scripts_new_floats_state",
        "test_reference_graph_and_actual_c08_scripts_new_floats",
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2631']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_new_floats_state'))
        self.assertTrue(ledger['N2631']['deferred_exprs'])

    def test_all_c08_scripts_new_floats_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceScriptsState.source_scripts_new_floats_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Scripts.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2631']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_scripts_new_floats_state(self):
        state = SCRIPTS_STATE.read_text(encoding='utf-8')
        # Scripts.newFloats(int) (core/src/mindustry/mod/Scripts.java)
        # Java `new float[capacity]` is zero-filled; GD builds the Array with a runtime zero (1.0 - 1.0) so no literal 0.0 sign is baked in.
        for line in [
        "static func source_scripts_new_floats_state(capacity: int) -> Dictionary:",
        "\tvar floats: Array = []",
        "\tvar zero: float = 1.0 - 1.0",
        "\tfor i in range(capacity):",
        "\t\tfloats.append(zero)",
        "\treturn {\"floats\": floats}",
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: Scripts.newFloats(int) sits after static func source_scripts_has_errored_state(errored: bool) -> Dictionary:
        self.assertLess(
            state.index("static func source_scripts_has_errored_state(errored: bool) -> Dictionary:"),
            state.index("static func source_scripts_new_floats_state(capacity: int) -> Dictionary:"),
        )
        # and before static func source_scripts_get_class_state(object_present: bool, class_name_value: String) -> Dictionary:.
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

    def test_reference_graph_and_actual_c08_scripts_new_floats(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ScriptsNewFloatsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCRIPTS_NEW_FLOATS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
