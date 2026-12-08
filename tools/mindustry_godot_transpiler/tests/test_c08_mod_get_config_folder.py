import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModGetConfigFolderProof.gd'

PROOF_KEYS = [
    "mod_get_config_folder_passthrough",
    "mod_get_config_folder_empty",
    "mod_get_config_folder_nested",
    "mod_get_config_folder_trailing_slash",
    "mod_get_config_folder_with_spaces",
    "mod_get_config_folder_returns_string",
    "mod_get_config_folder_result_has_key",
    "mod_get_config_folder_result_size_one",
]

EXPECTED_EXPRS = [
    "    public Fi getConfigFolder(){",
    "        return Vars.mods.getConfigFolder(this);",
    "public abstract class Mod{",
]

INPUT_SYMBOLS = [
    "source_mod_get_config_folder_state_input.folder_path",
    "source_mod_get_config_folder_state_result.config_folder",
]


class C08ModGetConfigFolderTests(unittest.TestCase):
    def test_c08_mod_get_config_folder_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mod.getConfigFolder() (core/src/mindustry/mod/Mod.java) is one of the thirteen
        # bundled methods of N2631 (batch C8-31,
        # C8-29 SLOT-A13, Tier A,
        # draft section 1 -- the whole mod singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2631 ports DataAssetCache.has(String), DataPatcher.getAddedContent(), DataPatcher.isPatched(Object), Mod.getConfigFolder(), Mod.getConfig(), Mods.getConfig(Mod), Scripts.getClass(Object), Scripts.newFloats(int), ContentAsset.getData(), PatchAsset.getData(), DataAssetType.create(), DataAssetType.localized(), ImageAsset.isGenerated()):
        #     public Fi getConfigFolder(){
        #         return Vars.mods.getConfigFolder(this);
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
            'Mod.getConfigFolder()',
            ledger['N2631']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2631']['source_symbols'])
        self.assertIn(
            'SourceModsState.source_mod_get_config_folder_state',
            ledger['N2631']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModGetConfigFolderProof',
            ledger['N2631']['runtime_proof'],
        )
        for name in [
        "test_c08_mod_get_config_folder_registration",
        "test_all_c08_mod_get_config_folder_input_evidence_is_exact",
        "test_mod_get_config_folder_state",
        "test_reference_graph_and_actual_c08_mod_get_config_folder",
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2631']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_get_config_folder_state'))
        self.assertTrue(ledger['N2631']['deferred_exprs'])

    def test_all_c08_mod_get_config_folder_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_get_config_folder_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mod.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2631']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mod_get_config_folder_state(self):
        state = MODS_STATE.read_text(encoding='utf-8')
        # Mod.getConfigFolder() (core/src/mindustry/mod/Mod.java)
        # Delegate into Vars.mods.getConfigFolder(this); Fi is a path String in the frame.
        for line in [
        "static func source_mod_get_config_folder_state(folder_path: String) -> Dictionary:",
        "\treturn {\"config_folder\": folder_path}",
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: Mod.getConfigFolder() sits after static func source_mods_list_state(mods: Array) -> Dictionary:
        self.assertLess(
            state.index("static func source_mods_list_state(mods: Array) -> Dictionary:"),
            state.index("static func source_mod_get_config_folder_state(folder_path: String) -> Dictionary:"),
        )
        # and before static func source_loaded_mod_is_java_state(meta_java: bool, main_present: bool, meta_main_present: bool) -> Dictionary:.
        self.assertLess(
            state.index("static func source_mod_get_config_folder_state(folder_path: String) -> Dictionary:"),
            state.index("static func source_loaded_mod_is_java_state(meta_java: bool, main_present: bool, meta_main_present: bool) -> Dictionary:"),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mod_get_config_folder(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModGetConfigFolderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MOD_GET_CONFIG_FOLDER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
