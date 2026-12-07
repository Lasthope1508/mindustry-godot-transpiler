import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROJECT_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorRectProjectProof.gd'

PROOF_KEYS = [
    'project_center_at_half_half',
    'project_corner_zero_zero',
    'project_corner_one_one',
    'project_midpoint_scales',
    'project_returns_one_key_envelope',
    'project_returns_vector3',
    'project_deterministic',
    'project_result_has_projected_key',
]

EXPECTED_EXPRS = [
    '        public Vec3 project(float x, float y){',
    '            float nx = (x - 0.5f) * 2f, ny = (y - 0.5f) * 2f;',
    '            return result.set(center).add(right, nx).add(top, ny);',
    '    public static class SectorRect{',
]

INPUT_SYMBOLS = [
    'source_sector_rect_project_state_input.x',
    'source_sector_rect_project_state_input.y',
    'source_sector_rect_project_state_input.center',
    'source_sector_rect_project_state_input.right',
    'source_sector_rect_project_state_input.top',
    'source_sector_rect_project_state_result.projected',
]


class C08SectorRectProjectTests(unittest.TestCase):
    def test_c08_sector_rect_project_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # SectorRect.project(float, float)
        # (Sector.java:299-302, inner class
        # SectorRect, Sector.java:284) is the sixth
        # of the eight bundled methods of N2608
        # (C8-26 SLOT-A3, Tier A -- the whole
        # Planet/Sector/UnitType leftovers bundle into
        # one slice number: same GD home, same frame;
        # N2608 ports getStartSector + getLightNormal
        # + getLight + getSize + toString + project
        # + needsBodyOutline + shieldColor):
        #     public Vec3 project(float x, float y){
        #         float nx = (x - 0.5f) * 2f, ny = (y - 0.5f) * 2f;
        #         return result.set(center).add(right, nx).add(top, ny);
        #     }
        # on `public static class SectorRect`
        # (Sector.java:284). Five input symbols (x
        # and y, the normalized coordinates in
        # [0, 1]; center, right and top, the final
        # Vec3 fields, Sector.java:285 -- all
        # precomputed) + one result symbol
        # (projected, the 3D point). Java returns an
        # alias of the `result` temp field
        # (Sector.java:286); GD returns a fresh
        # Vector3 value. The N2608 ledger entry is
        # shared by all eight bundled methods, so
        # this test asserts its own method/symbols/
        # proof are present in the combined entry
        # (combined java_method, godot_owner and
        # runtime_proof use the "; " separator
        # precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605).
        self.assertIn(
            'SectorRect.project(float, float)',
            ledger['N2608']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2608']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_rect_project_state',
            ledger['N2608']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorRectProjectProof',
            ledger['N2608']['runtime_proof'],
        )
        for name in [
            'test_c08_sector_rect_project_registration',
            'test_all_c08_sector_rect_project_input_evidence_is_exact',
            'test_sector_rect_project_state',
            'test_reference_graph_and_actual_c08_sector_rect_project',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2608']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_rect_project_state'))
        self.assertTrue(ledger['N2608']['deferred_exprs'])

    def test_all_c08_sector_rect_project_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_rect_project_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2608']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_rect_project_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # SectorRect.project(float, float)
        # (Sector.java:299-302) projects a normalized
        # [0, 1] coordinate into 3D space: the frame
        # carries the coordinates and the three final
        # basis vectors (center, right, top,
        # Sector.java:285) -- never the live
        # SectorRect. This slice ports ONLY project
        # of the bundle here: it does NOT touch
        # toString() (Sector.java:249-251, the fifth
        # N2608 method) or needsBodyOutline()
        # (UnitType.java:1217-1219, the seventh).
        self.assertIn('static func source_sector_rect_project_state(x: float, y: float, center: Vector3, right: Vector3, top: Vector3) -> Dictionary:', registry_state)
        self.assertIn('return {"projected": center + right * ((x - 0.5) * 2.0) + top * ((y - 0.5) * 2.0)}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: project (Java 299) sits after
        # toString (Java 249) and before
        # needsBodyOutline (Java 1217, UnitType) in
        # the Sector family tail.
        self.assertLess(
            registry_state.index('static func source_sector_to_string_state('),
            registry_state.index('static func source_sector_rect_project_state('),
        )
        self.assertLess(
            registry_state.index('static func source_sector_rect_project_state('),
            registry_state.index('static func source_unit_type_needs_body_outline_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): (0.5, 0.5) is the center, the
        # corners are center +/- right +/- top, and
        # repeated calls agree.
        proof = PROJECT_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_rect_project(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorRectProjectProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_RECT_PROJECT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
