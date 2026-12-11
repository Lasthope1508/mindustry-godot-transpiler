import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08TypeIOWriteContentProof.gd'

PROOF_KEYS = ['type_io_write_content_case_a', 'type_io_write_content_case_b', 'type_io_write_content_case_c', 'type_io_write_content_case_d', 'type_io_write_content_envelope', 'type_io_write_content_deterministic', 'type_io_write_content_stateless', 'type_io_write_content_case_e']

EXPECTED_EXPRS = ['    public static void writeContent(Writes write, Content cont){', '        write.b(cont.getContentType().ordinal());', '        write.s(cont.id);', 'public class TypeIO{']

INPUT_SYMBOLS = ['source_type_io_write_content_state_input.is_null', 'source_type_io_write_content_state_input.type_ordinal', 'source_type_io_write_content_state_input.content_id', 'source_type_io_write_content_state_result.ops', 'source_type_io_write_content_state_result.throws']


class C08TypeIOWriteContentTests(unittest.TestCase):
    def test_c08_type_io_write_content_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('TypeIO.writeContent(Writes, Content)', ledger['N2711']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2711']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_type_io_write_content_state', ledger['N2711']['godot_owner'])
        self.assertIn('/root/C08TypeIOWriteContentProof', ledger['N2711']['runtime_proof'])
        for name in ['test_c08_type_io_write_content_registration', 'test_all_c08_type_io_write_content_input_evidence_is_exact', 'test_type_io_write_content_state', 'test_reference_graph_and_actual_c08_type_io_write_content']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2711']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_content_state'))
        self.assertTrue(ledger['N2711']['deferred_exprs'])

    def test_all_c08_type_io_write_content_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_type_io_write_content_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/TypeIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2711']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_type_io_write_content_state(self):
        state_text = STATE_FILE.read_text(encoding='utf-8')
        self.assertLess(state_text.index('static func source_type_io_read_int_seq_state('), state_text.index('static func source_type_io_write_content_state('))
        self.assertLess(state_text.index('static func source_type_io_write_content_state('), state_text.index('static func source_type_io_read_content_state('))
        self.assertIn('static func source_type_io_write_content_state(is_null: bool, type_ordinal: int, content_id: int) -> Dictionary:', state_text)
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_type_io_write_content(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08TypeIOWriteContentProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_TYPE_IO_WRITE_CONTENT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
