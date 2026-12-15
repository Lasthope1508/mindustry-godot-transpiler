import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WeatherWeatherStateCompUpdateProof.gd'

PROOF_KEYS = ['weather_comp_update_fade_in', 'weather_comp_update_lerp_delta', 'weather_comp_update_life_decrement', 'weather_comp_update_ops_order', 'weather_comp_update_remove', 'weather_comp_update_no_remove_at_zero', 'weather_comp_update_null_weather_throws', 'weather_comp_update_identity']

EXPECTED_EXPRS = ['        public void update(){', '            if(life < fadeTime){', '                opacity = Math.min(life / fadeTime, opacity);', '                opacity = Mathf.lerpDelta(opacity, 1f, 0.004f);', '            life -= Time.delta;', '            weather.update(self());', '            weather.updateEffect(self());', '            if(life < 0){', '                remove();', '        }']

INPUT_SYMBOLS = ['source_weather_weather_state_comp_update_state_input.entity', 'source_weather_weather_state_comp_update_state_input.time_delta', 'source_weather_weather_state_comp_update_state_result.entity', 'source_weather_weather_state_comp_update_state_result.ops', 'source_weather_weather_state_comp_update_state_result.removed', 'source_weather_weather_state_comp_update_state_result.throws']


class C08WeatherWeatherStateCompUpdateTests(unittest.TestCase):
    def test_c08_weather_weather_state_comp_update_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Weather.WeatherStateComp.update()', ledger['N2782']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2782']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_weather_weather_state_comp_update_state', ledger['N2782']['godot_owner'])
        self.assertIn('/root/C08WeatherWeatherStateCompUpdateProof', ledger['N2782']['runtime_proof'])
        for name in ['test_c08_weather_weather_state_comp_update_registration', 'test_all_c08_weather_weather_state_comp_update_input_evidence_is_exact', 'test_weather_weather_state_comp_update_state', 'test_reference_graph_and_actual_c08_weather_weather_state_comp_update']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2782']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_weather_state_comp_update_state'))
        self.assertTrue(ledger['N2782']['deferred_exprs'])

    def test_all_c08_weather_weather_state_comp_update_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_weather_weather_state_comp_update_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Weather.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2782']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_weather_weather_state_comp_update_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_weather_weather_state_comp_update_state(entity: Dictionary, time_delta: float) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_weather_weather_state_comp_init_state('),
            state.index('static func source_weather_weather_state_comp_update_state('),
        )
        self.assertLess(
            state.index('static func source_weather_weather_state_comp_update_state('),
            state.index('static func source_sector_preset_is_hidden_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_weather_weather_state_comp_update(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WeatherWeatherStateCompUpdateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WEATHER_WEATHER_STATE_COMP_UPDATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
