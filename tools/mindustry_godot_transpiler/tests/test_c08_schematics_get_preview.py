import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsGetPreviewProof.gd'

PROOF_KEYS = ['get_preview_errored_guard', 'get_preview_errored_no_ops', 'get_preview_buffer_texture', 'get_preview_throw_error_texture', 'get_preview_throw_log_message', 'get_preview_throw_errored_add_identity', 'get_preview_throw_ops_order', 'get_preview_null_file_message']

EXPECTED_EXPRS = ['    public Texture getPreview(Schematic schematic){', '        if(errored.contains(schematic)) return errorTexture;', '            return getBuffer(schematic).getTexture();', '            Log.err("Failed to get preview for schematic \'@\' (@)", schematic.name(), schematic.file);', '            errored.add(schematic);', 'public class Schematics implements Loadable{']

INPUT_SYMBOLS = ['source_schematics_get_preview_state_input.schematic', 'source_schematics_get_preview_state_input.errored', 'source_schematics_get_preview_state_input.errored_contains', 'source_schematics_get_preview_state_input.buffer_texture', 'source_schematics_get_preview_state_input.get_buffer_throws', 'source_schematics_get_preview_state_input.schematic_name', 'source_schematics_get_preview_state_input.schematic_file', 'source_schematics_get_preview_state_input.error_texture', 'source_schematics_get_preview_state_result.texture', 'source_schematics_get_preview_state_result.ops', 'source_schematics_get_preview_state_result.errored']


class C08SchematicsGetPreviewTests(unittest.TestCase):
    def test_c08_schematics_get_preview_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.getPreview(Schematic)', ledger['N2762']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2762']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_get_preview_state', ledger['N2762']['godot_owner'])
        self.assertIn('/root/C08SchematicsGetPreviewProof', ledger['N2762']['runtime_proof'])
        for name in ['test_c08_schematics_get_preview_registration', 'test_all_c08_schematics_get_preview_input_evidence_is_exact', 'test_schematics_get_preview_state', 'test_reference_graph_and_actual_c08_schematics_get_preview']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2762']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_get_preview_state'))
        self.assertTrue(ledger['N2762']['deferred_exprs'])

    def test_all_c08_schematics_get_preview_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_get_preview_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2762']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_get_preview_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        for line in ['static func source_schematics_get_preview_state(schematic: Dictionary, errored: Array, errored_contains: bool, buffer_texture: Variant, get_buffer_throws: bool, schematic_name: String, schematic_file: Variant, error_texture: Variant) -> Dictionary:', '\tif errored_contains:']:
            with self.subTest(line=line):
                self.assertIn(line, state)
        self.assertLess(
            state.index("static func source_schematics_get_preview_state("),
            state.index("static func source_schematics_has_preview_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_get_preview(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsGetPreviewProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_GET_PREVIEW_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
