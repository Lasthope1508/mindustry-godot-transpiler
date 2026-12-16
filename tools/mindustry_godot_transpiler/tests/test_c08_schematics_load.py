import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsLoadProof.gd'

PROOF_KEYS = ['load_clears_and_loadouts_first', 'load_directory_ext_filter', 'load_workshop_all_attempted', 'load_mod_assigns_mod', 'load_mod_null_no_assign', 'load_sorted_by_name', 'load_shadow_buffer_posted', 'load_headless_no_post']

EXPECTED_EXPRS = ['    public void load(){', '        all.clear();', '        loadLoadouts();', '            if(file.extEquals(schematicExtension)){', '        platform.getWorkshopContent(Schematic.class).each(this::loadFile);', '            Schematic s = loadFile(file);', '        all.sort();', '            Core.app.post(() -> shadowBuffer = new FrameBuffer(maxSchematicSize + padding + 8, maxSchematicSize + padding + 8));']

INPUT_SYMBOLS = ['source_schematics_load_state_input.loadout_names', 'source_schematics_load_state_input.directory_files', 'source_schematics_load_state_input.workshop_files', 'source_schematics_load_state_input.mod_files', 'source_schematics_load_state_input.shadow_buffer_present', 'source_schematics_load_state_input.headless', 'source_schematics_load_state_input.max_schematic_size', 'source_schematics_load_state_input.padding', 'source_schematics_load_state_result.all', 'source_schematics_load_state_result.ops']


class C08SchematicsLoadTests(unittest.TestCase):
    def test_c08_schematics_load_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.load()', ledger['N2811']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2811']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_load_state', ledger['N2811']['godot_owner'])
        self.assertIn('/root/C08SchematicsLoadProof', ledger['N2811']['runtime_proof'])
        for name in ['test_c08_schematics_load_registration', 'test_all_c08_schematics_load_input_evidence_is_exact', 'test_schematics_load_state', 'test_reference_graph_and_actual_c08_schematics_load']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2811']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_load_state'))
        self.assertTrue(ledger['N2811']['deferred_exprs'])

    def test_all_c08_schematics_load_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_load_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2811']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_load_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_schematics_load_sync_state('), state_text.index('static func source_schematics_load_state('))
        self.assertLess(state_text.index('static func source_schematics_load_state('), state_text.index('static func source_schematics_load_loadouts_state('))
        self.assertIn('static func source_schematics_load_state(loadout_names: Array, directory_files: Array, workshop_files: Array, mod_files: Array, shadow_buffer_present: bool, headless: bool, max_schematic_size: int, padding: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_load(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsLoadProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_LOAD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
