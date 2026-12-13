import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserSupplyProof.gd'

PROOF_KEYS = ['supply_provider_type', 'supply_instance_identity', 'supply_no_set_accessible', 'supply_not_throws', 'supply_lambda_throws_deferred', 'supply_missing_constructor_throws', 'supply_missing_provider_null', 'supply_missing_ops']

EXPECTED_EXPRS = ['public class ContentParser{', '    private <T> Prov<T> supply(Class<T> type){', '        try{', '            Constructor<T> cons = type.getDeclaredConstructor();', '            return () -> {', '                try{', '                    return cons.newInstance();', '                }catch(Exception e){', '                    throw new RuntimeException(e);', '                }', '            };', '        }catch(Exception e){', '            throw new RuntimeException(e);', '        }', '    }']

INPUT_SYMBOLS = ['source_content_parser_supply_state_input.type_name', 'source_content_parser_supply_state_input.constructor_found', 'source_content_parser_supply_state_input.instance', 'source_content_parser_supply_state_input.instance_throws', 'source_content_parser_supply_state_result.provider', 'source_content_parser_supply_state_result.throws', 'source_content_parser_supply_state_result.ops']


class C08ContentParserSupplyTests(unittest.TestCase):
    def test_c08_content_parser_supply_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.supply(Class<T>)', ledger['N2759']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2759']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_supply_state', ledger['N2759']['godot_owner'])
        self.assertIn('/root/C08ContentParserSupplyProof', ledger['N2759']['runtime_proof'])
        for name in ['test_c08_content_parser_supply_registration', 'test_all_c08_content_parser_supply_input_evidence_is_exact', 'test_content_parser_supply_state', 'test_reference_graph_and_actual_c08_content_parser_supply']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2759']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_supply_state'))
        self.assertTrue(ledger['N2759']['deferred_exprs'])

    def test_all_c08_content_parser_supply_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_supply_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2759']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_supply_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_supply_state('), state_text.index('static func source_content_parser_resolve_controller_state('))
        self.assertIn('static func source_content_parser_supply_state(type_name: String, constructor_found: bool, instance: Variant, instance_throws: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_supply(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserSupplyProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_SUPPLY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
