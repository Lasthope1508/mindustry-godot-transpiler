import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LoadedModPrePublishProof.gd'

PROOF_KEYS = ['loaded_mod_pre_publish_folder_missing_result', 'loaded_mod_pre_publish_folder_missing_key', 'loaded_mod_pre_publish_preview_not_evaluated', 'loaded_mod_pre_publish_preview_missing_result', 'loaded_mod_pre_publish_preview_missing_key', 'loaded_mod_pre_publish_preview_evaluated', 'loaded_mod_pre_publish_ok_result', 'loaded_mod_pre_publish_ok_no_ops']

EXPECTED_EXPRS = ['    public static class LoadedMod implements Publishable, Disposable{', '        public boolean prePublish(){', '            if(!file.isDirectory()){', '                ui.showErrorMessage("@mod.folder.missing");', '                return false;', '            }', '            if(!file.child("preview.png").exists()){', '                ui.showErrorMessage("@mod.preview.missing");', '            return true;', '        }']

INPUT_SYMBOLS = ['source_loaded_mod_pre_publish_input.is_directory', 'source_loaded_mod_pre_publish_input.preview_exists', 'source_loaded_mod_pre_publish_result.result', 'source_loaded_mod_pre_publish_result.ops', 'source_loaded_mod_pre_publish_result.preview_evaluated']


class C08LoadedModPrePublishTests(unittest.TestCase):
    def test_c08_loaded_mod_pre_publish_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('LoadedMod.prePublish()', ledger['N2757']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2757']['source_symbols'])
        self.assertIn('SourceModsState.source_loaded_mod_pre_publish_state', ledger['N2757']['godot_owner'])
        self.assertIn('/root/C08LoadedModPrePublishProof', ledger['N2757']['runtime_proof'])
        for name in ['test_c08_loaded_mod_pre_publish_registration', 'test_all_c08_loaded_mod_pre_publish_input_evidence_is_exact', 'test_loaded_mod_pre_publish_state', 'test_reference_graph_and_actual_c08_loaded_mod_pre_publish']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2757']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_pre_publish_state'))
        self.assertTrue(ledger['N2757']['deferred_exprs'])

    def test_all_c08_loaded_mod_pre_publish_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_pre_publish_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2757']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_loaded_mod_pre_publish_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_loaded_mod_create_steam_preview_state('), state_text.index('static func source_loaded_mod_pre_publish_state('))
        self.assertLess(state_text.index('static func source_loaded_mod_pre_publish_state('), state_text.index('static func _strings_truncate('))
        self.assertIn('static func source_loaded_mod_pre_publish_state(is_directory: bool, preview_exists: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_loaded_mod_pre_publish(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LoadedModPrePublishProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOADED_MOD_PRE_PUBLISH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
