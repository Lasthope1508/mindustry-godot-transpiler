import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsLoadFileProof.gd'

PROOF_KEYS = ['wrong_extension_null', 'read_add_checkloadout_order', 'steamid_tag_external', 'no_steamid_in_directory', 'read_throw_logs_and_null', 'all_input_not_mutated', 'tags_input_not_mutated', 'returned_schematic_identity_fields']

EXPECTED_EXPRS = ['    private @Nullable Schematic loadFile(Fi file){', '        if(!file.extension().equals(schematicExtension)) return null;', '            Schematic s = read(file);', '            all.add(s);', '            checkLoadout(s, true);', '            if(!s.file.parent().equals(schematicDirectory)){', '                s.tags.put("steamid", s.file.parent().name());', '            return s;', '        }catch(Throwable e){', '            Log.err("Failed to read schematic from file \'@\'", file);', '            Log.err(e);', '        return null;']

INPUT_SYMBOLS = ['source_schematics_load_file_state_input.file', 'source_schematics_load_file_state_input.all', 'source_schematics_load_file_state_input.schematic_extension', 'source_schematics_load_file_state_input.schematic_directory', 'source_schematics_load_file_state_result.schematic', 'source_schematics_load_file_state_result.all', 'source_schematics_load_file_state_result.ops']


class C08SchematicsLoadFileTests(unittest.TestCase):
    def test_c08_schematics_load_file_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.loadFile(Fi)', ledger['N2794']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2794']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_load_file_state', ledger['N2794']['godot_owner'])
        self.assertIn('/root/C08SchematicsLoadFileProof', ledger['N2794']['runtime_proof'])
        for name in ['test_c08_schematics_load_file_registration', 'test_all_c08_schematics_load_file_input_evidence_is_exact', 'test_schematics_load_file_state', 'test_reference_graph_and_actual_c08_schematics_load_file']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2794']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_load_file_state'))
        self.assertTrue(ledger['N2794']['deferred_exprs'])

    def test_all_c08_schematics_load_file_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_load_file_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2794']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_load_file_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_load_file_state(', state)
        self.assertLess(state.index('static func source_schematics_load_loadouts_state('), state.index('static func source_schematics_load_file_state('))
        self.assertLess(state.index('static func source_schematics_load_file_state('), state.index('static func source_schematics_all_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_load_file(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsLoadFileProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_LOAD_FILE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
