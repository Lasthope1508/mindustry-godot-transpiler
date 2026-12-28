import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetDrawSelectionProof.gd'

PROOF_KEYS = ['quad_order_restore', 'mutate_restore_exact', 'quad_throw_keeps_scaled', 'arad_zero_nan', 'stroke_over_dst', 'batch_null_scaled', 'sector_null_explodes', 'empty_corners_noop']

EXPECTED_EXPRS = ['    public void drawSelection(VertexBatch3D batch, Sector sector, Color color, float stroke, float length){', '        float arad = (outlineRad + length) * radius;', '            Corner next = sector.tile.corners[(i + 1) % sector.tile.corners.length];', '            Corner curr = sector.tile.corners[i];', '            next.v.scl(arad);', '            curr.v.scl(arad);', '            sector.tile.v.scl(arad);', '            Tmp.v31.set(curr.v).sub(sector.tile.v).setLength(curr.v.dst(sector.tile.v) - stroke).add(sector.tile.v);', '            Tmp.v32.set(next.v).sub(sector.tile.v).setLength(next.v.dst(sector.tile.v) - stroke).add(sector.tile.v);', '            batch.quad(curr.v, next.v, Tmp.v32, Tmp.v31, color);', '            sector.tile.v.scl(1f / arad);', '            next.v.scl(1f / arad);', '            curr.v.scl(1f /arad);']

INPUT_SYMBOLS = ['source_planet_draw_selection_state_input.batch_null', 'source_planet_draw_selection_state_input.sector_null', 'source_planet_draw_selection_state_input.tile_null', 'source_planet_draw_selection_state_input.corners_null', 'source_planet_draw_selection_state_input.corners', 'source_planet_draw_selection_state_input.tile_v', 'source_planet_draw_selection_state_input.color', 'source_planet_draw_selection_state_input.stroke', 'source_planet_draw_selection_state_input.length', 'source_planet_draw_selection_state_input.outline_rad', 'source_planet_draw_selection_state_input.radius', 'source_planet_draw_selection_state_input.prior_tmp31', 'source_planet_draw_selection_state_input.prior_tmp32', 'source_planet_draw_selection_state_input.throw_at', 'source_planet_draw_selection_state_input.throw_call', 'source_planet_draw_selection_state_result.ops', 'source_planet_draw_selection_state_result.arad', 'source_planet_draw_selection_state_result.corners_after', 'source_planet_draw_selection_state_result.tile_v_after', 'source_planet_draw_selection_state_result.tmp31', 'source_planet_draw_selection_state_result.tmp32', 'source_planet_draw_selection_state_result.thrown_error', 'source_planet_draw_selection_state_result.thrown_stage']


class C08PlanetDrawSelectionTests(unittest.TestCase):
    def test_c08_planet_draw_selection_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.drawSelection(VertexBatch3D,Sector,Color,float,float)', ledger['N2954']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2954']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_draw_selection_state', ledger['N2954']['godot_owner'])
        self.assertIn('/root/C08PlanetDrawSelectionProof', ledger['N2954']['runtime_proof'])
        for name in ['test_c08_planet_draw_selection_registration', 'test_all_c08_planet_draw_selection_input_evidence_is_exact', 'test_planet_draw_selection_state', 'test_reference_graph_and_actual_c08_planet_draw_selection']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2954']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_selection_state'))
        self.assertTrue(ledger['N2954']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d.lower() for d in ledger['N2954']['deferred_exprs']))

    def test_all_c08_planet_draw_selection_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_draw_selection_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2954']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_draw_selection_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_draw_selection_state(', state)
        self.assertLess(state.index('static func source_planet_fill_state('), state.index('static func source_planet_draw_selection_state('))
        self.assertLess(state.index('static func source_planet_draw_selection_state('), state.index('static func source_planet_render_sectors_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_draw_selection(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetDrawSelectionProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_DRAW_SELECTION_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
