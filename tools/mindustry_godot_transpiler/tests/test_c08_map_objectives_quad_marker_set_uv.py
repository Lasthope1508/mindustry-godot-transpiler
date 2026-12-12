import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesQuadMarkerSetUvProof.gd'

PROOF_KEYS = ['set_uv_region_map', 'set_uv_headless_noop', 'set_uv_clamp', 'set_uv_repeat_no_clamp', 'set_uv_nan_u_skipped', 'set_uv_nan_v_skipped', 'set_uv_index_guard', 'set_uv_input_untouched']

EXPECTED_EXPRS = ['        private void setUv(int i, double u, double v){', '            if(headless) return;', '            if(i >= 0 && i < 4){', '                if(fetchedRegion == null) setTexture(texture);', '                    boolean clampU = fetchedRegion.texture.getUWrap() != TextureWrap.mirroredRepeat && fetchedRegion.texture.getUWrap() != TextureWrap.repeat;', '                    vertices[i * 6 + 3] = Mathf.map(clampU ? Mathf.clamp((float)u) : (float)u, fetchedRegion.u, fetchedRegion.u2);', '                    boolean clampV = fetchedRegion.texture.getVWrap() != TextureWrap.mirroredRepeat && fetchedRegion.texture.getVWrap() != TextureWrap.repeat;', '                    vertices[i * 6 + 4] = Mathf.map(clampV ? 1 - Mathf.clamp((float)v) : 1 - (float)v, fetchedRegion.v, fetchedRegion.v2);']

INPUT_SYMBOLS = ['source_map_objectives_quad_marker_set_uv_input.marker', 'source_map_objectives_quad_marker_set_uv_input.i', 'source_map_objectives_quad_marker_set_uv_input.u', 'source_map_objectives_quad_marker_set_uv_input.v', 'source_map_objectives_quad_marker_set_uv_input.headless', 'source_map_objectives_quad_marker_set_uv_input.region', 'source_map_objectives_quad_marker_set_uv_result.marker']


class C08MapObjectivesQuadMarkerSetUvTests(unittest.TestCase):
    def test_c08_map_objectives_quad_marker_set_uv_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.QuadMarker.setUv(int, double, double)', ledger['N2727']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2727']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_quad_marker_set_uv_state', ledger['N2727']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesQuadMarkerSetUvProof', ledger['N2727']['runtime_proof'])
        for name in ['test_c08_map_objectives_quad_marker_set_uv_registration', 'test_all_c08_map_objectives_quad_marker_set_uv_input_evidence_is_exact', 'test_map_objectives_quad_marker_set_uv_state', 'test_reference_graph_and_actual_c08_map_objectives_quad_marker_set_uv']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2727']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_quad_marker_set_uv_state'))
        self.assertTrue(ledger['N2727']['deferred_exprs'])

    def test_all_c08_map_objectives_quad_marker_set_uv_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_quad_marker_set_uv_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2727']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_quad_marker_set_uv_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_map_objectives_quad_marker_set_color_state('), state_text.index('static func source_map_objectives_quad_marker_set_uv_state('))
        self.assertIn('static func source_map_objectives_quad_marker_set_uv_state(marker: Dictionary, i: int, u: float, v: float, headless: bool, region: Dictionary) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_quad_marker_set_uv(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesQuadMarkerSetUvProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_QUAD_MARKER_SET_UV_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
