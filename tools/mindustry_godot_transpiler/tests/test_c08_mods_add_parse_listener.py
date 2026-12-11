import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsAddParseListenerProof.gd'

PROOF_KEYS = ['add_parse_listener_appended', 'add_parse_listener_order_kept', 'add_parse_listener_input_unmutated', 'add_parse_listener_duplicate_kept', 'add_parse_listener_null_appended', 'add_parse_listener_empty_list', 'add_parse_listener_size_grows', 'add_parse_listener_one_key_envelope']

EXPECTED_EXPRS = ['    public void addParseListener(ParseListener hook){', '        parser.listeners.add(hook);', 'public class Mods implements Loadable{']

INPUT_SYMBOLS = ['source_mods_add_parse_listener_input.listeners', 'source_mods_add_parse_listener_input.hook', 'source_mods_add_parse_listener_result.listeners']


class C08ModsAddParseListenerTests(unittest.TestCase):
    def test_c08_mods_add_parse_listener_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.addParseListener(ParseListener)', ledger['N2684']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2684']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_add_parse_listener_state', ledger['N2684']['godot_owner'])
        self.assertIn('/root/C08ModsAddParseListenerProof', ledger['N2684']['runtime_proof'])
        for name in ['test_c08_mods_add_parse_listener_registration', 'test_all_c08_mods_add_parse_listener_input_evidence_is_exact', 'test_mods_add_parse_listener_state', 'test_reference_graph_and_actual_c08_mods_add_parse_listener']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2684']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_add_parse_listener_state'))
        self.assertTrue(ledger['N2684']['deferred_exprs'])

    def test_all_c08_mods_add_parse_listener_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_add_parse_listener_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2684']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_add_parse_listener_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_has_content_errors_state('), state_text.index('static func source_mods_add_parse_listener_state('))
        self.assertLess(state_text.index('static func source_mods_add_parse_listener_state('), state_text.index('static func source_mods_get_mod_strings_state('))
        self.assertIn('static func source_mods_add_parse_listener_state(listeners: Array, hook: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_add_parse_listener(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsAddParseListenerProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_ADD_PARSE_LISTENER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
