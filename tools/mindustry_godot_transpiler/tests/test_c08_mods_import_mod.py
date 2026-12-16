import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsImportModProof.gd'

PROOF_KEYS = ['import_name_sanitized', 'import_conflict_count_suffix', 'import_ops_order', 'import_settings_enabled_key', 'import_copy_io_rethrows_deletes', 'import_load_other_wraps_io', 'import_load_io_rethrows', 'import_requires_reload_only_success']

EXPECTED_EXPRS = ['    public LoadedMod importMod(Fi file) throws IOException{', "        String baseName = file.nameWithoutExtension().replace(':', '_').replace(' ', '_');", '        while(modDirectory.child(finalName + ".zip").exists()){', '            Core.settings.put("mod-" + loaded.name + "-enabled", true);', '            Events.fire(Trigger.importMod);']

INPUT_SYMBOLS = ['source_mods_import_mod_state_input.file_name_without_extension', 'source_mods_import_mod_state_input.existing_zip_names', 'source_mods_import_mod_state_input.copy_throws', 'source_mods_import_mod_state_input.load_throws', 'source_mods_import_mod_state_input.loaded_name', 'source_mods_import_mod_state_result.ops', 'source_mods_import_mod_state_result.final_name', 'source_mods_import_mod_state_result.dest_name', 'source_mods_import_mod_state_result.loaded', 'source_mods_import_mod_state_result.error', 'source_mods_import_mod_state_result.requires_reload']


class C08ModsImportModTests(unittest.TestCase):
    def test_c08_mods_import_mod_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.importMod(Fi)', ledger['N2809']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2809']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_import_mod_state', ledger['N2809']['godot_owner'])
        self.assertIn('/root/C08ModsImportModProof', ledger['N2809']['runtime_proof'])
        for name in ['test_c08_mods_import_mod_registration', 'test_all_c08_mods_import_mod_input_evidence_is_exact', 'test_mods_import_mod_state', 'test_reference_graph_and_actual_c08_mods_import_mod']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2809']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_import_mod_state'))
        self.assertTrue(ledger['N2809']['deferred_exprs'])

    def test_all_c08_mods_import_mod_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_import_mod_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2809']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_import_mod_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_get_mod_by_class_state('), state_text.index('static func source_mods_import_mod_state('))
        self.assertLess(state_text.index('static func source_mods_import_mod_state('), state_text.index('static func source_mods_wait_for_main_state('))
        self.assertIn('static func source_mods_import_mod_state(file_name_without_extension: String, existing_zip_names: Array, copy_throws: Variant, load_throws: Variant, loaded_name: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_import_mod(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsImportModProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_IMPORT_MOD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
