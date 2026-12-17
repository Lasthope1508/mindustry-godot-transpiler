import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetFillProof.gd'

PROOF_KEYS = ['planet_fill_rr_value', 'planet_fill_tri_count_wrap', 'planet_fill_vertices_set_length', 'planet_fill_zero_corner_kept', 'planet_fill_empty_corners_no_ops', 'planet_fill_color_passthrough', 'planet_fill_negative_offset', 'planet_fill_keys']

EXPECTED_EXPRS = ['    public void fill(VertexBatch3D batch, Sector sector, Color color, float offset){', '        float rr = outlineRad * radius + offset;', '        for(int i = 0; i < sector.tile.corners.length; i++){', '            Corner c = sector.tile.corners[i], next = sector.tile.corners[(i+1) % sector.tile.corners.length];', '            batch.tri(Tmp.v31.set(c.v).setLength(rr), Tmp.v32.set(next.v).setLength(rr), Tmp.v33.set(sector.tile.v).setLength(rr), color);']

INPUT_SYMBOLS = ['source_planet_fill_state_input.outline_rad', 'source_planet_fill_state_input.radius', 'source_planet_fill_state_input.offset', 'source_planet_fill_state_input.corners', 'source_planet_fill_state_input.tile_v', 'source_planet_fill_state_input.color', 'source_planet_fill_state_result.rr', 'source_planet_fill_state_result.ops', 'source_planet_fill_state_result.tri_count']


class C08PlanetFillTests(unittest.TestCase):
    def test_c08_planet_fill_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Planet.fill(VertexBatch3D, Sector, Color, float)', ledger['N2827']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2827']['source_symbols'])
        self.assertIn('SourceContentRegistryRuntimeState.source_planet_fill_state', ledger['N2827']['godot_owner'])
        self.assertIn('/root/C08PlanetFillProof', ledger['N2827']['runtime_proof'])
        for name in ['test_c08_planet_fill_registration', 'test_all_c08_planet_fill_input_evidence_is_exact', 'test_planet_fill_state', 'test_reference_graph_and_actual_c08_planet_fill']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2827']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_fill_state'))
        self.assertTrue(ledger['N2827']['deferred_exprs'])

    def test_all_c08_planet_fill_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_fill_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2827']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_fill_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_planet_fill_state(outline_rad: float, radius: float, offset: float, corners: Array, tile_v: Vector3, color: Color) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_planet_intersect_state("),
            state.index("static func source_planet_fill_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_fill(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetFillProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_FILL_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
