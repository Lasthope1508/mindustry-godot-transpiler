import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsListProof.gd'

PROOF_KEYS = [
    'list_passthrough_preserves_order',
    'list_passthrough_empty',
    'list_returns_same_array',
    'list_returns_one_key_envelope',
    'list_result_has_mods_key',
    'list_deterministic',
    'list_stateless_across_calls',
    'list_distinct_inputs_distinct_outputs',
]

EXPECTED_EXPRS = [
    '    public Seq<LoadedMod> list(){',
    '        return mods;',
    'public class Mods implements Loadable{',
]


class C08ModsListTests(unittest.TestCase):
    def test_c08_mods_list_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mods.list() (Mods.java:1018-1020) is one of the
        # eight bundled methods of N2618 (batch
        # C8-28 SLOT-A3, Tier A). Frame: the GD
        # function receives precomputed field /
        # resolved values -- no live object, stream
        # or strategy is called from GD.
        self.assertIn(
            'Mods.list()',
            ledger['N2618']['java_method'],
        )
        for symbol_name in [
                'source_mods_list_state_input.mods',
                'source_mods_list_state_result.mods',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2618']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mods_list_state',
            ledger['N2618']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModsListProof',
            ledger['N2618']['runtime_proof'],
        )
        for name in [
                'test_c08_mods_list_registration',
                'test_all_c08_mods_list_input_evidence_is_exact',
                'test_mods_list_state',
                'test_reference_graph_and_actual_c08_mods_list',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2618']['tests'])
        for symbol_name in [
                'source_mods_list_state_input.mods',
                'source_mods_list_state_result.mods',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_list_state'))
        self.assertTrue(ledger['N2618']['deferred_exprs'])

    def test_all_c08_mods_list_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_mods_list_state_input.mods',
                'source_mods_list_state_result.mods',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_list_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2618']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_list_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # Mods.list() (Mods.java:1018-1020):
        # the GD function follows the frame of the
        # C8-26 SLOT-A8 draft: precomputed values
        # in, result envelope out. Function order in
        # the GD file follows the Java order.
        self.assertIn('static func source_mods_list_state(mods: Array) -> Dictionary:', gd_state)
        self.assertIn('return {"mods": mods}', gd_state)
        self.assertLess(gd_state.index('static func source_mods_get_mod_strings_state('), gd_state.index('static func source_mods_list_state('))
        self.assertLess(gd_state.index('static func source_mods_list_state('), gd_state.index('static func source_loaded_mod_is_supported_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_list(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsListProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_LIST_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
