import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserUnitTypeProof.gd'

PROOF_KEYS = ['unit_type_null_flying', 'unit_type_mech_legs', 'unit_type_naval_payload', 'unit_type_missile_tank', 'unit_type_hover_tether', 'unit_type_crawl', 'unit_type_invalid_throws', 'unit_type_invalid_message_exact']

EXPECTED_EXPRS = ['public class ContentParser{', '    Prov<Unit> unitType(JsonValue value){', '        if(value == null) return UnitEntity::create;', '        return switch(value.asString()){', '            case "flying" -> UnitEntity::create;', '            case "mech" -> MechUnit::create;', '            case "legs" -> LegsUnit::create;', '            case "naval" -> UnitWaterMove::create;', '            case "payload" -> PayloadUnit::create;', '            case "missile" -> TimedKillUnit::create;', '            case "tank" -> TankUnit::create;', '            case "hover" -> ElevationMoveUnit::create;', '            case "tether" -> BuildingTetherPayloadUnit::create;', '            case "crawl" -> CrawlUnit::create;', '            default -> throw new IllegalArgumentException("Invalid unit type: \'" + value.asString() + "\'. Must be \'flying/mech/legs/naval/payload/missile/tether/crawl\'.");', '        };', '    }']

INPUT_SYMBOLS = ['source_content_parser_unit_type_state_input.value', 'source_content_parser_unit_type_state_result.provider', 'source_content_parser_unit_type_state_result.throws', 'source_content_parser_unit_type_state_result.error_message']


class C08ContentParserUnitTypeTests(unittest.TestCase):
    def test_c08_content_parser_unit_type_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.unitType(JsonValue)', ledger['N2788']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2788']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_unit_type_state', ledger['N2788']['godot_owner'])
        self.assertIn('/root/C08ContentParserUnitTypeProof', ledger['N2788']['runtime_proof'])
        for name in ['test_c08_content_parser_unit_type_registration', 'test_all_c08_content_parser_unit_type_input_evidence_is_exact', 'test_content_parser_unit_type_state', 'test_reference_graph_and_actual_c08_content_parser_unit_type']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2788']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_unit_type_state'))
        self.assertTrue(ledger['N2788']['deferred_exprs'])

    def test_all_c08_content_parser_unit_type_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_unit_type_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2788']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_unit_type_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_unit_type_state('), state_text.index('static func source_content_parser_get_string_state('))
        self.assertIn('static func source_content_parser_unit_type_state(value: Variant) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_unit_type(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserUnitTypeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_UNIT_TYPE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
