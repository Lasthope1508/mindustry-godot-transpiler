import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
ADMIN_STATE = ROOT / 'godot-mindustry/src/game/SourceAdministrationState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08AdministrationDebugProof.gd'

PROOF_KEYS = [
    "administration_debug_true",
    "administration_debug_false",
    "administration_debug_returns_bool",
    "administration_debug_is_bool_not_int",
    "administration_debug_result_has_key",
    "administration_debug_result_size_one",
    "administration_debug_deterministic",
    "administration_debug_not_null"
]

EXPECTED_EXPRS = [
    "        private static boolean debug(){",
    "            return Config.debug.bool();",
    "    public static class Config{"
]

INPUT_SYMBOLS = [
    "source_administration_debug_state_input.debug_value",
    "source_administration_debug_state_result.debug"
]


class C08AdministrationDebugTests(unittest.TestCase):
    def test_c08_administration_debug_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Administration.debug() (core/src/mindustry/net/Administration.java) is one of the ten
        # bundled methods of N2630 (C8-28 SLOT-A12, Tier A,
        # draft section 4 -- the whole net singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2630 ports Packets.KickReason.toString() + Packets.KickReason.extraText() + NetConnection.isConnected() + Administration.debug() + ArcNetProvider.ArcConnection.isConnected() + BeControl.active() + BeControl.isUpdateAvailable() + ServerGroup.hidden() + ServerGroup.favorite() + ServerGroup.key()):
        #         private static boolean debug(){
#             return Config.debug.bool();
        # The N2630 ledger entry is shared by all ten bundled
        # methods, so this test asserts its own
        # method/symbols/proof are present in the
        # combined entry (combined java_method,
        # godot_owner and runtime_proof use the "; "
        # separator precedent of
        # N1800/N1803/N1807/N2581/N2582/N2583/N2584/
        # N2585/N2586/N2603/N2604/N2605/N2608/N2623/
        # N2624/N2625/N2626/N2627/N2628/N2629).
        self.assertIn(
            'Administration.debug()',
            ledger['N2630']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2630']['source_symbols'])
        self.assertIn(
            'SourceAdministrationState.source_administration_debug_state',
            ledger['N2630']['godot_owner'],
        )
        self.assertIn(
            '/root/C08AdministrationDebugProof',
            ledger['N2630']['runtime_proof'],
        )
        for name in [
        "test_c08_administration_debug_registration",
        "test_all_c08_administration_debug_input_evidence_is_exact",
        "test_administration_debug_state",
        "test_reference_graph_and_actual_c08_administration_debug"
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2630']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_debug_state'))
        self.assertTrue(ledger['N2630']['deferred_exprs'])

    def test_all_c08_administration_debug_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceAdministrationState.source_administration_debug_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Administration.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2630']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_administration_debug_state(self):
        state = ADMIN_STATE.read_text(encoding='utf-8')
        # Administration.debug() (core/src/mindustry/net/Administration.java)
        # Private static; Config.bool() is a settings read, the frame supplies the already resolved bool.
        for line in [
        "static func source_administration_debug_state(debug_value: bool) -> Dictionary:",
        "return {\"debug\": debug_value}"
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: Administration.debug() sits after static func source_administration_config_is_default_state(
        # and before static func _is_hex_digit(.
        self.assertLess(
            state.index('static func source_administration_config_is_default_state('),
            state.index('static func source_administration_debug_state(debug_value: bool) -> Dictionary:'),
        )
        self.assertLess(
            state.index('static func source_administration_debug_state(debug_value: bool) -> Dictionary:'),
            state.index('static func _is_hex_digit('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_administration_debug(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08AdministrationDebugProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ADMINISTRATION_DEBUG_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
