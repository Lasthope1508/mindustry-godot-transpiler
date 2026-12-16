import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicsPlaceLoadoutProof.gd'

PROOF_KEYS = ['schematics_place_loadout_ops', 'schematics_place_loadout_identity', 'schematics_place_loadout_default_team', 'schematics_place_loadout_coords', 'schematics_place_loadout_no_throw', 'schematics_place_loadout_throw_propagates', 'schematics_place_loadout_keys', 'schematics_place_loadout_repeatable']

EXPECTED_EXPRS = ['    public static void placeLoadout(Schematic schem, int x, int y){', '        placeLoadout(schem, x, y, state.rules.defaultTeam);']

INPUT_SYMBOLS = ['source_schematics_place_loadout_state_input.schem', 'source_schematics_place_loadout_state_input.x', 'source_schematics_place_loadout_state_input.y', 'source_schematics_place_loadout_state_input.default_team', 'source_schematics_place_loadout_state_input.delegate_throws', 'source_schematics_place_loadout_state_input.error', 'source_schematics_place_loadout_state_result.ops', 'source_schematics_place_loadout_state_result.throws', 'source_schematics_place_loadout_state_result.error']


class C08SchematicsPlaceLoadoutTests(unittest.TestCase):
    def test_c08_schematics_place_loadout_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematics.placeLoadout(Schematic, int, int)', ledger['N2825']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2825']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematics_place_loadout_state', ledger['N2825']['godot_owner'])
        self.assertIn('/root/C08SchematicsPlaceLoadoutProof', ledger['N2825']['runtime_proof'])
        for name in ['test_c08_schematics_place_loadout_registration', 'test_all_c08_schematics_place_loadout_input_evidence_is_exact', 'test_schematics_place_loadout_state', 'test_reference_graph_and_actual_c08_schematics_place_loadout']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2825']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematics_place_loadout_state'))
        self.assertTrue(ledger['N2825']['deferred_exprs'])

    def test_all_c08_schematics_place_loadout_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematics_place_loadout_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematics.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2825']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematics_place_loadout_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematics_place_loadout_state(schem: Variant, x: int, y: int, default_team: Variant, delegate_throws: bool, error: String) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_schematics_place_launch_loadout_state("),
            state.index("static func source_schematics_place_loadout_state("),
        )
        self.assertLess(
            state.index("static func source_schematics_place_loadout_state("),
            state.index("static func source_schematics_read_base64_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematics_place_loadout(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicsPlaceLoadoutProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATICS_PLACE_LOADOUT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
