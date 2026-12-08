import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsGetConfigProof.gd'

PROOF_KEYS = [
    "mods_get_config_joins_json",
    "mods_get_config_empty_folder",
    "mods_get_config_nested_folder",
    "mods_get_config_suffix_is_json",
    "mods_get_config_starts_with_folder",
    "mods_get_config_returns_string",
    "mods_get_config_result_has_key",
    "mods_get_config_result_size_one",
]

EXPECTED_EXPRS = [
    "    public Fi getConfig(Mod mod){",
    "        return getConfigFolder(mod).child(\"config.json\");",
    "public class Mods implements Loadable{",
]

INPUT_SYMBOLS = [
    "source_mods_get_config_state_input.config_folder_path",
    "source_mods_get_config_state_result.config",
]


class C08ModsGetConfigTests(unittest.TestCase):
    def test_c08_mods_get_config_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mods.getConfig(Mod) (core/src/mindustry/mod/Mods.java) is one of the thirteen
        # bundled methods of N2631 (batch C8-31,
        # C8-29 SLOT-A13, Tier A,
        # draft section 1 -- the whole mod singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2631 ports DataAssetCache.has(String), DataPatcher.getAddedContent(), DataPatcher.isPatched(Object), Mod.getConfigFolder(), Mod.getConfig(), Mods.getConfig(Mod), Scripts.getClass(Object), Scripts.newFloats(int), ContentAsset.getData(), PatchAsset.getData(), DataAssetType.create(), DataAssetType.localized(), ImageAsset.isGenerated()):
        #     public Fi getConfig(Mod mod){
        #         return getConfigFolder(mod).child("config.json");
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
            'Mods.getConfig(Mod)',
            ledger['N2631']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2631']['source_symbols'])
        self.assertIn(
            'SourceModsState.source_mods_get_config_state',
            ledger['N2631']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModsGetConfigProof',
            ledger['N2631']['runtime_proof'],
        )
        for name in [
        "test_c08_mods_get_config_registration",
        "test_all_c08_mods_get_config_input_evidence_is_exact",
        "test_mods_get_config_state",
        "test_reference_graph_and_actual_c08_mods_get_config",
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2631']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_config_state'))
        self.assertTrue(ledger['N2631']['deferred_exprs'])

    def test_all_c08_mods_get_config_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_config_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2631']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_get_config_state(self):
        state = MODS_STATE.read_text(encoding='utf-8')
        # Mods.getConfig(Mod) (core/src/mindustry/mod/Mods.java)
        # getConfigFolder(mod) is resolved by the frame (see Mods.java:64-69); GD only appends "/config.json".
        for line in [
        "static func source_mods_get_config_state(config_folder_path: String) -> Dictionary:",
        "\treturn {\"config\": config_folder_path + \"/config.json\"}",
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: Mods.getConfig(Mod) sits after static func source_mods_main_loader_state(main_loader: Variant) -> Dictionary:
        self.assertLess(
            state.index("static func source_mods_main_loader_state(main_loader: Variant) -> Dictionary:"),
            state.index("static func source_mods_get_config_state(config_folder_path: String) -> Dictionary:"),
        )
        # and before static func source_mods_get_mod_string_state(found_name: Variant) -> Dictionary:.
        self.assertLess(
            state.index("static func source_mods_get_config_state(config_folder_path: String) -> Dictionary:"),
            state.index("static func source_mods_get_mod_string_state(found_name: Variant) -> Dictionary:"),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_get_config(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsGetConfigProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_GET_CONFIG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
