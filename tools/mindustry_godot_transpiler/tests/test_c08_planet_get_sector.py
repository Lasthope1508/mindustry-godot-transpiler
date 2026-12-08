import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetSectorProof.gd'

PROOF_KEYS = [
    'sector_returns_first',
    'sector_returns_middle',
    'sector_returns_last',
    'sector_is_int',
    'sector_returns_one_key_envelope',
    'sector_result_has_sector_key',
    'sector_deterministic',
    'sector_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public Sector getSector(Ptile tile){',
    '        return sectors.get(tile.id);',
    'public class Planet extends UnlockableContent{',
]


class C08PlanetGetSectorTests(unittest.TestCase):
    def test_c08_planet_get_sector_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planet.getSector(Ptile) (Planet.java:494-495) is one of
        # the eleven bundled methods of N2613
        # (batch C8-27 SLOT-A3, Tier A). Frame: the
        # GD function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Planet.getSector(Ptile)',
            ledger['N2613']['java_method'],
        )
        for symbol_name in [
            'source_planet_get_sector_state_input.sectors',
            'source_planet_get_sector_state_input.tile_id',
            'source_planet_get_sector_state_result.sector',
]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2613']['source_symbols'],
                )
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planet_get_sector_state',
            ledger['N2613']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetGetSectorProof',
            ledger['N2613']['runtime_proof'],
        )
        for name in [
            'test_c08_planet_get_sector_registration',
            'test_all_c08_planet_get_sector_input_evidence_is_exact',
            'test_planet_get_sector_state',
            'test_reference_graph_and_actual_c08_planet_get_sector',
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2613']['tests'])
        for symbol_name in [
            'source_planet_get_sector_state_input.sectors',
            'source_planet_get_sector_state_input.tile_id',
            'source_planet_get_sector_state_result.sector',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_sector_state'))
        self.assertTrue(ledger['N2613']['deferred_exprs'])

    def test_all_c08_planet_get_sector_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_planet_get_sector_state_input.sectors',
            'source_planet_get_sector_state_input.tile_id',
            'source_planet_get_sector_state_result.sector',
]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_sector_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2613']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_sector_state(self):
        gd_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Planet.getSector(Ptile) (Planet.java:494-495):
        # the GD function follows the frame of the
        # C8-27 SLOT-A3 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_planet_get_sector_state(sectors: Array, tile_id: int) -> Dictionary:', gd_state)
        self.assertIn('return {"sector": sectors[tile_id]}', gd_state)
        self.assertLess(gd_state.index('static func source_planet_get_light_normal_state('), gd_state.index('static func source_planet_get_sector_state('))
        self.assertLess(gd_state.index('static func source_planet_get_sector_state('), gd_state.index('static func source_planet_visible_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_sector(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetSectorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_SECTOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
