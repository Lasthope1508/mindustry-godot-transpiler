import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapSetHighScoreProof.gd'

PROOF_KEYS = ['key_with_steamid', 'key_no_steamid', 'ops_put', 'score_echo', 'negative_score', 'empty_name_key', 'steamid_empty_tag', 'tags_not_mutated']
EXPECTED_EXPRS = ['    public void setHighScore(int score){', '        Core.settings.put("hiscore" + file.nameWithoutExtension() + tags.get("steamid", ""), score);']
SYMBOLS = ['source_map_set_high_score_state_input.file_name_without_extension', 'source_map_set_high_score_state_input.tags', 'source_map_set_high_score_state_input.score', 'source_map_set_high_score_state_result.settings_key', 'source_map_set_high_score_state_result.score', 'source_map_set_high_score_state_result.ops']


class C08MapSetHighScoreTests(unittest.TestCase):
    def test_c08_map_set_high_score_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Map.setHighScore(int)', ledger['N2744']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2744']['source_symbols'])
        self.assertIn('SourceMapState.source_map_set_high_score_state', ledger['N2744']['godot_owner'])
        self.assertIn('/root/C08MapSetHighScoreProof', ledger['N2744']['runtime_proof'])
        for name in ['test_c08_map_set_high_score_registration', 'test_all_c08_map_set_high_score_input_evidence_is_exact', 'test_map_set_high_score_state', 'test_reference_graph_and_actual_c08_map_set_high_score']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2744']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapState.source_map_set_high_score_state'))
        self.assertTrue(ledger['N2744']['deferred_exprs'])

    def test_all_c08_map_set_high_score_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_set_high_score_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2744']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_set_high_score_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_map_set_high_score_state(', state)
        self.assertLess(state.index('static func source_map_get_hight_score_state('), state.index('static func source_map_set_high_score_state('))
        self.assertLess(state.index('static func source_map_set_high_score_state('), state.index('static func source_map_apply_rules_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_set_high_score(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapSetHighScoreProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_SET_HIGH_SCORE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
