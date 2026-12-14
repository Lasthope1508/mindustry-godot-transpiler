import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetClientSetRuleProof.gd'

PROOF_KEYS = ['set_rule_ops_order', 'set_rule_no_log_on_success', 'set_rule_parse_throw_stops', 'set_rule_parse_throw_logs', 'set_rule_read_field_throw_keeps_ops', 'set_rule_read_field_throw_logs', 'set_rule_error_token_identity', 'set_rule_rule_echoed']

EXPECTED_EXPRS = ['    public static void setRule(String rule, String jsonData){', '            tmpJsonMap.child = null;', '            tmpJsonMap.addChild(rule, new JsonReader().parse(jsonData));', '            JsonIO.json.readField(state.rules, rule, tmpJsonMap);', '        }catch(Throwable error){', '            Log.err("Failed to read rule", error);']

INPUT_SYMBOLS = ['source_net_client_set_rule_state_input.rule', 'source_net_client_set_rule_state_input.json_data', 'source_net_client_set_rule_state_input.error_stage', 'source_net_client_set_rule_state_input.error', 'source_net_client_set_rule_state_result.ops', 'source_net_client_set_rule_state_result.logged', 'source_net_client_set_rule_state_result.rule', 'source_net_client_set_rule_state_result.error']


class C08NetClientSetRuleTests(unittest.TestCase):
    def test_c08_net_client_set_rule_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('NetClient.setRule(String, String)', ledger['N2764']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2764']['source_symbols'])
        self.assertIn('SourceNetState.source_net_client_set_rule_state', ledger['N2764']['godot_owner'])
        self.assertIn('/root/C08NetClientSetRuleProof', ledger['N2764']['runtime_proof'])
        for name in ['test_c08_net_client_set_rule_registration', 'test_all_c08_net_client_set_rule_input_evidence_is_exact', 'test_net_client_set_rule_state', 'test_reference_graph_and_actual_c08_net_client_set_rule']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2764']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_net_client_set_rule_state'))
        self.assertTrue(ledger['N2764']['deferred_exprs'])

    def test_all_c08_net_client_set_rule_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_net_client_set_rule_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/core/NetClient.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2764']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_net_client_set_rule_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_net_client_set_rule_state(rule: String, json_data: String, error_stage: String, error: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_net_client_set_rule_state("),
            state.index("static func source_net_client_set_objectives_state("),
        )
        self.assertLess(
            state.index("static func source_net_client_set_rules_state("),
            state.index("static func source_net_client_set_rule_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_net_client_set_rule(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetClientSetRuleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NET_CLIENT_SET_RULE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
