import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataManagerState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataAudioLoaderUnloadProof.gd'

PROOF_KEYS = ['unload_happy_ops_order', 'unload_headless_skips_assets', 'unload_sound_dispose_throws', 'unload_music_dispose_throws', 'unload_asset_throws', 'unload_empty_lists', 'unload_clears_all', 'unload_registered_names_kept_on_throw']

EXPECTED_EXPRS = ['        for(var sound : loadedSounds){', '            sound.dispose();', '        for(var music : loadedMusic){', '        if(!Vars.headless){', '           for(String reg : registered){', '               Core.assets.unload(reg);', '        loadedSounds.clear();', '        loadedMusic.clear();', '        registered.clear();']

INPUT_SYMBOLS = ['source_data_audio_loader_unload_state_input.loaded_sounds', 'source_data_audio_loader_unload_state_input.loaded_music', 'source_data_audio_loader_unload_state_input.registered', 'source_data_audio_loader_unload_state_input.headless', 'source_data_audio_loader_unload_state_result.ops', 'source_data_audio_loader_unload_state_result.loaded_sounds_after', 'source_data_audio_loader_unload_state_result.loaded_music_after', 'source_data_audio_loader_unload_state_result.registered_after', 'source_data_audio_loader_unload_state_result.error', 'source_data_audio_loader_unload_state_result.clears_done']


class C08DataAudioLoaderUnloadTests(unittest.TestCase):
    def test_c08_data_audio_loader_unload_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataAudioLoader.unload()', ledger['N2823']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2823']['source_symbols'])
        self.assertIn('SourceDataManagerState.source_data_audio_loader_unload_state', ledger['N2823']['godot_owner'])
        self.assertIn('/root/C08DataAudioLoaderUnloadProof', ledger['N2823']['runtime_proof'])
        for name in ['test_c08_data_audio_loader_unload_registration', 'test_all_c08_data_audio_loader_unload_input_evidence_is_exact', 'test_data_audio_loader_unload_state', 'test_reference_graph_and_actual_c08_data_audio_loader_unload']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2823']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_audio_loader_unload_state'))
        self.assertTrue(ledger['N2823']['deferred_exprs'])

    def test_all_c08_data_audio_loader_unload_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataManagerState.source_data_audio_loader_unload_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataAudioLoader.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2823']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_audio_loader_unload_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_audio_loader_load_state('), state_text.index('static func source_data_audio_loader_unload_state('))
        self.assertLess(state_text.index('static func source_data_audio_loader_unload_state('), state_text.index('static func source_data_bundle_loader_load_state('))
        self.assertIn('static func source_data_audio_loader_unload_state(loaded_sounds: Array, loaded_music: Array, registered: Array, headless: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_audio_loader_unload(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataAudioLoaderUnloadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_AUDIO_LOADER_UNLOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
