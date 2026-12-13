import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsAddProof.gd'

PROOF_KEYS = ['appended_and_sorted', 'file_assigned', 'write_throw_keeps_file', 'throw_shows_and_logs', 'check_loadout_applied', 'check_loadout_rejected_oversize', 'sort_stable', 'input_not_mutated']
EXPECTED_EXPRS = ['    public void add(Schematic schematic){', '        all.add(schematic);', '            Fi file = findFile(Strings.sanitizeFilename(schematic.name()));', '            write(schematic, file);', '            schematic.file = file;', '            ui.showException(e);', '            Log.err(e);', '        checkLoadout(schematic, true);', '        all.sort();']
SYMBOLS = ['source_schematics_add_state_input.all', 'source_schematics_add_state_input.loadouts', 'source_schematics_add_state_input.default_loadouts', 'source_schematics_add_state_input.schematic', 'source_schematics_add_state_input.sanitized_name', 'source_schematics_add_state_input.existing_files', 'source_schematics_add_state_input.directory', 'source_schematics_add_state_input.extension', 'source_schematics_add_state_input.write_throws', 'source_schematics_add_state_input.pad', 'source_schematics_add_state_result.all', 'source_schematics_add_state_result.loadouts', 'source_schematics_add_state_result.default_loadouts', 'source_schematics_add_state_result.schematic_file', 'source_schematics_add_state_result.ops']


class C08SchematicsAddTests(unittest.TestCase):
    def test_c08_schematics_add_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.add(Schematic)', ledger['N2742']['java_method'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2742']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_add_state', ledger['N2742']['godot_owner'])
        self.assertIn('/root/C08SchematicsAddProof', ledger['N2742']['runtime_proof'])
        for name in ['test_c08_schematics_add_registration', 'test_all_c08_schematics_add_input_evidence_is_exact', 'test_schematics_add_state', 'test_reference_graph_and_actual_c08_schematics_add']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2742']['tests'])
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_add_state'))
        self.assertTrue(ledger['N2742']['deferred_exprs'])

    def test_all_c08_schematics_add_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_add_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2742']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_add_state(self):
        state = STATE.read_text(encoding='utf-8')
        self.assertIn('static func source_schematics_add_state(', state)
        self.assertLess(state.index('static func source_schematics_find_file_state('), state.index('static func source_schematics_add_state('))
        self.assertLess(state.index('static func source_schematics_add_state('), state.index('static func source_schematics_remove_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_add(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsAddProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_ADD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
