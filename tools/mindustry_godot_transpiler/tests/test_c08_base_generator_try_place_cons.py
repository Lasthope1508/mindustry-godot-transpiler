import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BaseGeneratorTryPlaceConsProof.gd'

PROOF_KEYS = ['base_generator_try_place_cons_corner_math', 'base_generator_try_place_cons_validation_reject', 'base_generator_try_place_cons_oil_extractor_rule', 'base_generator_try_place_cons_posc_after_validation', 'base_generator_try_place_cons_drill_ore_set', 'base_generator_try_place_cons_place_and_fill', 'base_generator_try_place_cons_insanity_skips_validation', 'base_generator_try_place_cons_required_not_item']

EXPECTED_EXPRS = ['    public static boolean tryPlace(BasePart part, int x, int y, Team team, Rand random, @Nullable Intc2 posc){', '        int rotation = random.range(2);', '        axis.set((int)(part.schematic.width / 2f), (int)(part.schematic.height / 2f));', '        Schematic result = Schematics.rotate(part.schematic, rotation);', '        rotator.set(part.centerX, part.centerY).rotateAround(axis, rotation * 90);', '        int cx = x - (int)rotator.x;', '        int cy = y - (int)rotator.y;', '        if(!insanity){', '            for(Stile tile : result.tiles){', '                int realX = tile.x + cx, realY = tile.y + cy;', '                if(isTaken(tile.block, realX, realY) || (tile.block == Blocks.oilExtractor && tile.block.sumAttribute(Attribute.oil, realX, realY) <= 0.001f)){', '                    return false;', '        for(Stile tile : result.tiles){', '            int realX = tile.x + cx, realY = tile.y + cy;', '            if(posc != null){', '                posc.get(realX, realY);', '            }', '        }', '            for(Stile tile : result.tiles){', '                if(tile.block instanceof Drill && (!insanity || !isTaken(tile.block, tile.x + cx, tile.y + cy))){', '', '                    tile.block.iterateTaken(tile.x + cx, tile.y + cy, (ex, ey) -> {', '                        Tile placed = world.tiles.get(ex, ey);', '', '                        if(placed == null) return;', '', '                        if(placed.floor().hasSurface()){', '                            set(placed, item);', '                        }', '', '                        Tile rand = world.tiles.getc(ex + random.range(1), ey + random.range(1));', '                        if(rand.floor().hasSurface()){', '                            //random ores nearby to make it look more natural', '                            set(rand, item);', '                        }', '                    });', '                }', '            }', '        }', '', '        Schematics.place(result, cx + result.width/2, cy + result.height/2, team, false);', '', '        if(part.required instanceof Item item){', '', '                    var build = world.build(tile.x + cx, tile.y + cy);', '', '                    if(build != null && build.block == tile.block){', '                        build.items.add(item, build.block.itemCapacity);', '                    }', '                }', '            }', '        }', '', '        return true;', '    }']

INPUT_SYMBOLS = ['source_base_generator_try_place_cons_state_input.part', 'source_base_generator_try_place_cons_state_input.x', 'source_base_generator_try_place_cons_state_input.y', 'source_base_generator_try_place_cons_state_input.team', 'source_base_generator_try_place_cons_state_input.rotation', 'source_base_generator_try_place_cons_state_input.result_tiles', 'source_base_generator_try_place_cons_state_input.insanity', 'source_base_generator_try_place_cons_state_input.posc_present', 'source_base_generator_try_place_cons_state_result.ops', 'source_base_generator_try_place_cons_state_result.result', 'source_base_generator_try_place_cons_state_result.cx', 'source_base_generator_try_place_cons_state_result.cy', 'source_base_generator_try_place_cons_state_result.rotation', 'source_base_generator_try_place_cons_state_result.axis', 'source_base_generator_try_place_cons_state_result.rotator']


class C08BaseGeneratorTryPlaceConsTests(unittest.TestCase):
    def test_c08_base_generator_try_place_cons_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BaseGenerator.tryPlace(BasePart, int, int, Team, Rand, Intc2)', ledger['N2832']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2832']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_base_generator_try_place_cons_state', ledger['N2832']['godot_owner'])
        self.assertIn('/root/C08BaseGeneratorTryPlaceConsProof', ledger['N2832']['runtime_proof'])
        for name in ['test_c08_base_generator_try_place_cons_registration', 'test_all_c08_base_generator_try_place_cons_input_evidence_is_exact', 'test_base_generator_try_place_cons_state', 'test_reference_graph_and_actual_c08_base_generator_try_place_cons']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2832']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_try_place_cons_state'))
        self.assertTrue(ledger['N2832']['deferred_exprs'])

    def test_all_c08_base_generator_try_place_cons_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_try_place_cons_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BaseGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2832']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_base_generator_try_place_cons_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_base_generator_try_place_cons_state(', state)
        self.assertLess(state.index("static func source_base_generator_try_place_state("), state.index("static func source_base_generator_try_place_cons_state("))
        self.assertLess(state.index("static func source_base_generator_try_place_cons_state("), state.index("static func source_base_generator_set_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_base_generator_try_place_cons(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BaseGeneratorTryPlaceConsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASE_GENERATOR_TRY_PLACE_CONS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
