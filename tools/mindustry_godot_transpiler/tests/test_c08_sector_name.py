import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
SECTOR_NAME_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorNameProof.gd'

PROOF_KEYS = [
    'name_preset_branch_returns_localized',
    'name_preset_hidden_branch',
    'name_preset_no_unlock_falls_through',
    'name_single_sector_planet_branch',
    'name_multi_sector_falls_to_id',
    'name_info_present_wins',
    'name_returns_string',
    'name_result_has_name_key',
]

EXPECTED_EXPRS = [
    '    public String name(){',
    '        if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){',
    '            return preset.localizedName;',
    '        if(info.name == null && planet.sectors.size == 1){',
    '            return planet.localizedName;',
    '        return info.name == null ? id + "" : info.name;',
    'public class Sector{',
]

INPUT_SYMBOLS = [
    'source_sector_name_state_input.preset_present',
    'source_sector_name_state_input.info_name',
    'source_sector_name_state_input.preset_require_unlock',
    'source_sector_name_state_input.preset_show_hidden',
    'source_sector_name_state_input.preset_localized_name',
    'source_sector_name_state_input.planet_sectors_size',
    'source_sector_name_state_input.planet_localized_name',
    'source_sector_name_state_input.id',
    'source_sector_name_state_result.name',
]


class C08SectorNameTests(unittest.TestCase):
    def test_c08_sector_name_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Sector.name() (Sector.java:153-162) is the first of the
        # six bundled methods of N2627 (C8-28 SLOT-B6, Tier B --
        # Sector.name + Planet.getLastSector +
        # World.getQuadBounds + PayloadSeq.contains(Seq) +
        # ModMeta.getMinMajor + ModListing.toString):
        #     public String name(){
        #         if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){
        #             return preset.localizedName;
        #         }
        #         if(info.name == null && planet.sectors.size == 1){
        #             return planet.localizedName;
        #         }
        #         return info.name == null ? id + "" : info.name;
        #     }
        # on `public class Sector` (Sector.java).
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
            'Sector.name()',
            ledger['N2627']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2627']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_name_state',
            ledger['N2627']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorNameProof',
            ledger['N2627']['runtime_proof'],
        )
        for name in [
            'test_c08_sector_name_registration',
            'test_all_c08_sector_name_input_evidence_is_exact',
            'test_sector_name_state',
            'test_reference_graph_and_actual_c08_sector_name',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2627']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_name_state'))
        self.assertTrue(ledger['N2627']['deferred_exprs'])

    def test_all_c08_sector_name_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_name_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2627']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_name_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Sector.name() (Sector.java:153-162)
        #         if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){
        #             return preset.localizedName;
        #         }
        #         if(info.name == null && planet.sectors.size == 1){
        #             return planet.localizedName;
        #         }
        #         return info.name == null ? id + "" : info.name;
        # Three branches in Java order: the preset branch wins when
        # the info has no name and the preset requires unlock or is
        # hidden; a single-sector planet lends its own name;
        # otherwise the info name, or the id as a string.
        self.assertIn('static func source_sector_name_state(preset_present: bool, info_name, preset_require_unlock: bool, preset_show_hidden: bool, preset_localized_name: String, planet_sectors_size: int, planet_localized_name: String, id: int) -> Dictionary:', registry_state)
        self.assertIn('return {"name": preset_localized_name}', registry_state)
        self.assertIn('return {"name": planet_localized_name}', registry_state)
        self.assertIn('return {"name": str(id) if info_name == null else info_name}', registry_state)
        # Placement: name (Java 153) sits after allowLaunchLoadout
        # (Java 97) and before hasSave (Java 186) in the Sector family.
        self.assertLess(
            registry_state.index('static func source_sector_allow_launch_loadout_state('),
            registry_state.index('static func source_sector_name_state('),
        )
        self.assertLess(
            registry_state.index('static func source_sector_name_state('),
            registry_state.index('static func source_sector_has_save_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = SECTOR_NAME_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_name(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorNameProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_NAME_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
