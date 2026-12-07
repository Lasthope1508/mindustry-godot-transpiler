import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CONTENT_REGISTRY_STATE = ROOT / 'godot-mindustry/src/game/SourceContentRegistryRuntimeState.gd'
HAS_SAVE_PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08SectorHasSaveProof.gd'

PROOF_KEYS = [
    'has_save_present_is_true',
    'has_save_absent_is_false',
    'has_save_returns_one_key_envelope',
    'has_save_returns_bool_not_int',
    'has_save_true_not_int_one',
    'has_save_deterministic',
    'has_save_stateless_across_calls',
    'has_save_result_has_has_save_key',
]

EXPECTED_EXPRS = [
    '    public boolean hasSave(){',
    '        return save != null;',
    'public class Sector{',
]

INPUT_SYMBOLS = [
    'source_sector_has_save_state_input.save_present',
    'source_sector_has_save_state_result.has_save',
]


class C08SectorHasSaveTests(unittest.TestCase):
    def test_c08_sector_has_save_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Sector.hasSave() (Sector.java:186-188) is
        # the third of the three bundled methods of
        # N2604 (C8-25 BACKUP-D -- the whole Sector
        # trio bundles into one slice number: same GD
        # home, same frame; N2604 ports
        # allowLaunchSchematics + allowLaunchLoadout
        # + hasSave):
        #     public boolean hasSave(){
        #         return save != null;
        #     }
        # on `public class Sector` (Sector.java:23).
        # One input symbol (save_present, the
        # presence of the @Nullable save field,
        # Sector.java:32, precomputed as a bool) +
        # one result symbol (has_save). The N2604
        # ledger entry is shared by all three
        # bundled methods, so this test asserts its
        # own method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603).
        self.assertIn(
            'Sector.hasSave()',
            ledger['N2604']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2604']['source_symbols'])
        self.assertIn(
            'SourceContentRegistryRuntimeState.source_sector_has_save_state',
            ledger['N2604']['godot_owner'],
        )
        self.assertIn(
            '/root/C08SectorHasSaveProof',
            ledger['N2604']['runtime_proof'],
        )
        for name in [
            'test_c08_sector_has_save_registration',
            'test_all_c08_sector_has_save_input_evidence_is_exact',
            'test_sector_has_save_state',
            'test_reference_graph_and_actual_c08_sector_has_save',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2604']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_has_save_state'))
        self.assertTrue(ledger['N2604']['deferred_exprs'])

    def test_all_c08_sector_has_save_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceContentRegistryRuntimeState.source_sector_has_save_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/type/Sector.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2604']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_sector_has_save_state(self):
        registry_state = CONTENT_REGISTRY_STATE.read_text(encoding='utf-8')
        # Sector.hasSave() (Sector.java:186-188)
        # returns whether the @Nullable save field
        # (Sector.java:32) is set: the frame carries
        # the precomputed presence bool, and the GD
        # function is the identity on it. This slice
        # ports ONLY hasSave of the trio here: it
        # does NOT touch allowLaunchSchematics()
        # (Sector.java:93-95, the first N2604 method)
        # or allowLaunchLoadout()
        # (Sector.java:97-99, the second).
        self.assertIn('static func source_sector_has_save_state(save_present: bool) -> Dictionary:', registry_state)
        self.assertIn('return {"has_save": save_present}', registry_state)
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
        # Liquid family (source_liquid_can_extinguish_state,
        # N2587).
        self.assertLess(
            registry_state.index('static func source_sector_allow_launch_loadout_state('),
            registry_state.index('static func source_sector_has_save_state('),
        )
        self.assertLess(
            registry_state.index('static func source_sector_has_save_state('),
            registry_state.index('static func source_liquid_can_extinguish_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state): present is true, absent is false,
        # the value is a real bool (not int 1), and
        # repeated calls agree.
        proof = HAS_SAVE_PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_sector_has_save(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08SectorHasSaveProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_SECTOR_HAS_SAVE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
