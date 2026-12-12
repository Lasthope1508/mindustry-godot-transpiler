import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LoadedModRemoveSteamIdProof.gd'

PROOF_KEYS = ['loaded_mod_remove_steam_id_key', 'loaded_mod_remove_steam_id_op', 'loaded_mod_remove_steam_id_no_value', 'loaded_mod_remove_steam_id_empty_name', 'loaded_mod_remove_steam_id_op_shape', 'loaded_mod_remove_steam_id_no_prefix', 'loaded_mod_remove_steam_id_suffix', 'loaded_mod_remove_steam_id_single_op']

EXPECTED_EXPRS = ['        public void removeSteamID(){', '            Core.settings.remove(name + "-steamid");']

INPUT_SYMBOLS = ['source_loaded_mod_remove_steam_id_input.mod_name', 'source_loaded_mod_remove_steam_id_result.settings_ops']


class C08LoadedModRemoveSteamIdTests(unittest.TestCase):
    def test_c08_loaded_mod_remove_steam_id_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.LoadedMod.removeSteamID()', ledger['N2736']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2736']['source_symbols'])
        self.assertIn('SourceModsState.source_loaded_mod_remove_steam_id_state', ledger['N2736']['godot_owner'])
        self.assertIn('/root/C08LoadedModRemoveSteamIdProof', ledger['N2736']['runtime_proof'])
        for name in ['test_c08_loaded_mod_remove_steam_id_registration', 'test_all_c08_loaded_mod_remove_steam_id_input_evidence_is_exact', 'test_loaded_mod_remove_steam_id_state', 'test_reference_graph_and_actual_c08_loaded_mod_remove_steam_id']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2736']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_remove_steam_id_state'))
        self.assertTrue(ledger['N2736']['deferred_exprs'])

    def test_all_c08_loaded_mod_remove_steam_id_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_remove_steam_id_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2736']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_loaded_mod_remove_steam_id_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_loaded_mod_add_steam_id_state('), state_text.index('static func source_loaded_mod_remove_steam_id_state('))
        self.assertLess(state_text.index('static func source_loaded_mod_remove_steam_id_state('), state_text.index('static func source_loaded_mod_steam_title_state('))
        self.assertIn('static func source_loaded_mod_remove_steam_id_state(mod_name: String) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_loaded_mod_remove_steam_id(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LoadedModRemoveSteamIdProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOADED_MOD_REMOVE_STEAM_ID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
