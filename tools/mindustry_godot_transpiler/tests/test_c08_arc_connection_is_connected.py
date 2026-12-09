import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08ArcConnectionIsConnectedProof.gd'

PROOF_KEYS = [
    "arc_connection_is_connected_true",
    "arc_connection_is_connected_false",
    "arc_connection_is_connected_returns_bool",
    "arc_connection_is_connected_is_bool_not_int",
    "arc_connection_is_connected_result_has_key",
    "arc_connection_is_connected_result_size_one",
    "arc_connection_is_connected_deterministic",
    "arc_connection_is_connected_not_null"
]

EXPECTED_EXPRS = [
    "        public boolean isConnected(){",
    "            return connection.isConnected();",
    "    class ArcConnection extends NetConnection{"
]

INPUT_SYMBOLS = [
    "source_arc_connection_is_connected_state_input.connected",
    "source_arc_connection_is_connected_state_result.is_connected"
]


class C08ArcConnectionIsConnectedTests(unittest.TestCase):
    def test_c08_arc_connection_is_connected_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # ArcNetProvider.ArcConnection.isConnected() (core/src/mindustry/net/ArcNetProvider.java) is one of the ten
        # bundled methods of N2630 (C8-28 SLOT-A12, Tier A,
        # draft section 4 -- the whole net singles bundle
        # bundles into one slice number: same frame style,
        # canonical-only java_source; N2630 ports Packets.KickReason.toString() + Packets.KickReason.extraText() + NetConnection.isConnected() + Administration.debug() + ArcNetProvider.ArcConnection.isConnected() + BeControl.active() + BeControl.isUpdateAvailable() + ServerGroup.hidden() + ServerGroup.favorite() + ServerGroup.key()):
        #         public boolean isConnected(){
#             return connection.isConnected();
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
            'ArcNetProvider.ArcConnection.isConnected()',
            ledger['N2630']['java_method'],
        )
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2630']['source_symbols'])
        self.assertIn(
            'SourceNetState.source_arc_connection_is_connected_state',
            ledger['N2630']['godot_owner'],
        )
        self.assertIn(
            '/root/C08ArcConnectionIsConnectedProof',
            ledger['N2630']['runtime_proof'],
        )
        for name in [
        "test_c08_arc_connection_is_connected_registration",
        "test_all_c08_arc_connection_is_connected_input_evidence_is_exact",
        "test_arc_connection_is_connected_state",
        "test_reference_graph_and_actual_c08_arc_connection_is_connected"
]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2630']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_connection_is_connected_state'))
        self.assertTrue(ledger['N2630']['deferred_exprs'])

    def test_all_c08_arc_connection_is_connected_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_arc_connection_is_connected_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/ArcNetProvider.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2630']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_arc_connection_is_connected_state(self):
        state = NET_STATE.read_text(encoding='utf-8')
        # ArcNetProvider.ArcConnection.isConnected() (core/src/mindustry/net/ArcNetProvider.java)
        # An override of the NetConnection base method: the frame supplies the arc connection's already-read connected flag.
        for line in [
        "static func source_arc_connection_is_connected_state(connected: bool) -> Dictionary:",
        "return {\"is_connected\": connected}"
]:
            with self.subTest(line=line):
                self.assertIn(line, state)
        # Placement: ArcNetProvider.ArcConnection.isConnected() sits after static func source_net_connection_is_connected_state(
        # and before static func source_be_control_active_state(.
        self.assertLess(
            state.index('static func source_net_connection_is_connected_state('),
            state.index('static func source_arc_connection_is_connected_state(connected: bool) -> Dictionary:'),
        )
        self.assertLess(
            state.index('static func source_arc_connection_is_connected_state(connected: bool) -> Dictionary:'),
            state.index('static func source_be_control_active_state('),
        )
        # The proof drives the pure function with
        # synthetic frames (no live tick, no game
        # state).
        proof = PROOF.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_arc_connection_is_connected(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08ArcConnectionIsConnectedProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_ARC_CONNECTION_IS_CONNECTED_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
