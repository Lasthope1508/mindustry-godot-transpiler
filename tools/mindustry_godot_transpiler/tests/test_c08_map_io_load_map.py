import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
TYPE_IO_STATE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF_GD = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIOLoadMapProof.gd'

PROOF_KEYS = ['load_map_one_op', 'load_map_op_name', 'load_map_file_carried', 'load_map_empty_file_carried', 'load_map_returns_one_key_envelope', 'load_map_deterministic', 'load_map_stateless_across_calls', 'load_map_ops_fresh_each_call']

EXPECTED_EXPRS = ['    public static void loadMap(Map map){', '        SaveIO.load(map.file);', 'public class MapIO{']


class C08MapIoLoadMapTests(unittest.TestCase):
    def test_c08_map_io_load_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        # MapIO.loadMap(Map) (MapIO.java:65-67) is one of
        # the six MapIO map/pixmap methods of N2761
        # (research C8-37 SLOT-B4, Tier B, canonical-only).
        # Frame: delegate descriptor op -- SaveIO.load(Fi) sibling (research C8-37 SLOT-C1) is not yet ported, so GD emits a save_io_load descriptor op carrying map.file verbatim.
        self.assertIn(
            'MapIO.loadMap(Map)',
            ledger['N2761']['java_method'],
        )
        for symbol_name in ['source_map_io_load_map_state_input.file', 'source_map_io_load_map_state_result.ops']:
            with self.subTest(symbol=symbol_name):
                self.assertIn(
                    symbol_name,
                    ledger['N2761']['source_symbols'],
                )
        self.assertIn(
            'SourceTypeIOState.source_map_io_load_map_state',
            ledger['N2761']['godot_owner'],
        )
        self.assertIn(
            '/root/C08MapIOLoadMapProof',
            ledger['N2761']['runtime_proof'],
        )
        for name in ['test_c08_map_io_load_map_registration', 'test_all_c08_map_io_load_map_input_evidence_is_exact', 'test_map_io_load_map_state', 'test_reference_graph_and_actual_c08_map_io_load_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2761']['tests'])
        for symbol_name in ['source_map_io_load_map_state_input.file', 'source_map_io_load_map_state_result.ops']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_load_map_state'))
        self.assertTrue(ledger['N2761']['deferred_exprs'])

    def test_all_c08_map_io_load_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in ['source_map_io_load_map_state_input.file', 'source_map_io_load_map_state_result.ops']:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_load_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2761']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_load_map_state(self):
        type_io_state = TYPE_IO_STATE.read_text(encoding='utf-8')
        # GD home SourceTypeIOState.gd by stem convention
        # (existing map_io_* stems live there), Java order
        # around isImage/colorFor.
        self.assertIn('static func source_map_io_load_map_state(file: String) -> Dictionary:', type_io_state)
        self.assertLess(type_io_state.index('static func source_map_io_write_map_embed_state'), type_io_state.index('static func source_map_io_load_map_state'))
        self.assertLess(type_io_state.index('static func source_map_io_load_map_state'), type_io_state.index('static func source_map_io_generate_preview_tiles_state'))
        proof = PROOF_GD.read_text(encoding='utf-8')
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_load_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIOLoadMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_LOAD_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
