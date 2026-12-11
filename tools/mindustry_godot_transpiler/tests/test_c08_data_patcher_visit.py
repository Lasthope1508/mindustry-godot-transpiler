import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceDataPatcherState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08DataPatcherVisitProof.gd'

PROOF_KEYS = ['data_patcher_visit_stack_appends_always', 'data_patcher_visit_content_registers_after_patch', 'data_patcher_visit_usedpatches_adds_content', 'data_patcher_visit_second_visit_no_duplicate_callback', 'data_patcher_visit_second_visit_still_stacks', 'data_patcher_visit_non_content_no_registration', 'data_patcher_visit_non_content_not_in_usedpatches', 'data_patcher_visit_input_state_untouched']

EXPECTED_EXPRS = ['    void visit(Object object){', '        visitStack.add(object);', '        if(object instanceof Content c && usedpatches.add(c)){', '            after(c::afterPatch);']

INPUT_SYMBOLS = ['source_data_patcher_visit_input.state', 'source_data_patcher_visit_input.object', 'source_data_patcher_visit_result.state', 'source_data_patcher_visit_result.registered_after_patch']


class C08DataPatcherVisitTests(unittest.TestCase):
    def test_c08_data_patcher_visit_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('DataPatcher.visit(Object)', ledger['N2709']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2709']['source_symbols'])
        self.assertIn('SourceDataPatcherState.source_data_patcher_visit_state', ledger['N2709']['godot_owner'])
        self.assertIn('/root/C08DataPatcherVisitProof', ledger['N2709']['runtime_proof'])
        for name in ['test_c08_data_patcher_visit_registration', 'test_all_c08_data_patcher_visit_input_evidence_is_exact', 'test_data_patcher_visit_state', 'test_reference_graph_and_actual_c08_data_patcher_visit']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2709']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_visit_state'))
        self.assertTrue(ledger['N2709']['deferred_exprs'])

    def test_all_c08_data_patcher_visit_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceDataPatcherState.source_data_patcher_visit_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/DataPatcher.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2709']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_data_patcher_visit_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_data_patcher_get_added_content_state('), state_text.index('static func source_data_patcher_visit_state('))
        self.assertLess(state_text.index('static func source_data_patcher_visit_state('), state_text.index('static func source_data_patcher_resolve_state('))
        self.assertIn('static func source_data_patcher_visit_state(state: Dictionary, object: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_data_patcher_visit(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08DataPatcherVisitProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_DATA_PATCHER_VISIT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
