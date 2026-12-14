import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIOWriteMapProof.gd'

PROOF_KEYS = ['write_map_embed_always_true', 'write_map_extra_tags_identity', 'write_map_ops_save_io_write', 'write_map_success_no_throw', 'write_map_throw_wrapped', 'write_map_throw_message', 'write_map_throw_no_ops', 'write_map_deterministic']

EXPECTED_EXPRS = ['    public static void writeMap(Fi file, Map map) throws IOException{', '        writeMap(file, map, true);', 'public class MapIO{']


class C08MapIoWriteMapTests(unittest.TestCase):
    def test_c08_map_io_write_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapIO.writeMap(Fi, Map) (MapIO.java:49-51) is one of
        # the six MapIO map/pixmap methods of N2761
        # (research C8-37 SLOT-B4, Tier B, canonical-only).
        # Frame: pure delegate -- GD calls the sibling map_io_write_map_embed_state with embed=true verbatim (writeMap(file, map, true)); file/tags/throw descriptor forwarded unchanged.
        self.assertIn(
            'MapIO.writeMap(Fi, Map)',
            ledger['N2761']['java_method'],
        )
        for symbol_name in ['source_map_io_write_map_state_input.file', 'source_map_io_write_map_state_input.tags', 'source_map_io_write_map_state_input.write_throws', 'source_map_io_write_map_state_input.error_message', 'source_map_io_write_map_state_result.throws', 'source_map_io_write_map_state_result.message', 'source_map_io_write_map_state_result.options', 'source_map_io_write_map_state_result.ops']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2761']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_map_io_write_map_state',
            ledger['N2761']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapIOWriteMapProof',
            ledger['N2761']['runtime_proof'],
        )
        for name in ['test_c08_map_io_write_map_registration', 'test_all_c08_map_io_write_map_input_evidence_is_exact', 'test_map_io_write_map_state', 'test_reference_graph_and_actual_c08_map_io_write_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2761']['tests'])
        for symbol_name in ['source_map_io_write_map_state_input.file', 'source_map_io_write_map_state_input.tags', 'source_map_io_write_map_state_input.write_throws', 'source_map_io_write_map_state_input.error_message', 'source_map_io_write_map_state_result.throws', 'source_map_io_write_map_state_result.message', 'source_map_io_write_map_state_result.options', 'source_map_io_write_map_state_result.ops']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_write_map_state'))
        self.assertTrue(ledger['N2761']['deferred_exprs'])

    def test_all_c08_map_io_write_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_io_write_map_state_input.file', 'source_map_io_write_map_state_input.tags', 'source_map_io_write_map_state_input.write_throws', 'source_map_io_write_map_state_input.error_message', 'source_map_io_write_map_state_result.throws', 'source_map_io_write_map_state_result.message', 'source_map_io_write_map_state_result.options', 'source_map_io_write_map_state_result.ops']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_write_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2761']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_write_map_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # GD home SourceTypeIOState.gd by stem convention
        # (existing map_io_* stems live there), Java order
        # around isImage/colorFor.
        self.assertIn('static func source_map_io_write_map_state(file: String, tags: Dictionary, write_throws: bool, error_message: String) -> Dictionary:', type_io_state)
        self.assertLess(type_io_state.index('static func source_map_io_create_map_state'), type_io_state.index('static func source_map_io_write_map_state'))
        self.assertLess(type_io_state.index('static func source_map_io_write_map_state'), type_io_state.index('static func source_map_io_write_map_embed_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_write_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIOWriteMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_WRITE_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
