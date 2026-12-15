import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08BaseGeneratorIsTakenProof.gd'

PROOF_KEYS = ['enemy_core_short_circuits', 'center_and_radius_args', 'offset_truncating_division', 'pad_ring_visited_order', 'overlap_stops_at_first', 'no_overlap_false_full_scan', 'size1_footprint_3x3', 'visited_dx_outer_dy_inner']

EXPECTED_EXPRS = ['    static boolean isTaken(Block block, int x, int y){', '        if(state.teams.anyEnemyCoresWithin(state.rules.waveTeam, x * tilesize + block.offset, y * tilesize + block.offset, state.rules.enemyCoreBuildRadius + tilesize)) return true;', '        int offsetx = -(block.size - 1) / 2;', '        int offsety = -(block.size - 1) / 2;', '        int pad = 1;', '        for(int dx = -pad; dx < block.size + pad; dx++){', '            for(int dy = -pad; dy < block.size + pad; dy++){', '                if(overlaps(dx + offsetx + x, dy + offsety + y)){', '                    return true;', '        return false;']

INPUT_SYMBOLS = ['source_base_generator_is_taken_state_input.block_size', 'source_base_generator_is_taken_state_input.block_offset', 'source_base_generator_is_taken_state_input.x', 'source_base_generator_is_taken_state_input.y', 'source_base_generator_is_taken_state_input.tilesize', 'source_base_generator_is_taken_state_input.enemy_core_within', 'source_base_generator_is_taken_state_input.enemy_core_build_radius', 'source_base_generator_is_taken_state_input.overlaps', 'source_base_generator_is_taken_state_result.is_taken', 'source_base_generator_is_taken_state_result.visited', 'source_base_generator_is_taken_state_result.center_x', 'source_base_generator_is_taken_state_result.center_y', 'source_base_generator_is_taken_state_result.radius', 'source_base_generator_is_taken_state_result.ops']


class C08BaseGeneratorIsTakenTests(unittest.TestCase):
    def test_c08_base_generator_is_taken_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('BaseGenerator.isTaken(Block, int, int)', ledger['N2794']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2794']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_base_generator_is_taken_state', ledger['N2794']['godot_owner'])
        self.assertIn('/root/C08BaseGeneratorIsTakenProof', ledger['N2794']['runtime_proof'])
        for name in ['test_c08_base_generator_is_taken_registration', 'test_all_c08_base_generator_is_taken_input_evidence_is_exact', 'test_base_generator_is_taken_state', 'test_reference_graph_and_actual_c08_base_generator_is_taken']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2794']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_is_taken_state'))
        self.assertTrue(ledger['N2794']['deferred_exprs'])

    def test_all_c08_base_generator_is_taken_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_base_generator_is_taken_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/BaseGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2794']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_base_generator_is_taken_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_base_generator_is_taken_state(', state)
        self.assertLess(state.index('static func source_base_generator_set_state('), state.index('static func source_base_generator_is_taken_state('))
        self.assertLess(state.index('static func source_base_generator_is_taken_state('), state.index('static func source_base_generator_overlaps_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_base_generator_is_taken(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08BaseGeneratorIsTakenProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_BASE_GENERATOR_IS_TAKEN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
