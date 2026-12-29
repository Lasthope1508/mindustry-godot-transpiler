import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetDrawArcLineProof.gd'

PROOF_KEYS = ['arc_line_ops_order', 'normal_cross', 'vertex_pair_stroke', 'cull_face_flush_throw', 'point_count_negative_flush', 'batch_null_no_gl', 'from_null_points_mutated', 'color_set_twice']

EXPECTED_EXPRS = ['    public void drawArcLine(VertexBatch3D batch, Vec3 a, Vec3 b, Color from, Color to, float length, float timeScale, int pointCount, float stroke){', '        Vec3 normal = tmpNormal;', '        Vec3 point1 = points.get(0), point2 = points.get(1), point3 = points.get(2);', '        normal.set(point1).sub(point2).crs(point2.x - point3.x, point2.y - point3.y, point2.z - point3.z).nor();', '            batch.vertex(Tmp.bz3.valueAt(Tmp.v32, f).add(normal, stroke));', '            batch.vertex(Tmp.bz3.valueAt(Tmp.v32, f).add(normal, -stroke));', '        Gl.disable(Gl.cullFace);', '        batch.flush(Gl.triangleStrip);', '        Gl.enable(Gl.cullFace);']

INPUT_SYMBOLS = ['source_planet_draw_arc_line_state_input.batch_null', 'source_planet_draw_arc_line_state_input.a_null', 'source_planet_draw_arc_line_state_input.a', 'source_planet_draw_arc_line_state_input.b_null', 'source_planet_draw_arc_line_state_input.b', 'source_planet_draw_arc_line_state_input.from_null', 'source_planet_draw_arc_line_state_input.from', 'source_planet_draw_arc_line_state_input.to_null', 'source_planet_draw_arc_line_state_input.to', 'source_planet_draw_arc_line_state_input.length', 'source_planet_draw_arc_line_state_input.time_scale', 'source_planet_draw_arc_line_state_input.point_count', 'source_planet_draw_arc_line_state_input.global_time', 'source_planet_draw_arc_line_state_input.radius', 'source_planet_draw_arc_line_state_input.outline_rad', 'source_planet_draw_arc_line_state_input.prior_color', 'source_planet_draw_arc_line_state_input.prior_tmp31', 'source_planet_draw_arc_line_state_input.prior_tmp32', 'source_planet_draw_arc_line_state_input.prior_tmp33', 'source_planet_draw_arc_line_state_input.prior_tmp34', 'source_planet_draw_arc_line_state_input.prior_points', 'source_planet_draw_arc_line_state_input.throw_at', 'source_planet_draw_arc_line_state_input.throw_call', 'source_planet_draw_arc_line_state_input.stroke', 'source_planet_draw_arc_line_state_input.prior_normal', 'source_planet_draw_arc_line_state_input.prior_cull_face_enabled', 'source_planet_draw_arc_line_state_result.ops', 'source_planet_draw_arc_line_state_result.scaled_outline_rad', 'source_planet_draw_arc_line_state_result.dot', 'source_planet_draw_arc_line_state_result.avg', 'source_planet_draw_arc_line_state_result.points', 'source_planet_draw_arc_line_state_result.tmp31', 'source_planet_draw_arc_line_state_result.tmp32', 'source_planet_draw_arc_line_state_result.tmp33', 'source_planet_draw_arc_line_state_result.tmp34', 'source_planet_draw_arc_line_state_result.color', 'source_planet_draw_arc_line_state_result.thrown_error', 'source_planet_draw_arc_line_state_result.thrown_stage', 'source_planet_draw_arc_line_state_result.normal', 'source_planet_draw_arc_line_state_result.cull_face_enabled']


class C08PlanetDrawArcLineTests(unittest.TestCase):
    def test_c08_planet_draw_arc_line_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.drawArcLine(VertexBatch3D,Vec3,Vec3,Color,Color,float,float,int,float)', ledger['N2958']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2958']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_draw_arc_line_state', ledger['N2958']['godot_owner'])
        self.assertIn('/root/C08PlanetDrawArcLineProof', ledger['N2958']['runtime_proof'])
        for name in ['test_c08_planet_draw_arc_line_registration', 'test_all_c08_planet_draw_arc_line_input_evidence_is_exact', 'test_planet_draw_arc_line_state', 'test_reference_graph_and_actual_c08_planet_draw_arc_line']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2958']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_arc_line_state'))
        self.assertTrue(ledger['N2958']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2958']['deferred_exprs']))

    def test_all_c08_planet_draw_arc_line_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_arc_line_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2958']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_draw_arc_line_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_draw_arc_line_state(', state)
        self.assertLess(state.index('static func source_planet_draw_arc_state('), state.index('static func source_planet_draw_arc_line_state('))
        self.assertLess(state.index('static func source_planet_draw_arc_line_state('), state.index('static func source_planet_look_at_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_draw_arc_line(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetDrawArcLineProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_DRAW_ARC_LINE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
