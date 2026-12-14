import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceFileTreeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FileTreeGetAudioPathProof.gd'

PROOF_KEYS = ['file_tree_get_audio_path_ops', 'file_tree_get_audio_path_ogg_wins', 'file_tree_get_audio_path_mp3', 'file_tree_get_audio_path_missing_warn', 'file_tree_get_audio_path_null', 'file_tree_get_audio_path_keys', 'file_tree_get_audio_path_repeatable', 'file_tree_get_audio_path_not_empty']

EXPECTED_EXPRS = ['    private static @Nullable String getAudioPath(String name){', '        Fi ogg = Vars.tree.get(name + ".ogg"), mp3 = Vars.tree.get(name + ".mp3");', '        if(ogg.exists()) return name + ".ogg";', '        if(mp3.exists()) return name + ".mp3";', '        Log.warn("Audio file not found: @ (.mp3 or .ogg)", name);']

INPUT_SYMBOLS = ['source_file_tree_get_audio_path_state_input.name', 'source_file_tree_get_audio_path_state_input.ogg_exists', 'source_file_tree_get_audio_path_state_input.mp3_exists', 'source_file_tree_get_audio_path_state_result.ops', 'source_file_tree_get_audio_path_state_result.path', 'source_file_tree_get_audio_path_state_result.warning']


class C08FileTreeGetAudioPathTests(unittest.TestCase):
    def test_c08_file_tree_get_audio_path_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FileTree.getAudioPath(String)', ledger['N2777']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2777']['source_symbols'])
        self.assertIn('SourceFileTreeState.source_file_tree_get_audio_path_state', ledger['N2777']['godot_owner'])
        self.assertIn('/root/C08FileTreeGetAudioPathProof', ledger['N2777']['runtime_proof'])
        for name in ['test_c08_file_tree_get_audio_path_registration', 'test_all_c08_file_tree_get_audio_path_input_evidence_is_exact', 'test_file_tree_get_audio_path_state', 'test_reference_graph_and_actual_c08_file_tree_get_audio_path']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2777']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceFileTreeState.source_file_tree_get_audio_path_state'))
        self.assertTrue(ledger['N2777']['deferred_exprs'])

    def test_all_c08_file_tree_get_audio_path_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceFileTreeState.source_file_tree_get_audio_path_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/FileTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2777']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_file_tree_get_audio_path_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_file_tree_get_audio_path_state(name: String, ogg_exists: bool, mp3_exists: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_file_tree_load_music_state("),
            state.index("static func source_file_tree_get_audio_path_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_file_tree_get_audio_path(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FileTreeGetAudioPathProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FILE_TREE_GET_AUDIO_PATH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
