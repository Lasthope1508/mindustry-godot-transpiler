import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationAllowActionProof.gd'

PROOF_KEYS = ['allow4_null_player_always', 'allow4_tile_set_on_action', 'allow4_outer_setter_overwrites_tile', 'allow4_reject_short_circuits', 'allow4_all_pass', 'allow4_player_type_identity', 'allow4_no_filters_setter_called', 'allow4_action_freed']

EXPECTED_EXPRS = ['public class Administration{', '    public boolean allowAction(Player player, ActionType type, Tile tile, Cons<PlayerAction> setter){', '        return allowAction(player, type, action -> setter.get(action.set(player, type, tile)));']

INPUT_SYMBOLS = ['source_administration_allow_action_input.player', 'source_administration_allow_action_input.action_type', 'source_administration_allow_action_input.tile', 'source_administration_allow_action_input.setter_action', 'source_administration_allow_action_input.filter_results', 'source_administration_allow_action_result.allowed', 'source_administration_allow_action_result.setter_called', 'source_administration_allow_action_result.filters_evaluated', 'source_administration_allow_action_result.action', 'source_administration_allow_action_result.action_freed']


class C08AdministrationAllowActionTests(unittest.TestCase):
    def test_c08_administration_allow_action_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.allowAction(Player, ActionType, Tile, Cons<PlayerAction>)', ledger['N2751']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2751']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_allow_action_state', ledger['N2751']['godot_owner'])
        self.assertIn('/root/C08AdministrationAllowActionProof', ledger['N2751']['runtime_proof'])
        for name in ['test_c08_administration_allow_action_registration', 'test_all_c08_administration_allow_action_input_evidence_is_exact', 'test_allow_action_state', 'test_reference_graph_and_actual_c08_administration_allow_action']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2751']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_allow_action_state'))
        self.assertTrue(ledger['N2751']['deferred_exprs'])

    def test_all_c08_administration_allow_action_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_allow_action_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2751']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_allow_action_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_administration_add_action_filter_state('), state_text.index('static func source_administration_allow_action_state('))
        self.assertLess(state_text.index('static func source_administration_allow_action_state('), state_text.index('static func source_administration_allow_action_setter_state('))
        self.assertIn('static func source_administration_allow_action_state(player: Variant, action_type: Variant, tile: Variant, setter_action: Dictionary, filter_results: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_allow_action(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationAllowActionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_ALLOW_ACTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
