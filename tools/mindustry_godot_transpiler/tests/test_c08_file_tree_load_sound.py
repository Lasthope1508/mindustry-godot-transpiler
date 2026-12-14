import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceFileTreeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08FileTreeLoadSoundProof.gd'

PROOF_KEYS = ['load_sound_headless', 'load_sound_cache_hit_identity', 'load_sound_cache_hit_no_ops', 'load_sound_ogg_preferred', 'load_sound_mp3_fallback', 'load_sound_missing_warns_and_caches', 'load_sound_asset_load_ops', 'load_sound_input_cache_not_mutated']

EXPECTED_EXPRS = ['    public Sound loadSound(String soundName){', '        if(Vars.headless) return Sounds.none;', '        return loadedSounds.get(soundName, () -> {', '            String name = "sounds/" + soundName;', '            String path = getAudioPath(name);', '            var sound = new Sound();', '            if(path == null) return sound;', '            var desc = Core.assets.load(path, Sound.class, new SoundParameter(sound));', '            desc.errored = Throwable::printStackTrace;']

INPUT_SYMBOLS = ['source_file_tree_load_sound_state_input.headless', 'source_file_tree_load_sound_state_input.loaded_cache', 'source_file_tree_load_sound_state_input.name', 'source_file_tree_load_sound_state_input.ogg_exists', 'source_file_tree_load_sound_state_input.mp3_exists', 'source_file_tree_load_sound_state_result.loaded_cache', 'source_file_tree_load_sound_state_result.sound', 'source_file_tree_load_sound_state_result.ops', 'source_file_tree_load_sound_state_result.cached']


class C08FileTreeLoadSoundTests(unittest.TestCase):
    def test_c08_file_tree_load_sound_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('FileTree.loadSound(String)', ledger['N2764']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2764']['source_symbols'])
        self.assertIn('SourceFileTreeState.source_file_tree_load_sound_state', ledger['N2764']['godot_owner'])
        self.assertIn('/root/C08FileTreeLoadSoundProof', ledger['N2764']['runtime_proof'])
        for name in ['test_c08_file_tree_load_sound_registration', 'test_all_c08_file_tree_load_sound_input_evidence_is_exact', 'test_file_tree_load_sound_state', 'test_reference_graph_and_actual_c08_file_tree_load_sound']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2764']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceFileTreeState.source_file_tree_load_sound_state'))
        self.assertTrue(ledger['N2764']['deferred_exprs'])

    def test_all_c08_file_tree_load_sound_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceFileTreeState.source_file_tree_load_sound_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/FileTree.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2764']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_file_tree_load_sound_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_file_tree_load_sound_state(headless: bool, loaded_cache: Dictionary, name: String, ogg_exists: bool, mp3_exists: bool) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_file_tree_load_sound_state("),
            state.index("static func source_file_tree_load_music_state("),
        )
        self.assertLess(
            state.index("static func source_file_tree_resolve_state("),
            state.index("static func source_file_tree_load_sound_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_file_tree_load_sound(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08FileTreeLoadSoundProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_FILE_TREE_LOAD_SOUND_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
