import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherUpdateEffectProof.gd'

PROOF_KEYS = ['weather_update_effect_timer_reset', 'weather_update_effect_apply_ops', 'weather_update_effect_timer_decrement', 'weather_update_effect_none_status', 'weather_update_effect_sound_volume', 'weather_update_effect_sound_floor', 'weather_update_effect_headless_skip', 'weather_update_effect_state_identity']

EXPECTED_EXPRS = ['    public void updateEffect(WeatherState state){', '        if(status != StatusEffects.none){', '            if(state.effectTimer <= 0){', '                state.effectTimer = statusDuration - 5f;', '                Groups.unit.each(u -> {', '                    if(u.checkTarget(statusAir, statusGround)){', '                        u.apply(status, statusDuration);', '                state.effectTimer -= Time.delta;', '        if(!headless && sound != Sounds.none){', '            float noise = soundVolOscMag > 0 ? (float)Math.abs(Noise.rawNoise(Time.time / soundVolOscScl)) * soundVolOscMag : 0;', '            control.sound.loop(sound, Math.max((soundVol + noise) * state.opacity, soundVolMin));', '    }']

INPUT_SYMBOLS = ['source_weather_update_effect_state_input.weather', 'source_weather_update_effect_state_input.state', 'source_weather_update_effect_state_input.units', 'source_weather_update_effect_state_input.time_delta', 'source_weather_update_effect_state_input.headless', 'source_weather_update_effect_state_input.raw_noise', 'source_weather_update_effect_state_result.state', 'source_weather_update_effect_state_result.ops', 'source_weather_update_effect_state_result.visited', 'source_weather_update_effect_state_result.noise', 'source_weather_update_effect_state_result.noise_evaluated']


class C08WeatherUpdateEffectTests(unittest.TestCase):
    def test_c08_weather_update_effect_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.updateEffect(WeatherState)', ledger['N2782']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2782']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_update_effect_state', ledger['N2782']['godot_owner'])
        self.assertIn('/root/C08WeatherUpdateEffectProof', ledger['N2782']['runtime_proof'])
        for name in ['test_c08_weather_update_effect_registration', 'test_all_c08_weather_update_effect_input_evidence_is_exact', 'test_weather_update_effect_state', 'test_reference_graph_and_actual_c08_weather_update_effect']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2782']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_update_effect_state'))
        self.assertTrue(ledger['N2782']['deferred_exprs'])

    def test_all_c08_weather_update_effect_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_update_effect_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2782']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_update_effect_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_update_effect_state(weather: Dictionary, state: Dictionary, units: Array, time_delta: float, headless: bool, raw_noise: float) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_weather_update_state_state('),
            state.index('static func source_weather_update_effect_state('),
        )
        self.assertLess(
            state.index('static func source_weather_update_effect_state('),
            state.index('static func source_weather_is_hidden_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_update_effect(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherUpdateEffectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_UPDATE_EFFECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
