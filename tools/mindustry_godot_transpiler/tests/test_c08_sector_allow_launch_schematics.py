import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
SCHEMATICS_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorAllowLaunchSchematicsProof.gd'

PROOF_KEYS = [
    'allow_launch_schematics_preset_branch_true',
    'allow_launch_schematics_preset_branch_false',
    'allow_launch_schematics_no_override_planet_true',
    'allow_launch_schematics_no_override_planet_false',
    'allow_launch_schematics_no_preset_planet_true',
    'allow_launch_schematics_no_preset_planet_false',
    'allow_launch_schematics_returns_bool_not_int',
    'allow_launch_schematics_envelope_and_deterministic',
]

EXPECTED_EXPRS = [
    '    public boolean allowLaunchSchematics(){',
    '        return (preset != null && preset.overrideLaunchDefaults) ? preset.allowLaunchSchematics : planet.allowLaunchSchematics;',
    'public class Sector{',
]

INPUT_SYMBOLS = [
    'source_sector_allow_launch_schematics_state_input.preset_present',
    'source_sector_allow_launch_schematics_state_input.preset_override_launch_defaults',
    'source_sector_allow_launch_schematics_state_input.preset_allow_launch_schematics',
    'source_sector_allow_launch_schematics_state_input.planet_allow_launch_schematics',
    'source_sector_allow_launch_schematics_state_result.allow_launch_schematics',
]


class C08SectorAllowLaunchSchematicsTests(unittest.TestCase):
    def test_c08_sector_allow_launch_schematics_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Sector.allowLaunchSchematics()
        # (Sector.java:93-95) is the first of the
        # three bundled methods of N2604 (C8-25
        # BACKUP-D -- the whole Sector trio bundles
        # into one slice number: same GD home, same
        # frame; N2604 ports allowLaunchSchematics +
        # allowLaunchLoadout + hasSave):
        #     public boolean allowLaunchSchematics(){
        #         return (preset != null && preset.overrideLaunchDefaults) ? preset.allowLaunchSchematics : planet.allowLaunchSchematics;
        #     }
        # on `public class Sector` (Sector.java:23).
        # Four input symbols (preset presence, the
        # preset override flag, the preset value and
        # the planet value -- all precomputed bools)
        # + one result symbol
        # (allow_launch_schematics). The N2604 ledger
        # entry is shared by all three bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603).
        self.assertIn(
            'Sector.allowLaunchSchematics()',
            ledger['N2604']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2604']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_allow_launch_schematics_state',
            ledger['N2604']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorAllowLaunchSchematicsProof',
            ledger['N2604']['runtime_proof'],
        )
        for name in [
            'test_c08_sector_allow_launch_schematics_registration',
            'test_all_c08_sector_allow_launch_schematics_input_evidence_is_exact',
            'test_sector_allow_launch_schematics_state',
            'test_reference_graph_and_actual_c08_sector_allow_launch_schematics',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2604']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_allow_launch_schematics_state'))
        self.assertTrue(ledger['N2604']['deferred_exprs'])

    def test_all_c08_sector_allow_launch_schematics_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_allow_launch_schematics_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2604']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_allow_launch_schematics_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Sector.allowLaunchSchematics()
        # (Sector.java:93-95) picks the preset value
        # exactly when a preset is present AND the
        # preset overrides launch defaults
        # (SectorPreset.overrideLaunchDefaults,
        # SectorPreset.java:33); otherwise the planet
        # value (Planet.allowLaunchSchematics,
        # Planet.java:115). The frame carries all
        # four bools precomputed -- never the live
        # Sector/SectorPreset/Planet. This slice
        # ports ONLY allowLaunchSchematics of the
        # trio here: it does NOT touch
        # allowLaunchLoadout() (Sector.java:97-99,
        # the second N2604 method) or hasSave()
        # (Sector.java:186-188, the third).
        self.assertIn('static func source_sector_allow_launch_schematics_state(preset_present: bool, preset_override_launch_defaults: bool, preset_allow_launch_schematics: bool, planet_allow_launch_schematics: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"allow_launch_schematics": preset_allow_launch_schematics if preset_present and preset_override_launch_defaults else planet_allow_launch_schematics}', registry_state)
        # No function in this file returns the block
        # content-type constant (the N2581 trap: a GD
        # comment quoting the sibling literal trips
        # the N2493 whole-file scan).
        self.assertNotIn('return {"content_type": "ContentType.block"}', registry_state)
        self.assertNotIn('"ContentType.block"', registry_state)
        # Placement: the three N2604 functions sit
        # right after the Planet family (after
        # source_planet_visible_state, N2586) in Java
        # order allowLaunchSchematics ->
        # allowLaunchLoadout -> hasSave, before the
        # Liquid family.
        self.assertLess(
            registry_state.index('static func source_planet_visible_state('),
            registry_state.index('static func source_sector_allow_launch_schematics_state('),
        )
        self.assertLess(
            registry_state.index('static func source_sector_allow_launch_schematics_state('),
            registry_state.index('static func source_sector_allow_launch_loadout_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): the preset branch wins in both
        # directions when present + overriding, the
        # planet branch serves no-preset and
        # no-override frames, the value is a real
        # bool (not int 1), and repeated calls agree.
        proof = SCHEMATICS_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_allow_launch_schematics(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorAllowLaunchSchematicsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_ALLOW_LAUNCH_SCHEMATICS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
