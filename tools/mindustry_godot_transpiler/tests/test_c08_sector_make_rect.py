import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
SECTOR_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorMakeRectProof.gd'

PROOF_KEYS = [
    'make_rect_hexagon_radius',
    'make_rect_hexagon_center',
    'make_rect_hexagon_top',
    'make_rect_hexagon_right',
    'make_rect_hexagon_angle',
    'make_rect_pentagon_values',
    'make_rect_envelope_keys_exact',
    'make_rect_deterministic',
]

EXPECTED_EXPRS = [
    '    protected SectorRect makeRect(){',
    '        Vec3[] corners = new Vec3[tile.corners.length];',
    '            corners[i] = tile.corners[i].v.cpy().setLength(planet.radius);',
    '        Vec3 center = Tmp.v33.scl(1f / corners.length).cpy();',
    '        float radius = Tmp.v33.dst(corners[0]) * 0.98f;',
    '        plane.set(corners[0], corners[2], corners[4]);',
    '        Vec3 planeTop = plane.project(center.cpy().add(0f, 1f, 0f)).sub(center).setLength(radius);',
    '        Vec3 planeRight = plane.project(center.cpy().rotate(Vec3.Y, -4f)).sub(center).setLength(radius);',
    '        Vec3 first = corners[1].cpy().sub(center); //first vector relative to center',
    '        float angle = first.angle(planeTop);',
    '        return new SectorRect(radius, center, planeTop, planeRight, angle);',
    '    public static class SectorRect{',
]


class C08SectorMakeRectTests(unittest.TestCase):
    def test_c08_sector_make_rect_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Sector.makeRect() (Sector.java:255-282) is the
        # single method of N2663 (batch C8-37 SLOT-C3,
        # Tier C, MIRROR). Frame: the GD function
        # receives the precomputed tile corners
        # (tile.corners[i].v, unit vectors) + the
        # planet radius; GD does the Vec3/plane math
        # itself. The live Sector/Planet are never
        # carried into the frame.
        self.assertIn(
            'Sector.makeRect()',
            ledger['N2663']['java_method'],
        )
        for symbol_name in [
                'source_sector_make_rect_state_input.corners',
                'source_sector_make_rect_state_input.planet_radius',
                'source_sector_make_rect_state_result.radius',
                'source_sector_make_rect_state_result.center',
                'source_sector_make_rect_state_result.top',
                'source_sector_make_rect_state_result.right',
                'source_sector_make_rect_state_result.rotation',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2663']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_make_rect_state',
            ledger['N2663']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorMakeRectProof',
            ledger['N2663']['runtime_proof'],
        )
        for name in [
                'test_c08_sector_make_rect_registration',
                'test_all_c08_sector_make_rect_input_evidence_is_exact',
                'test_sector_make_rect_state',
                'test_reference_graph_and_actual_c08_sector_make_rect',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2663']['tests'])
        for symbol_name in [
                'source_sector_make_rect_state_input.corners',
                'source_sector_make_rect_state_result.radius',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_make_rect_state'))
        self.assertTrue(ledger['N2663']['deferred_exprs'])

    def test_all_c08_sector_make_rect_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_sector_make_rect_state_input.corners',
                'source_sector_make_rect_state_input.planet_radius',
                'source_sector_make_rect_state_result.radius',
                'source_sector_make_rect_state_result.center',
                'source_sector_make_rect_state_result.top',
                'source_sector_make_rect_state_result.right',
                'source_sector_make_rect_state_result.rotation',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_make_rect_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2663']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_make_rect_state(self):
        gd_state = SECTOR_STATE.read_text(encoding='utf-8')
        # Sector.makeRect() (Sector.java:255-282): the GD
        # function follows the frame of the C8-31 SLOT-C3
        # draft: precomputed corners + planet radius in,
        # SectorRect dict out. Function order in the GD
        # file follows the Java order: after toString
        # (Sector.java:249), before SectorRect.project
        # (Sector.java:299).
        self.assertIn('static func source_sector_make_rect_state(corners: Array, planet_radius: float) -> Dictionary:', gd_state)
        self.assertIn('deg_to_rad(-4.0)', gd_state)
        self.assertIn('rad_to_deg(', gd_state)
        self.assertLess(gd_state.index('static func source_sector_to_string_state('), gd_state.index('static func source_sector_make_rect_state('))
        self.assertLess(gd_state.index('static func source_sector_make_rect_state('), gd_state.index('static func source_sector_rect_project_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_make_rect(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorMakeRectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_MAKE_RECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
