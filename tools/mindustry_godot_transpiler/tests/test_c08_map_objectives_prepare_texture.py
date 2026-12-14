import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapObjectivesState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapObjectivesPrepareTextureProof.gd'

PROOF_KEYS = ['display_disposed_error', 'display_ok_process', 'canvas_null_error', 'canvas_disposed_not_evaluated', 'canvas_ok_update', 'not_added_none', 'other_none_no_eval', 'marker_identity']

EXPECTED_EXPRS = ['    private static void prepareTexture(ObjectiveMarker marker, Object texture){', '        if(texture instanceof LogicDisplayBuild d && d.isAdded()){', '            if(d.buffer == null || d.buffer.isDisposed()){', '                marker.setTexture("error");', '                d.processCommands();', '        }else if(texture instanceof CanvasBuild c && c.isAdded()){', '            if(c.texture == null || c.texture.isDisposed()){', '                c.updateTexture();']

INPUT_SYMBOLS = ['source_map_objectives_prepare_texture_state_input.marker', 'source_map_objectives_prepare_texture_state_input.kind', 'source_map_objectives_prepare_texture_state_input.is_added', 'source_map_objectives_prepare_texture_state_input.resource_present', 'source_map_objectives_prepare_texture_state_input.resource_disposed', 'source_map_objectives_prepare_texture_state_result.calls', 'source_map_objectives_prepare_texture_state_result.marker', 'source_map_objectives_prepare_texture_state_result.branch', 'source_map_objectives_prepare_texture_state_result.added_evaluated', 'source_map_objectives_prepare_texture_state_result.disposed_evaluated']


class C08MapObjectivesPrepareTextureTests(unittest.TestCase):
    def test_c08_map_objectives_prepare_texture_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapObjectives.prepareTexture(ObjectiveMarker, Object)', ledger['N2769']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2769']['source_symbols'])
        self.assertIn('SourceMapObjectivesState.source_map_objectives_prepare_texture_state', ledger['N2769']['godot_owner'])
        self.assertIn('/root/C08MapObjectivesPrepareTextureProof', ledger['N2769']['runtime_proof'])
        for name in ['test_c08_map_objectives_prepare_texture_registration', 'test_all_c08_map_objectives_prepare_texture_input_evidence_is_exact', 'test_map_objectives_prepare_texture_state', 'test_reference_graph_and_actual_c08_map_objectives_prepare_texture']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2769']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_prepare_texture_state'))
        self.assertTrue(ledger['N2769']['deferred_exprs'])

    def test_all_c08_map_objectives_prepare_texture_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapObjectivesState.source_map_objectives_prepare_texture_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/game/MapObjectives.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2769']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_objectives_prepare_texture_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_objectives_prepare_texture_state(', state)
        self.assertLess(state.index("static func source_map_objectives_quad_marker_set_uv_state("), state.index("static func source_map_objectives_prepare_texture_state("))
        self.assertLess(state.index("static func source_map_objectives_prepare_texture_state("), state.index("static func source_map_objectives_texture_holder_write_state("))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_objectives_prepare_texture(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapObjectivesPrepareTextureProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_OBJECTIVES_PREPARE_TEXTURE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
