import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LoadedModDisposeProof.gd'

PROOF_KEYS = ['loaded_mod_dispose_ops', 'loaded_mod_dispose_nulled', 'loaded_mod_dispose_flag', 'loaded_mod_dispose_null_noop', 'loaded_mod_dispose_null_stays_null', 'loaded_mod_dispose_token', 'loaded_mod_dispose_single_op', 'loaded_mod_dispose_keys']

EXPECTED_EXPRS = ['        public void dispose(){', '            if(iconTexture != null){', '                iconTexture.dispose();', '                iconTexture = null;']

INPUT_SYMBOLS = ['source_loaded_mod_dispose_state_input.icon_texture', 'source_loaded_mod_dispose_state_result.icon_texture', 'source_loaded_mod_dispose_state_result.ops', 'source_loaded_mod_dispose_state_result.disposed']


class C08LoadedModDisposeTests(unittest.TestCase):
    def test_c08_loaded_mod_dispose_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Mods.LoadedMod.dispose()', ledger['N2774']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2774']['source_symbols'])
        self.assertIn('SourceModsState.source_loaded_mod_dispose_state', ledger['N2774']['godot_owner'])
        self.assertIn('/root/C08LoadedModDisposeProof', ledger['N2774']['runtime_proof'])
        for name in ['test_c08_loaded_mod_dispose_registration', 'test_all_c08_loaded_mod_dispose_input_evidence_is_exact', 'test_loaded_mod_dispose_state', 'test_reference_graph_and_actual_c08_loaded_mod_dispose']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2774']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceModsState.source_loaded_mod_dispose_state'))
        self.assertTrue(ledger['N2774']['deferred_exprs'])

    def test_all_c08_loaded_mod_dispose_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_dispose_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2774']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_loaded_mod_dispose_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_loaded_mod_dispose_state(icon_texture: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_loaded_mod_dispose_state("),
            state.index("static func source_loaded_mod_get_steam_id_state("),
        )
        self.assertLess(
            state.index("static func source_loaded_mod_get_min_major_state("),
            state.index("static func source_loaded_mod_dispose_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_loaded_mod_dispose(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LoadedModDisposeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOADED_MOD_DISPOSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
