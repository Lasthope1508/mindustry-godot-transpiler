import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ErekirGenerateProof.gd'

PROOF_KEYS = ['erekir_gen_temp_hot', 'erekir_gen_spawn_trns', 'erekir_gen_ark_liq', 'erekir_gen_detail', 'erekir_gen_ores', 'erekir_gen_vents', 'erekir_gen_retry_materials', 'erekir_gen_rules_ops']

EXPECTED_EXPRS = ['    protected void generate(){', '        float temp = rawTemp(sector.tile.v);', '        if(temp > 0.7){', '                    float noise = noise(x + 782, y, 7, 0.8f, 280f, 1f);', '                    if(noise > 0.62f){', '                    if(noise > 0.635f){', '                    if(noise > 0.55f && floor == Blocks.beryllicStone){', '            if(floor == Blocks.regolith && noise(x, y, 3, 0.4f, 13f, 1f) > 0.59f){', '        float length = width/2.6f;', '        Vec2 trns = Tmp.v1.trns(rand.random(360f), length);', '        spawnX = (int)(trns.x + width/2f), spawnY = (int)(trns.y + height/2f),', '        endX = (int)(-trns.x + width/2f), endY = (int)(-trns.y + height/2f);', '        float maxd = Mathf.dst(width/2f, height/2f);', '        erase(spawnX, spawnY, 15);', '        brush(pathfind(spawnX, spawnY, endX, endY, tile -> (tile.solid() ? 300f : 0f) + maxd - tile.dst(width/2f, height/2f)/10f, Astar.manhattan), 9);', '        erase(endX, endY, 15);', '            if(Math.abs(noise(x, y + 500f, 5, 0.6f, 40f, 1f) - 0.5f) < 0.09f){', '            if(noise > liqThresh){', '        median(2, 0.6, Blocks.arkyciteFloor);', '        blend(Blocks.arkyciteFloor, Blocks.arkyicStone, 4);', '        blend(Blocks.slag, Blocks.yellowStonePlates, 4);', '        distort(5f, 7f);', '        median(3, 0.6, Blocks.slag);', '            if(floor == Blocks.slag && Mathf.within(x, y, spawnX, spawnY, 30f + noise(x, y, 2, 0.8f, 9f, 15f))){', '            if((floor == Blocks.arkyciteFloor || floor == Blocks.arkyicStone) && block.isStatic()){', '            if(floor == Blocks.yellowStonePlates && noise(x + 78 + y, y, 3, 0.8f, 6f, 1f) > 0.44f){', '            if(floor == Blocks.redStone && noise(x + 78 - y, y, 4, 0.73f, 19f, 1f) > 0.63f){', '        inverseFloodFill(tiles.getn(spawnX, spawnY));', '        blend(Blocks.redStoneWall, Blocks.denseRedStone, 4);', '        erase(endX, endY, 6);', '        tiles.getn(endX, endY).setOverlay(Blocks.spawn);', '                    }else if(block != Blocks.carbonWall && noise(x + 782, y, 4, 0.8f, 38f, 1f) > 0.665f){', '                if(noise(x + 150, y + x*2 + 100, 4, 0.8f, 55f, 1f) > 0.76f){', '                if(noise(x + 999, y + 600 - x, 4, 0.63f, 45f, 1f) < 0.27f && floor == Blocks.crystallineStone){', '            if(noise(x + 999, y + 600 - x, 5, 0.8f, 45f, 1f) < 0.44f && floor == Blocks.crystallineStone){', '        int minVents = rand.random(6, 9);', '        while(ventCount < minVents && iterations++ < maxIterations){', '                if(rand.chance(0.00018 * (1 + iterations)) && !Mathf.within(tile.x, tile.y, spawnX, spawnY, 5f)){', '                    int crad = rand.random(6, 14), crad2 = crad * crad;', '        state.rules.placeRangeCheck = true;', '        Schematics.placeLaunchLoadout(spawnX, spawnY);']

INPUT_SYMBOLS = ['source_erekir_generate_state_input.width', 'source_erekir_generate_state_input.height', 'source_erekir_generate_state_input.temp', 'source_erekir_generate_state_input.hot_tiles', 'source_erekir_generate_state_input.regolith_tiles', 'source_erekir_generate_state_input.angle', 'source_erekir_generate_state_input.ark_tiles', 'source_erekir_generate_state_input.detail_tiles', 'source_erekir_generate_state_input.ore_tiles', 'source_erekir_generate_state_input.vent_tiles', 'source_erekir_generate_state_input.min_vents', 'source_erekir_generate_state_input.retry_rounds', 'source_erekir_generate_state_input.default_env', 'source_erekir_generate_state_result.hot_pass', 'source_erekir_generate_state_result.hot_results', 'source_erekir_generate_state_result.regolith_results', 'source_erekir_generate_state_result.length', 'source_erekir_generate_state_result.trns', 'source_erekir_generate_state_result.spawn', 'source_erekir_generate_state_result.end', 'source_erekir_generate_state_result.maxd', 'source_erekir_generate_state_result.ark_results', 'source_erekir_generate_state_result.detail_results', 'source_erekir_generate_state_result.ore_results', 'source_erekir_generate_state_result.vent_count', 'source_erekir_generate_state_result.iterations', 'source_erekir_generate_state_result.retry_results', 'source_erekir_generate_state_result.env', 'source_erekir_generate_state_result.place_range_check', 'source_erekir_generate_state_result.waves', 'source_erekir_generate_state_result.hide_spawns', 'source_erekir_generate_state_result.ops']


class C08ErekirGenerateTests(unittest.TestCase):
    def test_c08_erekir_generate_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ErekirPlanetGenerator.generate()', ledger['N2835']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2835']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_erekir_generate_state', ledger['N2835']['godot_owner'])
        self.assertIn('/root/C08ErekirGenerateProof', ledger['N2835']['runtime_proof'])
        for name in ['test_c08_erekir_generate_registration', 'test_all_c08_erekir_generate_input_evidence_is_exact', 'test_erekir_generate_state', 'test_reference_graph_and_actual_c08_erekir_generate']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2835']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_generate_state'))
        self.assertTrue(ledger['N2835']['deferred_exprs'])

    def test_all_c08_erekir_generate_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_erekir_generate_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/ErekirPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2835']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_erekir_generate_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_erekir_generate_state(width: int, height: int, temp: float, hot_tiles: Array, regolith_tiles: Array, angle: float, ark_tiles: Array, detail_tiles: Array, ore_tiles: Array, vent_tiles: Array, min_vents: int, retry_rounds: Array, default_env: int) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_erekir_planet_generator_gen_tile_state('),
            state.index('static func source_erekir_generate_state('),
        )
        self.assertLess(
            state.index('static func source_erekir_generate_state('),
            state.index('static func source_serpulo_planet_generator_raw_height_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_erekir_generate(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ErekirGenerateProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_EREKIR_GENERATE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
