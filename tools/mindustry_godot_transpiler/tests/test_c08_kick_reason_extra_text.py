import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08KickReasonExtraTextProof.gd'

PROOF_KEYS = [
    "extra_text_present",
    "extra_text_null",
    "extra_text_banned",
    "extra_text_server_restarting",
    "extra_text_returns_string_or_null",
    "extra_text_result_has_key",
    "extra_text_result_size_one",
    "extra_text_null_is_nil"
]

EXPECTED_EXPRS = [
    "        public String extraText(){",
    "            return Core.bundle.getOrNull(\"server.kicked.\" + name() + \".text\");",
    "    public enum KickReason{"
]

INPUT_SYMBOLS = [
    "source_kick_reason_extra_text_state_input.reason_name",
    "source_kick_reason_extra_text_state_input.localized_or_null",
    "source_kick_reason_extra_text_state_result.extra_text"
]


class C08KickReasonExtraTextTests(unittest.TestCase):
    def test_c08_kick_reason_extra_text_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Packets.KickReason.extraText() (core/src/mindustry/net/Packets.java) is one of the ten
        # bundled methods of N2630 (C8-28 SLOT-A12, Tier A,
        # draft section 4 -- the whole net singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2630 ports Packets.KickReason.toString() + Packets.KickReason.extraText() + NetConnection.isConnected() + Administration.debug() + ArcNetProvider.ArcConnection.isConnected() + BeControl.active() + BeControl.isUpdateAvailable() + ServerGroup.hidden() + ServerGroup.favorite() + ServerGroup.key()):
        #         public String extraText(){
#             return Core.bundle.getOrNull("server.kicked." + name() + ".text");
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
            'Packets.KickReason.extraText()',
            ledger['N2630']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2630']['source_symbols'])
        self.assertIn(
            'SourceNetState.source_kick_reason_extra_text_state',
            ledger['N2630']['godot_owner'],
        )
        self.assertIn(
            '/root/C08KickReasonExtraTextProof',
            ledger['N2630']['runtime_proof'],
        )
        for name in [
        "test_c08_kick_reason_extra_text_registration",
        "test_all_c08_kick_reason_extra_text_input_evidence_is_exact",
        "test_kick_reason_extra_text_state",
        "test_reference_graph_and_actual_c08_kick_reason_extra_text"
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2630']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_kick_reason_extra_text_state'))
        self.assertTrue(ledger['N2630']['deferred_exprs'])

    def test_all_c08_kick_reason_extra_text_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_kick_reason_extra_text_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Packets.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2630']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_kick_reason_extra_text_state(self):
        state = NET_STATE.read_text(encoding='utf-8')
        # Packets.KickReason.extraText() (core/src/mindustry/net/Packets.java)
        # getOrNull returns null when the ".text" key is absent, so the frame value is Variant.
        for line in [
        "static func source_kick_reason_extra_text_state(reason_name: String, localized_or_null: Variant) -> Dictionary:",
        "return {\"extra_text\": localized_or_null}"
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: Packets.KickReason.extraText() sits after static func source_kick_reason_to_string_state(
        # and before static func source_net_client_is_connecting_state(.
        self.assertLess(
            state.index('static func source_kick_reason_to_string_state('),
            state.index('static func source_kick_reason_extra_text_state(reason_name: String, localized_or_null: Variant) -> Dictionary:'),
        )
        self.assertLess(
            state.index('static func source_kick_reason_extra_text_state(reason_name: String, localized_or_null: Variant) -> Dictionary:'),
            state.index('static func source_net_client_is_connecting_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_kick_reason_extra_text(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08KickReasonExtraTextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_KICK_REASON_EXTRA_TEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
