import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicAddSteamIdProof.gd'

PROOF_KEYS = ['add_new', 'overwrite', 'null_id', 'empty_id', 'other_tags_preserved', 'ops_order', 'original_unchanged', 'schematic_identity']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_schematic_add_steam_id_state_input.tags', 'source_schematic_add_steam_id_state_input.steam_id', 'source_schematic_add_steam_id_state_input.schematic', 'source_schematic_add_steam_id_state_result.tags', 'source_schematic_add_steam_id_state_result.overwritten', 'source_schematic_add_steam_id_state_result.ops']


class C08SchematicAddSteamIdTests(unittest.TestCase):
    def test_c08_schematic_add_steam_id_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematic.addSteamID(String)', ledger['N2865']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2865']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematic_add_steam_id_state', ledger['N2865']['godot_owner'])
        self.assertIn('/root/C08SchematicAddSteamIdProof', ledger['N2865']['runtime_proof'])
        for name in ['test_c08_schematic_add_steam_id_registration', 'test_all_c08_schematic_add_steam_id_input_evidence_is_exact', 'test_schematic_add_steam_id_state', 'test_reference_graph_and_actual_c08_schematic_add_steam_id']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2865']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematic_add_steam_id_state'))
        self.assertTrue(ledger['N2865']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2730' in d for d in ledger['N2865']['deferred_exprs']))

    def test_all_c08_schematic_add_steam_id_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_add_steam_id_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2865']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematic_add_steam_id_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematic_add_steam_id_state(', state)
        self.assertLess(state.index('static func source_schematic_get_steam_id_state('), state.index('static func source_schematic_add_steam_id_state('))
        self.assertLess(state.index('static func source_schematic_add_steam_id_state('), state.index('static func source_schematic_remove_steam_id_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematic_add_steam_id(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicAddSteamIdProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATIC_ADD_STEAM_ID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
