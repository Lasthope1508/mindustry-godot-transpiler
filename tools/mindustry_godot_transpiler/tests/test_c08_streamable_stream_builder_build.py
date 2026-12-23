import json, os
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceNetState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08StreamableStreamBuilderBuildProof.gd'

PROOF_KEYS = ['new_packet_by_type', 'stream_from_buffer', 'build_before_done_allowed', 'buffer_not_cleared', 'second_build_independent', 'received_total_untouched', 'negative_type_verbatim', 'empty_buffer_builds']

EXPECTED_EXPRS = ['        public Streamable build(){', '            Streamable s = Net.newPacket(type);', '            s.stream = new ByteArrayInputStream(stream.toByteArray());', '            return s;']

INPUT_SYMBOLS = ['source_streamable_stream_builder_build_state_input.type', 'source_streamable_stream_builder_build_state_input.stream_bytes', 'source_streamable_stream_builder_build_state_input.new_packet', 'source_streamable_stream_builder_build_state_input.received', 'source_streamable_stream_builder_build_state_input.total', 'source_streamable_stream_builder_build_state_result.ops', 'source_streamable_stream_builder_build_state_result.packet', 'source_streamable_stream_builder_build_state_result.stream', 'source_streamable_stream_builder_build_state_result.buffer', 'source_streamable_stream_builder_build_state_result.received', 'source_streamable_stream_builder_build_state_result.total']


class C08StreamableStreamBuilderBuildTests(unittest.TestCase):
    def test_c08_streamable_stream_builder_build_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Streamable.StreamBuilder.build()', ledger['N2902']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2902']['source_symbols'])
        self.assertIn('SourceNetState.source_streamable_stream_builder_build_state', ledger['N2902']['godot_owner'])
        self.assertIn('/root/C08StreamableStreamBuilderBuildProof', ledger['N2902']['runtime_proof'])
        for name in ['test_c08_streamable_stream_builder_build_registration', 'test_all_c08_streamable_stream_builder_build_input_evidence_is_exact', 'test_streamable_stream_builder_build_state', 'test_reference_graph_and_actual_c08_streamable_stream_builder_build']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2902']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceNetState.source_streamable_stream_builder_build_state'))
        self.assertTrue(ledger['N2902']['deferred_exprs'])
        self.assertTrue(any('newPacket' in d for d in ledger['N2902']['deferred_exprs']))

    def test_all_c08_streamable_stream_builder_build_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceNetState.source_streamable_stream_builder_build_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/net/Streamable.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2902']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_streamable_stream_builder_build_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_streamable_stream_builder_build_state(', state)
        self.assertLess(state.index('static func source_streamable_stream_builder_add_state('), state.index('static func source_streamable_stream_builder_build_state('))
        self.assertLess(state.index('static func source_streamable_stream_builder_build_state('), state.index('static func source_stream_builder_is_done_state('))
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_streamable_stream_builder_build(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08StreamableStreamBuilderBuildProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_STREAMABLE_STREAM_BUILDER_BUILD_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
