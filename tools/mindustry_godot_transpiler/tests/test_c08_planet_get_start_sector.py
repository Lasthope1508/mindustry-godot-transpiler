import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_START_SECTOR_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PlanetGetStartSectorProof.gd'

PROOF_KEYS = [
    'start_sector_nonempty_returns_id',
    'start_sector_empty_returns_null',
    'start_sector_empty_result_is_nil',
    'start_sector_returns_one_key_envelope',
    'start_sector_nonempty_result_is_int',
    'start_sector_deterministic',
    'start_sector_stateless_across_calls',
    'start_sector_result_has_start_sector_key',
]

EXPECTED_EXPRS = [
    '    public @Nullable Sector getStartSector(){',
    '        return sectors.size == 0 ? null : sectors.get(startSector);',
    'public class Planet extends UnlockableContent{',
]

INPUT_SYMBOLS = [
    'source_planet_get_start_sector_state_input.sectors_size',
    'source_planet_get_start_sector_state_input.start_sector_id',
    'source_planet_get_start_sector_state_result.start_sector',
]


class C08PlanetGetStartSectorTests(unittest.TestCase):
    def test_c08_planet_get_start_sector_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Planet.getStartSector() (Planet.java:287-289) is
        # the first of the eight bundled methods of
        # N2608 (C8-26 SLOT-A3, Tier A -- the whole
        # Planet/Sector/UnitType leftovers bundle into
        # one slice number: same GD home, same frame;
        # N2608 ports getStartSector + getLightNormal
        # + getLight + getSize + toString + project
        # + needsBodyOutline + shieldColor):
        #     public @Nullable Sector getStartSector(){
        #         return sectors.size == 0 ? null : sectors.get(startSector);
        #     }
        # on `public class Planet extends
        # UnlockableContent` (Planet.java:31). Two
        # input symbols (sectors_size, the
        # precomputed sector count, Planet.java:53;
        # start_sector_id, the id of
        # sectors.get(startSector), precomputed --
        # the Sector itself is represented by its
        # id int, the C8-25 F19 design) + one result
        # symbol (start_sector, the id or null).
        # The N2608 ledger entry is shared by all
        # eight bundled methods, so this test asserts
        # its own method/symbols/proof are present in
        # the combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605).
        self.assertIn(
            'Planet.getStartSector()',
            ledger['N2608']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2608']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_planet_get_start_sector_state',
            ledger['N2608']['godot_owner'],
        )
        self.assertIn(
            '/root/C08PlanetGetStartSectorProof',
            ledger['N2608']['runtime_proof'],
        )
        for name in [
            'test_c08_planet_get_start_sector_registration',
            'test_all_c08_planet_get_start_sector_input_evidence_is_exact',
            'test_planet_get_start_sector_state',
            'test_reference_graph_and_actual_c08_planet_get_start_sector',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2608']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_start_sector_state'))
        self.assertTrue(ledger['N2608']['deferred_exprs'])

    def test_all_c08_planet_get_start_sector_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_planet_get_start_sector_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Planet.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2608']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_planet_get_start_sector_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Planet.getStartSector() (Planet.java:287-289)
        # returns the start sector (sectors.get(
        # startSector), Planet.java:95) when the
        # planet has sectors, else null: the frame
        # carries the precomputed sector count and
        # the precomputed start-sector id (a Sector
        # is represented by its id int, C8-25 F19) --
        # never the live sectors Seq. This slice
        # ports ONLY getStartSector of the bundle
        # here: it does NOT touch getLightNormal()
        # (Planet.java:345-347, the second N2608
        # method).
        self.assertIn('static func source_planet_get_start_sector_state(sectors_size: int, start_sector_id: Variant) -> Dictionary:', registry_state)
        self.assertIn('return {"start_sector": start_sector_id if sectors_size > 0 else null}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: getStartSector (Java 287) sits
        # before the N2586 Planet family -- before
        # hasGrid (Java 328) -- and after the
        # compareTo family (source_payload_stack_
        # compare_to_state, N2603).
        self.assertLess(
            registry_state.index('static func source_payload_stack_compare_to_state('),
            registry_state.index('static func source_planet_get_start_sector_state('),
        )
        self.assertLess(
            registry_state.index('static func source_planet_get_start_sector_state('),
            registry_state.index('static func source_planet_has_grid_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): a nonempty planet returns the
        # precomputed id, an empty planet returns
        # null, and repeated calls agree.
        proof = GET_START_SECTOR_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_planet_get_start_sector(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PlanetGetStartSectorProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PLANET_GET_START_SECTOR_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
