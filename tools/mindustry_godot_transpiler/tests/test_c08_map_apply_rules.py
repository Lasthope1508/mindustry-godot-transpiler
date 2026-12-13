import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapApplyRulesProof.gd'

PROOF_KEYS = ['ops_order', 'rules_identity', 'mode_echo', 'survival_mode', 'pvp_mode', 'rules_content_kept', 'ops_size', 'input_not_mutated']
EXPECTED_EXPRS = ['    public Rules applyRules(Gamemode mode){', '        Rules out = new Rules();', '        mode.apply(out);', '        return rules(out);']
SYMBOLS = ['source_map_apply_rules_state_input.mode', 'source_map_apply_rules_state_input.rules_result', 'source_map_apply_rules_state_result.mode', 'source_map_apply_rules_state_result.ops', 'source_map_apply_rules_state_result.rules']


class C08MapApplyRulesTests(unittest.TestCase):
    def test_c08_map_apply_rules_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Map.applyRules(Gamemode)', ledger['N2744']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2744']['source_symbols'])
        self.assertIn('SourceMapState.source_map_apply_rules_state', ledger['N2744']['godot_owner'])
        self.assertIn('/root/C08MapApplyRulesProof', ledger['N2744']['runtime_proof'])
        for name in ['test_c08_map_apply_rules_registration', 'test_all_c08_map_apply_rules_input_evidence_is_exact', 'test_map_apply_rules_state', 'test_reference_graph_and_actual_c08_map_apply_rules']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2744']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapState.source_map_apply_rules_state'))
        self.assertTrue(ledger['N2744']['deferred_exprs'])

    def test_all_c08_map_apply_rules_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_apply_rules_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2744']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_apply_rules_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_map_apply_rules_state(', state)
        self.assertLess(state.index('static func source_map_set_high_score_state('), state.index('static func source_map_apply_rules_state('))
        self.assertLess(state.index('static func source_map_apply_rules_state('), state.index('static func source_map_filters_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_apply_rules(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapApplyRulesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_APPLY_RULES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
