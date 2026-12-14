import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsReadBase64Proof.gd'

PROOF_KEYS = ['read_base64_trim_decode', 'read_base64_result_identity', 'read_base64_round_trip', 'read_base64_success_no_throw', 'read_base64_throw_flag', 'read_base64_throw_message', 'read_base64_throw_empty_result', 'read_base64_deterministic']

EXPECTED_EXPRS = ['    public static Schematic readBase64(String schematic){', '            return read(new ByteArrayInputStream(Base64Coder.decode(schematic.trim())));', '            throw new RuntimeException(e);', 'public class Schematics implements Loadable{']

INPUT_SYMBOLS = ['source_schematics_read_base64_state_input.schematic', 'source_schematics_read_base64_state_input.read_result', 'source_schematics_read_base64_state_input.read_throws', 'source_schematics_read_base64_state_input.io_message', 'source_schematics_read_base64_state_result.schematic', 'source_schematics_read_base64_state_result.decoded_bytes', 'source_schematics_read_base64_state_result.throws', 'source_schematics_read_base64_state_result.message']


class C08SchematicsReadBase64Tests(unittest.TestCase):
    def test_c08_schematics_read_base64_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.readBase64(String)', ledger['N2762']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2762']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_read_base64_state', ledger['N2762']['godot_owner'])
        self.assertIn('/root/C08SchematicsReadBase64Proof', ledger['N2762']['runtime_proof'])
        for name in ['test_c08_schematics_read_base64_registration', 'test_all_c08_schematics_read_base64_input_evidence_is_exact', 'test_schematics_read_base64_state', 'test_reference_graph_and_actual_c08_schematics_read_base64']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2762']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_read_base64_state'))
        self.assertTrue(ledger['N2762']['deferred_exprs'])

    def test_all_c08_schematics_read_base64_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_read_base64_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2762']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_read_base64_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        for line in ['static func source_schematics_read_base64_state(schematic: String, read_result: Dictionary, read_throws: bool, io_message: String) -> Dictionary:', '\tvar decoded: PackedByteArray = Marshalls.base64_to_raw(schematic.strip_edges())']:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_schematics_read_base64_state("),
            state.index("static func source_schematics_map_config_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_read_base64(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsReadBase64Proof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_READ_BASE_64_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
