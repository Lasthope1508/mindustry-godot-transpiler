import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsSortModsProof.gd'

PROOF_KEYS = ['ordinal_first', 'name_tiebreak', 'stable_equal_keys', 'case_sensitive_name', 'empty_list', 'single_mod', 'input_not_mutated', 'negative_ordinal']

EXPECTED_EXPRS = ['    private void sortMods(){', '        //sort mods to make sure servers handle them properly and they appear correctly in the dialog', '        mods.sort(Structs.comps(Structs.comparingInt(m -> m.state.ordinal()), Structs.comparing(m -> m.name)));', '    }']

INPUT_SYMBOLS = ['source_mods_sort_mods_input.mods', 'source_mods_sort_mods_result.mods']


class C08ModsSortModsTests(unittest.TestCase):
    def test_c08_mods_sort_mods_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.sortMods()', ledger['N2723']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2723']['source_symbols'])
        self.assertIn('SourceModsState.source_mods_sort_mods_state', ledger['N2723']['godot_owner'])
        self.assertIn('/root/C08ModsSortModsProof', ledger['N2723']['runtime_proof'])
        for name in ['test_c08_mods_sort_mods_registration', 'test_all_c08_mods_sort_mods_input_evidence_is_exact', 'test_mods_sort_mods_state', 'test_reference_graph_and_actual_c08_mods_sort_mods']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2723']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_sort_mods_state'))
        self.assertTrue(ledger['N2723']['deferred_exprs'])

    def test_all_c08_mods_sort_mods_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_sort_mods_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2723']['exact_exprs'], expr)

    def test_mods_sort_mods_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_mods_skip_mod_loading_state('), state_text.index('static func source_mods_sort_mods_state('))
        self.assertLess(state_text.index('static func source_mods_sort_mods_state('), state_text.index('static func source_mods_ordered_mods_state('))
        self.assertIn('static func source_mods_sort_mods_state(mods: Array) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_sort_mods(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsSortModsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_SORT_MODS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
