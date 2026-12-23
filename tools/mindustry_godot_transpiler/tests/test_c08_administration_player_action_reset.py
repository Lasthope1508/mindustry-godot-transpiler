import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationPlayerActionResetProof.gd'

PROOF_KEYS = ['clears_nine_fields', 'item_amount_zero', 'stale_rotation_payload', 'stale_unit_ids_command', 'stale_building_ping', 'returns_same_state', 'empty_state_resets', 'idempotent']

EXPECTED_EXPRS = ['            item = null;', '            itemAmount = 0;', '            config = null;', '            player = null;', '            type = null;', '            tile = null;', '            block = null;', '            unit = null;', '            plans = null;']

INPUT_SYMBOLS = ['source_administration_player_action_reset_state_input.state', 'source_administration_player_action_reset_state_result.state', 'source_administration_player_action_reset_state_result.item', 'source_administration_player_action_reset_state_result.item_amount', 'source_administration_player_action_reset_state_result.config', 'source_administration_player_action_reset_state_result.player', 'source_administration_player_action_reset_state_result.type', 'source_administration_player_action_reset_state_result.tile', 'source_administration_player_action_reset_state_result.block', 'source_administration_player_action_reset_state_result.unit', 'source_administration_player_action_reset_state_result.plans', 'source_administration_player_action_reset_state_result.rotation', 'source_administration_player_action_reset_state_result.payload', 'source_administration_player_action_reset_state_result.unit_ids', 'source_administration_player_action_reset_state_result.unit_command', 'source_administration_player_action_reset_state_result.building_positions', 'source_administration_player_action_reset_state_result.ping_text', 'source_administration_player_action_reset_state_result.ping_x', 'source_administration_player_action_reset_state_result.ping_y']


class C08AdministrationPlayerActionResetTests(unittest.TestCase):
    def test_c08_administration_player_action_reset_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.PlayerAction.reset()', ledger['N2888']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2888']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_player_action_reset_state', ledger['N2888']['godot_owner'])
        self.assertIn('/root/C08AdministrationPlayerActionResetProof', ledger['N2888']['runtime_proof'])
        for name in ['test_c08_administration_player_action_reset_registration', 'test_all_c08_administration_player_action_reset_input_evidence_is_exact', 'test_administration_player_action_reset_state', 'test_reference_graph_and_actual_c08_administration_player_action_reset']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2888']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceAdministrationState.source_administration_player_action_reset_state'))
        self.assertTrue(ledger['N2888']['deferred_exprs'])

    def test_all_c08_administration_player_action_reset_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_player_action_reset_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2888']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_player_action_reset_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_administration_player_action_reset_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_player_action_reset(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationPlayerActionResetProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_PLAYER_ACTION_RESET_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
