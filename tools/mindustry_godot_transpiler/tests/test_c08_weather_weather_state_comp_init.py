import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherWeatherStateCompInitProof.gd'

PROOF_KEYS = ['weather_comp_init_sets_weather', 'weather_comp_init_identity', 'weather_comp_init_overwrites', 'weather_comp_init_fields_kept', 'weather_comp_init_null_weather', 'weather_comp_init_result_keys', 'weather_comp_init_repeat_same', 'weather_comp_init_weather_identity']

EXPECTED_EXPRS = ['        void init(Weather weather){', '            this.weather = weather;', '        }']

INPUT_SYMBOLS = ['source_weather_weather_state_comp_init_state_input.entity', 'source_weather_weather_state_comp_init_state_input.weather', 'source_weather_weather_state_comp_init_state_result.entity']


class C08WeatherWeatherStateCompInitTests(unittest.TestCase):
    def test_c08_weather_weather_state_comp_init_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.WeatherStateComp.init(Weather)', ledger['N2782']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2782']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_weather_state_comp_init_state', ledger['N2782']['godot_owner'])
        self.assertIn('/root/C08WeatherWeatherStateCompInitProof', ledger['N2782']['runtime_proof'])
        for name in ['test_c08_weather_weather_state_comp_init_registration', 'test_all_c08_weather_weather_state_comp_init_input_evidence_is_exact', 'test_weather_weather_state_comp_init_state', 'test_reference_graph_and_actual_c08_weather_weather_state_comp_init']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2782']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_weather_state_comp_init_state'))
        self.assertTrue(ledger['N2782']['deferred_exprs'])

    def test_all_c08_weather_weather_state_comp_init_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_weather_state_comp_init_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2782']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_weather_state_comp_init_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_weather_state_comp_init_state(entity: Dictionary, weather: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_weather_create_weather_state('),
            state.index('static func source_weather_weather_state_comp_init_state('),
        )
        self.assertLess(
            state.index('static func source_weather_weather_state_comp_init_state('),
            state.index('static func source_weather_weather_state_comp_update_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_weather_state_comp_init(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherWeatherStateCompInitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_WEATHER_STATE_COMP_INIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
