import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloGenerateProof.gd'

PROOF_KEYS = ['serpulo_gen_rooms_spawn', 'serpulo_gen_naval_boundary', 'serpulo_gen_ores', 'serpulo_gen_thorium_218', 'serpulo_gen_frequencies', 'serpulo_gen_ruins', 'serpulo_gen_attack_winwave', 'serpulo_gen_wave_spacing_ops']

EXPECTED_EXPRS = ['    protected void generate(){', '        cells(4);', '        distort(10f, 12f);', '        float constraint = 1.3f;', '        float radius = width / 2f / Mathf.sqrt3;', '        int rooms = rand.random(2, 5);', '        int enemySpawns = rand.random(1, Math.max((int)(sector.threat * 4), 1));', '        float length = width/2.55f - rand.random(13, 23);', '            if(waterTiles <= 4 || (i + angleStep >= 360)){', '        int connections = rand.random(Math.max(rooms - 1, 1), rooms + 3);', '        cells(1);', '        boolean naval = (float)waters / total >= 0.19f;', '        distort(10f, 6f);', '        Seq<Block> ores = Seq.with(Blocks.oreCopper, Blocks.oreLead);', '        float poles = Math.abs(sector.tile.v.y);', '        if(rand.chance(0.25)){', '            frequencies.add(rand.random(-0.1f, 0.01f) - i * 0.01f + poles * 0.04f);', '        trimDark();', '        median(2);', '        inverseFloodFill(tiles.getn(spawn.x, spawn.y));', '        tech();', '        float difficulty = sector.threat;', '        int ruinCount = rand.random(-2, 4);', '        Schematics.placeLaunchLoadout(spawn.x, spawn.y);', '            state.rules.attackMode = sector.info.attack = true;', '            state.rules.winWave = sector.info.winWave = 10 + 5 * (int)Math.max(difficulty * 10, 1);', '        state.rules.waveSpacing = Mathf.lerp(60 * 65 * 2, 60f * 60f * 1f, Math.max(difficulty - waveTimeDec, 0f));', '        state.rules.waves = true;', '        state.rules.env = sector.planet.defaultEnv;', '        state.rules.enemyCoreBuildRadius = 600f;', '        state.rules.spawns = Waves.generate(difficulty, new Rand(sector.id), state.rules.attackMode, state.rules.attackMode && spawner.countGroundSpawns() == 0, naval);']

INPUT_SYMBOLS = ['source_serpulo_generate_state_input.width', 'source_serpulo_generate_state_input.height', 'source_serpulo_generate_state_input.rooms', 'source_serpulo_generate_state_input.room_positions', 'source_serpulo_generate_state_input.sector_threat', 'source_serpulo_generate_state_input.enemy_spawns', 'source_serpulo_generate_state_input.spawn_candidates', 'source_serpulo_generate_state_input.connections', 'source_serpulo_generate_state_input.connection_pairs', 'source_serpulo_generate_state_input.total', 'source_serpulo_generate_state_input.waters', 'source_serpulo_generate_state_input.seed', 'source_serpulo_generate_state_input.sector_id', 'source_serpulo_generate_state_input.poles', 'source_serpulo_generate_state_input.coal_noise', 'source_serpulo_generate_state_input.titanium_noise', 'source_serpulo_generate_state_input.thorium_noise', 'source_serpulo_generate_state_input.scrap_chance', 'source_serpulo_generate_state_input.freq_randoms', 'source_serpulo_generate_state_input.ruin_count', 'source_serpulo_generate_state_input.ruin_placed', 'source_serpulo_generate_state_input.has_enemy_base', 'source_serpulo_generate_state_input.ground_spawns', 'source_serpulo_generate_state_input.default_env', 'source_serpulo_generate_state_input.waves_result', 'source_serpulo_generate_state_result.radius', 'source_serpulo_generate_state_result.roomseq', 'source_serpulo_generate_state_result.spawn', 'source_serpulo_generate_state_result.enemies', 'source_serpulo_generate_state_result.spawn_attempts', 'source_serpulo_generate_state_result.enemy_spawns_max', 'source_serpulo_generate_state_result.connections_min', 'source_serpulo_generate_state_result.connections_max', 'source_serpulo_generate_state_result.naval', 'source_serpulo_generate_state_result.ores', 'source_serpulo_generate_state_result.frequencies', 'source_serpulo_generate_state_result.thorium_id_checked', 'source_serpulo_generate_state_result.ruin_placed_effective', 'source_serpulo_generate_state_result.attack_mode', 'source_serpulo_generate_state_result.win_wave', 'source_serpulo_generate_state_result.wave_spacing', 'source_serpulo_generate_state_result.waves', 'source_serpulo_generate_state_result.env', 'source_serpulo_generate_state_result.enemy_core_build_radius', 'source_serpulo_generate_state_result.waves_args', 'source_serpulo_generate_state_result.ground_spawns_evaluated', 'source_serpulo_generate_state_result.spawns', 'source_serpulo_generate_state_result.ops']


class C08SerpuloGenerateTests(unittest.TestCase):
    def test_c08_serpulo_generate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.generate()', ledger['N2834']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2834']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_generate_state', ledger['N2834']['godot_owner'])
        self.assertIn('/root/C08SerpuloGenerateProof', ledger['N2834']['runtime_proof'])
        for name in ['test_c08_serpulo_generate_registration', 'test_all_c08_serpulo_generate_input_evidence_is_exact', 'test_serpulo_generate_state', 'test_reference_graph_and_actual_c08_serpulo_generate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2834']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_generate_state'))
        self.assertTrue(ledger['N2834']['deferred_exprs'])

    def test_all_c08_serpulo_generate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_generate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2834']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_generate_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_generate_state(width: int, height: int, rooms: int, room_positions: Array, sector_threat: float, enemy_spawns: int, spawn_candidates: Array, connections: int, connection_pairs: Array, total: int, waters: int, seed: int, sector_id: int, poles: float, coal_noise: float, titanium_noise: float, thorium_noise: float, scrap_chance: bool, freq_randoms: Array, ruin_count: int, ruin_placed: int, has_enemy_base: bool, ground_spawns: int, default_env: int, waves_result: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_serpulo_planet_generator_noise_state('),
            state.index('static func source_serpulo_generate_state('),
        )
        self.assertLess(
            state.index('static func source_serpulo_generate_state('),
            state.index('static func source_serpulo_room_join_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_generate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloGenerateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_GENERATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
