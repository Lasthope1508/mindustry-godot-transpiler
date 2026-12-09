import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
PLANET_GET_LAST_SECTOR_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetLastSectorProof.gd'

PROOF_KEYS = [
    'last_sector_empty_is_null',
    'last_sector_stored_value_used',
    'last_sector_clamped_to_last',
    'last_sector_start_sector_default',
    'last_sector_start_clamped',
    'last_sector_single_sector_is_zero',
    'last_sector_returns_int',
    'last_sector_result_has_key',
]

EXPECTED_EXPRS = [
    '    public @Nullable Sector getLastSector(){',
    '        if(sectors.isEmpty()){',
    '            return null;',
    '        return sectors.get(Math.min(Core.settings.getInt(name + "-last-sector", startSector), sectors.size - 1));',
    'public class Planet extends UnlockableContent{',
]

INPUT_SYMBOLS = [
    'source_planet_get_last_sector_state_input.sectors_size',
    'source_planet_get_last_sector_state_input.stored_present',
    'source_planet_get_last_sector_state_input.stored_value',
    'source_planet_get_last_sector_state_input.start_sector',
    'source_planet_get_last_sector_state_result.last_sector',
]


class C08PlanetGetLastSectorTests(unittest.TestCase):
    def test_c08_planet_get_last_sector_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planet.getLastSector() (Planet.java:312-317) is the second
        # of the six bundled methods of N2627 (C8-28 SLOT-B6,
        # Tier B -- Sector.name + Planet.getLastSector +
        # World.getQuadBounds + PayloadSeq.contains(Seq) +
        # ModMeta.getMinMajor + ModListing.toString):
        #     public @Nullable Sector getLastSector(){
        #         if(sectors.isEmpty()){
        #             return null;
        #         }
        #         return sectors.get(Math.min(Core.settings.getInt(name + "-last-sector", startSector), sectors.size - 1));
        #     }
        # on `public class Planet extends UnlockableContent`
        # (Planet.java).
        # The N2627 ledger entry is shared by all six bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626).
        self.assertIn(
            'Planet.getLastSector()',
            ledger['N2627']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2627']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planet_get_last_sector_state',
            ledger['N2627']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetGetLastSectorProof',
            ledger['N2627']['runtime_proof'],
        )
        for name in [
            'test_c08_planet_get_last_sector_registration',
            'test_all_c08_planet_get_last_sector_input_evidence_is_exact',
            'test_planet_get_last_sector_state',
            'test_reference_graph_and_actual_c08_planet_get_last_sector',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2627']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_last_sector_state'))
        self.assertTrue(ledger['N2627']['deferred_exprs'])

    def test_all_c08_planet_get_last_sector_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_last_sector_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2627']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_last_sector_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Planet.getLastSector() (Planet.java:312-317)
        #         if(sectors.isEmpty()){
        #             return null;
        #         }
        #         return sectors.get(Math.min(Core.settings.getInt(name + "-last-sector", startSector), sectors.size - 1));
        # The GD function returns the INDEX of the last sector (the
        # frame model of the Sector, as in getStartSector), or null
        # when there are no sectors.
        self.assertIn('static func source_planet_get_last_sector_state(sectors_size: int, stored_present: bool, stored_value: int, start_sector: int) -> Dictionary:', registry_state)
        self.assertIn('return {"last_sector": null}', registry_state)
        self.assertIn('return {"last_sector": mini(stored_value if stored_present else start_sector, sectors_size - 1)}', registry_state)
        # Placement: getLastSector (Java 312) sits after
        # getStartSector (Java 287) and before hasGrid (Java 328)
        # in the Planet family.
        self.assertLess(
            registry_state.index('static func source_planet_get_start_sector_state('),
            registry_state.index('static func source_planet_get_last_sector_state('),
        )
        self.assertLess(
            registry_state.index('static func source_planet_get_last_sector_state('),
            registry_state.index('static func source_planet_has_grid_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PLANET_GET_LAST_SECTOR_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_last_sector(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetLastSectorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_LAST_SECTOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
