import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08LoadedModEnabledProof.gd'

PROOF_KEYS = [
    'enabled_true_enabled',
    'enabled_true_content_errors',
    'enabled_false_disabled',
    'enabled_false_other_state',
    'enabled_returns_one_key_envelope',
    'enabled_result_has_enabled_key',
    'enabled_deterministic',
    'enabled_distinct_inputs_distinct_outputs',
]

EXPECTED_EXPRS = [
    '        public boolean enabled(){',
    '            return state == ModState.enabled || state == ModState.contentErrors;',
    '    public static class LoadedMod implements Publishable, Disposable{',
]


class C08LoadedModEnabledTests(unittest.TestCase):
    def test_c08_loaded_mod_enabled_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # LoadedMod.enabled() (Mods.java:1306-1308) is one of the
        # fifteen bundled methods of N2620 (batch
        # C8-28 SLOT-A5, Tier A). Frame: the GD
        # function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'LoadedMod.enabled()',
            ledger['N2620']['java_method'],
        )
        for symbol_name in [
                'source_loaded_mod_enabled_state_input.state_name',
                'source_loaded_mod_enabled_state_result.enabled',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2620']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_loaded_mod_enabled_state',
            ledger['N2620']['godot_owner'],
        )
        self.assertIn(
            '/root/C08LoadedModEnabledProof',
            ledger['N2620']['runtime_proof'],
        )
        for name in [
                'test_c08_loaded_mod_enabled_registration',
                'test_all_c08_loaded_mod_enabled_input_evidence_is_exact',
                'test_loaded_mod_enabled_state',
                'test_reference_graph_and_actual_c08_loaded_mod_enabled',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2620']['tests'])
        for symbol_name in [
                'source_loaded_mod_enabled_state_input.state_name',
                'source_loaded_mod_enabled_state_result.enabled',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_enabled_state'))
        self.assertTrue(ledger['N2620']['deferred_exprs'])

    def test_all_c08_loaded_mod_enabled_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_loaded_mod_enabled_state_input.state_name',
                'source_loaded_mod_enabled_state_result.enabled',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_loaded_mod_enabled_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2620']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_loaded_mod_enabled_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # LoadedMod.enabled() (Mods.java:1306-1308):
        # the GD function follows the frame of the
        # C8-26 SLOT-A10 draft: precomputed values
        # in, result envelope out. Function order in
        # the GD file follows the Java order.
        self.assertIn('static func source_loaded_mod_enabled_state(state_name: String) -> Dictionary:', gd_state)
        self.assertIn('return {"enabled": state_name == "enabled" or state_name == "contentErrors"}', gd_state)
        self.assertLess(gd_state.index('static func source_loaded_mod_get_repo_state('), gd_state.index('static func source_loaded_mod_enabled_state('))
        self.assertLess(gd_state.index('static func source_loaded_mod_enabled_state('), gd_state.index('static func source_loaded_mod_should_be_enabled_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_loaded_mod_enabled(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08LoadedModEnabledProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_LOADED_MOD_ENABLED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
