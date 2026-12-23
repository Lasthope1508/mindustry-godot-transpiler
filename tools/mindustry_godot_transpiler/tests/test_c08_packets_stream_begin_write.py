import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08PacketsStreamBeginWriteProof.gd'

PROOF_KEYS = ['ops_order', 'type_byte_wrap', 'negative_id_total', 'zero_fields', 'large_values', 'ops_fresh_each_call', 'type_127_kept', 'type_128_wraps']

EXPECTED_EXPRS = ['        public void write(Writes buffer){', '            buffer.i(id);', '            buffer.i(total);', '            buffer.b(type);']

INPUT_SYMBOLS = ['source_packets_stream_begin_write_state_input.id', 'source_packets_stream_begin_write_state_input.total', 'source_packets_stream_begin_write_state_input.type', 'source_packets_stream_begin_write_state_result.ops', 'source_packets_stream_begin_write_state_result.id', 'source_packets_stream_begin_write_state_result.total', 'source_packets_stream_begin_write_state_result.type']


class C08PacketsStreamBeginWriteTests(unittest.TestCase):
    def test_c08_packets_stream_begin_write_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Packets.StreamBegin.write(Writes)', ledger['N2889']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2889']['source_symbols'])
        self.assertIn('SourceNetState.source_packets_stream_begin_write_state', ledger['N2889']['godot_owner'])
        self.assertIn('/root/C08PacketsStreamBeginWriteProof', ledger['N2889']['runtime_proof'])
        for name in ['test_c08_packets_stream_begin_write_registration', 'test_all_c08_packets_stream_begin_write_input_evidence_is_exact', 'test_packets_stream_begin_write_state', 'test_reference_graph_and_actual_c08_packets_stream_begin_write']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2889']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_packets_stream_begin_write_state'))
        self.assertTrue(ledger['N2889']['deferred_exprs'])

    def test_all_c08_packets_stream_begin_write_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_packets_stream_begin_write_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Packets.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2889']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_packets_stream_begin_write_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_packets_stream_begin_write_state(', state)
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_packets_stream_begin_write(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08PacketsStreamBeginWriteProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_PACKETS_STREAM_BEGIN_WRITE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
