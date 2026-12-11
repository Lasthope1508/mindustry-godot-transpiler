import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationGetCreateInfoProof.gd'

PROOF_KEYS = ['created_new', 'info_id', 'modified_on_create', 'hit_not_created', 'hit_same_entry', 'hit_no_save', 'defaults_admin_false', 'defaults_admin_usid_null']

EXPECTED_EXPRS = ['public class Administration{', '    private PlayerInfo getCreateInfo(String id){', '        if(playerInfo.containsKey(id)){', '            return playerInfo.get(id);', '            PlayerInfo info = new PlayerInfo(id);', '            playerInfo.put(id, info);', '            save();', '            return info;']

INPUT_SYMBOLS = ['source_administration_get_create_info_input.id', 'source_administration_get_create_info_input.state', 'source_administration_get_create_info_result.state', 'source_administration_get_create_info_result.modified', 'source_administration_get_create_info_result.info', 'source_administration_get_create_info_result.created']


class C08AdministrationGetCreateInfoTests(unittest.TestCase):
    def test_c08_administration_get_create_info_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.getCreateInfo(String)', ledger['N2698']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2698']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_get_create_info_state', ledger['N2698']['godot_owner'])
        self.assertIn('/root/C08AdministrationGetCreateInfoProof', ledger['N2698']['runtime_proof'])
        for name in ['test_c08_administration_get_create_info_registration', 'test_all_c08_administration_get_create_info_input_evidence_is_exact', 'test_administration_get_create_info_state', 'test_reference_graph_and_actual_c08_administration_get_create_info']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2698']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_create_info_state'))
        self.assertTrue(ledger['N2698']['deferred_exprs'])

    def test_all_c08_administration_get_create_info_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_get_create_info_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2698']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_get_create_info_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_administration_get_create_info_state(id: String, state: Dictionary) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_administration_get_info_state'), state_text.index('static func source_administration_get_create_info_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_get_create_info(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationGetCreateInfoProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_GET_CREATE_INFO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
