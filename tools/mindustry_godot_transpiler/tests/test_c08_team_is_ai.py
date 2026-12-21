import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTeamsRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TeamIsAiProof.gd'

PROOF_KEYS = ['waves_ai', 'attack_ai', 'campaign_ai', 'no_mode_not_ai', 'default_team_not_ai', 'pvp_not_ai', 'waves_short_circuits', 'no_mode_skips_rest']

EXPECTED_EXPRS = ['        return (state.rules.waves || state.rules.attackMode || state.isCampaign()) && this != state.rules.defaultTeam && !state.rules.pvp;']

INPUT_SYMBOLS = ['source_team_is_ai_state_input.waves', 'source_team_is_ai_state_input.attack_mode', 'source_team_is_ai_state_input.is_campaign', 'source_team_is_ai_state_input.is_default_team', 'source_team_is_ai_state_input.pvp', 'source_team_is_ai_state_result.is_ai', 'source_team_is_ai_state_result.attack_mode_evaluated', 'source_team_is_ai_state_result.is_campaign_evaluated', 'source_team_is_ai_state_result.default_team_checked', 'source_team_is_ai_state_result.pvp_checked']


class C08TeamIsAiTests(unittest.TestCase):
    def test_c08_team_is_ai_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Team.isAI()', ledger['N2865']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2865']['source_symbols'])
        self.assertIn('SourceTeamsRuntimeState.source_team_is_ai_state', ledger['N2865']['godot_owner'])
        self.assertIn('/root/C08TeamIsAiProof', ledger['N2865']['runtime_proof'])
        for name in ['test_c08_team_is_ai_registration', 'test_all_c08_team_is_ai_input_evidence_is_exact', 'test_team_is_ai_state', 'test_reference_graph_and_actual_c08_team_is_ai']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2865']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_is_ai_state'))
        self.assertTrue(ledger['N2865']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2124' in d for d in ledger['N2865']['deferred_exprs']))

    def test_all_c08_team_is_ai_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTeamsRuntimeState.source_team_is_ai_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Team.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2865']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_team_is_ai_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_team_is_ai_state(', state)
        self.assertLess(state.index('static func source_team_is_ai_state('), state.index('static func source_team_localized_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_team_is_ai(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TeamIsAiProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TEAM_IS_AI_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
