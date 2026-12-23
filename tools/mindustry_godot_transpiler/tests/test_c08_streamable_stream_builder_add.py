import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StreamableStreamBuilderAddProof.gd'

PROOF_KEYS = ['received_incremented_first', 'nonincremental_stream_write', 'incremental_delegates_add', 'io_error_wrapped_runtime', 'received_kept_on_error', 'empty_bytes_still_writes', 'ops_order_pinned', 'error_null_on_success']

EXPECTED_EXPRS = ['        public void add(byte[] bytes){', '            received += bytes.length;', '                if(incrementalStream != null){', '                    incrementalStream.add(bytes);', '                    stream.write(bytes);', '            }catch(IOException e){', '                throw new RuntimeException(e);']

INPUT_SYMBOLS = ['source_streamable_stream_builder_add_state_input.received', 'source_streamable_stream_builder_add_state_input.bytes', 'source_streamable_stream_builder_add_state_input.incremental_stream', 'source_streamable_stream_builder_add_state_input.fail_write', 'source_streamable_stream_builder_add_state_result.ops', 'source_streamable_stream_builder_add_state_result.received', 'source_streamable_stream_builder_add_state_result.error']


class C08StreamableStreamBuilderAddTests(unittest.TestCase):
    def test_c08_streamable_stream_builder_add_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Streamable.StreamBuilder.add(byte[])', ledger['N2902']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2902']['source_symbols'])
        self.assertIn('SourceNetState.source_streamable_stream_builder_add_state', ledger['N2902']['godot_owner'])
        self.assertIn('/root/C08StreamableStreamBuilderAddProof', ledger['N2902']['runtime_proof'])
        for name in ['test_c08_streamable_stream_builder_add_registration', 'test_all_c08_streamable_stream_builder_add_input_evidence_is_exact', 'test_streamable_stream_builder_add_state', 'test_reference_graph_and_actual_c08_streamable_stream_builder_add']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2902']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_streamable_stream_builder_add_state'))
        self.assertTrue(ledger['N2902']['deferred_exprs'])
        self.assertTrue(any('owned generic' in d for d in ledger['N2902']['deferred_exprs']))

    def test_all_c08_streamable_stream_builder_add_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_streamable_stream_builder_add_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Streamable.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2902']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_streamable_stream_builder_add_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_streamable_stream_builder_add_state(', state)
        self.assertLess(state.index('static func source_stream_builder_progress_state('), state.index('static func source_streamable_stream_builder_add_state('))
        self.assertLess(state.index('static func source_streamable_stream_builder_add_state('), state.index('static func source_streamable_stream_builder_build_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_streamable_stream_builder_add(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StreamableStreamBuilderAddProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STREAMABLE_STREAM_BUILDER_ADD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
