import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SerpuloRoomConnectProof.gd'

PROOF_KEYS = ['connect_early_connected', 'connect_self_adds_first', 'connect_direct_midpoint', 'connect_indirect_chance', 'connect_indirect_no_chance', 'connect_limit_clamp', 'connect_ops', 'connect_connected_appended']

EXPECTED_EXPRS = ['            void connect(Room to){', '                if(!connected.add(to) || to == this) return;', '                Vec2 midpoint = Tmp.v1.set(to.x, to.y).add(x, y).scl(0.5f);', '                rand.nextFloat();', '                if(indirectPaths){', '                    midpoint.add(Tmp.v2.set(1, 0f).setAngle(Angles.angle(to.x, to.y, x, y) + 90f * (rand.chance(0.5) ? 1f : -1f)).scl(Tmp.v1.dst(x, y) * 2f));', '                    midpoint.add(Tmp.v2.setToRandomDirection(rand).scl(Tmp.v1.dst(x, y)));', '                midpoint.sub(width/2f, height/2f).limit(width / 2f / Mathf.sqrt3).add(width/2f, height/2f);', '                int mx = (int)midpoint.x, my = (int)midpoint.y;', '                join(x, y, mx, my);', '                join(mx, my, to.x, to.y);']

INPUT_SYMBOLS = ['source_serpulo_room_connect_state_input.room', 'source_serpulo_room_connect_state_input.to', 'source_serpulo_room_connect_state_input.connected_ids', 'source_serpulo_room_connect_state_input.indirect_paths', 'source_serpulo_room_connect_state_input.width', 'source_serpulo_room_connect_state_input.height', 'source_serpulo_room_connect_state_input.chance_result', 'source_serpulo_room_connect_state_input.random_direction', 'source_serpulo_room_connect_state_result.connected_ids', 'source_serpulo_room_connect_state_result.midpoint', 'source_serpulo_room_connect_state_result.mx', 'source_serpulo_room_connect_state_result.my', 'source_serpulo_room_connect_state_result.ops', 'source_serpulo_room_connect_state_result.returned_early']


class C08SerpuloRoomConnectTests(unittest.TestCase):
    def test_c08_serpulo_room_connect_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('SerpuloPlanetGenerator.Room.connect(Room)', ledger['N2833']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2833']['source_symbols'])
        self.assertIn('SourcePlanetGeneratorState.source_serpulo_room_connect_state', ledger['N2833']['godot_owner'])
        self.assertIn('/root/C08SerpuloRoomConnectProof', ledger['N2833']['runtime_proof'])
        for name in ['test_c08_serpulo_room_connect_registration', 'test_all_c08_serpulo_room_connect_input_evidence_is_exact', 'test_serpulo_room_connect_state', 'test_reference_graph_and_actual_c08_serpulo_room_connect']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2833']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_room_connect_state'))
        self.assertTrue(ledger['N2833']['deferred_exprs'])

    def test_all_c08_serpulo_room_connect_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_serpulo_room_connect_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/planet/SerpuloPlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2833']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_serpulo_room_connect_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_serpulo_room_connect_state(room: Dictionary, to: Dictionary, connected_ids: Array, indirect_paths: bool, width: int, height: int, chance_result: bool, random_direction: Vector2) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_serpulo_room_connect_state('),
            state.index('static func source_serpulo_room_join_liquid_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_serpulo_room_connect(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SerpuloRoomConnectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERPULO_ROOM_CONNECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
