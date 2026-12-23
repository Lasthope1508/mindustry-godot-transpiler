import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationBanPlayerProof.gd'

PROOF_KEYS = ['id_ban_short_circuits', 'id_false_ip_true', 'both_false', 'absent_info_unknown_ip', 'absent_info_ip_false', 'present_info_last_ip', 'ops_order_pinned', 'uuid_passthrough']

EXPECTED_EXPRS = ['    public boolean banPlayer(String uuid){', '        return banPlayerID(uuid) || banPlayerIP(getInfo(uuid).lastIP);']

INPUT_SYMBOLS = ['source_administration_ban_player_state_input.uuid', 'source_administration_ban_player_state_input.ban_id_result', 'source_administration_ban_player_state_input.info_present', 'source_administration_ban_player_state_input.last_ip', 'source_administration_ban_player_state_input.ban_ip_result', 'source_administration_ban_player_state_result.banned', 'source_administration_ban_player_state_result.ops', 'source_administration_ban_player_state_result.ip_leg_evaluated', 'source_administration_ban_player_state_result.info_created']


class C08AdministrationBanPlayerTests(unittest.TestCase):
    def test_c08_administration_ban_player_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.banPlayer(String)', ledger['N2887']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2887']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_ban_player_state', ledger['N2887']['godot_owner'])
        self.assertIn('/root/C08AdministrationBanPlayerProof', ledger['N2887']['runtime_proof'])
        for name in ['test_c08_administration_ban_player_registration', 'test_all_c08_administration_ban_player_input_evidence_is_exact', 'test_administration_ban_player_state', 'test_reference_graph_and_actual_c08_administration_ban_player']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2887']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceAdministrationState.source_administration_ban_player_state'))
        self.assertTrue(ledger['N2887']['deferred_exprs'])
        self.assertTrue(any('Short-circuit' in d for d in ledger['N2887']['deferred_exprs']))

    def test_all_c08_administration_ban_player_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_ban_player_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2887']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_ban_player_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_administration_ban_player_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_ban_player(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationBanPlayerProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_BAN_PLAYER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
