import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08KickReasonToStringProof.gd'

PROOF_KEYS = [
    "to_string_kick",
    "to_string_client_outdated",
    "to_string_banned",
    "to_string_gameover",
    "to_string_server_restarting",
    "to_string_returns_string",
    "to_string_result_has_key",
    "to_string_result_size_one"
]

EXPECTED_EXPRS = [
    "        public String toString(){",
    "            return Core.bundle.get(\"server.kicked.\" + name());",
    "    public enum KickReason{"
]

INPUT_SYMBOLS = [
    "source_kick_reason_to_string_state_input.reason_name",
    "source_kick_reason_to_string_state_input.localized",
    "source_kick_reason_to_string_state_result.to_string"
]


class C08KickReasonToStringTests(unittest.TestCase):
    def test_c08_kick_reason_to_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # Packets.KickReason.toString() (core/src/mindustry/net/Packets.java) is one of the ten
        # bundled methods of N2630 (C8-28 SLOT-A12, Tier A,
        # draft section 4 -- the whole net singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2630 ports Packets.KickReason.toString() + Packets.KickReason.extraText() + NetConnection.isConnected() + Administration.debug() + ArcNetProvider.ArcConnection.isConnected() + BeControl.active() + BeControl.isUpdateAvailable() + ServerGroup.hidden() + ServerGroup.favorite() + ServerGroup.key()):
        #         public String toString(){
#             return Core.bundle.get("server.kicked." + name());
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
            'Packets.KickReason.toString()',
            ledger['N2630']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2630']['source_symbols'])
        self.assertIn(
            'SourceNetState.source_kick_reason_to_string_state',
            ledger['N2630']['godot_owner'],
        )
        self.assertIn(
            '/root/C08KickReasonToStringProof',
            ledger['N2630']['runtime_proof'],
        )
        for name in [
        "test_c08_kick_reason_to_string_registration",
        "test_all_c08_kick_reason_to_string_input_evidence_is_exact",
        "test_kick_reason_to_string_state",
        "test_reference_graph_and_actual_c08_kick_reason_to_string"
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2630']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_kick_reason_to_string_state'))
        self.assertTrue(ledger['N2630']['deferred_exprs'])

    def test_all_c08_kick_reason_to_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_kick_reason_to_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Packets.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2630']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_kick_reason_to_string_state(self):
        state = NET_STATE.read_text(encoding='utf-8')
        # Packets.KickReason.toString() (core/src/mindustry/net/Packets.java)
        # Bundle lookup, precomputed by the frame as localized; the enum name itself (reason_name) only selects which bundle key was read.
        for line in [
        "static func source_kick_reason_to_string_state(reason_name: String, localized: String) -> Dictionary:",
        "return {\"to_string\": localized}"
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: Packets.KickReason.toString() sits after static func source_stream_builder_is_done_state(
        # and before static func source_kick_reason_extra_text_state(.
        self.assertLess(
            state.index('static func source_stream_builder_is_done_state('),
            state.index('static func source_kick_reason_to_string_state(reason_name: String, localized: String) -> Dictionary:'),
        )
        self.assertLess(
            state.index('static func source_kick_reason_to_string_state(reason_name: String, localized: String) -> Dictionary:'),
            state.index('static func source_kick_reason_extra_text_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_kick_reason_to_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08KickReasonToStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_KICK_REASON_TO_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
