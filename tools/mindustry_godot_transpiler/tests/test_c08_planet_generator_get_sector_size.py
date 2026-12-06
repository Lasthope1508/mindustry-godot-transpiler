import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
GENERATOR_STATE = ROOT / 'godot-mindustry/src/game/SourcePlanetGeneratorState.gd'
GET_SECTOR_SIZE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGeneratorGetSectorSizeProof.gd'

PROOF_KEYS = [
    'get_sector_size_zero_radius',
    'get_sector_size_odd_rounds_up',
    'get_sector_size_even_unchanged',
    'get_sector_size_uses_precomputed_scl',
    'get_sector_size_returns_one_key_envelope',
    'get_sector_size_returns_int',
    'get_sector_size_deterministic',
    'get_sector_size_not_null',
]

EXPECTED_EXPRS = [
    '    public int getSectorSize(Sector sector){',
    '        int res = (int)(sector.rect.radius * getSizeScl());',
    '        return res % 2 == 0 ? res : res + 1;',
    'public abstract class PlanetGenerator extends BasicGenerator implements HexMesher{',
]


class C08PlanetGeneratorGetSectorSizeTests(unittest.TestCase):
    def test_c08_planet_generator_get_sector_size_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # PlanetGenerator.getSectorSize(Sector)
        # (PlanetGenerator.java:177-180) is the third of
        # the three bundled methods of N2593 (C8-23
        # SLOT-C, the PlanetGenerator base trio):
        #     public int getSectorSize(Sector sector){
        #         int res = (int)(sector.rect.radius * getSizeScl());
        #         return res % 2 == 0 ? res : res + 1;
        #     }
        # Int math on two precomputed floats: the sector
        # rect radius (Sector.java:287, `public final
        # float radius, rotation;`) and the size scale
        # (the precomputed value of the virtual
        # getSizeScl()). Two input symbols
        # (sector_rect_radius, size_scl) + one result
        # symbol (sector_size). The N2593 ledger entry
        # is shared by all three bundled methods, so
        # this test asserts its own method/symbols/proof
        # are present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of N1800/N1803/
        # N1807/N2581/N2582/N2583/N2584/N2585/N2586/
        # N2587/N2589/N2590/N2591/N2592).
        self.assertIn(
            'PlanetGenerator.getSectorSize(Sector)',
            ledger['N2593']['java_method'],
        )
        self.assertIn(
            'source_planet_generator_get_sector_size_state_input.sector_rect_radius',
            ledger['N2593']['source_symbols'],
        )
        self.assertIn(
            'source_planet_generator_get_sector_size_state_input.size_scl',
            ledger['N2593']['source_symbols'],
        )
        self.assertIn(
            'source_planet_generator_get_sector_size_state_result.sector_size',
            ledger['N2593']['source_symbols'],
        )
        self.assertIn(
            'SourcePlanetGeneratorState.source_planet_generator_get_sector_size_state',
            ledger['N2593']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetGeneratorGetSectorSizeProof',
            ledger['N2593']['runtime_proof'],
        )
        for name in [
            'test_c08_planet_generator_get_sector_size_registration',
            'test_all_c08_planet_generator_get_sector_size_input_evidence_is_exact',
            'test_planet_generator_get_sector_size_state',
            'test_reference_graph_and_actual_c08_planet_generator_get_sector_size',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2593']['tests'])
        for symbol_name in [
            'source_planet_generator_get_sector_size_state_input.sector_rect_radius',
            'source_planet_generator_get_sector_size_state_input.size_scl',
            'source_planet_generator_get_sector_size_state_result.sector_size',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_get_sector_size_state'))
        self.assertTrue(ledger['N2593']['deferred_exprs'])

    def test_all_c08_planet_generator_get_sector_size_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_planet_generator_get_sector_size_state_input.sector_rect_radius',
            'source_planet_generator_get_sector_size_state_input.size_scl',
            'source_planet_generator_get_sector_size_state_result.sector_size',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourcePlanetGeneratorState.source_planet_generator_get_sector_size_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/generators/PlanetGenerator.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2593']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_generator_get_sector_size_state(self):
        generator_state = GENERATOR_STATE.read_text(encoding='utf-8')
        # PlanetGenerator.getSectorSize(Sector)
        # (PlanetGenerator.java:177-180) is int math on
        # two precomputed floats: the sector rect radius
        # and the size scale. The Java `(int)` cast
        # truncates toward zero; GD `int()` has the same
        # semantics for the non-negative radii in frame.
        # The size scale is a PRECOMPUTED input because
        # getSizeScl() is virtual (subclass overrides
        # return other values -- C8-23 BACKUP-D); this
        # function does NOT call the GD getSizeScl
        # function. This slice ports ONLY getSectorSize:
        # it does NOT touch allowAcceleratorLanding()
        # (PlanetGenerator.java:98-100, the first N2593
        # method) or getSizeScl() (PlanetGenerator.java:
        # 173-175, the second), and it does NOT port
        # Sector.getSize() (Sector.java:204, a call-site
        # of getSectorSize).
        self.assertIn('static func source_planet_generator_get_sector_size_state(sector_rect_radius: float, size_scl: float) -> Dictionary:', generator_state)
        self.assertIn('var res: int = int(sector_rect_radius * size_scl)', generator_state)
        self.assertIn('return {"sector_size": res if res % 2 == 0 else res + 1}', generator_state)
        # Placement: the three N2593 functions sit in
        # this NEW file in Java order
        # allowAcceleratorLanding (98) -> getSizeScl
        # (173) -> getSectorSize (177).
        self.assertLess(
            generator_state.index('static func source_planet_generator_allow_accelerator_landing_state('),
            generator_state.index('static func source_planet_generator_get_sector_size_state('),
        )
        self.assertLess(
            generator_state.index('static func source_planet_generator_get_size_scl_state('),
            generator_state.index('static func source_planet_generator_get_sector_size_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins radius 0 -> 0, an odd
        # truncated product rounding up, an even
        # truncated product unchanged, and that the
        # size scale is a precomputed input (a 2000.0
        # scale gives a different answer than 3200.0).
        proof = GET_SECTOR_SIZE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_generator_get_sector_size(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGeneratorGetSectorSizeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GENERATOR_GET_SECTOR_SIZE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
