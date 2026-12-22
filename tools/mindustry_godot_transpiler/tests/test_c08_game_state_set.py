import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceGameState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08GameStateSetProof.gd'

PROOF_KEYS = ['same_no_fire', 'change_fire_then_assign', 'menu_to_playing', 'playing_to_paused', 'null_astate_fires', 'null_to_null_noop', 'null_to_menu_fires', 'round_trip_pairs']

EXPECTED_EXPRS = ['        //nothing to change.', '        if(state == astate) return;', '        Events.fire(new StateChangeEvent(state, astate));', '        state = astate;']

INPUT_SYMBOLS = ['source_game_state_set_state_input.current_state', 'source_game_state_set_state_input.astate', 'source_game_state_set_state_result.state', 'source_game_state_set_state_result.changed', 'source_game_state_set_state_result.ops']


class C08GameStateSetTests(unittest.TestCase):
    def test_c08_game_state_set_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('GameState.set(State)', ledger['N2885']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2885']['source_symbols'])
        self.assertIn('SourceGameState.source_game_state_set_state', ledger['N2885']['godot_owner'])
        self.assertIn('/root/C08GameStateSetProof', ledger['N2885']['runtime_proof'])
        for name in ['test_c08_game_state_set_registration', 'test_all_c08_game_state_set_input_evidence_is_exact', 'test_game_state_set_state', 'test_reference_graph_and_actual_c08_game_state_set']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2885']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceGameState.source_game_state_set_state'))
        self.assertTrue(ledger['N2885']['deferred_exprs'])
        self.assertTrue(any('N2123' in d and 'StateChangeEvent' in d for d in ledger['N2885']['deferred_exprs']))

    def test_all_c08_game_state_set_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceGameState.source_game_state_set_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/GameState.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2885']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_game_state_set_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_game_state_set_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_game_state_set(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08GameStateSetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_GAME_STATE_SET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
