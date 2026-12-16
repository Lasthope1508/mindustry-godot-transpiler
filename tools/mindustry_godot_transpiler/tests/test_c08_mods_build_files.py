import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsBuildFilesProof.gd'

PROOF_KEYS = ['build_tree_paths_directory_mod', 'build_tree_paths_zip_folder', 'build_special_folders_skipped', 'build_bundles_collected', 'build_bundle_locale_chain', 'build_bundle_load_error_logged', 'build_event_before_bundle_load', 'build_substring_bounds_error']

EXPECTED_EXPRS = ['    private void buildFiles(){', '            boolean zipFolder = !mod.file.isDirectory() && mod.root.parent() != null;', '                        bundles.get(name, Seq::new).add(file);', '        Events.fire(new FileTreeInitEvent());', '                    Log.err("Error loading bundle: " + file + "/" + locale, e);']

INPUT_SYMBOLS = ['source_mods_build_files_state_input.mods', 'source_mods_build_files_state_input.special_folders', 'source_mods_build_files_state_input.bundle_chain', 'source_mods_build_files_state_input.reader_outcomes', 'source_mods_build_files_state_result.ops', 'source_mods_build_files_state_result.bundles', 'source_mods_build_files_state_result.error']


class C08ModsBuildFilesTests(unittest.TestCase):
    def test_c08_mods_build_files_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.buildFiles()', ledger['N2809']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2809']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_build_files_state', ledger['N2809']['godot_owner'])
        self.assertIn('/root/C08ModsBuildFilesProof', ledger['N2809']['runtime_proof'])
        for name in ['test_c08_mods_build_files_registration', 'test_all_c08_mods_build_files_input_evidence_is_exact', 'test_mods_build_files_state', 'test_reference_graph_and_actual_c08_mods_build_files']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2809']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_build_files_state'))
        self.assertTrue(ledger['N2809']['deferred_exprs'])

    def test_all_c08_mods_build_files_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_build_files_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2809']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_build_files_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_locate_mod_state('), state_text.index('static func source_mods_build_files_state('))
        self.assertLess(state_text.index('static func source_mods_build_files_state('), state_text.index('static func source_mods_download_dependencies_state('))
        self.assertIn('static func source_mods_build_files_state(mods: Array, special_folders: Array, bundle_chain: Array, reader_outcomes: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_build_files(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsBuildFilesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_BUILD_FILES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
