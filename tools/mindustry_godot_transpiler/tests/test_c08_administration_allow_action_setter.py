import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationAllowActionSetterProof.gd'

PROOF_KEYS = ['allow_null_player_always', 'allow_all_filters_pass', 'allow_first_reject_short_circuits', 'allow_later_reject', 'allow_no_filters', 'allow_action_fields', 'allow_setter_overwrites_type', 'allow_action_freed_both_paths']

EXPECTED_EXPRS = ['public class Administration{', '    public boolean allowAction(Player player, ActionType type, Cons<PlayerAction> setter){', '        if(player == null) return true;', '        PlayerAction act = Pools.obtain(PlayerAction.class, PlayerAction::new);', '        act.player = player;', '        act.type = type;', '        setter.get(act);', '        for(ActionFilter filter : actionFilters){', '            if(!filter.allow(act)){', '                Pools.free(act);', '                return false;', '        return true;']

INPUT_SYMBOLS = ['source_administration_allow_action_setter_input.player', 'source_administration_allow_action_setter_input.action_type', 'source_administration_allow_action_setter_input.setter_action', 'source_administration_allow_action_setter_input.filter_results', 'source_administration_allow_action_setter_result.allowed', 'source_administration_allow_action_setter_result.setter_called', 'source_administration_allow_action_setter_result.filters_evaluated', 'source_administration_allow_action_setter_result.action', 'source_administration_allow_action_setter_result.action_freed']


class C08AdministrationAllowActionSetterTests(unittest.TestCase):
    def test_c08_administration_allow_action_setter_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.allowAction(Player, ActionType, Cons<PlayerAction>)', ledger['N2751']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2751']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_allow_action_setter_state', ledger['N2751']['godot_owner'])
        self.assertIn('/root/C08AdministrationAllowActionSetterProof', ledger['N2751']['runtime_proof'])
        for name in ['test_c08_administration_allow_action_setter_registration', 'test_all_c08_administration_allow_action_setter_input_evidence_is_exact', 'test_allow_action_setter_state', 'test_reference_graph_and_actual_c08_administration_allow_action_setter']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2751']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_allow_action_setter_state'))
        self.assertTrue(ledger['N2751']['deferred_exprs'])

    def test_all_c08_administration_allow_action_setter_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_allow_action_setter_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2751']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_allow_action_setter_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_administration_allow_action_state('), state_text.index('static func source_administration_allow_action_setter_state('))
        self.assertLess(state_text.index('static func source_administration_allow_action_setter_state('), state_text.index('static func source_administration_get_player_limit_state('))
        self.assertIn('static func source_administration_allow_action_setter_state(player: Variant, action_type: Variant, setter_action: Dictionary, filter_results: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_allow_action_setter(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationAllowActionSetterProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_ALLOW_ACTION_SETTER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
