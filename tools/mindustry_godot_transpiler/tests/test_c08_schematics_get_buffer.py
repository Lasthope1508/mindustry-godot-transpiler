import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsGetBufferProof.gd'

PROOF_KEYS = ['schematics_get_buffer_cached_identity', 'schematics_get_buffer_clear_disposes_oldest', 'schematics_get_buffer_clear_guards', 'schematics_get_buffer_miss_dims', 'schematics_get_buffer_shadow_squares', 'schematics_get_buffer_plan_order', 'schematics_get_buffer_put_and_return', 'schematics_get_buffer_keys']

EXPECTED_EXPRS = ['    public FrameBuffer getBuffer(Schematic schematic){', '        //dispose unneeded previews to prevent memory outage errors.', '        //only runs every 2 seconds', '        if(mobile && Time.timeSinceMillis(lastClearTime) > 1000 * 2 && previews.size > maxPreviewsMobile){', '            Seq<Schematic> keys = previews.orderedKeys().copy();', '            for(int i = 0; i < previews.size - maxPreviewsMobile; i++){', '                //dispose and remove unneeded previews', '                previews.remove(keys.get(i)).dispose();', '            }', '            //update last clear time', '            lastClearTime = Time.millis();', '        }', '        if(!previews.containsKey(schematic)){', '            Draw.blend();', '            Draw.reset();', '            Tmp.m1.set(Draw.proj());', '            Tmp.m2.set(Draw.trans());', '            FrameBuffer buffer = new FrameBuffer((schematic.width + padding) * resolution, (schematic.height + padding) * resolution);', '            shadowBuffer.begin(Color.clear);', '            Draw.trans().idt();', '            Draw.proj().setOrtho(0, 0, shadowBuffer.getWidth(), shadowBuffer.getHeight());', '            Draw.color();', '            schematic.tiles.each(t -> {', '                int size = t.block.size;', '                int offsetx = -(size - 1) / 2;', '                int offsety = -(size - 1) / 2;', '                for(int dx = 0; dx < size; dx++){', '                    for(int dy = 0; dy < size; dy++){', '                        int wx = t.x + dx + offsetx;', '                        int wy = t.y + dy + offsety;', '                        Fill.square(padding/2f + wx + 0.5f, padding/2f + wy + 0.5f, 0.5f);', '                    }', '                }', '            });', '            shadowBuffer.end();', '            buffer.begin(Color.clear);', '            Draw.proj().setOrtho(0, buffer.getHeight(), buffer.getWidth(), -buffer.getHeight());', '            Tmp.tr1.set(shadowBuffer.getTexture(), 0, 0, schematic.width + padding, schematic.height + padding);', '            Draw.color(0f, 0f, 0f, 1f);', '            Draw.rect(Tmp.tr1, buffer.getWidth()/2f, buffer.getHeight()/2f, buffer.getWidth(), -buffer.getHeight());', '            Draw.color();', '            Seq<BuildPlan> plans = schematic.tiles.map(t -> new BuildPlan(t.x, t.y, t.rotation, t.block, t.config));', '            Draw.flush();', '            //scale each plan to fit schematic', '            Draw.trans().scale(resolution / tilesize, resolution / tilesize).translate(tilesize*1.5f, tilesize*1.5f);', '            QueryEachable eachPlans = new QueryEachable(null, plans);', '            //draw plans', '            plans.each(req -> {', '                req.animScale = 1f;', '                req.worldContext = false;', '                req.block.drawPlanRegion(req, eachPlans);', '            });', '            plans.each(req -> req.block.drawPlanConfigTop(req, eachPlans));', '            Draw.flush();', '            Draw.trans().idt();', '            buffer.end();', '            Draw.proj(Tmp.m1);', '            Draw.trans(Tmp.m2);', '            previews.put(schematic, buffer);', '        }', '        return previews.get(schematic);', '    }']

INPUT_SYMBOLS = ['source_schematics_get_buffer_state_input.mobile', 'source_schematics_get_buffer_state_input.time_since_clear', 'source_schematics_get_buffer_state_input.previews', 'source_schematics_get_buffer_state_input.ordered_keys', 'source_schematics_get_buffer_state_input.max_previews_mobile', 'source_schematics_get_buffer_state_input.schematic_key', 'source_schematics_get_buffer_state_input.schematic', 'source_schematics_get_buffer_state_input.padding', 'source_schematics_get_buffer_state_input.resolution', 'source_schematics_get_buffer_state_input.tilesize', 'source_schematics_get_buffer_state_input.shadow_width', 'source_schematics_get_buffer_state_input.shadow_height', 'source_schematics_get_buffer_state_input.new_buffer', 'source_schematics_get_buffer_state_input.now_millis', 'source_schematics_get_buffer_state_input.last_clear_time', 'source_schematics_get_buffer_state_result.buffer', 'source_schematics_get_buffer_state_result.ops', 'source_schematics_get_buffer_state_result.previews', 'source_schematics_get_buffer_state_result.last_clear_time', 'source_schematics_get_buffer_state_result.cleared_count']


class C08SchematicsGetBufferTests(unittest.TestCase):
    def test_c08_schematics_get_buffer_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.getBuffer(Schematic)', ledger['N2828']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2828']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_get_buffer_state', ledger['N2828']['godot_owner'])
        self.assertIn('/root/C08SchematicsGetBufferProof', ledger['N2828']['runtime_proof'])
        for name in ['test_c08_schematics_get_buffer_registration', 'test_all_c08_schematics_get_buffer_input_evidence_is_exact', 'test_schematics_get_buffer_state', 'test_reference_graph_and_actual_c08_schematics_get_buffer']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2828']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_get_buffer_state'))
        self.assertTrue(ledger['N2828']['deferred_exprs'])

    def test_all_c08_schematics_get_buffer_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_get_buffer_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2828']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_get_buffer_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_get_buffer_state(mobile: bool, time_since_clear: int, previews: Dictionary, ordered_keys: Array, max_previews_mobile: int, schematic_key: String, schematic: Dictionary, padding: int, resolution: int, tilesize: int, shadow_width: int, shadow_height: int, new_buffer: Variant, now_millis: int, last_clear_time: int) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_schematics_has_preview_state("),
            state.index("static func source_schematics_get_buffer_state("),
        )
        self.assertLess(
            state.index("static func source_schematics_get_buffer_state("),
            state.index("static func source_schematics_to_plans_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_get_buffer(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsGetBufferProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_GET_BUFFER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
