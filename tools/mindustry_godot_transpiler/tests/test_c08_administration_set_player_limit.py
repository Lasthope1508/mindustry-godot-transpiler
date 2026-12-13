import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationSetPlayerLimitProof.gd'

PROOF_KEYS = ['set_limit_ops_put', 'set_limit_key_literal', 'set_limit_value', 'set_limit_zero', 'set_limit_negative', 'set_limit_large', 'set_limit_single_op', 'set_limit_op_kind_first']

EXPECTED_EXPRS = ['public class Administration{', '    public void setPlayerLimit(int limit){', '        Core.settings.put("playerlimit", limit);']

INPUT_SYMBOLS = ['source_administration_set_player_limit_input.limit', 'source_administration_set_player_limit_result.ops']


class C08AdministrationSetPlayerLimitTests(unittest.TestCase):
    def test_c08_administration_set_player_limit_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.setPlayerLimit(int)', ledger['N2751']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2751']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_set_player_limit_state', ledger['N2751']['godot_owner'])
        self.assertIn('/root/C08AdministrationSetPlayerLimitProof', ledger['N2751']['runtime_proof'])
        for name in ['test_c08_administration_set_player_limit_registration', 'test_all_c08_administration_set_player_limit_input_evidence_is_exact', 'test_set_player_limit_state', 'test_reference_graph_and_actual_c08_administration_set_player_limit']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2751']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_set_player_limit_state'))
        self.assertTrue(ledger['N2751']['deferred_exprs'])

    def test_all_c08_administration_set_player_limit_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_set_player_limit_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2751']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_set_player_limit_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_administration_get_player_limit_state('), state_text.index('static func source_administration_set_player_limit_state('))
        self.assertLess(state_text.index('static func source_administration_set_player_limit_state('), state_text.index('static func source_administration_is_strict_state('))
        self.assertIn('static func source_administration_set_player_limit_state(limit: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_set_player_limit(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationSetPlayerLimitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_SET_PLAYER_LIMIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
