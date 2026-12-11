import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIoIsImageProof.gd'

PROOF_KEYS = ['png_header_true', 'wrong_byte_false', 'short_file_false', 'empty_false', 'io_exception_false', 'extra_bytes_ignored', 'last_byte_wrong_false', 'result_is_bool']

EXPECTED_EXPRS = ['public class MapIO{', '    private static final int[] pngHeader = {0x89, 0x50, 0x4E, 0x47, 0x0D, 0x0A, 0x1A, 0x0A};', '    public static boolean isImage(Fi file){', '        try(InputStream stream = file.read(32)){', '            for(int i1 : pngHeader){', '                if(stream.read() != i1){', '        }catch(IOException e){']

INPUT_SYMBOLS = ['source_map_io_is_image_input.first_bytes', 'source_map_io_is_image_input.io_exception', 'source_map_io_is_image_result.is_image']


class C08MapIoIsImageTests(unittest.TestCase):
    def test_c08_map_io_is_image_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapIO.isImage(Fi)', ledger['N2698']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2698']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_map_io_is_image_state', ledger['N2698']['godot_owner'])
        self.assertIn('/root/C08MapIoIsImageProof', ledger['N2698']['runtime_proof'])
        for name in ['test_c08_map_io_is_image_registration', 'test_all_c08_map_io_is_image_input_evidence_is_exact', 'test_map_io_is_image_state', 'test_reference_graph_and_actual_c08_map_io_is_image']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2698']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_is_image_state'))
        self.assertTrue(ledger['N2698']['deferred_exprs'])

    def test_all_c08_map_io_is_image_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_is_image_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2698']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_is_image_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertIn('static func source_map_io_is_image_state(first_bytes: Array, io_exception: bool) -> Dictionary:', state_text)
        self.assertLess(state_text.index('static func source_unit_box_to_string_state'), state_text.index('static func source_map_io_is_image_state'))
        self.assertLess(state_text.index('static func source_map_io_is_image_state'), state_text.index('static func source_map_io_color_for_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_is_image(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIoIsImageProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_IS_IMAGE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
