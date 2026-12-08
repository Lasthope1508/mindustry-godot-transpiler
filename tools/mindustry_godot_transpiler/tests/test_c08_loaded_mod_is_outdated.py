import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LoadedModIsOutdatedProof.gd'

PROOF_KEYS = [
    'outdated_java_below_threshold',
    'outdated_java_at_threshold',
    'outdated_nonjava_below_threshold',
    'outdated_nonjava_at_threshold',
    'outdated_thresholds_differ_by_java',
    'outdated_legacy_compatible_overrides',
    'outdated_threshold_constants_match_vars',
    'outdated_result_is_bool_envelope',
]

EXPECTED_EXPRS = [
    '        public boolean isOutdated(){',
    '            return getMinMajor() < (isJava() ? minJavaModGameVersion : minModGameVersion) && !meta.legacyCompatible;',
    '    public static final int minModGameVersion = 136;',
    '    public static final int minJavaModGameVersion = 154;',
]


class C08LoadedModIsOutdatedTests(unittest.TestCase):
    def test_c08_loaded_mod_is_outdated_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # LoadedMod.isOutdated() (Mods.java:1338-1339)
        # is one of the four bundled methods of N2615
        # (batch C8-27 SLOT-B1, Tier B). Frame: the GD
        # function receives the precomputed min major,
        # the isJava flag and the legacyCompatible
        # field; the two thresholds are the Vars
        # constants 136 / 154 (Vars.java:53/55).
        self.assertIn(
            'LoadedMod.isOutdated()',
            ledger['N2615']['java_method'],
        )
        for symbol_name in [
                'source_loaded_mod_is_outdated_state_input.min_major',
                'source_loaded_mod_is_outdated_state_input.is_java',
                'source_loaded_mod_is_outdated_state_input.legacy_compatible',
                'source_loaded_mod_is_outdated_state_result.is_outdated',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2615']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_loaded_mod_is_outdated_state',
            ledger['N2615']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LoadedModIsOutdatedProof',
            ledger['N2615']['runtime_proof'],
        )
        for name in [
                'test_c08_loaded_mod_is_outdated_registration',
                'test_all_c08_loaded_mod_is_outdated_input_evidence_is_exact',
                'test_loaded_mod_is_outdated_state',
                'test_reference_graph_and_actual_c08_loaded_mod_is_outdated',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2615']['tests'])
        for symbol_name in [
                'source_loaded_mod_is_outdated_state_input.min_major',
                'source_loaded_mod_is_outdated_state_input.is_java',
                'source_loaded_mod_is_outdated_state_input.legacy_compatible',
                'source_loaded_mod_is_outdated_state_result.is_outdated',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_is_outdated_state'))
        self.assertTrue(ledger['N2615']['deferred_exprs'])

    def test_all_c08_loaded_mod_is_outdated_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_loaded_mod_is_outdated_state_input.min_major',
                'source_loaded_mod_is_outdated_state_input.is_java',
                'source_loaded_mod_is_outdated_state_input.legacy_compatible',
                'source_loaded_mod_is_outdated_state_result.is_outdated',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_is_outdated_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        vars_upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/Vars.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2615']['exact_exprs'], expr)
                self.assertTrue(expr in upstream or expr in vars_upstream, expr)

    def test_loaded_mod_is_outdated_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # LoadedMod.isOutdated() (Mods.java:1338-1339):
        # minMajor below the java/non-java threshold
        # and not legacyCompatible. The thresholds
        # are the Vars constants, pinned as GD consts.
        # Function order in the GD file follows the
        # Java order (isOutdated 1338 sits between
        # isSupported 1323 and shortDescription
        # 1450).
        self.assertIn('static func source_loaded_mod_is_outdated_state(min_major: int, is_java: bool, legacy_compatible: bool) -> Dictionary:', gd_state)
        self.assertIn('const MIN_MOD_GAME_VERSION: int = 136', gd_state)
        self.assertIn('const MIN_JAVA_MOD_GAME_VERSION: int = 154', gd_state)
        self.assertLess(gd_state.index('static func source_loaded_mod_is_supported_state'), gd_state.index('static func source_loaded_mod_is_outdated_state'))
        self.assertLess(gd_state.index('static func source_loaded_mod_is_outdated_state'), gd_state.index('static func source_mod_meta_short_description_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_loaded_mod_is_outdated(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LoadedModIsOutdatedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOADED_MOD_IS_OUTDATED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
