import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ServerGroupSetFavoriteProof.gd'

PROOF_KEYS = ['server_group_set_favorite_named', 'server_group_set_favorite_address', 'server_group_set_favorite_empty', 'server_group_set_favorite_false', 'server_group_set_favorite_op_shape', 'server_group_set_favorite_key_sibling', 'server_group_set_favorite_suffix', 'server_group_set_favorite_single_op']

EXPECTED_EXPRS = ['    public void setFavorite(boolean favorite){', '        Core.settings.put(key() + "-favorite", favorite);']

INPUT_SYMBOLS = ['source_server_group_set_favorite_input.name', 'source_server_group_set_favorite_input.first_address', 'source_server_group_set_favorite_input.addresses_size', 'source_server_group_set_favorite_input.favorite', 'source_server_group_set_favorite_result.settings_ops']


class C08ServerGroupSetFavoriteTests(unittest.TestCase):
    def test_c08_server_group_set_favorite_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('ServerGroup.setFavorite(boolean)', ledger['N2736']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2736']['source_symbols'])
        self.assertIn('SourceNetState.source_server_group_set_favorite_state', ledger['N2736']['godot_owner'])
        self.assertIn('/root/C08ServerGroupSetFavoriteProof', ledger['N2736']['runtime_proof'])
        for name in ['test_c08_server_group_set_favorite_registration', 'test_all_c08_server_group_set_favorite_input_evidence_is_exact', 'test_server_group_set_favorite_state', 'test_reference_graph_and_actual_c08_server_group_set_favorite']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2736']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_server_group_set_favorite_state'))
        self.assertTrue(ledger['N2736']['deferred_exprs'])

    def test_all_c08_server_group_set_favorite_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_server_group_set_favorite_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ServerGroup.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2736']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_server_group_set_favorite_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_server_group_set_hidden_state('), state_text.index('static func source_server_group_set_favorite_state('))
        self.assertLess(state_text.index('static func source_server_group_set_favorite_state('), state_text.index('static func source_server_group_key_state('))
        self.assertIn('static func source_server_group_set_favorite_state(name: String, first_address: String, addresses_size: int, favorite: bool) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_server_group_set_favorite(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ServerGroupSetFavoriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SERVER_GROUP_SET_FAVORITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
