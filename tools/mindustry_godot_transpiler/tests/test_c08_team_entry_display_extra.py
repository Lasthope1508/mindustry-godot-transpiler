import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TeamEntryDisplayExtraProof.gd'

PROOF_KEYS = ['text_bundle_key_built', 'name_null_becomes_null_text', 'ops_chain_order_exact', 'pad_values_exact', 'width_float_400', 'table_null_throws_at_add', 'table_null_text_still_built', 'chain_throws_after_add']

EXPECTED_EXPRS = ['    public void displayExtra(Table table){', '        table.add("@team." + name + ".log").pad(6).padTop(20).width(400f).wrap().fillX();']

INPUT_SYMBOLS = ['source_team_entry_display_extra_state_input.table', 'source_team_entry_display_extra_state_input.name', 'source_team_entry_display_extra_state_input.chain_throws', 'source_team_entry_display_extra_state_result.text', 'source_team_entry_display_extra_state_result.ops', 'source_team_entry_display_extra_state_result.thrown_error', 'source_team_entry_display_extra_state_result.thrown_stage']


class C08TeamEntryDisplayExtraTests(unittest.TestCase):
    def test_c08_team_entry_display_extra_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TeamEntry.displayExtra(Table)', ledger['N2924']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2924']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_team_entry_display_extra_state', ledger['N2924']['godot_owner'])
        self.assertIn('/root/C08TeamEntryDisplayExtraProof', ledger['N2924']['runtime_proof'])
        for name in ['test_c08_team_entry_display_extra_registration', 'test_all_c08_team_entry_display_extra_input_evidence_is_exact', 'test_team_entry_display_extra_state', 'test_reference_graph_and_actual_c08_team_entry_display_extra']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2924']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_team_entry_display_extra_state'))
        self.assertTrue(ledger['N2924']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2924']['deferred_exprs']))

    def test_all_c08_team_entry_display_extra_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_team_entry_display_extra_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/TeamEntry.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2924']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_team_entry_display_extra_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_team_entry_display_extra_state(', state)
        self.assertLess(state.index('static func source_team_entry_display_extra_state('), state.index('static func source_team_entry_get_content_type_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_team_entry_display_extra(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TeamEntryDisplayExtraProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TEAM_ENTRY_DISPLAY_EXTRA_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
