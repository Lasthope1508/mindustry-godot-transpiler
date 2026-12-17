import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BaseGeneratorGenerateSectorProof.gd'

PROOF_KEYS = ['base_generator_generate_sector_early_return', 'base_generator_generate_sector_seed_and_walls', 'base_generator_generate_sector_core_loadout_items', 'base_generator_generate_sector_pass_chance_short_circuit', 'base_generator_generate_sector_pass_else_branch', 'base_generator_generate_sector_small_walls', 'base_generator_generate_sector_large_walls', 'base_generator_generate_sector_path_clear']

EXPECTED_EXPRS = ['    public void generate(Tiles tiles, Seq<Tile> cores, Tile spawn, Team team, Sector sector, float difficulty){', '        this.tiles = tiles;', '        this.cores = cores;', '        if(bases.cores.isEmpty()) return;', '        Mathf.rand.setSeed(sector.id);', '        Mathf.rand.nextDouble();', '        float bracketRange = 0.17f;', '        float baseChance = Mathf.lerp(0.7f, 2.1f, difficulty);', '        int wallAngle = 70; //180 for full coverage', '        double resourceChance = 0.5 * baseChance;', '        double nonResourceChance = 0.002 * baseChance;', '        int passes = difficulty < 0.4 ? 1 : difficulty < 0.8 ? 3 : 5;', '        Block wall = getDifficultyWall(1, difficulty), wallLarge = getDifficultyWall(2, difficulty);', '        for(Tile tile : cores){', '            tile.clearOverlay();', '            Schematics.placeLoadout(bases.cores.getFrac((difficulty + Mathf.rand.range(0.4f)) / 1.4f).schematic, tile.x, tile.y, team, false);', '            Building entity = tile.build;', '            pass(tile -> {', '                if(!tile.block().alwaysReplace) return;', '                || (tile.floor().liquidDrop != null && Mathf.rand.chance(nonResourceChance * 2))) && Mathf.rand.chance(resourceChance)){', '                    Seq<BasePart> parts = bases.forResource(tile.drop() != null ? tile.drop() : tile.floor().liquidDrop);', '                    if(!parts.isEmpty()){', '                    }', '                }else if(Mathf.rand.chance(nonResourceChance)){', '                }', '            });', '        if(wallAngle > 0){', '                if(tile.block().alwaysReplace){', '                    boolean any = false;', '                        if(Angles.angleDist(Angles.angle(p.x, p.y), spawn.angleTo(tile)) > wallAngle){', '                            continue;', '                    }', '', '                    if(any){', '                    }', '            //large walls', '            pass(curr -> {', '                int walls = 0;', '                        Tile tile = tiles.get(curr.x + cx, curr.y + cy);', '                        if(tile == null || tile.block().size != 1 || (tile.block() != wall && !tile.block().alwaysReplace)) return;', '', '                            walls ++;', '', '                if(walls >= 3){', '                    curr.setBlock(wallLarge, team);', '                }', '', '        //clear path for ground units', '            Astar.pathfind(tile, spawn, t -> t.team() == state.rules.waveTeam && !t.within(tile, coreDst) ? 100000 : t.floor().hasSurface() ? 1 : 10, t -> !t.block().isStatic()).each(t -> {', '                if(!t.within(tile, coreDst)){', '                    if(t.team() == state.rules.waveTeam){', '                    }', '', '                    for(Point2 p : Geometry.d8){', '                        Tile other = t.nearby(p);', '                        if(other != null && other.team() == state.rules.waveTeam){', '                            other.setBlock(Blocks.air);', '                        }', '                    }', '                }', '            });', '        }', '    }']

INPUT_SYMBOLS = ['source_base_generator_generate_sector_state_input.tiles', 'source_base_generator_generate_sector_state_input.cores', 'source_base_generator_generate_sector_state_input.spawn', 'source_base_generator_generate_sector_state_input.team', 'source_base_generator_generate_sector_state_input.sector_id', 'source_base_generator_generate_sector_state_input.difficulty', 'source_base_generator_generate_sector_state_input.bases_cores_empty', 'source_base_generator_generate_sector_state_input.core_parts', 'source_base_generator_generate_sector_state_input.items', 'source_base_generator_generate_sector_state_input.pass_tiles', 'source_base_generator_generate_sector_state_input.wall', 'source_base_generator_generate_sector_state_input.wall_large', 'source_base_generator_generate_sector_state_input.wall_tiles', 'source_base_generator_generate_sector_state_input.large_wall_tiles', 'source_base_generator_generate_sector_state_input.path_tiles', 'source_base_generator_generate_sector_state_result.ops', 'source_base_generator_generate_sector_state_result.returned_early', 'source_base_generator_generate_sector_state_result.passes', 'source_base_generator_generate_sector_state_result.base_chance', 'source_base_generator_generate_sector_state_result.resource_chance', 'source_base_generator_generate_sector_state_result.non_resource_chance', 'source_base_generator_generate_sector_state_result.wall_angle', 'source_base_generator_generate_sector_state_result.core_dst']


class C08BaseGeneratorGenerateSectorTests(unittest.TestCase):
    def test_c08_base_generator_generate_sector_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BaseGenerator.generate(Tiles, Seq<Tile>, Tile, Team, Sector, float)', ledger['N2832']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2832']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_base_generator_generate_sector_state', ledger['N2832']['godot_owner'])
        self.assertIn('/root/C08BaseGeneratorGenerateSectorProof', ledger['N2832']['runtime_proof'])
        for name in ['test_c08_base_generator_generate_sector_registration', 'test_all_c08_base_generator_generate_sector_input_evidence_is_exact', 'test_base_generator_generate_sector_state', 'test_reference_graph_and_actual_c08_base_generator_generate_sector']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2832']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_generate_sector_state'))
        self.assertTrue(ledger['N2832']['deferred_exprs'])

    def test_all_c08_base_generator_generate_sector_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_generate_sector_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BaseGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2832']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_base_generator_generate_sector_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_base_generator_generate_sector_state(', state)
        self.assertLess(state.index("static func source_base_generator_get_difficulty_wall_state("), state.index("static func source_base_generator_generate_sector_state("))
        self.assertLess(state.index("static func source_base_generator_generate_sector_state("), state.index("static func source_base_generator_post_generate_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_base_generator_generate_sector(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BaseGeneratorGenerateSectorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASE_GENERATOR_GENERATE_SECTOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
