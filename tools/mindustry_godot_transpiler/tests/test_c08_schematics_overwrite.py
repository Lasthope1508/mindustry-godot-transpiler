import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsOverwriteProof.gd'

PROOF_KEYS = ['ovr_preview_disposed_removed', 'ovr_no_preview_skip', 'ovr_target_tiles_replaced', 'ovr_labels_from_target', 'ovr_tags_target_wins', 'ovr_file_from_target', 'ovr_loadouts_remove_first', 'ovr_write_error_logged']

EXPECTED_EXPRS = ['    public void overwrite(Schematic target, Schematic newSchematic){', '            previews.get(target).dispose();', '        target.tiles.addAll(newSchematic.tiles);', '        newSchematic.labels = target.labels;', '        newSchematic.tags.putAll(target.tags);', '        loadouts.each((block, list) -> list.remove(target));', '            write(newSchematic, target.file);', '            Log.err("Failed to overwrite schematic \'@\' (@)", newSchematic.name(), target.file);']

INPUT_SYMBOLS = ['source_schematics_overwrite_state_input.target', 'source_schematics_overwrite_state_input.new_schematic', 'source_schematics_overwrite_state_input.has_preview', 'source_schematics_overwrite_state_input.loadouts', 'source_schematics_overwrite_state_input.write_throws', 'source_schematics_overwrite_state_input.error', 'source_schematics_overwrite_state_result.target', 'source_schematics_overwrite_state_result.new_schematic', 'source_schematics_overwrite_state_result.loadouts', 'source_schematics_overwrite_state_result.ops', 'source_schematics_overwrite_state_result.preview_removed']


class C08SchematicsOverwriteTests(unittest.TestCase):
    def test_c08_schematics_overwrite_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.overwrite(Schematic,Schematic)', ledger['N2811']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2811']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_overwrite_state', ledger['N2811']['godot_owner'])
        self.assertIn('/root/C08SchematicsOverwriteProof', ledger['N2811']['runtime_proof'])
        for name in ['test_c08_schematics_overwrite_registration', 'test_all_c08_schematics_overwrite_input_evidence_is_exact', 'test_schematics_overwrite_state', 'test_reference_graph_and_actual_c08_schematics_overwrite']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2811']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_overwrite_state'))
        self.assertTrue(ledger['N2811']['deferred_exprs'])

    def test_all_c08_schematics_overwrite_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_overwrite_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2811']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_overwrite_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_schematics_load_loadouts_state('), state_text.index('static func source_schematics_overwrite_state('))
        self.assertLess(state_text.index('static func source_schematics_overwrite_state('), state_text.index('static func source_schematics_load_file_state('))
        self.assertIn('static func source_schematics_overwrite_state(target: Dictionary, new_schematic: Dictionary, has_preview: bool, loadouts: Dictionary, write_throws: bool, error: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_overwrite(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsOverwriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_OVERWRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
