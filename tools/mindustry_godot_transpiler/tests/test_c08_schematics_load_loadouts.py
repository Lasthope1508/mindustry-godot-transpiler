import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsLoadLoadoutsProof.gd'

PROOF_KEYS = ['all_four_defaults_cached', 'defaults_become_default_loadouts', 'order_preserved_per_core', 'no_core_default_skipped', 'oversize_non_custom_still_cached', 'existing_entries_preserved', 'empty_defaults_noop', 'input_not_mutated']

EXPECTED_EXPRS = ['    private void loadLoadouts(){', '        Seq.with(Loadouts.basicShard, Loadouts.basicFoundation, Loadouts.basicNucleus, Loadouts.basicBastion).each(s -> checkLoadout(s, false));']

INPUT_SYMBOLS = ['source_schematics_load_loadouts_input.defaults', 'source_schematics_load_loadouts_input.loadouts', 'source_schematics_load_loadouts_input.default_loadouts', 'source_schematics_load_loadouts_input.pad', 'source_schematics_load_loadouts_result.loadouts', 'source_schematics_load_loadouts_result.default_loadouts']


class C08SchematicsLoadLoadoutsTests(unittest.TestCase):
    def test_c08_schematics_load_loadouts_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.loadLoadouts()', ledger['N2720']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2720']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_load_loadouts_state', ledger['N2720']['godot_owner'])
        self.assertIn('/root/C08SchematicsLoadLoadoutsProof', ledger['N2720']['runtime_proof'])
        for name in ['test_c08_schematics_load_loadouts_registration', 'test_all_c08_schematics_load_loadouts_input_evidence_is_exact', 'test_schematics_load_loadouts_state', 'test_reference_graph_and_actual_c08_schematics_load_loadouts']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2720']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_load_loadouts_state'))
        self.assertTrue(ledger['N2720']['deferred_exprs'])

    def test_all_c08_schematics_load_loadouts_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_load_loadouts_state'))
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2720']['exact_exprs'], expr)

    def test_schematics_load_loadouts_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_schematic_stile_copy_state('), state_text.index('static func source_schematics_load_loadouts_state('))
        self.assertLess(state_text.index('static func source_schematics_load_loadouts_state('), state_text.index('static func source_schematics_all_state('))
        self.assertIn('static func source_schematics_load_loadouts_state(defaults: Array, loadouts: Dictionary, default_loadouts: Dictionary, pad: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_load_loadouts(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsLoadLoadoutsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_LOAD_LOADOUTS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
