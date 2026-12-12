import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsFindFileProof.gd'

PROOF_KEYS = ['free_name_no_suffix', 'one_collision_suffix_1', 'two_collisions_suffix_2', 'gap_in_suffixes_taken', 'empty_name_becomes_empty', 'empty_name_collision', 'extension_and_directory_joined', 'unrelated_files_ignored']

EXPECTED_EXPRS = ['    Fi findFile(String schematicName){', '        if(schematicName.isEmpty()) schematicName = "empty";', '        while(result == null || result.exists()){', '            result = schematicDirectory.child(schematicName + (index == 0 ? "" : "_" + index) + "." + schematicExtension);']

INPUT_SYMBOLS = ['source_schematics_find_file_input.schematic_name', 'source_schematics_find_file_input.existing_files', 'source_schematics_find_file_input.directory', 'source_schematics_find_file_input.extension', 'source_schematics_find_file_result.file']


class C08SchematicsFindFileTests(unittest.TestCase):
    def test_c08_schematics_find_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.findFile(String)', ledger['N2720']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2720']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_find_file_state', ledger['N2720']['godot_owner'])
        self.assertIn('/root/C08SchematicsFindFileProof', ledger['N2720']['runtime_proof'])
        for name in ['test_c08_schematics_find_file_registration', 'test_all_c08_schematics_find_file_input_evidence_is_exact', 'test_schematics_find_file_state', 'test_reference_graph_and_actual_c08_schematics_find_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2720']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_find_file_state'))
        self.assertTrue(ledger['N2720']['deferred_exprs'])

    def test_all_c08_schematics_find_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_find_file_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2720']['exact_exprs'], expr)

    def test_schematics_find_file_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_schematics_get_max_launch_size_state('), state_text.index('static func source_schematics_find_file_state('))
        self.assertLess(state_text.index('static func source_schematics_find_file_state('), state_text.index('static func source_schematics_map_config_state('))
        self.assertIn('static func source_schematics_find_file_state(schematic_name: String, existing_files: Array, directory: String, extension: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_find_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsFindFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_FIND_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
