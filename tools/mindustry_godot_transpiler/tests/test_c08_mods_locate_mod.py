import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsLocateModProof.gd'

PROOF_KEYS = [
    'locate_mod_found_enabled_name_passthrough',
    'locate_mod_null_when_not_found',
    'locate_mod_empty_name_passthrough',
    'locate_mod_returns_one_key_envelope',
    'locate_mod_result_has_mod_key',
    'locate_mod_deterministic',
    'locate_mod_stateless_across_calls',
    'locate_mod_distinct_names_distinct_results',
]

EXPECTED_EXPRS = [
    '    public LoadedMod locateMod(String name){',
    '        return mods.find(mod -> mod.enabled() && mod.name.equals(name));',
    'public class Mods implements Loadable{',
]


class C08ModsLocateModTests(unittest.TestCase):
    def test_c08_mods_locate_mod_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mods.locateMod(String) (Mods.java:610-612) is one of the
        # eight bundled methods of N2618 (batch
        # C8-28 SLOT-A3, Tier A). Frame: the GD
        # function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Mods.locateMod(String)',
            ledger['N2618']['java_method'],
        )
        for symbol_name in [
                'source_mods_locate_mod_state_input.found_name',
                'source_mods_locate_mod_state_result.mod',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2618']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mods_locate_mod_state',
            ledger['N2618']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModsLocateModProof',
            ledger['N2618']['runtime_proof'],
        )
        for name in [
                'test_c08_mods_locate_mod_registration',
                'test_all_c08_mods_locate_mod_input_evidence_is_exact',
                'test_mods_locate_mod_state',
                'test_reference_graph_and_actual_c08_mods_locate_mod',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2618']['tests'])
        for symbol_name in [
                'source_mods_locate_mod_state_input.found_name',
                'source_mods_locate_mod_state_result.mod',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_locate_mod_state'))
        self.assertTrue(ledger['N2618']['deferred_exprs'])

    def test_all_c08_mods_locate_mod_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_mods_locate_mod_state_input.found_name',
                'source_mods_locate_mod_state_result.mod',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_locate_mod_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2618']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_locate_mod_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # Mods.locateMod(String) (Mods.java:610-612):
        # the GD function follows the frame of the
        # C8-26 SLOT-A8 draft: precomputed values
        # in, result envelope out. Function order in
        # the GD file follows the Java order.
        self.assertIn('static func source_mods_locate_mod_state(found_name: Variant) -> Dictionary:', gd_state)
        self.assertIn('return {"mod": found_name}', gd_state)
        self.assertLess(gd_state.index('static func source_mods_skip_mod_loading_state('), gd_state.index('static func source_mods_locate_mod_state('))
        self.assertLess(gd_state.index('static func source_mods_locate_mod_state('), gd_state.index('static func source_mods_has_content_errors_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_locate_mod(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsLocateModProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LOCATE_MOD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
