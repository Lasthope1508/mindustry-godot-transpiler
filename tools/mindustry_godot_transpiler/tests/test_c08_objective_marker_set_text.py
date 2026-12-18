import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ObjectiveMarkerSetTextProof.gd'

PROOF_KEYS = ['set_text_identity', 'set_text_no_calls', 'set_text_unchanged', 'set_text_null_text', 'set_text_fetch_ignored', 'set_text_keys', 'set_text_second_marker', 'set_text_changed_false']

EXPECTED_EXPRS = ['        public void setText(String text, boolean fetch){}']

INPUT_SYMBOLS = ['source_map_objectives_objective_marker_set_text_state_input.marker', 'source_map_objectives_objective_marker_set_text_state_input.text', 'source_map_objectives_objective_marker_set_text_state_input.fetch', 'source_map_objectives_objective_marker_set_text_state_result.marker', 'source_map_objectives_objective_marker_set_text_state_result.calls', 'source_map_objectives_objective_marker_set_text_state_result.changed']


class C08ObjectiveMarkerSetTextTests(unittest.TestCase):
    def test_c08_objective_marker_set_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.ObjectiveMarker.setText(String, boolean)', ledger['N2850']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2850']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_objective_marker_set_text_state', ledger['N2850']['godot_owner'])
        self.assertIn('/root/C08ObjectiveMarkerSetTextProof', ledger['N2850']['runtime_proof'])
        for name in ['test_c08_objective_marker_set_text_registration', 'test_all_c08_objective_marker_set_text_input_evidence_is_exact', 'test_objective_marker_set_text_state', 'test_reference_graph_and_actual_c08_objective_marker_set_text']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2850']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_set_text_state'))
        self.assertTrue(ledger['N2850']['deferred_exprs'])

    def test_all_c08_objective_marker_set_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_objective_marker_set_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2850']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_objective_marker_set_text_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_objectives_objective_marker_set_text_state(marker: Dictionary, text: Variant, fetch: bool) -> Dictionary:', state)
        self.assertLess(
            state.index('static func source_map_objectives_objective_marker_control_state('),
            state.index('static func source_map_objectives_objective_marker_set_text_'),
        )
        self.assertLess(
            state.index('static func source_map_objectives_objective_marker_set_text_'),
            state.index('static func source_map_objectives_objective_marker_set_texture_state('),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_objective_marker_set_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ObjectiveMarkerSetTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_OBJECTIVE_MARKER_SET_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
