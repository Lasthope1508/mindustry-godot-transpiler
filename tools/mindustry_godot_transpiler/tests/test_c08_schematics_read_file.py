import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsReadFileProof.gd'

PROOF_KEYS = ['schematics_read_file_ops_buffer', 'schematics_read_file_name_filled', 'schematics_read_file_name_not_overwritten', 'schematics_read_file_name_not_evaluated', 'schematics_read_file_file_set', 'schematics_read_file_identity', 'schematics_read_file_throw_no_mutation', 'schematics_read_file_keys']

EXPECTED_EXPRS = ['    public static Schematic read(Fi file) throws IOException{', '        Schematic s = read(new DataInputStream(file.read(1024)));', '        if(!s.tags.containsKey("name")){', '            s.tags.put("name", file.nameWithoutExtension());', '        s.file = file;', '        return s;']

INPUT_SYMBOLS = ['source_schematics_read_file_state_input.file', 'source_schematics_read_file_state_input.read_result', 'source_schematics_read_file_state_input.name_without_extension', 'source_schematics_read_file_state_input.read_throws', 'source_schematics_read_file_state_input.io_message', 'source_schematics_read_file_state_result.schematic', 'source_schematics_read_file_state_result.ops', 'source_schematics_read_file_state_result.throws', 'source_schematics_read_file_state_result.message', 'source_schematics_read_file_state_result.name_set', 'source_schematics_read_file_state_result.name_evaluated', 'source_schematics_read_file_state_result.file_set']


class C08SchematicsReadFileTests(unittest.TestCase):
    def test_c08_schematics_read_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.read(Fi)', ledger['N2825']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2825']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_read_file_state', ledger['N2825']['godot_owner'])
        self.assertIn('/root/C08SchematicsReadFileProof', ledger['N2825']['runtime_proof'])
        for name in ['test_c08_schematics_read_file_registration', 'test_all_c08_schematics_read_file_input_evidence_is_exact', 'test_schematics_read_file_state', 'test_reference_graph_and_actual_c08_schematics_read_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2825']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_read_file_state'))
        self.assertTrue(ledger['N2825']['deferred_exprs'])

    def test_all_c08_schematics_read_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_read_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2825']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_read_file_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_read_file_state(file: Variant, read_result: Dictionary, name_without_extension: String, read_throws: bool, io_message: String) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_schematics_read_base64_state("),
            state.index("static func source_schematics_read_file_state("),
        )
        self.assertLess(
            state.index("static func source_schematics_read_file_state("),
            state.index("static func source_schematics_write_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_read_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsReadFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_READ_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
