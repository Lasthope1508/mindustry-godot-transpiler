import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationAddNameBanProof.gd'

PROOF_KEYS = ['add_pattern_flags', 'add_appends_order', 'add_error_no_append', 'add_error_no_save', 'add_saves_modified', 'add_identity_state', 'add_duplicate_allowed', 'add_empty_regex']

EXPECTED_EXPRS = ['public class Administration{', '    public Seq<Pattern> bannedNames = new Seq<>();', '    public void addNameBan(String regex) throws PatternSyntaxException{', '        bannedNames.add(Pattern.compile(regex, Pattern.CASE_INSENSITIVE));', '        save();']

INPUT_SYMBOLS = ['source_administration_add_name_ban_input.regex', 'source_administration_add_name_ban_input.compile_error', 'source_administration_add_name_ban_input.state', 'source_administration_add_name_ban_result.state', 'source_administration_add_name_ban_result.modified', 'source_administration_add_name_ban_result.error']


class C08AdministrationAddNameBanTests(unittest.TestCase):
    def test_c08_administration_add_name_ban_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.addNameBan(String)', ledger['N2695']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2695']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_add_name_ban_state', ledger['N2695']['godot_owner'])
        self.assertIn('/root/C08AdministrationAddNameBanProof', ledger['N2695']['runtime_proof'])
        for name in ['test_c08_administration_add_name_ban_registration', 'test_all_c08_administration_add_name_ban_input_evidence_is_exact', 'test_administration_add_name_ban_state', 'test_reference_graph_and_actual_c08_administration_add_name_ban']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2695']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_add_name_ban_state'))
        self.assertTrue(ledger['N2695']['deferred_exprs'])

    def test_all_c08_administration_add_name_ban_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_add_name_ban_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2695']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_add_name_ban_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_administration_add_subnet_ban_state('), state_text.index('static func source_administration_add_name_ban_state('))
        self.assertIn('static func source_administration_add_name_ban_state(regex: String, compile_error: String, state: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_add_name_ban(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationAddNameBanProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_ADD_NAME_BAN_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
