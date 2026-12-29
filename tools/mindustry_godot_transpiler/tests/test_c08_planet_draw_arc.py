import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetDrawArcProof.gd'

PROOF_KEYS = ['arc_ops_order', 'dot_opposite_same', 'avg_alias_points', 'color_lerp_clamp_remainder', 'a_null_first', 'from_to_null_stages', 'batch_null_after_color', 'point_count_zero_nan']

EXPECTED_EXPRS = ['    public void drawArc(VertexBatch3D batch, Vec3 a, Vec3 b, Color from, Color to, float length, float timeScale, int pointCount){', '        float dot = 1f - (Tmp.v32.set(a).nor().dot(Tmp.v33.set(b).nor()) + 1f)/2f;', '        Vec3 avg = Tmp.v31.set(b).add(a).scl(0.5f);', '        avg.setLength(radius * (1f + length) + dot * 1.35f);', '        points.clear();', '        points.addAll(Tmp.v33.set(b).setLength(scaledOutlineRad), Tmp.v31, Tmp.v34.set(a).setLength(scaledOutlineRad));', '        Tmp.bz3.set(points);', '        for(int i = 0; i < pointCount + 1; i++){', '            float f = i / (float)pointCount;', '            Tmp.c1.set(from).lerp(to, (f + Time.globalTime / timeScale) % 1f);', '            batch.color(Tmp.c1);', '            batch.vertex(Tmp.bz3.valueAt(Tmp.v32, f));', '        batch.flush(Gl.lineStrip);']

INPUT_SYMBOLS = ['source_planet_draw_arc_state_input.batch_null', 'source_planet_draw_arc_state_input.a_null', 'source_planet_draw_arc_state_input.a', 'source_planet_draw_arc_state_input.b_null', 'source_planet_draw_arc_state_input.b', 'source_planet_draw_arc_state_input.from_null', 'source_planet_draw_arc_state_input.from', 'source_planet_draw_arc_state_input.to_null', 'source_planet_draw_arc_state_input.to', 'source_planet_draw_arc_state_input.length', 'source_planet_draw_arc_state_input.time_scale', 'source_planet_draw_arc_state_input.point_count', 'source_planet_draw_arc_state_input.global_time', 'source_planet_draw_arc_state_input.radius', 'source_planet_draw_arc_state_input.outline_rad', 'source_planet_draw_arc_state_input.prior_color', 'source_planet_draw_arc_state_input.prior_tmp31', 'source_planet_draw_arc_state_input.prior_tmp32', 'source_planet_draw_arc_state_input.prior_tmp33', 'source_planet_draw_arc_state_input.prior_tmp34', 'source_planet_draw_arc_state_input.prior_points', 'source_planet_draw_arc_state_input.throw_at', 'source_planet_draw_arc_state_input.throw_call', 'source_planet_draw_arc_state_result.ops', 'source_planet_draw_arc_state_result.scaled_outline_rad', 'source_planet_draw_arc_state_result.dot', 'source_planet_draw_arc_state_result.avg', 'source_planet_draw_arc_state_result.points', 'source_planet_draw_arc_state_result.tmp31', 'source_planet_draw_arc_state_result.tmp32', 'source_planet_draw_arc_state_result.tmp33', 'source_planet_draw_arc_state_result.tmp34', 'source_planet_draw_arc_state_result.color', 'source_planet_draw_arc_state_result.thrown_error', 'source_planet_draw_arc_state_result.thrown_stage']


class C08PlanetDrawArcTests(unittest.TestCase):
    def test_c08_planet_draw_arc_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.drawArc(VertexBatch3D,Vec3,Vec3,Color,Color,float,float,int)', ledger['N2958']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2958']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_draw_arc_state', ledger['N2958']['godot_owner'])
        self.assertIn('/root/C08PlanetDrawArcProof', ledger['N2958']['runtime_proof'])
        for name in ['test_c08_planet_draw_arc_registration', 'test_all_c08_planet_draw_arc_input_evidence_is_exact', 'test_planet_draw_arc_state', 'test_reference_graph_and_actual_c08_planet_draw_arc']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2958']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_arc_state'))
        self.assertTrue(ledger['N2958']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2958']['deferred_exprs']))

    def test_all_c08_planet_draw_arc_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_arc_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2958']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_draw_arc_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_draw_arc_state(', state)
        self.assertLess(state.index('static func source_planet_render_sectors_state('), state.index('static func source_planet_draw_arc_state('))
        self.assertLess(state.index('static func source_planet_draw_arc_state('), state.index('static func source_planet_draw_arc_line_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_draw_arc(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetDrawArcProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_DRAW_ARC_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
