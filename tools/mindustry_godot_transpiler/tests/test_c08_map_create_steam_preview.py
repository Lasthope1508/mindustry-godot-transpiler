import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapCreateSteamPreviewProof.gd'

PROOF_KEYS = ['map_create_steam_preview_parent_leg', 'map_create_steam_preview_missing_parent_leg', 'map_create_steam_preview_non_png_leg', 'map_create_steam_preview_non_workshop_leg', 'map_create_steam_preview_parent_flag', 'map_create_steam_preview_fallback_flag', 'map_create_steam_preview_suffix', 'map_create_steam_preview_sibling_delegate']

EXPECTED_EXPRS = ['public class Map implements Comparable<Map>, Publishable{', '    public Fi createSteamPreview(String id){', '        return Vars.mapPreviewDirectory.child((workshop && file.parent().exists() && file.parent().extEquals(".png") ? file.parent().name() : file.nameWithoutExtension()) + "_v2.png");', '    }']

INPUT_SYMBOLS = ['source_map_create_steam_preview_input.map_preview_directory', 'source_map_create_steam_preview_input.workshop', 'source_map_create_steam_preview_input.file_parent_exists', 'source_map_create_steam_preview_input.file_parent_ext_png', 'source_map_create_steam_preview_input.file_parent_name', 'source_map_create_steam_preview_input.file_name_without_extension', 'source_map_create_steam_preview_result.preview', 'source_map_create_steam_preview_result.parent_name_used']


class C08MapCreateSteamPreviewTests(unittest.TestCase):
    def test_c08_map_create_steam_preview_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Map.createSteamPreview(String)', ledger['N2757']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2757']['source_symbols'])
        self.assertIn('SourceMapState.source_map_create_steam_preview_state', ledger['N2757']['godot_owner'])
        self.assertIn('/root/C08MapCreateSteamPreviewProof', ledger['N2757']['runtime_proof'])
        for name in ['test_c08_map_create_steam_preview_registration', 'test_all_c08_map_create_steam_preview_input_evidence_is_exact', 'test_map_create_steam_preview_state', 'test_reference_graph_and_actual_c08_map_create_steam_preview']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2757']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_create_steam_preview_state'))
        self.assertTrue(ledger['N2757']['deferred_exprs'])

    def test_all_c08_map_create_steam_preview_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_create_steam_preview_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2757']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_create_steam_preview_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_create_steam_folder_state('), state_text.index('static func source_map_create_steam_preview_state('))
        self.assertLess(state_text.index('static func source_map_create_steam_preview_state('), state_text.index('static func source_map_extra_tags_state('))
        self.assertIn('static func source_map_create_steam_preview_state(map_preview_directory: String, workshop: bool, file_parent_exists: bool, file_parent_ext_png: bool, file_parent_name: String, file_name_without_extension: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_create_steam_preview(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapCreateSteamPreviewProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_CREATE_STEAM_PREVIEW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
