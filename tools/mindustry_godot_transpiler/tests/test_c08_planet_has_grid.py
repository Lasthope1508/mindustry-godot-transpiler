import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
HAS_GRID_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetHasGridProof.gd'

PROOF_KEYS = [
    'has_grid_all_false',
    'has_grid_grid_only',
    'has_grid_generator_only',
    'has_grid_sectors_only',
    'has_grid_grid_and_generator',
    'has_grid_grid_and_sectors',
    'has_grid_generator_and_sectors',
    'has_grid_all_true',
]

EXPECTED_EXPRS = [
    '    public boolean hasGrid(){',
    '        return grid != null && generator != null && sectors.size > 0;',
    'public class Planet extends UnlockableContent{',
]


class C08PlanetHasGridTests(unittest.TestCase):
    def test_c08_planet_has_grid_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planet.hasGrid() (Planet.java:328-330) is the
        # first of the three bundled methods of N2586
        # (C8-22 SLOT-A, plan §7.3 -- the whole Planet
        # trio bundles into one slice number: same GD
        # home, same frame; N2586 ports hasGrid +
        # isLandable + visible):
        #     public boolean hasGrid(){
        #         return grid != null && generator != null && sectors.size > 0;
        #     }
        # on `public class Planet extends
        # UnlockableContent` (Planet.java:31). The frame
        # carries the PRESENCE of the two @Nullable
        # fields (grid Planet.java:49, generator
        # Planet.java:51) as bools plus the sector
        # count -- never the live grid, generator or
        # sectors objects. The N2586 ledger entry is
        # shared by all three bundled methods, so this
        # test asserts its own method/symbols/proof are
        # present in the combined entry (combined
        # java_method, godot_owner and runtime_proof use
        # the "; " separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585).
        self.assertIn(
            'Planet.hasGrid()',
            ledger['N2586']['java_method'],
        )
        self.assertIn(
            'source_planet_has_grid_state_input.grid_present',
            ledger['N2586']['source_symbols'],
        )
        self.assertIn(
            'source_planet_has_grid_state_input.generator_present',
            ledger['N2586']['source_symbols'],
        )
        self.assertIn(
            'source_planet_has_grid_state_input.sectors_size',
            ledger['N2586']['source_symbols'],
        )
        self.assertIn(
            'source_planet_has_grid_state_result.has_grid',
            ledger['N2586']['source_symbols'],
        )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planet_has_grid_state',
            ledger['N2586']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetHasGridProof',
            ledger['N2586']['runtime_proof'],
        )
        for name in [
            'test_c08_planet_has_grid_registration',
            'test_all_c08_planet_has_grid_input_evidence_is_exact',
            'test_planet_has_grid_state',
            'test_reference_graph_and_actual_c08_planet_has_grid',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2586']['tests'])
        for symbol_name in [
            'source_planet_has_grid_state_input.grid_present',
            'source_planet_has_grid_state_input.generator_present',
            'source_planet_has_grid_state_input.sectors_size',
            'source_planet_has_grid_state_result.has_grid',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_has_grid_state'))
        self.assertTrue(ledger['N2586']['deferred_exprs'])

    def test_all_c08_planet_has_grid_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_planet_has_grid_state_input.grid_present',
            'source_planet_has_grid_state_input.generator_present',
            'source_planet_has_grid_state_input.sectors_size',
            'source_planet_has_grid_state_result.has_grid',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_has_grid_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2586']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_has_grid_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Planet.hasGrid() (Planet.java:328-330) is a
        # pure conjunction of three precomputed facts:
        # the grid is present, the generator is present,
        # and the sector count is positive. The frame
        # never carries the live grid, generator or
        # sectors objects -- only their presence/count.
        # This slice ports ONLY hasGrid: it does NOT
        # touch isLandable() (Planet.java:333-335, the
        # second N2586 method) or visible()
        # (Planet.java:529-531, the third).
        self.assertIn('static func source_planet_has_grid_state(grid_present: bool, generator_present: bool, sectors_size: int) -> Dictionary:', registry_state)
        self.assertIn('return {"has_grid": grid_present and generator_present and sectors_size > 0}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips the
        # N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        # Placement: the three N2586 functions sit right
        # after source_liquid_stack_equals_state (N2585,
        # closes the stack family) in Java order
        # hasGrid -> isLandable -> visible, before
        # transformName.
        self.assertLess(
            registry_state.index('static func source_liquid_stack_equals_state('),
            registry_state.index('static func source_planet_has_grid_state('),
        )
        self.assertLess(
            registry_state.index('static func source_planet_has_grid_state('),
            registry_state.index('static func source_planet_is_landable_state('),
        )
        self.assertLess(
            registry_state.index('static func source_planet_has_grid_state('),
            registry_state.index('static func source_content_loader_transform_name_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): it pins the full 8-combination truth
        # table of the three precomputed facts -- only
        # all three true gives true.
        proof = HAS_GRID_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_has_grid(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetHasGridProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_HAS_GRID_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
