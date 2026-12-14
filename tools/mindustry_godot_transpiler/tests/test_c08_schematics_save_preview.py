import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsSavePreviewProof.gd'

PROOF_KEYS = ['save_preview_ops_order', 'save_preview_pixmap_rect', 'save_preview_write_png_file', 'save_preview_buffer_end_last', 'save_preview_success_no_throw', 'save_preview_throw_skips_end', 'save_preview_throw_flag', 'save_preview_deterministic']

EXPECTED_EXPRS = ['    public void savePreview(Schematic schematic, Fi file){', '        FrameBuffer buffer = getBuffer(schematic);', '        Pixmap pixmap = ScreenUtils.getFrameBufferPixmap(0, 0, buffer.getWidth(), buffer.getHeight());', '        file.writePng(pixmap);', 'public class Schematics implements Loadable{']

INPUT_SYMBOLS = ['source_schematics_save_preview_state_input.schematic', 'source_schematics_save_preview_state_input.buffer_width', 'source_schematics_save_preview_state_input.buffer_height', 'source_schematics_save_preview_state_input.file', 'source_schematics_save_preview_state_input.write_throws', 'source_schematics_save_preview_state_result.ops', 'source_schematics_save_preview_state_result.throws', 'source_schematics_save_preview_state_result.file']


class C08SchematicsSavePreviewTests(unittest.TestCase):
    def test_c08_schematics_save_preview_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.savePreview(Schematic, Fi)', ledger['N2762']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2762']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_save_preview_state', ledger['N2762']['godot_owner'])
        self.assertIn('/root/C08SchematicsSavePreviewProof', ledger['N2762']['runtime_proof'])
        for name in ['test_c08_schematics_save_preview_registration', 'test_all_c08_schematics_save_preview_input_evidence_is_exact', 'test_schematics_save_preview_state', 'test_reference_graph_and_actual_c08_schematics_save_preview']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2762']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_save_preview_state'))
        self.assertTrue(ledger['N2762']['deferred_exprs'])

    def test_all_c08_schematics_save_preview_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_save_preview_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2762']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_save_preview_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        for line in ['static func source_schematics_save_preview_state(schematic: Dictionary, buffer_width: int, buffer_height: int, file: String, write_throws: bool) -> Dictionary:', '\t\t{"op": "get_frame_buffer_pixmap", "x": 0, "y": 0, "width": buffer_width, "height": buffer_height},']:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_schematics_save_preview_state("),
            state.index("static func source_schematics_get_preview_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_save_preview(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsSavePreviewProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_SAVE_PREVIEW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
