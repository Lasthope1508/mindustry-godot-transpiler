import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModMetaIsBlacklistedProof.gd'

PROOF_KEYS = [
    'is_blacklisted_true_via_name',
    'is_blacklisted_true_via_name_version',
    'is_blacklisted_false_when_neither',
    'is_blacklisted_returns_one_key_envelope',
    'is_blacklisted_result_has_key',
    'is_blacklisted_deterministic',
    'is_blacklisted_stateless_across_calls',
    'is_blacklisted_distinct_inputs_distinct_outputs',
]

EXPECTED_EXPRS = [
    '        public boolean isBlacklisted(){',
    '            return blacklistedMods.contains(name) || blacklistedMods.contains(name + ":" + version);',
    '    public static class ModMeta{',
]


class C08ModMetaIsBlacklistedTests(unittest.TestCase):
    def test_c08_mod_meta_is_blacklisted_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ModMeta.isBlacklisted() (Mods.java:1446-1448) is one of the
        # fifteen bundled methods of N2620 (batch
        # C8-28 SLOT-A5, Tier A). Frame: the GD
        # function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'ModMeta.isBlacklisted()',
            ledger['N2620']['java_method'],
        )
        for symbol_name in [
                'source_mod_meta_is_blacklisted_state_input.contains_name',
                'source_mod_meta_is_blacklisted_state_input.contains_name_version',
                'source_mod_meta_is_blacklisted_state_result.is_blacklisted',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2620']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mod_meta_is_blacklisted_state',
            ledger['N2620']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModMetaIsBlacklistedProof',
            ledger['N2620']['runtime_proof'],
        )
        for name in [
                'test_c08_mod_meta_is_blacklisted_registration',
                'test_all_c08_mod_meta_is_blacklisted_input_evidence_is_exact',
                'test_mod_meta_is_blacklisted_state',
                'test_reference_graph_and_actual_c08_mod_meta_is_blacklisted',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2620']['tests'])
        for symbol_name in [
                'source_mod_meta_is_blacklisted_state_input.contains_name',
                'source_mod_meta_is_blacklisted_state_input.contains_name_version',
                'source_mod_meta_is_blacklisted_state_result.is_blacklisted',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_is_blacklisted_state'))
        self.assertTrue(ledger['N2620']['deferred_exprs'])

    def test_all_c08_mod_meta_is_blacklisted_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_mod_meta_is_blacklisted_state_input.contains_name',
                'source_mod_meta_is_blacklisted_state_input.contains_name_version',
                'source_mod_meta_is_blacklisted_state_result.is_blacklisted',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mod_meta_is_blacklisted_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2620']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mod_meta_is_blacklisted_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # ModMeta.isBlacklisted() (Mods.java:1446-1448):
        # the GD function follows the frame of the
        # C8-26 SLOT-A10 draft: precomputed values
        # in, result envelope out. Function order in
        # the GD file follows the Java order.
        self.assertIn('static func source_mod_meta_is_blacklisted_state(contains_name: bool, contains_name_version: bool) -> Dictionary:', gd_state)
        self.assertIn('return {"is_blacklisted": contains_name or contains_name_version}', gd_state)
        self.assertLess(gd_state.index('static func source_loaded_mod_create_steam_preview_state('), gd_state.index('static func source_mod_meta_is_blacklisted_state('))
        self.assertLess(gd_state.index('static func source_mod_meta_is_blacklisted_state('), gd_state.index('static func source_mod_meta_short_description_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mod_meta_is_blacklisted(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModMetaIsBlacklistedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MOD_META_IS_BLACKLISTED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
