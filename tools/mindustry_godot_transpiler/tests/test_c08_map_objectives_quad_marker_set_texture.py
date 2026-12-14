import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesQuadMarkerSetTextureProof.gd'

PROOF_KEYS = ['first_map_clears', 'first_uv_remapped', 'headless_unchanged', 'headless_map_kept', 'else_uv_unmapped', 'else_map_kept', 'texture_value_set', 'fetched_is_lookup']

EXPECTED_EXPRS = ['        public void setTexture(Object texture){', '            this.texture.value = texture;', '            if(headless) return;', '            boolean firstUpdate = fetchedRegion == null;', '            if(firstUpdate) fetchedRegion = new TextureRegion();', '            Tmp.tr1.set(fetchedRegion);', '            lookupRegion(texture, fetchedRegion);', '            if(firstUpdate){', '                if(mapRegion){', '                    mapRegion = false;', '                        setUv(i, vertices[i * 6 + 3], vertices[i * 6 + 4]);', '                    setUv(i, unmap(vertices[i * 6 + 3], Tmp.tr1.u, Tmp.tr1.u2), 1 - unmap(vertices[i * 6 + 4], Tmp.tr1.v, Tmp.tr1.v2));']

INPUT_SYMBOLS = ['source_map_objectives_quad_marker_set_texture_state_input.marker', 'source_map_objectives_quad_marker_set_texture_state_input.texture', 'source_map_objectives_quad_marker_set_texture_state_input.headless', 'source_map_objectives_quad_marker_set_texture_state_input.fetched_region', 'source_map_objectives_quad_marker_set_texture_state_input.map_region', 'source_map_objectives_quad_marker_set_texture_state_input.lookup_result', 'source_map_objectives_quad_marker_set_texture_state_input.old_region', 'source_map_objectives_quad_marker_set_texture_state_result.marker', 'source_map_objectives_quad_marker_set_texture_state_result.texture', 'source_map_objectives_quad_marker_set_texture_state_result.headless', 'source_map_objectives_quad_marker_set_texture_state_result.first_update', 'source_map_objectives_quad_marker_set_texture_state_result.map_region', 'source_map_objectives_quad_marker_set_texture_state_result.fetched_region', 'source_map_objectives_quad_marker_set_texture_state_result.calls']


class C08MapObjectivesQuadMarkerSetTextureTests(unittest.TestCase):
    def test_c08_map_objectives_quad_marker_set_texture_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.QuadMarker.setTexture(Object)', ledger['N2769']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2769']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_quad_marker_set_texture_state', ledger['N2769']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesQuadMarkerSetTextureProof', ledger['N2769']['runtime_proof'])
        for name in ['test_c08_map_objectives_quad_marker_set_texture_registration', 'test_all_c08_map_objectives_quad_marker_set_texture_input_evidence_is_exact', 'test_map_objectives_quad_marker_set_texture_state', 'test_reference_graph_and_actual_c08_map_objectives_quad_marker_set_texture']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2769']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_quad_marker_set_texture_state'))
        self.assertTrue(ledger['N2769']['deferred_exprs'])

    def test_all_c08_map_objectives_quad_marker_set_texture_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_quad_marker_set_texture_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2769']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_quad_marker_set_texture_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_objectives_quad_marker_set_texture_state(', state)
        self.assertLess(state.index("static func source_map_objectives_quad_marker_control_state("), state.index("static func source_map_objectives_quad_marker_set_texture_state("))
        self.assertLess(state.index("static func source_map_objectives_quad_marker_set_texture_state("), state.index("static func source_map_objectives_quad_marker_set_pos_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_quad_marker_set_texture(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesQuadMarkerSetTextureProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_QUAD_MARKER_SET_TEXTURE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
