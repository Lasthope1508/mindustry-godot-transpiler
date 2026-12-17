import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesLookupRegionProof.gd'

PROOF_KEYS = ['lookup_region_string_found', 'lookup_region_string_asset', 'lookup_region_string_error', 'lookup_region_unlockable_icon', 'lookup_region_logic_added', 'lookup_region_logic_not_added_error', 'lookup_region_canvas_null_texture', 'lookup_region_other_error']

EXPECTED_EXPRS = ['    private static void lookupRegion(Object texture, TextureRegion out){', '        if(texture instanceof String name){', '            TextureRegion region = Core.atlas.find(name);', '            if(region.found()){', '                out.set(region);', '            }else if(Core.assets.isLoaded(name, Texture.class)){', '                out.set(Core.assets.get(name, Texture.class));', '            }else{', '                out.set(Core.atlas.find("error"));', '            }', '        }else if(texture instanceof UnlockableContent u){', '            out.set(u.fullIcon);', '        }else if(texture instanceof LogicDisplayBuild d && d.isAdded()){', '            d.ensureBuffer();', '            d.getBufferRegion(out);', '        }else if(texture instanceof CanvasBuild c && c.isAdded()){', '            c.updateTexture();', '            if(c.texture != null) out.set(c.texture);', '        }else{', '            out.set(Core.atlas.find("error"));', '        }', '    }']

INPUT_SYMBOLS = ['source_map_objectives_lookup_region_state_input.kind', 'source_map_objectives_lookup_region_state_input.name', 'source_map_objectives_lookup_region_state_input.atlas_region', 'source_map_objectives_lookup_region_state_input.region_found', 'source_map_objectives_lookup_region_state_input.assets_loaded', 'source_map_objectives_lookup_region_state_input.asset_texture', 'source_map_objectives_lookup_region_state_input.error_region', 'source_map_objectives_lookup_region_state_input.full_icon', 'source_map_objectives_lookup_region_state_input.is_added', 'source_map_objectives_lookup_region_state_input.canvas_texture', 'source_map_objectives_lookup_region_state_result.ops', 'source_map_objectives_lookup_region_state_result.out_value', 'source_map_objectives_lookup_region_state_result.out_set', 'source_map_objectives_lookup_region_state_result.branch', 'source_map_objectives_lookup_region_state_result.assets_loaded_evaluated', 'source_map_objectives_lookup_region_state_result.is_added_evaluated']


class C08MapObjectivesLookupRegionTests(unittest.TestCase):
    def test_c08_map_objectives_lookup_region_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.lookupRegion(Object, TextureRegion)', ledger['N2828']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2828']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_lookup_region_state', ledger['N2828']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesLookupRegionProof', ledger['N2828']['runtime_proof'])
        for name in ['test_c08_map_objectives_lookup_region_registration', 'test_all_c08_map_objectives_lookup_region_input_evidence_is_exact', 'test_map_objectives_lookup_region_state', 'test_reference_graph_and_actual_c08_map_objectives_lookup_region']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2828']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_lookup_region_state'))
        self.assertTrue(ledger['N2828']['deferred_exprs'])

    def test_all_c08_map_objectives_lookup_region_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_lookup_region_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2828']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_lookup_region_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_objectives_lookup_region_state(kind: String, name: String, atlas_region: Variant, region_found: bool, assets_loaded: bool, asset_texture: Variant, error_region: Variant, full_icon: Variant, is_added: bool, canvas_texture: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_map_objectives_quad_marker_set_uv_state("),
            state.index("static func source_map_objectives_lookup_region_state("),
        )
        self.assertLess(
            state.index("static func source_map_objectives_lookup_region_state("),
            state.index("static func source_map_objectives_prepare_texture_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_lookup_region(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesLookupRegionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_LOOKUP_REGION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
