import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08CrashHandlerGetModCauseProof.gd'

PROOF_KEYS = [
    'get_mod_cause_returns_null_when_no_mods',
    'get_mod_cause_returns_matching_mod',
    'get_mod_cause_skips_system_classes',
    'get_mod_cause_js_file_match',
    'get_mod_cause_returns_null_when_no_match',
    'get_mod_cause_returns_first_matching_mod',
    'get_mod_cause_envelope_keys_exact',
    'get_mod_cause_deterministic',
]

EXPECTED_EXPRS = [
    '    public static @Nullable LoadedMod getModCause(Throwable e){',
    '        if(Vars.mods == null) return null;',
    '            for(var element : e.getStackTrace()){',
    '                String name = element.getClassName();',
    '                if(!name.matches("(mindustry|arc|java|javax|sun|jdk)\\\\..*")){',
    '                    for(var mod : mods.list()){',
    '                        if(mod.meta.main != null && getMatches(mod.meta.main, name) > 0){',
    '                            return mod;',
    '        return null;',
    'public class CrashHandler{',
]


class C08CrashHandlerGetModCauseTests(unittest.TestCase):
    def test_c08_crash_handler_get_mod_cause_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # CrashHandler.getModCause(Throwable) (CrashHandler.java:120-137) is
        # the first of the five bundled methods of N2661
        # (batch C8-37 SLOT-B10, Tier B). Frame: the
        # GD function receives precomputed values --
        # no live object, stream or strategy is
        # called from GD.
        self.assertIn(
            'CrashHandler.getModCause(Throwable)',
            ledger['N2661']['java_method'],
        )
        for symbol_name in [
                'source_crash_handler_get_mod_cause_state_input.mods_present',
                'source_crash_handler_get_mod_cause_state_input.stack_trace',
                'source_crash_handler_get_mod_cause_state_input.mods',
                'source_crash_handler_get_mod_cause_state_result.mod',
            ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2661']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_crash_handler_get_mod_cause_state',
            ledger['N2661']['godot_owner'],
        )
        self.assertIn(
            '/root/C08CrashHandlerGetModCauseProof',
            ledger['N2661']['runtime_proof'],
        )
        for name in [
                'test_c08_crash_handler_get_mod_cause_registration',
                'test_all_c08_crash_handler_get_mod_cause_input_evidence_is_exact',
                'test_crash_handler_get_mod_cause_state',
                'test_reference_graph_and_actual_c08_crash_handler_get_mod_cause',
            ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2661']['tests'])
        for symbol_name in [
                'source_crash_handler_get_mod_cause_state_input.mods_present',
                'source_crash_handler_get_mod_cause_state_input.stack_trace',
                'source_crash_handler_get_mod_cause_state_input.mods',
                'source_crash_handler_get_mod_cause_state_result.mod',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_crash_handler_get_mod_cause_state'))
        self.assertTrue(ledger['N2661']['deferred_exprs'])

    def test_all_c08_crash_handler_get_mod_cause_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
                'source_crash_handler_get_mod_cause_state_input.mods_present',
                'source_crash_handler_get_mod_cause_state_input.stack_trace',
                'source_crash_handler_get_mod_cause_state_input.mods',
                'source_crash_handler_get_mod_cause_state_result.mod',
            ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_crash_handler_get_mod_cause_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/CrashHandler.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2661']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_crash_handler_get_mod_cause_state(self):
        gd_state = NET_STATE.read_text(encoding='utf-8')
        # CrashHandler.getModCause(Throwable) (CrashHandler.java:120-137):
        # the GD function follows the frame of the
        # C8-30 SLOT-B10 draft: precomputed values
        # in, result envelope out. Function order
        # in the GD file follows the Java order.
        self.assertIn('static func source_crash_handler_get_mod_cause_state(mods_present: bool, stack_trace: Array, mods: Array) -> Dictionary:', gd_state)
        self.assertIn('return {"mod": null}', gd_state)
        self.assertLess(gd_state.index('static func source_network_io_read_string_state('), gd_state.index('static func source_crash_handler_get_mod_cause_state('))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_crash_handler_get_mod_cause(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08CrashHandlerGetModCauseProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_CRASH_HANDLER_GET_MOD_CAUSE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
