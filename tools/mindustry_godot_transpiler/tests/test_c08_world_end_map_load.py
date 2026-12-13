import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceWorldState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08WorldEndMapLoadProof.gd'

PROOF_KEYS = ['end_ops_java_order', 'end_legacy_skips_proximity', 'end_no_build_no_proximity', 'end_groups_resize_bounds', 'end_generating_false', 'end_empty_tiles_still_full_sequence', 'end_darkness_delegates_sibling', 'end_inputs_not_mutated']

EXPECTED_EXPRS = ['public class World{', '    public void endMapLoad(){', '        Events.fire(new WorldLoadEndEvent());', '        for(Tile tile : tiles){', '            if(tile.block() instanceof LegacyBlock l){', '                l.removeSelf(tile);', '                continue;', '            if(tile.build != null){', '                tile.build.updateProximity();', '        addDarkness(tiles);', '        Groups.resize(-finalWorldBounds, -finalWorldBounds, tiles.width * tilesize + finalWorldBounds * 2, tiles.height * tilesize + finalWorldBounds * 2);', '        generating = false;', '        Events.fire(new WorldLoadEvent());']

INPUT_SYMBOLS = ['source_world_end_map_load_state_input.tiles', 'source_world_end_map_load_state_input.tiles_width', 'source_world_end_map_load_state_input.tiles_height', 'source_world_end_map_load_state_input.tilesize', 'source_world_end_map_load_state_input.final_world_bounds', 'source_world_end_map_load_state_input.darkened', 'source_world_end_map_load_state_input.data', 'source_world_end_map_load_state_result.ops', 'source_world_end_map_load_state_result.generating', 'source_world_end_map_load_state_result.darkness_data']


class C08WorldEndMapLoadTests(unittest.TestCase):
    def test_c08_world_end_map_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('World.endMapLoad()', ledger['N2752']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2752']['source_symbols'])
        self.assertIn('SourceWorldState.source_world_end_map_load_state', ledger['N2752']['godot_owner'])
        self.assertIn('/root/C08WorldEndMapLoadProof', ledger['N2752']['runtime_proof'])
        for name in ['test_c08_world_end_map_load_registration', 'test_all_c08_world_end_map_load_input_evidence_is_exact', 'test_world_end_map_load_state', 'test_reference_graph_and_actual_c08_world_end_map_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2752']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_end_map_load_state'))
        self.assertTrue(ledger['N2752']['deferred_exprs'])

    def test_all_c08_world_end_map_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceWorldState.source_world_end_map_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/World.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2752']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_world_end_map_load_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_world_begin_map_load_state('), state_text.index('static func source_world_end_map_load_state('))
        self.assertLess(state_text.index('static func source_world_end_map_load_state('), state_text.index('static func source_world_get_quad_bounds_state('))
        self.assertIn('static func source_world_end_map_load_state(tiles: Array, tiles_width: int, tiles_height: int, tilesize: int, final_world_bounds: float, darkened: Array, data: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_world_end_map_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08WorldEndMapLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_WORLD_END_MAP_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
