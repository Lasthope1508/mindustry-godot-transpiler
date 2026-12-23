import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StreamableIncrementalStreamReadSingleProof.gd'

PROOF_KEYS = ['byte_unsigned_0x80', 'delegate_takes_next_chunk', 'eof_finished_minus_one_single_unchanged', 'closed_throws_single_unchanged', 'signal_unfinished_throws', 'interrupted_wrapped_state_kept', 'empty_queue_blocked', 'sequential_reads_overwrite_single']

EXPECTED_EXPRS = ['        public int read() throws IOException{', '            int result = read(singleByte, 0, 1);', '            return result == -1 ? -1 : (singleByte[0] & 0xFF);']

INPUT_SYMBOLS = ['source_streamable_incremental_stream_read_single_state_input.is_closed', 'source_streamable_incremental_stream_read_single_state_input.is_finished', 'source_streamable_incremental_stream_read_single_state_input.current_buffer', 'source_streamable_incremental_stream_read_single_state_input.current_offset', 'source_streamable_incremental_stream_read_single_state_input.queue', 'source_streamable_incremental_stream_read_single_state_input.take_interrupted', 'source_streamable_incremental_stream_read_single_state_input.single_byte', 'source_streamable_incremental_stream_read_single_state_result.result', 'source_streamable_incremental_stream_read_single_state_result.error', 'source_streamable_incremental_stream_read_single_state_result.single_byte', 'source_streamable_incremental_stream_read_single_state_result.current_buffer', 'source_streamable_incremental_stream_read_single_state_result.current_offset', 'source_streamable_incremental_stream_read_single_state_result.queue', 'source_streamable_incremental_stream_read_single_state_result.ops', 'source_streamable_incremental_stream_read_single_state_result.blocked']


class C08StreamableIncrementalStreamReadSingleTests(unittest.TestCase):
    def test_c08_streamable_incremental_stream_read_single_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Streamable.IncrementalStream.read()', ledger['N2908']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2908']['source_symbols'])
        self.assertIn('SourceNetState.source_streamable_incremental_stream_read_single_state', ledger['N2908']['godot_owner'])
        self.assertIn('/root/C08StreamableIncrementalStreamReadSingleProof', ledger['N2908']['runtime_proof'])
        for name in ['test_c08_streamable_incremental_stream_read_single_registration', 'test_all_c08_streamable_incremental_stream_read_single_input_evidence_is_exact', 'test_streamable_incremental_stream_read_single_state', 'test_reference_graph_and_actual_c08_streamable_incremental_stream_read_single']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2908']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_streamable_incremental_stream_read_single_state'))
        self.assertTrue(ledger['N2908']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d for d in ledger['N2908']['deferred_exprs']))

    def test_all_c08_streamable_incremental_stream_read_single_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_streamable_incremental_stream_read_single_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Streamable.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2908']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_streamable_incremental_stream_read_single_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_streamable_incremental_stream_read_single_state(', state)
        self.assertLess(state.index('static func source_streamable_incremental_stream_read_bytes_state('), state.index('static func source_streamable_incremental_stream_read_single_state('))
        self.assertLess(state.index('static func source_streamable_incremental_stream_read_single_state('), state.index('static func source_streamable_incremental_stream_finish_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_streamable_incremental_stream_read_single(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StreamableIncrementalStreamReadSingleProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STREAMABLE_INCREMENTAL_STREAM_READ_SINGLE_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
