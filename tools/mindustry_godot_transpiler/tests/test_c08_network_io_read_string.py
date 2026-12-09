import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
NET_STATE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08NetworkIOReadStringProof.gd'

PROOF_KEYS = ['string_zero_length_is_empty', 'string_bytes_decode', 'string_is_variant', 'string_returns_one_key_envelope', 'string_result_has_string_key', 'string_deterministic', 'string_stateless_across_calls', 'string_long_unsigned_length']

EXPECTED_EXPRS = ['    private static String readString(ByteBuffer buffer){', '        short length = (short)(buffer.get() & 0xff);', '        byte[] bytes = new byte[length];', '        buffer.get(bytes);', '        return new String(bytes, charset);', 'public class NetworkIO{']


class C08NetworkIoReadStringTests(unittest.TestCase):
    def test_c08_network_io_read_string_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # NetworkIO.readString(ByteBuffer) (NetworkIO.java:223-228)
        # is one of the four bundled io misc decodes of
        # N2655 (batch C8-35 SLOT-B4, Tier B).
        # Frame: the GD function receives the already-read
        # unsigned-byte length and the length bytes the
        # ByteBuffer would have produced, already read --
        # there is no stream in GD. The bytes decode as
        # UTF-8 (Vars.charset is UTF-8, Vars.java:75).
        # NOT a twin of TypeIO.readString(ByteBuffer)
        # (N2652): different length semantics (unsigned
        # byte vs short) and a different class/file -- the
        # decl+return pair is 0-hit (private + param name
        # `buffer` vs public + `read`).
        self.assertIn(
            'NetworkIO.readString(ByteBuffer)',
            ledger['N2655']['java_method'],
        )
        for symbol_name in ['source_network_io_read_string_state_input.length', 'source_network_io_read_string_state_input.bytes', 'source_network_io_read_string_state_result.string']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2655']['source_symbols'],
                )
        self.assertIn(
            'SourceNetState.source_network_io_read_string_state',
            ledger['N2655']['godot_owner'],
        )
        self.assertIn(
            '/root/C08NetworkIOReadStringProof',
            ledger['N2655']['runtime_proof'],
        )
        for name in ['test_c08_network_io_read_string_registration', 'test_all_c08_network_io_read_string_input_evidence_is_exact', 'test_network_io_read_string_state', 'test_reference_graph_and_actual_c08_network_io_read_string']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2655']['tests'])
        for symbol_name in ['source_network_io_read_string_state_input.length', 'source_network_io_read_string_state_input.bytes', 'source_network_io_read_string_state_result.string']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_network_io_read_string_state'))
        self.assertTrue(ledger['N2655']['deferred_exprs'])

    def test_all_c08_network_io_read_string_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_network_io_read_string_state_input.length', 'source_network_io_read_string_state_input.bytes', 'source_network_io_read_string_state_result.string']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_network_io_read_string_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/NetworkIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2655']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_network_io_read_string_state(self):
        net_state = NET_STATE.read_text(encoding='utf-8')
        # NetworkIO.readString(ByteBuffer) (NetworkIO.java:223-228):
        # the GD function follows the frame of the
        # C8-30 SLOT-B4 draft: precomputed read values
        # in, result envelope out. This is the first
        # NetworkIO function in the net home
        # (SourceNetState.gd holds no other NetworkIO
        # function yet), so it sits after the last
        # SteamAdmin function (isAdmin) at the end of
        # the file.
        self.assertIn('static func source_network_io_read_string_state(length: int, bytes: PackedByteArray) -> Dictionary:', net_state)
        self.assertIn('return {"string": bytes.get_string_from_utf8()}', net_state)
        self.assertLess(net_state.index('static func source_steam_admin_is_admin_state'), net_state.index('static func source_network_io_read_string_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_network_io_read_string(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08NetworkIOReadStringProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_NETWORK_IO_READ_STRING_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
