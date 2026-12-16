import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentParserState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ContentParserParseMeshSingleProof.gd'

PROOF_KEYS = ['parse_mesh_single_array_multi', 'parse_mesh_single_noise_defaults', 'parse_mesh_single_capitalize_type', 'parse_mesh_single_color_fallback', 'parse_mesh_single_sun_colors', 'parse_mesh_single_mat_mesh', 'parse_mesh_single_unknown_throws', 'parse_mesh_single_hex_sky']

EXPECTED_EXPRS = ['public class ContentParser{', '    private GenericMesh parseMesh(Planet planet, JsonValue data){', '        if(data.isArray()){', '            return new MultiMesh(parseMeshes(planet, data));', '', '        String tname = Strings.capitalize(data.getString("type", "NoiseMesh"));', '', '            case "MultiMesh" -> new MultiMesh(parseMeshes(planet, data.get("meshes")));', '            case "MatMesh" -> new MatMesh(parseMesh(planet, data.get("mesh")), parser.readValue(Mat3D.class, data.get("mat")));', '            default -> throw new RuntimeException("Unknown mesh type: " + tname);', '        };', '    }']

INPUT_SYMBOLS = ['source_content_parser_parse_mesh_single_state_input.planet', 'source_content_parser_parse_mesh_single_state_input.data', 'source_content_parser_parse_mesh_single_state_result.mesh', 'source_content_parser_parse_mesh_single_state_result.throws', 'source_content_parser_parse_mesh_single_state_result.error_message', 'source_content_parser_parse_mesh_single_state_result.ops']


class C08ContentParserParseMeshSingleTests(unittest.TestCase):
    def test_c08_content_parser_parse_mesh_single_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ContentParser.parseMesh(Planet, JsonValue)', ledger['N2807']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2807']['source_symbols'])
        self.assertIn('SourceContentParserState.source_content_parser_parse_mesh_single_state', ledger['N2807']['godot_owner'])
        self.assertIn('/root/C08ContentParserParseMeshSingleProof', ledger['N2807']['runtime_proof'])
        for name in ['test_c08_content_parser_parse_mesh_single_registration', 'test_all_c08_content_parser_parse_mesh_single_input_evidence_is_exact', 'test_content_parser_parse_mesh_single_state', 'test_reference_graph_and_actual_c08_content_parser_parse_mesh_single']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2807']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_parse_mesh_single_state'))
        self.assertTrue(ledger['N2807']['deferred_exprs'])

    def test_all_c08_content_parser_parse_mesh_single_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentParserState.source_content_parser_parse_mesh_single_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/ContentParser.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2807']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_content_parser_parse_mesh_single_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_content_parser_parse_meshes_state('), state_text.index('static func source_content_parser_parse_mesh_single_state('))
        self.assertLess(state_text.index('static func source_content_parser_parse_mesh_single_state('), state_text.index('static func source_content_parser_parse_progress_op_state('))
        self.assertIn('static func source_content_parser_parse_mesh_single_state(planet: Variant, data: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_content_parser_parse_mesh_single(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ContentParserParseMeshSingleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CONTENT_PARSER_PARSE_MESH_SINGLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
