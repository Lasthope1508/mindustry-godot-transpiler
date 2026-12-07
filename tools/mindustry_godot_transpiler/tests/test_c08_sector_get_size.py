import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
GET_SIZE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorGetSizeProof.gd'

PROOF_KEYS = [
    'size_generator_present_returns_sector_size',
    'size_generator_absent_returns_one',
    'size_returns_one_key_envelope',
    'size_returns_int_not_float',
    'size_present_not_one',
    'size_deterministic',
    'size_stateless_across_calls',
    'size_result_has_size_key',
]

EXPECTED_EXPRS = [
    '    public int getSize(){',
    '        return planet.generator == null ? 1 : planet.generator.getSectorSize(this);',
    'public class Sector{',
]

INPUT_SYMBOLS = [
    'source_sector_get_size_state_input.generator_present',
    'source_sector_get_size_state_input.sector_size',
    'source_sector_get_size_state_result.size',
]


class C08SectorGetSizeTests(unittest.TestCase):
    def test_c08_sector_get_size_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Sector.getSize() (Sector.java:203-205) is
        # the fourth of the eight bundled methods of
        # N2608 (C8-26 SLOT-A3, Tier A -- the whole
        # Planet/Sector/UnitType leftovers bundle into
        # one slice number: same GD home, same frame;
        # N2608 ports getStartSector + getLightNormal
        # + getLight + getSize + toString + project
        # + needsBodyOutline + shieldColor):
        #     public int getSize(){
        #         return planet.generator == null ? 1 : planet.generator.getSectorSize(this);
        #     }
        # on `public class Sector` (Sector.java:23).
        # Two input symbols (generator_present, the
        # presence of planet.generator,
        # Planet.java:51, precomputed as a bool; and
        # sector_size, the generator's sector size
        # for this sector, precomputed -- the virtual
        # dispatch planet.generator.getSectorSize(
        # this) is already resolved by the frame;
        # getSectorSize itself was ported in N2593
        # base / N2594 subclass) + one result symbol
        # (size, the sector size in tiles, 1 when
        # there is no generator). The N2608 ledger
        # entry is shared by all eight bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605).
        self.assertIn(
            'Sector.getSize()',
            ledger['N2608']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2608']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_get_size_state',
            ledger['N2608']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorGetSizeProof',
            ledger['N2608']['runtime_proof'],
        )
        for name in [
            'test_c08_sector_get_size_registration',
            'test_all_c08_sector_get_size_input_evidence_is_exact',
            'test_sector_get_size_state',
            'test_reference_graph_and_actual_c08_sector_get_size',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2608']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_get_size_state'))
        self.assertTrue(ledger['N2608']['deferred_exprs'])

    def test_all_c08_sector_get_size_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_get_size_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2608']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_get_size_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Sector.getSize() (Sector.java:203-205)
        # returns the sector size in tiles: the
        # generator's sector size when the planet
        # has a generator, else 1. The frame carries
        # the precomputed generator presence and the
        # precomputed sector size -- never the live
        # Planet or PlanetGenerator. This slice ports
        # ONLY getSize of the bundle here: it does
        # NOT touch getLight() (Sector.java:195-199,
        # the third N2608 method) or toString()
        # (Sector.java:249-251, the fifth).
        self.assertIn('static func source_sector_get_size_state(generator_present: bool, sector_size: int) -> Dictionary:', registry_state)
        self.assertIn('return {"size": sector_size if generator_present else 1}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: getSize (Java 203) sits after
        # getLight (Java 195) and before toString
        # (Java 249) in the Sector family.
        self.assertLess(
            registry_state.index('static func source_sector_get_light_state('),
            registry_state.index('static func source_sector_get_size_state('),
        )
        self.assertLess(
            registry_state.index('static func source_sector_get_size_state('),
            registry_state.index('static func source_sector_to_string_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): a present generator returns the
        # precomputed size, an absent generator
        # returns 1, and repeated calls agree.
        proof = GET_SIZE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_get_size(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorGetSizeProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_GET_SIZE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
