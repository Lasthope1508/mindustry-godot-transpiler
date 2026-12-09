import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOReadTraceInfoProof.gd'

PROOF_KEYS = [
    'trace_info_strings_match',
    'trace_info_modded_is_read_bool',
    'trace_info_mobile_is_read_bool',
    'trace_info_counts_match',
    'trace_info_ips_match',
    'trace_info_names_match',
    'trace_info_returns_nine_key_envelope',
    'trace_info_deterministic',
]

EXPECTED_EXPRS = [
    '    public static TraceInfo readTraceInfo(Reads read){',
    '        return new TraceInfo(readString(read), readString(read), readString(read), read.b() == 1, read.b() == 1, read.i(), read.i(), readStrings(read), readStrings(read));',
    'public class TypeIO{',
]


class C08TypeIoReadTraceInfoTests(unittest.TestCase):
    def test_c08_type_io_read_trace_info_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # TypeIO.readTraceInfo(Reads) (TypeIO.java:1221-1222) is one of
        # the thirteen bundled TypeIO read-decode
        # delegates of N2611 (batch C8-27 SLOT-A1,
        # Tier A). Frame: the GD function receives
        # the values the Java Reads stream would
        # have produced, already read -- there is
        # no stream in GD.
        self.assertIn(
            'TypeIO.readTraceInfo(Reads)',
            ledger['N2611']['java_method'],
        )
        for symbol_name in [
            'source_type_io_read_trace_info_state_input.ip',
            'source_type_io_read_trace_info_state_input.uuid',
            'source_type_io_read_trace_info_state_input.locale',
            'source_type_io_read_trace_info_state_input.modded',
            'source_type_io_read_trace_info_state_input.mobile',
            'source_type_io_read_trace_info_state_input.times_joined',
            'source_type_io_read_trace_info_state_input.times_kicked',
            'source_type_io_read_trace_info_state_input.ips',
            'source_type_io_read_trace_info_state_input.names',
            'source_type_io_read_trace_info_state_result.ip',
            'source_type_io_read_trace_info_state_result.uuid',
            'source_type_io_read_trace_info_state_result.locale',
            'source_type_io_read_trace_info_state_result.modded',
            'source_type_io_read_trace_info_state_result.mobile',
            'source_type_io_read_trace_info_state_result.times_joined',
            'source_type_io_read_trace_info_state_result.times_kicked',
            'source_type_io_read_trace_info_state_result.ips',
            'source_type_io_read_trace_info_state_result.names',
        ]:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2611']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_type_io_read_trace_info_state',
            ledger['N2611']['godot_owner'],
        )
        self.assertIn(
            '/root/C08TypeIOReadTraceInfoProof',
            ledger['N2611']['runtime_proof'],
        )
        for name in [
            'test_c08_type_io_read_trace_info_registration',
            'test_all_c08_type_io_read_trace_info_input_evidence_is_exact',
            'test_type_io_read_trace_info_state',
            'test_reference_graph_and_actual_c08_type_io_read_trace_info',
        ]:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2611']['tests'])
        for symbol_name in [
            'source_type_io_read_trace_info_state_input.ip',
            'source_type_io_read_trace_info_state_input.uuid',
            'source_type_io_read_trace_info_state_input.locale',
            'source_type_io_read_trace_info_state_input.modded',
            'source_type_io_read_trace_info_state_input.mobile',
            'source_type_io_read_trace_info_state_input.times_joined',
            'source_type_io_read_trace_info_state_input.times_kicked',
            'source_type_io_read_trace_info_state_input.ips',
            'source_type_io_read_trace_info_state_input.names',
            'source_type_io_read_trace_info_state_result.ip',
            'source_type_io_read_trace_info_state_result.uuid',
            'source_type_io_read_trace_info_state_result.locale',
            'source_type_io_read_trace_info_state_result.modded',
            'source_type_io_read_trace_info_state_result.mobile',
            'source_type_io_read_trace_info_state_result.times_joined',
            'source_type_io_read_trace_info_state_result.times_kicked',
            'source_type_io_read_trace_info_state_result.ips',
            'source_type_io_read_trace_info_state_result.names',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_trace_info_state'))
        self.assertTrue(ledger['N2611']['deferred_exprs'])

    def test_all_c08_type_io_read_trace_info_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in [
            'source_type_io_read_trace_info_state_input.ip',
            'source_type_io_read_trace_info_state_input.uuid',
            'source_type_io_read_trace_info_state_input.locale',
            'source_type_io_read_trace_info_state_input.modded',
            'source_type_io_read_trace_info_state_input.mobile',
            'source_type_io_read_trace_info_state_input.times_joined',
            'source_type_io_read_trace_info_state_input.times_kicked',
            'source_type_io_read_trace_info_state_input.ips',
            'source_type_io_read_trace_info_state_input.names',
            'source_type_io_read_trace_info_state_result.ip',
            'source_type_io_read_trace_info_state_result.uuid',
            'source_type_io_read_trace_info_state_result.locale',
            'source_type_io_read_trace_info_state_result.modded',
            'source_type_io_read_trace_info_state_result.mobile',
            'source_type_io_read_trace_info_state_result.times_joined',
            'source_type_io_read_trace_info_state_result.times_kicked',
            'source_type_io_read_trace_info_state_result.ips',
            'source_type_io_read_trace_info_state_result.names',
        ]:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_read_trace_info_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2611']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_read_trace_info_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # TypeIO.readTraceInfo(Reads) (TypeIO.java:1221-1222):
        # the GD function follows the frame of the
        # C8-27 SLOT-A1 draft: precomputed read
        # values in, result envelope out. Function
        # order in the GD file follows the Java
        # order (909 -> 1221).
        self.assertIn('static func source_type_io_read_trace_info_state(ip: String, uuid: String, locale: String, modded: bool, mobile: bool, times_joined: int, times_kicked: int, ips: Array, names: Array) -> Dictionary:', type_io_state)
        self.assertIn('return {"ip": ip, "uuid": uuid, "locale": locale, "modded": modded, "mobile": mobile, "times_joined": times_joined, "times_kicked": times_kicked, "ips": ips, "names": names}', type_io_state)
        self.assertLess(type_io_state.index('static func source_type_io_read_sound_state'), type_io_state.index('static func source_type_io_read_trace_info_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_read_trace_info(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOReadTraceInfoProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_READ_TRACE_INFO_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
