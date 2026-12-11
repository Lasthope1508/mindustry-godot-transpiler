import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationUpdatePlayerJoinedProof.gd'

PROOF_KEYS = ['join_new_creates_info', 'join_sets_last_name_ip', 'join_times_increment', 'join_names_dedupe', 'join_names_case_sensitive', 'join_ips_dedupe', 'join_saves_on_create_only', 'join_identity_info']

EXPECTED_EXPRS = ['public class Administration{', '    public void updatePlayerJoined(String id, String ip, String name){', '        PlayerInfo info = getCreateInfo(id);', '        info.lastName = name;', '        info.lastIP = ip;', '        info.timesJoined++;', '        if(!info.names.contains(name, false)) info.names.add(name);', '        if(!info.ips.contains(ip, false)) info.ips.add(ip);']

INPUT_SYMBOLS = ['source_administration_update_player_joined_input.id', 'source_administration_update_player_joined_input.ip', 'source_administration_update_player_joined_input.name', 'source_administration_update_player_joined_input.state', 'source_administration_update_player_joined_result.state', 'source_administration_update_player_joined_result.modified', 'source_administration_update_player_joined_result.times_joined']


class C08AdministrationUpdatePlayerJoinedTests(unittest.TestCase):
    def test_c08_administration_update_player_joined_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.updatePlayerJoined(String, String, String)', ledger['N2696']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2696']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_update_player_joined_state', ledger['N2696']['godot_owner'])
        self.assertIn('/root/C08AdministrationUpdatePlayerJoinedProof', ledger['N2696']['runtime_proof'])
        for name in ['test_c08_administration_update_player_joined_registration', 'test_all_c08_administration_update_player_joined_input_evidence_is_exact', 'test_administration_update_player_joined_state', 'test_reference_graph_and_actual_c08_administration_update_player_joined']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2696']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_update_player_joined_state'))
        self.assertTrue(ledger['N2696']['deferred_exprs'])

    def test_all_c08_administration_update_player_joined_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_update_player_joined_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2696']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_update_player_joined_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_administration_handle_kicked_state('), state_text.index('static func source_administration_update_player_joined_state('))
        self.assertIn('static func source_administration_update_player_joined_state(id: String, ip: String, name: String, state: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_update_player_joined(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationUpdatePlayerJoinedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_UPDATE_PLAYER_JOINED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
