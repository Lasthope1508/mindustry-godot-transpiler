import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicCreateSteamFolderProof.gd'

PROOF_KEYS = ['schematic_create_steam_folder_path', 'schematic_create_steam_folder_single_op', 'schematic_create_steam_folder_op_name', 'schematic_create_steam_folder_source_identity', 'schematic_create_steam_folder_destination', 'schematic_create_steam_folder_empty_id', 'schematic_create_steam_folder_extension', 'schematic_create_steam_folder_result_keys']

EXPECTED_EXPRS = ['public class Schematic implements Publishable, Comparable<Schematic>{', '    public Fi createSteamFolder(String id){', '        Fi directory = tmpDirectory.child("schematic_" + id).child("schematic." + schematicExtension);', '        file.copyTo(directory);', '        return directory;', '    }']

INPUT_SYMBOLS = ['source_schematic_create_steam_folder_input.tmp_directory', 'source_schematic_create_steam_folder_input.id', 'source_schematic_create_steam_folder_input.file', 'source_schematic_create_steam_folder_input.schematic_extension', 'source_schematic_create_steam_folder_result.directory', 'source_schematic_create_steam_folder_result.ops']


class C08SchematicCreateSteamFolderTests(unittest.TestCase):
    def test_c08_schematic_create_steam_folder_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematic.createSteamFolder(String)', ledger['N2757']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2757']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematic_create_steam_folder_state', ledger['N2757']['godot_owner'])
        self.assertIn('/root/C08SchematicCreateSteamFolderProof', ledger['N2757']['runtime_proof'])
        for name in ['test_c08_schematic_create_steam_folder_registration', 'test_all_c08_schematic_create_steam_folder_input_evidence_is_exact', 'test_schematic_create_steam_folder_state', 'test_reference_graph_and_actual_c08_schematic_create_steam_folder']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2757']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_create_steam_folder_state'))
        self.assertTrue(ledger['N2757']['deferred_exprs'])

    def test_all_c08_schematic_create_steam_folder_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_create_steam_folder_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2757']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematic_create_steam_folder_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_schematic_steam_tag_state('), state_text.index('static func source_schematic_create_steam_folder_state('))
        self.assertLess(state_text.index('static func source_schematic_create_steam_folder_state('), state_text.index('static func source_schematic_create_steam_preview_state('))
        self.assertIn('static func source_schematic_create_steam_folder_state(tmp_directory: String, id: String, file: Variant, schematic_extension: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematic_create_steam_folder(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicCreateSteamFolderProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATIC_CREATE_STEAM_FOLDER_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
