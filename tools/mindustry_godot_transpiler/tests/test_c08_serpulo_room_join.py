import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloRoomJoinProof.gd'

PROOF_KEYS = ['join_nscl', 'join_stroke', 'join_random_ops', 'join_pathfind_op', 'join_brush_op', 'join_heuristic_solid', 'join_heuristic_noise', 'join_keys']

EXPECTED_EXPRS = ['            void join(int x1, int y1, int x2, int y2){', '                float nscl = rand.random(100f, 140f) * 6f;', '                int stroke = rand.random(3, 9);', '                brush(pathfind(x1, y1, x2, y2, tile -> (tile.solid() ? 50f : 0f) + noise(tile.x, tile.y, 2, 0.4f, 1f / nscl) * 500, Astar.manhattan), stroke);']

INPUT_SYMBOLS = ['source_serpulo_room_join_state_input.x1', 'source_serpulo_room_join_state_input.y1', 'source_serpulo_room_join_state_input.x2', 'source_serpulo_room_join_state_input.y2', 'source_serpulo_room_join_state_input.nscl_rand', 'source_serpulo_room_join_state_input.stroke', 'source_serpulo_room_join_state_input.path', 'source_serpulo_room_join_state_result.nscl', 'source_serpulo_room_join_state_result.stroke', 'source_serpulo_room_join_state_result.heuristic', 'source_serpulo_room_join_state_result.ops']


class C08SerpuloRoomJoinTests(unittest.TestCase):
    def test_c08_serpulo_room_join_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.Room.join(int, int, int, int)', ledger['N2833']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2833']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_room_join_state', ledger['N2833']['godot_owner'])
        self.assertIn('/root/C08SerpuloRoomJoinProof', ledger['N2833']['runtime_proof'])
        for name in ['test_c08_serpulo_room_join_registration', 'test_all_c08_serpulo_room_join_input_evidence_is_exact', 'test_serpulo_room_join_state', 'test_reference_graph_and_actual_c08_serpulo_room_join']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2833']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_room_join_state'))
        self.assertTrue(ledger['N2833']['deferred_exprs'])

    def test_all_c08_serpulo_room_join_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_room_join_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2833']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_room_join_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_room_join_state(x1: int, y1: int, x2: int, y2: int, nscl_rand: float, stroke: int, path: Array) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_serpulo_room_join_state('),
            state.index('static func source_serpulo_room_connect_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_room_join(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloRoomJoinProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_ROOM_JOIN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
