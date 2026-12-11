import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationUnwhitelistProof.gd'

PROOF_KEYS = ['unwhitelist_present_removes', 'unwhitelist_present_returns_true', 'unwhitelist_absent_returns_false', 'unwhitelist_absent_no_save', 'unwhitelist_new_id_creates_and_saves', 'unwhitelist_only_first_match_removed', 'unwhitelist_uses_admin_usid', 'unwhitelist_identity_state']

EXPECTED_EXPRS = ['public class Administration{', '    public boolean unwhitelist(String id){', '        PlayerInfo info = getCreateInfo(id);', '        if(whitelist.contains(info.adminUsid + id)){', '            whitelist.remove(info.adminUsid + id);', '            save();', '            return true;', '        return false;']

INPUT_SYMBOLS = ['source_administration_unwhitelist_input.id', 'source_administration_unwhitelist_input.state', 'source_administration_unwhitelist_result.state', 'source_administration_unwhitelist_result.modified', 'source_administration_unwhitelist_result.unwhitelisted']


class C08AdministrationUnwhitelistTests(unittest.TestCase):
    def test_c08_administration_unwhitelist_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.unwhitelist(String)', ledger['N2696']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2696']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_unwhitelist_state', ledger['N2696']['godot_owner'])
        self.assertIn('/root/C08AdministrationUnwhitelistProof', ledger['N2696']['runtime_proof'])
        for name in ['test_c08_administration_unwhitelist_registration', 'test_all_c08_administration_unwhitelist_input_evidence_is_exact', 'test_administration_unwhitelist_state', 'test_reference_graph_and_actual_c08_administration_unwhitelist']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2696']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_unwhitelist_state'))
        self.assertTrue(ledger['N2696']['deferred_exprs'])

    def test_all_c08_administration_unwhitelist_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_unwhitelist_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2696']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_unwhitelist_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_administration_whitelist_state('), state_text.index('static func source_administration_unwhitelist_state('))
        self.assertIn('static func source_administration_unwhitelist_state(id: String, state: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_unwhitelist(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationUnwhitelistProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_UNWHITELIST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
