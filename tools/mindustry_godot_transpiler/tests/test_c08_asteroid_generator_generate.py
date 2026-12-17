import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AsteroidGeneratorGenerateProof.gd'

PROOF_KEYS = ['asteroid_gen_seed_center', 'asteroid_gen_spawn_side0', 'asteroid_gen_spawn_sides', 'asteroid_gen_ops_order', 'asteroid_gen_ore_scales', 'asteroid_gen_rules', 'asteroid_gen_background', 'asteroid_gen_keys']

EXPECTED_EXPRS = ['    public void generate(){', '        seed = state.rules.sector.planet.id;', '        int sx = width/2, sy = height/2;', '        rand = new Rand(seed);', '        tiles.eachTile(t -> t.setFloor(background));', '        asteroid(sx, sy, rand.random(30, 50));', '        int amount = rand.random(min, max);', '        int smalls = rand.random(min, max) * 3;', '        decoration(0.017f);', '        oreAround(Blocks.oreLead, Blocks.stoneWall, 3, 70f, 0.6f * leadScale);', '        int spawnSide = rand.random(3);', '        int sizeOffset = width / 2 - 1;', '        Schematics.placeLaunchLoadout(sx, sy);', '        state.rules.dragMultiplier = 0.7f; //yes, space actually has 0 drag but true 0% drag is very annoying', '        state.rules.borderDarkness = false;', '        state.rules.waves = true;', '        state.rules.hideSpawns = false;', '        state.rules.spawns = Waves.generate(0.5f, rand, false, true, false);']

INPUT_SYMBOLS = ['source_asteroid_generator_generate_state_input.planet_id', 'source_asteroid_generator_generate_state_input.width', 'source_asteroid_generator_generate_state_input.height', 'source_asteroid_generator_generate_state_input.min', 'source_asteroid_generator_generate_state_input.max', 'source_asteroid_generator_generate_state_input.center_radius', 'source_asteroid_generator_generate_state_input.asteroids', 'source_asteroid_generator_generate_state_input.small_asteroids', 'source_asteroid_generator_generate_state_input.spawn_side', 'source_asteroid_generator_generate_state_input.sector_planet', 'source_asteroid_generator_generate_state_input.waves_result', 'source_asteroid_generator_generate_state_input.lead_scale', 'source_asteroid_generator_generate_state_input.copper_scale', 'source_asteroid_generator_generate_state_input.thorium_scl', 'source_asteroid_generator_generate_state_input.graphite_scale', 'source_asteroid_generator_generate_state_input.beryllium_scale', 'source_asteroid_generator_generate_state_result.seed', 'source_asteroid_generator_generate_state_result.sx', 'source_asteroid_generator_generate_state_result.sy', 'source_asteroid_generator_generate_state_result.spawn_x', 'source_asteroid_generator_generate_state_result.spawn_y', 'source_asteroid_generator_generate_state_result.planet_background', 'source_asteroid_generator_generate_state_result.drag_multiplier', 'source_asteroid_generator_generate_state_result.border_darkness', 'source_asteroid_generator_generate_state_result.waves', 'source_asteroid_generator_generate_state_result.hide_spawns', 'source_asteroid_generator_generate_state_result.spawns', 'source_asteroid_generator_generate_state_result.ops']


class C08AsteroidGeneratorGenerateTests(unittest.TestCase):
    def test_c08_asteroid_generator_generate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('AsteroidGenerator.generate()', ledger['N2833']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2833']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_asteroid_generator_generate_state', ledger['N2833']['godot_owner'])
        self.assertIn('/root/C08AsteroidGeneratorGenerateProof', ledger['N2833']['runtime_proof'])
        for name in ['test_c08_asteroid_generator_generate_registration', 'test_all_c08_asteroid_generator_generate_input_evidence_is_exact', 'test_asteroid_generator_generate_state', 'test_reference_graph_and_actual_c08_asteroid_generator_generate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2833']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_asteroid_generator_generate_state'))
        self.assertTrue(ledger['N2833']['deferred_exprs'])

    def test_all_c08_asteroid_generator_generate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_asteroid_generator_generate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/AsteroidGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2833']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_asteroid_generator_generate_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_asteroid_generator_generate_state(planet_id: int, width: int, height: int, min: int, max: int, center_radius: int, asteroids: Array, small_asteroids: Array, spawn_side: int, sector_planet: Variant, waves_result: Variant, lead_scale: float, copper_scale: float, thorium_scl: float, graphite_scale: float, beryllium_scale: float) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_asteroid_generator_generate_state('),
            state.index('static func source_asteroid_generator_get_sector_size_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_asteroid_generator_generate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AsteroidGeneratorGenerateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ASTEROID_GENERATOR_GENERATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
