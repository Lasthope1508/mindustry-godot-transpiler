import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloRoomJoinLiquidProof.gd'

PROOF_KEYS = ['join_liquid_nscl_avoid', 'join_liquid_skip_near_core', 'join_liquid_skip_boundary', 'join_liquid_air_circle', 'join_liquid_floor_center_only', 'join_liquid_sand_water', 'join_liquid_tainted', 'join_liquid_liquid_floor_no_set']

EXPECTED_EXPRS = ['            void joinLiquid(int x1, int y1, int x2, int y2){', '                int rad = rand.random(7, 11);', '                int avoid = 2 + rad;', '                var path = pathfind(x1, y1, x2, y2, tile -> (tile.solid() || !tile.floor().isLiquid ? 70f : 0f) + noise(tile.x, tile.y, 2, 0.4f, 1f / nscl) * 500, Astar.manhattan);', '                    if(Mathf.dst2(t.x, t.y, x2, y2) <= avoid * avoid){', '                            if(Structs.inBounds(wx, wy, width, height) && Mathf.within(x, y, rad)){', '                                other.setBlock(Blocks.air);', '                                if(Mathf.within(x, y, rad - 1) && !other.floor().isLiquid){', '                                    other.setFloor((Floor)(floor == Blocks.sand || floor == Blocks.salt ? Blocks.sandWater : Blocks.darksandTaintedWater));']

INPUT_SYMBOLS = ['source_serpulo_room_join_liquid_state_input.x1', 'source_serpulo_room_join_liquid_state_input.y1', 'source_serpulo_room_join_liquid_state_input.x2', 'source_serpulo_room_join_liquid_state_input.y2', 'source_serpulo_room_join_liquid_state_input.nscl_rand', 'source_serpulo_room_join_liquid_state_input.rad', 'source_serpulo_room_join_liquid_state_input.path', 'source_serpulo_room_join_liquid_state_input.width', 'source_serpulo_room_join_liquid_state_input.height', 'source_serpulo_room_join_liquid_state_input.cells', 'source_serpulo_room_join_liquid_state_result.nscl', 'source_serpulo_room_join_liquid_state_result.rad', 'source_serpulo_room_join_liquid_state_result.avoid', 'source_serpulo_room_join_liquid_state_result.heuristic', 'source_serpulo_room_join_liquid_state_result.ops', 'source_serpulo_room_join_liquid_state_result.skipped']


class C08SerpuloRoomJoinLiquidTests(unittest.TestCase):
    def test_c08_serpulo_room_join_liquid_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.Room.joinLiquid(int, int, int, int)', ledger['N2833']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2833']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_room_join_liquid_state', ledger['N2833']['godot_owner'])
        self.assertIn('/root/C08SerpuloRoomJoinLiquidProof', ledger['N2833']['runtime_proof'])
        for name in ['test_c08_serpulo_room_join_liquid_registration', 'test_all_c08_serpulo_room_join_liquid_input_evidence_is_exact', 'test_serpulo_room_join_liquid_state', 'test_reference_graph_and_actual_c08_serpulo_room_join_liquid']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2833']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_room_join_liquid_state'))
        self.assertTrue(ledger['N2833']['deferred_exprs'])

    def test_all_c08_serpulo_room_join_liquid_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_room_join_liquid_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2833']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_room_join_liquid_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_room_join_liquid_state(x1: int, y1: int, x2: int, y2: int, nscl_rand: float, rad: int, path: Array, width: int, height: int, cells: Dictionary) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_serpulo_room_join_liquid_state('),
            state.index('static func source_serpulo_room_connect_liquid_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_room_join_liquid(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloRoomJoinLiquidProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_ROOM_JOIN_LIQUID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
