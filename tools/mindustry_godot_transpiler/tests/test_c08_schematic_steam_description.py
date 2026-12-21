import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceSchematicState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SchematicSteamDescriptionProof.gd'

PROOF_KEYS = ['plain_text', 'empty_default', 'whitespace', 'unicode', 'delegate_op', 'null_value', 'multiline', 'long_text']

EXPECTED_EXPRS = []

INPUT_SYMBOLS = ['source_schematic_steam_description_state_input.description_value', 'source_schematic_steam_description_state_result.steam_description', 'source_schematic_steam_description_state_result.ops']


class C08SchematicSteamDescriptionTests(unittest.TestCase):
    def test_c08_schematic_steam_description_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Schematic.steamDescription()', ledger['N2865']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2865']['source_symbols'])
        self.assertIn('SourceSchematicState.source_schematic_steam_description_state', ledger['N2865']['godot_owner'])
        self.assertIn('/root/C08SchematicSteamDescriptionProof', ledger['N2865']['runtime_proof'])
        for name in ['test_c08_schematic_steam_description_registration', 'test_all_c08_schematic_steam_description_input_evidence_is_exact', 'test_schematic_steam_description_state', 'test_reference_graph_and_actual_c08_schematic_steam_description']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2865']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceSchematicState.source_schematic_steam_description_state'))
        self.assertTrue(ledger['N2865']['deferred_exprs'])
        self.assertTrue(any('twin-register' in d and 'N2590' in d for d in ledger['N2865']['deferred_exprs']))

    def test_all_c08_schematic_steam_description_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceSchematicState.source_schematic_steam_description_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/Schematic.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2865']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_schematic_steam_description_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_schematic_steam_description_state(', state)
        self.assertLess(state.index('static func source_schematic_steam_title_state('), state.index('static func source_schematic_steam_description_state('))
        self.assertLess(state.index('static func source_schematic_steam_description_state('), state.index('static func source_schematic_steam_tag_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_schematic_steam_description(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SchematicSteamDescriptionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SCHEMATIC_STEAM_DESCRIPTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
