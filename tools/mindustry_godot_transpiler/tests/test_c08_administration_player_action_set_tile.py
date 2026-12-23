import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationPlayerActionSetTileProof.gd'

PROOF_KEYS = ['assigns_player_type_tile', 'stale_unit_survives', 'other_fields_untouched', 'null_tile_assigns', 'null_player_type_assign', 'returns_same_state', 'overwrites_previous', 'unit_null_stays_null']

EXPECTED_EXPRS = ['        public PlayerAction set(Player player, ActionType type, Tile tile){', '            this.player = player;', '            this.type = type;']

INPUT_SYMBOLS = ['source_administration_player_action_set_tile_state_input.state', 'source_administration_player_action_set_tile_state_input.player', 'source_administration_player_action_set_tile_state_input.type', 'source_administration_player_action_set_tile_state_input.tile', 'source_administration_player_action_set_tile_state_result.state', 'source_administration_player_action_set_tile_state_result.player', 'source_administration_player_action_set_tile_state_result.type', 'source_administration_player_action_set_tile_state_result.tile', 'source_administration_player_action_set_tile_state_result.unit']


class C08AdministrationPlayerActionSetTileTests(unittest.TestCase):
    def test_c08_administration_player_action_set_tile_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.PlayerAction.set(Player,ActionType,Tile)', ledger['N2888']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2888']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_player_action_set_tile_state', ledger['N2888']['godot_owner'])
        self.assertIn('/root/C08AdministrationPlayerActionSetTileProof', ledger['N2888']['runtime_proof'])
        for name in ['test_c08_administration_player_action_set_tile_registration', 'test_all_c08_administration_player_action_set_tile_input_evidence_is_exact', 'test_administration_player_action_set_tile_state', 'test_reference_graph_and_actual_c08_administration_player_action_set_tile']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2888']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceAdministrationState.source_administration_player_action_set_tile_state'))
        self.assertTrue(ledger['N2888']['deferred_exprs'])

    def test_all_c08_administration_player_action_set_tile_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_player_action_set_tile_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2888']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_player_action_set_tile_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_administration_player_action_set_tile_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_player_action_set_tile(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationPlayerActionSetTileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_PLAYER_ACTION_SET_TILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
