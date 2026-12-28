import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetDrawBordersProof.gd'

PROOF_KEYS = ['tri2_wrap_order', 'color_alpha_unclamped', 'base_null_explodes_first', 'sector_null_after_color', 'batch_null_keeps_tmp', 'corner_null_partial_tmp', 'empty_corners_noop', 'tri2_throw_keeps_ops']

EXPECTED_EXPRS = ['    public void drawBorders(VertexBatch3D batch, Sector sector, Color base, float alpha){', '        Color color = Tmp.c1.set(base).a((base.a + 0.3f + Mathf.absin(Time.globalTime, 5f, 0.3f)) * alpha);', '        float r1 = radius;', '        float r2 = outlineRad * radius + 0.001f;', '            Tmp.v31.set(c.v).setLength(r2);', '            Tmp.v32.set(next.v).setLength(r2);', '            Tmp.v33.set(c.v).setLength(r1);', '            batch.tri2(Tmp.v31, Tmp.v32, Tmp.v33, color);', '            Tmp.v31.set(next.v).setLength(r2);', '            Tmp.v32.set(next.v).setLength(r1);', '            Tmp.v33.set(c.v).setLength(r1);']

INPUT_SYMBOLS = ['source_planet_draw_borders_state_input.batch_null', 'source_planet_draw_borders_state_input.sector_null', 'source_planet_draw_borders_state_input.tile_null', 'source_planet_draw_borders_state_input.corners_null', 'source_planet_draw_borders_state_input.corners', 'source_planet_draw_borders_state_input.base_null', 'source_planet_draw_borders_state_input.base', 'source_planet_draw_borders_state_input.alpha', 'source_planet_draw_borders_state_input.global_time', 'source_planet_draw_borders_state_input.radius', 'source_planet_draw_borders_state_input.outline_rad', 'source_planet_draw_borders_state_input.prior_color', 'source_planet_draw_borders_state_input.prior_tmp31', 'source_planet_draw_borders_state_input.prior_tmp32', 'source_planet_draw_borders_state_input.prior_tmp33', 'source_planet_draw_borders_state_input.throw_at', 'source_planet_draw_borders_state_input.throw_call', 'source_planet_draw_borders_state_result.ops', 'source_planet_draw_borders_state_result.color', 'source_planet_draw_borders_state_result.r1', 'source_planet_draw_borders_state_result.r2', 'source_planet_draw_borders_state_result.tmp31', 'source_planet_draw_borders_state_result.tmp32', 'source_planet_draw_borders_state_result.tmp33', 'source_planet_draw_borders_state_result.thrown_error', 'source_planet_draw_borders_state_result.thrown_stage']


class C08PlanetDrawBordersTests(unittest.TestCase):
    def test_c08_planet_draw_borders_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.drawBorders(VertexBatch3D,Sector,Color,float)', ledger['N2954']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2954']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_draw_borders_state', ledger['N2954']['godot_owner'])
        self.assertIn('/root/C08PlanetDrawBordersProof', ledger['N2954']['runtime_proof'])
        for name in ['test_c08_planet_draw_borders_registration', 'test_all_c08_planet_draw_borders_input_evidence_is_exact', 'test_planet_draw_borders_state', 'test_reference_graph_and_actual_c08_planet_draw_borders']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2954']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_borders_state'))
        self.assertTrue(ledger['N2954']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2954']['deferred_exprs']))

    def test_all_c08_planet_draw_borders_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_borders_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2954']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_draw_borders_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_draw_borders_state(', state)
        self.assertLess(state.index('static func source_planet_draw_clouds_state('), state.index('static func source_planet_draw_borders_state('))
        self.assertLess(state.index('static func source_planet_draw_borders_state('), state.index('static func source_planet_fill_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_draw_borders(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetDrawBordersProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_DRAW_BORDERS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
