import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LoadedModIsSupportedProof.gd'

PROOF_KEYS = [
    'is_supported_headless_overrides_all',
    'is_supported_outdated_blocks',
    'is_supported_blacklisted_blocks',
    'is_supported_equal_versions_pass',
    'is_supported_older_game_fails',
    'is_supported_dotted_revision_decides',
    'is_supported_null_min_passes',
    'is_supported_result_is_bool_envelope',
]

EXPECTED_EXPRS = [
    '        public boolean isSupported(){',
    '            if(headless) return true;',
    '            if(isOutdated() || isBlacklisted()) return false;',
    '            return Version.isAtLeast(meta.minGameVersion);',
    '    public static class LoadedMod implements Publishable, Disposable{',
]


class C08LoadedModIsSupportedTests(unittest.TestCase):
    def test_c08_loaded_mod_is_supported_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # LoadedMod.isSupported() (Mods.java:1323-1329)
        # is one of the four bundled methods of N2615
        # (batch C8-27 SLOT-B1, Tier B). Frame: the GD
        # function receives precomputed headless /
        # is_outdated / is_blacklisted flags plus the
        # min game version and the game version as
        # Strings; the version comparison delegates
        # to the ported Version.isAtLeast(String)
        # (N2552 into N2548).
        self.assertIn(
            'LoadedMod.isSupported()',
            ledger['N2615']['java_method'],
        )
        for symbol_name in [
                'source_loaded_mod_is_supported_state_input.headless',
                'source_loaded_mod_is_supported_state_input.is_outdated',
                'source_loaded_mod_is_supported_state_input.is_blacklisted',
                'source_loaded_mod_is_supported_state_input.min_game_version',
                'source_loaded_mod_is_supported_state_input.game_version',
                'source_loaded_mod_is_supported_state_result.is_supported',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2615']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_loaded_mod_is_supported_state',
            ledger['N2615']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LoadedModIsSupportedProof',
            ledger['N2615']['runtime_proof'],
        )
        for name in [
                'test_c08_loaded_mod_is_supported_registration',
                'test_all_c08_loaded_mod_is_supported_input_evidence_is_exact',
                'test_loaded_mod_is_supported_state',
                'test_reference_graph_and_actual_c08_loaded_mod_is_supported',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2615']['tests'])
        for symbol_name in [
                'source_loaded_mod_is_supported_state_input.headless',
                'source_loaded_mod_is_supported_state_input.is_outdated',
                'source_loaded_mod_is_supported_state_input.is_blacklisted',
                'source_loaded_mod_is_supported_state_input.min_game_version',
                'source_loaded_mod_is_supported_state_input.game_version',
                'source_loaded_mod_is_supported_state_result.is_supported',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_is_supported_state'))
        self.assertTrue(ledger['N2615']['deferred_exprs'])

    def test_all_c08_loaded_mod_is_supported_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_loaded_mod_is_supported_state_input.headless',
                'source_loaded_mod_is_supported_state_input.is_outdated',
                'source_loaded_mod_is_supported_state_input.is_blacklisted',
                'source_loaded_mod_is_supported_state_input.min_game_version',
                'source_loaded_mod_is_supported_state_input.game_version',
                'source_loaded_mod_is_supported_state_result.is_supported',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_is_supported_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2615']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_loaded_mod_is_supported_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # LoadedMod.isSupported() (Mods.java:1323-1329):
        # three returns in Java order -- headless
        # short-circuit, outdated/blacklisted veto,
        # then the Version.isAtLeast delegate (the
        # ported N2552 callee, never re-implemented
        # here). Function order in the GD file
        # follows the Java order (isSupported 1323
        # sits between getModStrings 990 and
        # isOutdated 1338).
        self.assertIn('static func source_loaded_mod_is_supported_state(headless: bool, is_outdated: bool, is_blacklisted: bool, min_game_version, game_version: String) -> Dictionary:', gd_state)
        self.assertIn('SourceVersionState.source_version_is_at_least_string_state', gd_state)
        self.assertLess(gd_state.index('static func source_mods_get_mod_strings_state'), gd_state.index('static func source_loaded_mod_is_supported_state'))
        self.assertLess(gd_state.index('static func source_loaded_mod_is_supported_state'), gd_state.index('static func source_loaded_mod_is_outdated_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_loaded_mod_is_supported(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LoadedModIsSupportedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOADED_MOD_IS_SUPPORTED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
