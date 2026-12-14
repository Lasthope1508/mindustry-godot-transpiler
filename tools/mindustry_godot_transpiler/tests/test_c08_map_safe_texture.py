import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapSafeTextureProof.gd'

PROOF_KEYS = ['map_safe_texture_present_kept', 'map_safe_texture_present_no_ops', 'map_safe_texture_null_fallback', 'map_safe_texture_path_pinned', 'map_safe_texture_ops_single', 'map_safe_texture_empty_dict_kept', 'map_safe_texture_result_keys', 'map_safe_texture_error_not_used_when_present']

EXPECTED_EXPRS = ['    public Texture safeTexture(){', '        return texture == null ? Core.assets.get("sprites/error.png") : texture;']

INPUT_SYMBOLS = ['source_map_safe_texture_state_input.texture', 'source_map_safe_texture_state_input.error_texture', 'source_map_safe_texture_state_result.texture', 'source_map_safe_texture_state_result.ops']


class C08MapSafeTextureTests(unittest.TestCase):
    def test_c08_map_safe_texture_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Map.safeTexture()', ledger['N2775']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2775']['source_symbols'])
        self.assertIn('SourceMapState.source_map_safe_texture_state', ledger['N2775']['godot_owner'])
        self.assertIn('/root/C08MapSafeTextureProof', ledger['N2775']['runtime_proof'])
        for name in ['test_c08_map_safe_texture_registration', 'test_all_c08_map_safe_texture_input_evidence_is_exact', 'test_map_safe_texture_state', 'test_reference_graph_and_actual_c08_map_safe_texture']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2775']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapState.source_map_safe_texture_state'))
        self.assertTrue(ledger['N2775']['deferred_exprs'])

    def test_all_c08_map_safe_texture_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapState.source_map_safe_texture_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Map.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2775']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_safe_texture_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_safe_texture_state(texture: Variant, error_texture: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_map_get_hight_score_state("),
            state.index("static func source_map_safe_texture_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_safe_texture(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapSafeTextureProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_SAFE_TEXTURE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
