import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationUnBlacklistDosProof.gd'

PROOF_KEYS = ['un_blacklist_dos_address_removed', 'un_blacklist_dos_absent_noop', 'un_blacklist_dos_others_kept', 'un_blacklist_dos_input_unmutated', 'un_blacklist_dos_empty_set', 'un_blacklist_dos_case_sensitive', 'un_blacklist_dos_size_shrinks', 'un_blacklist_dos_one_key_envelope']

EXPECTED_EXPRS = ['    public synchronized void unBlacklistDos(String address){', '        dosBlacklist.remove(address);', 'public class Administration{']

INPUT_SYMBOLS = ['source_administration_un_blacklist_dos_input.dos_blacklist', 'source_administration_un_blacklist_dos_input.address', 'source_administration_un_blacklist_dos_result.dos_blacklist']


class C08AdministrationUnBlacklistDosTests(unittest.TestCase):
    def test_c08_administration_un_blacklist_dos_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Administration.unBlacklistDos(String)', ledger['N2684']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2684']['source_symbols'])
        self.assertIn('SourceAdministrationState.source_administration_un_blacklist_dos_state', ledger['N2684']['godot_owner'])
        self.assertIn('/root/C08AdministrationUnBlacklistDosProof', ledger['N2684']['runtime_proof'])
        for name in ['test_c08_administration_un_blacklist_dos_registration', 'test_all_c08_administration_un_blacklist_dos_input_evidence_is_exact', 'test_administration_un_blacklist_dos_state', 'test_reference_graph_and_actual_c08_administration_un_blacklist_dos']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2684']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_un_blacklist_dos_state'))
        self.assertTrue(ledger['N2684']['deferred_exprs'])

    def test_all_c08_administration_un_blacklist_dos_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_un_blacklist_dos_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2684']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_un_blacklist_dos_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_administration_blacklist_dos_state('), state_text.index('static func source_administration_un_blacklist_dos_state('))
        self.assertLess(state_text.index('static func source_administration_un_blacklist_dos_state('), state_text.index('static func source_administration_is_dos_blacklisted_state('))
        self.assertIn('static func source_administration_un_blacklist_dos_state(dos_blacklist: Array, address: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_un_blacklist_dos(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationUnBlacklistDosProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_UN_BLACKLIST_DOS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
