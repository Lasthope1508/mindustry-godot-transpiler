import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceTypeIOState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapIOLoadMapContextProof.gd'

PROOF_KEYS = ['load_context_op_kind', 'load_context_file_verbatim', 'load_context_identity', 'load_context_null_context', 'load_context_single_op', 'load_context_empty_file', 'load_context_context_not_copied', 'load_context_deterministic']

EXPECTED_EXPRS = ['    public static void loadMap(Map map, WorldContext cons){', '        SaveIO.load(map.file, cons);']

INPUT_SYMBOLS = ['source_map_io_load_map_context_state_input.file', 'source_map_io_load_map_context_state_input.context', 'source_map_io_load_map_context_state_result.ops']


class C08MapIOLoadMapContextTests(unittest.TestCase):
    def test_c08_map_io_load_map_context_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('MapIO.loadMap(Map, WorldContext)', ledger['N2763']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2763']['source_symbols'])
        self.assertIn('SourceTypeIOState.source_map_io_load_map_context_state', ledger['N2763']['godot_owner'])
        self.assertIn('/root/C08MapIOLoadMapContextProof', ledger['N2763']['runtime_proof'])
        for name in ['test_c08_map_io_load_map_context_registration', 'test_all_c08_map_io_load_map_context_input_evidence_is_exact', 'test_map_io_load_map_context_state', 'test_reference_graph_and_actual_c08_map_io_load_map_context']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2763']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceTypeIOState.source_map_io_load_map_context_state'))
        self.assertTrue(ledger['N2763']['deferred_exprs'])

    def test_all_c08_map_io_load_map_context_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceTypeIOState.source_map_io_load_map_context_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/io/MapIO.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2763']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_map_io_load_map_context_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_map_io_load_map_context_state(file: String, context: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_map_io_load_map_state("),
            state.index("static func source_map_io_load_map_context_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_map_io_load_map_context(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapIOLoadMapContextProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAP_IO_LOAD_MAP_CONTEXT_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
