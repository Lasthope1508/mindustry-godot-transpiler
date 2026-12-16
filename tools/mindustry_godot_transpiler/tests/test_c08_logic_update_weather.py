import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameLoopRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LogicUpdateWeatherProof.gd'

PROOF_KEYS = ['uw_null_weather_removed', 'uw_cooldown_decrements', 'uw_create_when_negative', 'uw_zero_cooldown_no_create', 'uw_always_infinite_duration', 'uw_active_blocks_create', 'uw_cooldown_reset_sum', 'uw_create_args_order']

EXPECTED_EXPRS = ['    protected void updateWeather(){', '        state.rules.weather.removeAll(w -> w.weather == null);', '        for(WeatherEntry entry : state.rules.weather){', '            entry.cooldown -= Time.delta;', '            if((entry.cooldown < 0 || entry.always) && !entry.weather.isActive()){', '                float duration = entry.always ? Float.POSITIVE_INFINITY : Mathf.random(entry.minDuration, entry.maxDuration);', '                entry.cooldown = duration + Mathf.random(entry.minFrequency, entry.maxFrequency);', '                Tmp.v1.setToRandomDirection();', '                Call.createWeather(entry.weather, entry.intensity, duration, Tmp.v1.x, Tmp.v1.y);']

INPUT_SYMBOLS = ['source_logic_update_weather_state_input.entries', 'source_logic_update_weather_state_input.delta', 'source_logic_update_weather_state_result.ops', 'source_logic_update_weather_state_result.entries', 'source_logic_update_weather_state_result.removed', 'source_logic_update_weather_state_result.created']


class LogicUpdateWeatherTests(unittest.TestCase):
    def test_c08_logic_update_weather_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Logic.updateWeather()', ledger['N2813']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2813']['source_symbols'])
        self.assertIn('SourceGameLoopRuntimeState.source_logic_update_weather_state', ledger['N2813']['godot_owner'])
        self.assertIn('/root/C08LogicUpdateWeatherProof', ledger['N2813']['runtime_proof'])
        for name in ['test_c08_logic_update_weather_registration', 'test_all_c08_logic_update_weather_input_evidence_is_exact', 'test_logic_update_weather_state', 'test_reference_graph_and_actual_c08_logic_update_weather']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2813']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_update_weather_state'))
        self.assertTrue(ledger['N2813']['deferred_exprs'])

    def test_all_c08_logic_update_weather_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameLoopRuntimeState.source_logic_update_weather_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/Logic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2813']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_logic_update_weather_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_logic_reset_state('), state_text.index('static func source_logic_update_weather_state('))
        self.assertLess(state_text.index('static func source_logic_update_weather_state('), state_text.index('static func source_logic_sector_capture_state('))
        self.assertIn('static func source_logic_update_weather_state(entries: Array, delta: float) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_logic_update_weather(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LogicUpdateWeatherProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOGIC_UPDATE_WEATHER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
