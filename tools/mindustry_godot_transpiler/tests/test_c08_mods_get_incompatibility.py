import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
MODS_STATE = ROOT / 'godot-mindustry/src/game/SourceModsState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ModsGetIncompatibilityProof.gd'

PROOF_KEYS = ['incompatibility_removes_out_mods', 'incompatibility_keeps_other_mods', 'incompatibility_empty_out_keeps_all', 'incompatibility_all_in_out_gives_empty', 'incompatibility_duplicate_mod_in_out', 'incompatibility_out_copy_not_mutated', 'incompatibility_returns_one_key_envelope', 'incompatibility_deterministic']

EXPECTED_EXPRS = ['    public Seq<String> getIncompatibility(Seq<String> out){', '        Seq<String> mods = getModStrings();', '        Seq<String> result = mods.copy();', '        for(String mod : mods){', '            if(out.remove(mod)){', '                result.remove(mod);', '            }', '        }', '        return result;', 'public class Mods implements Loadable{']


class C08ModsGetIncompatibilityTests(unittest.TestCase):
    def test_c08_mods_get_incompatibility_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Mods.getIncompatibility(Seq)
        # (Mods.java:1007-1016) is one of the five
        # bundled schematics/mod methods of N2659
        # (batch C8-36 SLOT-B8, Tier B,
        # canonical-only). Pure Seq set-difference
        # on precomputed mod strings; mutates its
        # out arg -- frame takes a copy.
        self.assertIn(
            'Mods.getIncompatibility(Seq)',
            ledger['N2659']['java_method'],
        )
        for symbol_name in ['source_mods_get_incompatibility_state_input.mods', 'source_mods_get_incompatibility_state_input.out', 'source_mods_get_incompatibility_state_result.incompatible']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2659']['source_symbols'],
                )
        self.assertIn(
            'SourceModsState.source_mods_get_incompatibility_state',
            ledger['N2659']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ModsGetIncompatibilityProof',
            ledger['N2659']['runtime_proof'],
        )
        for name in ['test_c08_mods_get_incompatibility_registration', 'test_all_c08_mods_get_incompatibility_input_evidence_is_exact', 'test_mods_get_incompatibility_state', 'test_reference_graph_and_actual_c08_mods_get_incompatibility']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2659']['tests'])
        for symbol_name in ['source_mods_get_incompatibility_state_input.mods', 'source_mods_get_incompatibility_state_input.out', 'source_mods_get_incompatibility_state_result.incompatible']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_incompatibility_state'))
        self.assertTrue(ledger['N2659']['deferred_exprs'])

    def test_all_c08_mods_get_incompatibility_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_mods_get_incompatibility_state_input.mods', 'source_mods_get_incompatibility_state_input.out', 'source_mods_get_incompatibility_state_result.incompatible']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceModsState.source_mods_get_incompatibility_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/mod/Mods.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2659']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_mods_get_incompatibility_state(self):
        mods_state = MODS_STATE.read_text(encoding='utf-8')
        # Mods.getIncompatibility(Seq)
        # (Mods.java:1007-1016): result starts as a
        # copy of getModStrings(); every mod also
        # present in out is removed from result
        # (and from the frame copy of out). After
        # getModStrings (Java 990), before list
        # (Java 1018) in Java order.
        for line in ['static func source_mods_get_incompatibility_state(mods: Array, out: Array) -> Dictionary:', 'return {"incompatible": result}']:
            with self.subTest(line=line):
                self.assertIn(line, mods_state)
        # Placement: getModStrings < getIncompatibility < list.
        self.assertLess(
            mods_state.index('static func source_mods_get_mod_strings_state('),
            mods_state.index('static func source_mods_get_incompatibility_state('),
        )
        self.assertLess(
            mods_state.index('static func source_mods_get_incompatibility_state('),
            mods_state.index('static func source_mods_list_state('),
        )
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_mods_get_incompatibility(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ModsGetIncompatibilityProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MODS_GET_INCOMPATIBILITY_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
