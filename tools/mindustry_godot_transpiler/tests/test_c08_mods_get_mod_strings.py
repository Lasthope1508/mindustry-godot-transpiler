import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsGetModStringsProof.gd'

PROOF_KEYS = [
    'mod_strings_filters_hidden_and_disabled',
    'mod_strings_format_name_colon_version',
    'mod_strings_preserves_order',
    'mod_strings_empty_when_none_qualify',
    'mod_strings_empty_input_gives_empty',
    'mod_strings_returns_one_key_envelope',
    'mod_strings_deterministic',
    'mod_strings_stateless_across_calls',
]

EXPECTED_EXPRS = [
    '    public Seq<String> getModStrings(){',
    '        return mods.select(l -> !l.meta.hidden && l.enabled()).map(l -> l.name + ":" + l.meta.version);',
    'public class Mods implements Loadable{',
]


class C08ModsGetModStringsTests(unittest.TestCase):
    def test_c08_mods_get_mod_strings_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mods.getModStrings() (Mods.java:990-991) is
        # one of the four bundled methods of N2615
        # (batch C8-27 SLOT-B1, Tier B). Frame: the
        # GD function receives the precomputed mods
        # list -- no live object is called from GD.
        self.assertIn(
            'Mods.getModStrings()',
            ledger['N2615']['java_method'],
        )
        for symbol_name in [
                'source_mods_get_mod_strings_state_input.mods',
                'source_mods_get_mod_strings_state_result.mod_strings',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2615']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mods_get_mod_strings_state',
            ledger['N2615']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModsGetModStringsProof',
            ledger['N2615']['runtime_proof'],
        )
        for name in [
                'test_c08_mods_get_mod_strings_registration',
                'test_all_c08_mods_get_mod_strings_input_evidence_is_exact',
                'test_mods_get_mod_strings_state',
                'test_reference_graph_and_actual_c08_mods_get_mod_strings',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2615']['tests'])
        for symbol_name in [
                'source_mods_get_mod_strings_state_input.mods',
                'source_mods_get_mod_strings_state_result.mod_strings',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_mod_strings_state'))
        self.assertTrue(ledger['N2615']['deferred_exprs'])

    def test_all_c08_mods_get_mod_strings_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_mods_get_mod_strings_state_input.mods',
                'source_mods_get_mod_strings_state_result.mod_strings',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_mod_strings_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2615']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_get_mod_strings_state(self):
        gd_state = MODS_STATE.read_text(encoding='utf-8')
        # Mods.getModStrings() (Mods.java:990-991):
        # the GD function follows the frame of the
        # C8-27 SLOT-B1 draft: precomputed mods list
        # in, result envelope out. Function order in
        # the GD file follows the Java order
        # (getModStrings 990 precedes isSupported
        # 1323).
        self.assertIn('static func source_mods_get_mod_strings_state(mods: Array) -> Dictionary:', gd_state)
        self.assertIn('mod_strings.append(entry["name"] + ":" + entry["version"])', gd_state)
        self.assertIn('return {"mod_strings": mod_strings}', gd_state)
        self.assertLess(gd_state.index('static func source_mods_get_mod_strings_state'), gd_state.index('static func source_loaded_mod_is_supported_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_get_mod_strings(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsGetModStringsProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_GET_MOD_STRINGS_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
