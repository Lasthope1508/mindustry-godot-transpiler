import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsGetConfigFolderProof.gd'

PROOF_KEYS = ['config_folder_path_built', 'config_folder_mkdir_op', 'config_folder_null_load_throws', 'config_folder_throw_message_exact', 'config_folder_throw_no_ops', 'config_folder_empty_name_kept', 'config_folder_nested_directory', 'config_folder_success_no_throw']

EXPECTED_EXPRS = ['', '    public Fi getConfigFolder(Mod mod){', '        ModMeta load = metas.get(mod.getClass());', '        if(load == null) throw new IllegalArgumentException("Mod is not loaded yet (or missing)!");', '        Fi result = modDirectory.child(load.name);', '        result.mkdirs();', '        return result;']

INPUT_SYMBOLS = ['source_mods_get_config_folder_state_input.load_name', 'source_mods_get_config_folder_state_input.mod_directory', 'source_mods_get_config_folder_state_result.folder', 'source_mods_get_config_folder_state_result.ops', 'source_mods_get_config_folder_state_result.throws', 'source_mods_get_config_folder_state_result.message']


class C08ModsGetConfigFolderTests(unittest.TestCase):
    def test_c08_mods_get_config_folder_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.getConfigFolder(Mod)', ledger['N2754']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2754']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_get_config_folder_state', ledger['N2754']['godot_owner'])
        self.assertIn('/root/C08ModsGetConfigFolderProof', ledger['N2754']['runtime_proof'])
        for name in ['test_c08_mods_get_config_folder_registration', 'test_all_c08_mods_get_config_folder_input_evidence_is_exact', 'test_mods_get_config_folder_state', 'test_reference_graph_and_actual_c08_mods_get_config_folder']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2754']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_config_folder_state'))
        self.assertTrue(ledger['N2754']['deferred_exprs'])

    def test_all_c08_mods_get_config_folder_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_config_folder_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2754']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_get_config_folder_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_main_loader_state('), state_text.index('static func source_mods_get_config_folder_state('))
        self.assertLess(state_text.index('static func source_mods_get_config_folder_state('), state_text.index('static func source_mods_get_config_state('))
        self.assertIn('static func source_mods_get_config_folder_state(load_name: Variant, mod_directory: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_get_config_folder(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsGetConfigFolderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_GET_CONFIG_FOLDER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
