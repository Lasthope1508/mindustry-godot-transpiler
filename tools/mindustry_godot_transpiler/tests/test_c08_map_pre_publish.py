import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapPrePublishProof.gd'

PROOF_KEYS = ['map_pre_publish_result_true', 'map_pre_publish_tags_author', 'map_pre_publish_editor_author', 'map_pre_publish_ops_order', 'map_pre_publish_ops_values', 'map_pre_publish_inputs_not_mutated', 'map_pre_publish_other_tags_kept', 'map_pre_publish_result_keys']

EXPECTED_EXPRS = ['public class Map implements Comparable<Map>, Publishable{', '    public boolean prePublish(){', '        tags.put("author", player.name);', '        editor.tags.put("author", player.name);', '        ui.editor.save();', '        return true;', '    }']

INPUT_SYMBOLS = ['source_map_pre_publish_input.tags', 'source_map_pre_publish_input.editor_tags', 'source_map_pre_publish_input.player_name', 'source_map_pre_publish_result.tags', 'source_map_pre_publish_result.editor_tags', 'source_map_pre_publish_result.ops', 'source_map_pre_publish_result.result']


class C08MapPrePublishTests(unittest.TestCase):
    def test_c08_map_pre_publish_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Map.prePublish()', ledger['N2757']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2757']['source_symbols'])
        self.assertIn('SourceMapState.source_map_pre_publish_state', ledger['N2757']['godot_owner'])
        self.assertIn('/root/C08MapPrePublishProof', ledger['N2757']['runtime_proof'])
        for name in ['test_c08_map_pre_publish_registration', 'test_all_c08_map_pre_publish_input_evidence_is_exact', 'test_map_pre_publish_state', 'test_reference_graph_and_actual_c08_map_pre_publish']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2757']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_pre_publish_state'))
        self.assertTrue(ledger['N2757']['deferred_exprs'])

    def test_all_c08_map_pre_publish_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_pre_publish_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2757']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_pre_publish_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_extra_tags_state('), state_text.index('static func source_map_pre_publish_state('))
        self.assertLess(state_text.index('static func source_map_pre_publish_state('), state_text.index('static func source_map_compare_to_state('))
        self.assertIn('static func source_map_pre_publish_state(tags: Dictionary, editor_tags: Dictionary, player_name: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_pre_publish(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapPrePublishProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_PRE_PUBLISH_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
