import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LoadedModCreateSteamFolderProof.gd'

PROOF_KEYS = [
    'create_steam_folder_passthrough_path',
    'create_steam_folder_folder_path',
    'create_steam_folder_returns_one_key_envelope',
    'create_steam_folder_result_has_key',
    'create_steam_folder_deterministic',
    'create_steam_folder_stateless_across_calls',
    'create_steam_folder_distinct_inputs_distinct_outputs',
    'create_steam_folder_empty_path',
]

EXPECTED_EXPRS = [
    '        public Fi createSteamFolder(String id){',
    '            return file;',
    '    public static class LoadedMod implements Publishable, Disposable{',
]


class C08LoadedModCreateSteamFolderTests(unittest.TestCase):
    def test_c08_loaded_mod_create_steam_folder_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # LoadedMod.createSteamFolder(String) (Mods.java:1385-1387) is one of the
        # fifteen bundled methods of N2620 (batch
        # C8-28 SLOT-A5, Tier A). Frame: the GD
        # function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'LoadedMod.createSteamFolder(String)',
            ledger['N2620']['java_method'],
        )
        for symbol_name in [
                'source_loaded_mod_create_steam_folder_state_input.file_path',
                'source_loaded_mod_create_steam_folder_state_result.steam_folder',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2620']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_loaded_mod_create_steam_folder_state',
            ledger['N2620']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LoadedModCreateSteamFolderProof',
            ledger['N2620']['runtime_proof'],
        )
        for name in [
                'test_c08_loaded_mod_create_steam_folder_registration',
                'test_all_c08_loaded_mod_create_steam_folder_input_evidence_is_exact',
                'test_loaded_mod_create_steam_folder_state',
                'test_reference_graph_and_actual_c08_loaded_mod_create_steam_folder',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2620']['tests'])
        for symbol_name in [
                'source_loaded_mod_create_steam_folder_state_input.file_path',
                'source_loaded_mod_create_steam_folder_state_result.steam_folder',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_create_steam_folder_state'))
        self.assertTrue(ledger['N2620']['deferred_exprs'])

    def test_all_c08_loaded_mod_create_steam_folder_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_loaded_mod_create_steam_folder_state_input.file_path',
                'source_loaded_mod_create_steam_folder_state_result.steam_folder',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_create_steam_folder_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2620']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_loaded_mod_create_steam_folder_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # LoadedMod.createSteamFolder(String) (Mods.java:1385-1387):
        # the GD function follows the frame of the
        # C8-26 SLOT-A10 draft: precomputed values
        # in, result envelope out. Function order in
        # the GD file follows the Java order.
        self.assertIn('static func source_loaded_mod_create_steam_folder_state(file_path: String) -> Dictionary:', gd_state)
        self.assertIn('return {"steam_folder": file_path}', gd_state)
        self.assertLess(gd_state.index('static func source_loaded_mod_steam_tag_state('), gd_state.index('static func source_loaded_mod_create_steam_folder_state('))
        self.assertLess(gd_state.index('static func source_loaded_mod_create_steam_folder_state('), gd_state.index('static func source_loaded_mod_create_steam_preview_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_loaded_mod_create_steam_folder(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LoadedModCreateSteamFolderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOADED_MOD_CREATE_STEAM_FOLDER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
