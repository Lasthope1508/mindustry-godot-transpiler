import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsFindFileProof.gd'

PROOF_KEYS = ['plain_name', 'index_suffix', 'blank_fallback', 'dot_name', 'dotdot_name', 'reserved_name', 'unsafe_chars', 'double_suffix']
EXPECTED_EXPRS = ['    private Fi findFile(String unsanitizedName){', '        String name = Strings.sanitizeFilename(unsanitizedName);', '        if(name.isEmpty()) name = "blank";', '        while(result == null || result.exists()){', '            result = customMapDirectory.child(name + (index == 0 ? "" : "_" + index) + "." + mapExtension);']
SYMBOLS = ['source_maps_find_file_state_input.unsanitized_name', 'source_maps_find_file_state_input.custom_map_directory', 'source_maps_find_file_state_input.existing', 'source_maps_find_file_state_result.file', 'source_maps_find_file_state_result.name', 'source_maps_find_file_state_result.index']


class C08MapsFindFileTests(unittest.TestCase):
    def test_c08_maps_find_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.findFile(String)', ledger['N2744']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2744']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_find_file_state', ledger['N2744']['godot_owner'])
        self.assertIn('/root/C08MapsFindFileProof', ledger['N2744']['runtime_proof'])
        for name in ['test_c08_maps_find_file_registration', 'test_all_c08_maps_find_file_input_evidence_is_exact', 'test_maps_find_file_state', 'test_reference_graph_and_actual_c08_maps_find_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2744']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_find_file_state'))
        self.assertTrue(ledger['N2744']['deferred_exprs'])

    def test_all_c08_maps_find_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_find_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2744']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_find_file_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_maps_find_file_state(', state)
        self.assertLess(state.index('static func source_maps_queue_new_preview_state('), state.index('static func source_maps_find_file_state('))
        self.assertLess(state.index('static func source_maps_find_file_state('), state.index('static func source_maps_shuffle_mode_valid_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_find_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsFindFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_FIND_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
