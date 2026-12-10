import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CrashHandlerGetMatchesProof.gd'

PROOF_KEYS = [
    'get_matches_counts_common_segments',
    'get_matches_returns_first_mismatch_index',
    'get_matches_ignores_common_prefixes',
    'get_matches_both_empty_is_one',
    'get_matches_empty_vs_nonempty_is_zero',
    'get_matches_trailing_dot_same_as_plain',
    'get_matches_envelope_keys_exact',
    'get_matches_deterministic',
]

EXPECTED_EXPRS = [
    '    private static int getMatches(String name1, String name2){',
    '        String[] arr1 = name1.split("\\\\."), arr2 = name2.split("\\\\.");',
    '        int matches = 0;',
    '        for(int i = 0; i < Math.min(arr1.length, arr2.length); i++){',
    '            if(!arr1[i].equals(arr2[i])){',
    '                return i;',
    '            }else if(!arr1[i].matches("net|org|com|io")){ //ignore common domain prefixes, as that\'s usually not enough to call something a "match"',
    '                matches ++;',
    '        return matches;',
    'public class CrashHandler{',
]


class C08CrashHandlerGetMatchesTests(unittest.TestCase):
    def test_c08_crash_handler_get_matches_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # CrashHandler.getMatches(String, String) (CrashHandler.java:139-151)
        # is the second of the five bundled methods of N2661
        # (batch C8-37 SLOT-B10, Tier B). Frame: the
        # GD function receives the two precomputed
        # strings -- no live object is called from GD.
        self.assertIn(
            'CrashHandler.getMatches(String, String)',
            ledger['N2661']['java_method'],
        )
        for symbol_name in [
                'source_crash_handler_get_matches_state_input.name1',
                'source_crash_handler_get_matches_state_input.name2',
                'source_crash_handler_get_matches_state_result.matches',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2661']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_crash_handler_get_matches_state',
            ledger['N2661']['godot_owner'],
        )
        self.assertIn(
            '/root/C08CrashHandlerGetMatchesProof',
            ledger['N2661']['runtime_proof'],
        )
        for name in [
                'test_c08_crash_handler_get_matches_registration',
                'test_all_c08_crash_handler_get_matches_input_evidence_is_exact',
                'test_crash_handler_get_matches_state',
                'test_reference_graph_and_actual_c08_crash_handler_get_matches',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2661']['tests'])
        for symbol_name in [
                'source_crash_handler_get_matches_state_input.name1',
                'source_crash_handler_get_matches_state_input.name2',
                'source_crash_handler_get_matches_state_result.matches',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_crash_handler_get_matches_state'))
        self.assertTrue(ledger['N2661']['deferred_exprs'])

    def test_all_c08_crash_handler_get_matches_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_crash_handler_get_matches_state_input.name1',
                'source_crash_handler_get_matches_state_input.name2',
                'source_crash_handler_get_matches_state_result.matches',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_crash_handler_get_matches_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/CrashHandler.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2661']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_crash_handler_get_matches_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # CrashHandler.getMatches(String, String) (CrashHandler.java:139-151):
        # the GD function follows the frame of the
        # C8-30 SLOT-B10 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_crash_handler_get_matches_state(name1: String, name2: String) -> Dictionary:', gd_state)
        self.assertIn('return {"matches": i}', gd_state)
        self.assertIn('return {"matches": matches}', gd_state)
        self.assertLess(gd_state.index('static func source_crash_handler_get_mod_cause_state('), gd_state.index('static func source_crash_handler_get_matches_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_crash_handler_get_matches(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CrashHandlerGetMatchesProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CRASH_HANDLER_GET_MATCHES_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
