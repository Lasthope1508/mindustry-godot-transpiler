import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGeneratorAddWeatherProof.gd'

PROOF_KEYS = ['snow_top_floor', 'rain_and_fog', 'desert_sandstorm', 'spore_storm', 'below_threshold_clears', 'darkness_skipped', 'static_not_counted_water_content', 'overlay_counted_air_skipped']

EXPECTED_EXPRS = ['    public void addWeather(Sector sector, Rules rules){', '        rules.weather.clear();', '        ObjectIntMap<Block> floorc = new ObjectIntMap<>();', '            if(world.getDarkness(tile.x, tile.y) >= 3){', '            if(!tile.block().isStatic()){', '        entries.sort(e -> -e.value);', '        entries.removeAll(e -> e.value < 30);', '        boolean hasSnow = floors.length > 0 && (floors[0].name.contains("ice") || floors[0].name.contains("snow"));', '            rules.weather.add(new WeatherEntry(Weathers.snow));', '            rules.weather.add(new WeatherEntry(Weathers.sporestorm));']

INPUT_SYMBOLS = ['source_planet_generator_add_weather_input.tiles', 'source_planet_generator_add_weather_input.current_weather', 'source_planet_generator_add_weather_input.air_block', 'source_planet_generator_add_weather_input.sand_block', 'source_planet_generator_add_weather_input.water_liquid', 'source_planet_generator_add_weather_result.weather', 'source_planet_generator_add_weather_result.floors', 'source_planet_generator_add_weather_result.has_snow', 'source_planet_generator_add_weather_result.has_rain', 'source_planet_generator_add_weather_result.has_desert', 'source_planet_generator_add_weather_result.has_spores']


class C08PlanetGeneratorAddWeatherTests(unittest.TestCase):
    def test_c08_planet_generator_add_weather_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('PlanetGenerator.addWeather(Sector, Rules)', ledger['N2729']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2729']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_planet_generator_add_weather_state', ledger['N2729']['godot_owner'])
        self.assertIn('/root/C08PlanetGeneratorAddWeatherProof', ledger['N2729']['runtime_proof'])
        for name in ['test_c08_planet_generator_add_weather_registration', 'test_all_c08_planet_generator_add_weather_input_evidence_is_exact', 'test_planet_generator_add_weather_state', 'test_reference_graph_and_actual_c08_planet_generator_add_weather']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2729']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_add_weather_state'))
        self.assertTrue(ledger['N2729']['deferred_exprs'])

    def test_all_c08_planet_generator_add_weather_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_add_weather_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/PlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2729']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_generator_add_weather_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_planet_generator_allow_accelerator_landing_state('), state_text.index('static func source_planet_generator_add_weather_state('))
        self.assertLess(state_text.index('static func source_planet_generator_add_weather_state('), state_text.index('static func source_blank_planet_generator_add_weather_state('))
        self.assertLess(state_text.index('static func source_blank_planet_generator_add_weather_state('), state_text.index('static func source_planet_generator_get_size_scl_state('))
        self.assertIn('static func source_planet_generator_add_weather_state(tiles: Array, current_weather: Array, air_block: String, sand_block: String, water_liquid: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_generator_add_weather(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGeneratorAddWeatherProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GENERATOR_ADD_WEATHER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
