import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationWhitelistProof.gd'

PROOF_KEYS = ['whitelist_new_adds_null_usid_key', 'whitelist_new_returns_true', 'whitelist_duplicate_returns_false', 'whitelist_duplicate_no_second_entry', 'whitelist_uses_admin_usid', 'whitelist_saves_modified', 'whitelist_creates_info', 'whitelist_identity_state']

EXPECTED_EXPRS = ['public class Administration{', '    public boolean whitelist(String id){', '        PlayerInfo info = getCreateInfo(id);', '        if(whitelist.contains(info.adminUsid + id)) return false;', '        whitelist.add(info.adminUsid + id);', '        save();', '        return true;']

INPUT_SYMBOLS = ['source_administration_whitelist_input.id', 'source_administration_whitelist_input.state', 'source_administration_whitelist_result.state', 'source_administration_whitelist_result.modified', 'source_administration_whitelist_result.whitelisted']


class C08AdministrationWhitelistTests(unittest.TestCase):
    def test_c08_administration_whitelist_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.whitelist(String)', ledger['N2696']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2696']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_whitelist_state', ledger['N2696']['godot_owner'])
        self.assertIn('/root/C08AdministrationWhitelistProof', ledger['N2696']['runtime_proof'])
        for name in ['test_c08_administration_whitelist_registration', 'test_all_c08_administration_whitelist_input_evidence_is_exact', 'test_administration_whitelist_state', 'test_reference_graph_and_actual_c08_administration_whitelist']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2696']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_whitelist_state'))
        self.assertTrue(ledger['N2696']['deferred_exprs'])

    def test_all_c08_administration_whitelist_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_whitelist_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2696']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_whitelist_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_administration_update_player_joined_state('), state_text.index('static func source_administration_whitelist_state('))
        self.assertIn('static func source_administration_whitelist_state(id: String, state: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_whitelist(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationWhitelistProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_WHITELIST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
