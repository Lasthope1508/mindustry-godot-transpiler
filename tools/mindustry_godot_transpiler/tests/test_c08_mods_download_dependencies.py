import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsDownloadDependenciesProof.gd'

PROOF_KEYS = ['download_deps_all_succeed', 'download_deps_all_fail_no_reload', 'download_deps_partial', 'download_deps_remove_all_first_occurrence', 'download_deps_ops_order', 'download_deps_empty_import', 'download_deps_input_not_mutated', 'download_deps_remaining_is_copy']

EXPECTED_EXPRS = ['', '    private void downloadDependencies(Seq<String> toImport){', '        Seq<String> remaining = toImport.copy();', '        ui.mods.importDependencies(remaining, () -> {', '            toImport.removeAll(remaining);', '            if(toImport.any()) requiresReload = true;', '            displayDependencyImportStatus(remaining, toImport);']

INPUT_SYMBOLS = ['source_mods_download_dependencies_state_input.to_import', 'source_mods_download_dependencies_state_input.remaining_after_import', 'source_mods_download_dependencies_state_result.remaining', 'source_mods_download_dependencies_state_result.success', 'source_mods_download_dependencies_state_result.requires_reload', 'source_mods_download_dependencies_state_result.ops']


class C08ModsDownloadDependenciesTests(unittest.TestCase):
    def test_c08_mods_download_dependencies_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.downloadDependencies(Seq<String>)', ledger['N2754']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2754']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_download_dependencies_state', ledger['N2754']['godot_owner'])
        self.assertIn('/root/C08ModsDownloadDependenciesProof', ledger['N2754']['runtime_proof'])
        for name in ['test_c08_mods_download_dependencies_registration', 'test_all_c08_mods_download_dependencies_input_evidence_is_exact', 'test_mods_download_dependencies_state', 'test_reference_graph_and_actual_c08_mods_download_dependencies']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2754']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_download_dependencies_state'))
        self.assertTrue(ledger['N2754']['deferred_exprs'])

    def test_all_c08_mods_download_dependencies_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_download_dependencies_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2754']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_download_dependencies_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_locate_mod_state('), state_text.index('static func source_mods_download_dependencies_state('))
        self.assertLess(state_text.index('static func source_mods_download_dependencies_state('), state_text.index('static func source_mods_reload_state('))
        self.assertIn('static func source_mods_download_dependencies_state(to_import: Array, remaining_after_import: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_download_dependencies(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsDownloadDependenciesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_DOWNLOAD_DEPENDENCIES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
