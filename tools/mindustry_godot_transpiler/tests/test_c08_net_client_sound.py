import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientSoundProof.gd'

PROOF_KEYS = ['played_basic', 'volume_clamped_high', 'pitch_clamped_high', 'volume_times_sfx', 'guard_null_sound', 'guard_headless', 'negative_clamped_zero', 'nan_propagates']

EXPECTED_EXPRS = ['    public static void sound(Sound sound, float volume, float pitch, float pan){', '        if(sound == null || headless) return;', '        sound.play(Mathf.clamp(volume, 0, 8f) * Core.audio.sfxVolume, Mathf.clamp(pitch, 0f, 20f), pan, false, false);']

INPUT_SYMBOLS = ['source_net_client_sound_input.sound', 'source_net_client_sound_input.volume', 'source_net_client_sound_input.pitch', 'source_net_client_sound_input.pan', 'source_net_client_sound_input.headless', 'source_net_client_sound_input.sfx_volume', 'source_net_client_sound_result.played', 'source_net_client_sound_result.sound', 'source_net_client_sound_result.volume', 'source_net_client_sound_result.pitch', 'source_net_client_sound_result.pan', 'source_net_client_sound_result.loop', 'source_net_client_sound_result.protect']


class C08NetClientSoundTests(unittest.TestCase):
    def test_c08_net_client_sound_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.sound(Sound, float, float, float)', ledger['N2732']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2732']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_sound_state', ledger['N2732']['godot_owner'])
        self.assertIn('/root/C08NetClientSoundProof', ledger['N2732']['runtime_proof'])
        for name in ['test_c08_net_client_sound_registration', 'test_all_c08_net_client_sound_input_evidence_is_exact', 'test_net_client_sound_state', 'test_reference_graph_and_actual_c08_net_client_sound']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2732']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_sound_state'))
        self.assertTrue(ledger['N2732']['deferred_exprs'])

    def test_all_c08_net_client_sound_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_sound_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2732']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_sound_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_net_client_client_packet_unreliable_state('), state_text.index('static func source_net_client_sound_state('))
        self.assertLess(state_text.index('static func source_net_client_sound_state('), state_text.index('static func source_net_client_sound_at_state('))
        self.assertIn('static func source_net_client_sound_state(sound: Variant, volume: float, pitch: float, pan: float, headless: bool, sfx_volume: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_sound(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientSoundProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_SOUND_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
