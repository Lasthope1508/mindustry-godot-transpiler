import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
STATE_FILE = ROOT / 'godot-mindustry/src/game/SourceMapsState.gd'
PROOF = ROOT / 'godot-mindustry/tools/runtime_proofs/C08MapsSaveMapProof.gd'

PROOF_KEYS = ['save_map_embed_true', 'save_map_map_identity', 'save_map_tags_identity', 'save_map_op_kind', 'save_map_null_map', 'save_map_empty_tags', 'save_map_single_op', 'save_map_tags_not_copied']

EXPECTED_EXPRS = ['    public Map saveMap(ObjectMap<String, String> baseTags){', '        return saveMap(baseTags, true);']

INPUT_SYMBOLS = ['source_maps_save_map_state_input.base_tags', 'source_maps_save_map_state_input.saved_map', 'source_maps_save_map_state_result.map', 'source_maps_save_map_state_result.embed_assets', 'source_maps_save_map_state_result.ops']


class C08MapsSaveMapTests(unittest.TestCase):
    def test_c08_maps_save_map_registration(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        self.assertIn('Maps.saveMap(ObjectMap<String, String>)', ledger['N2763']['java_method'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertIn(symbol_name, ledger['N2763']['source_symbols'])
        self.assertIn('SourceMapsState.source_maps_save_map_state', ledger['N2763']['godot_owner'])
        self.assertIn('/root/C08MapsSaveMapProof', ledger['N2763']['runtime_proof'])
        for name in ['test_c08_maps_save_map_registration', 'test_all_c08_maps_save_map_input_evidence_is_exact', 'test_maps_save_map_state', 'test_reference_graph_and_actual_c08_maps_save_map']:
            with self.subTest(test=name):
                self.assertIn(name, ledger['N2763']['tests'])
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                self.assertTrue(symbols[symbol_name]['godot_owner'].startswith('SourceMapsState.source_maps_save_map_state'))
        self.assertTrue(ledger['N2763']['deferred_exprs'])

    def test_all_c08_maps_save_map_input_evidence_is_exact(self):
        generated = ROOT / 'godot-mindustry/src/generated'
        ledger = json.loads((generated / 'source_slice_ledger.json').read_text(encoding='utf-8'))['slices']
        symbols = json.loads((generated / 'source_symbol_registry.json').read_text(encoding='utf-8'))['symbols']
        for symbol_name in INPUT_SYMBOLS:
            with self.subTest(symbol=symbol_name):
                symbol = symbols[symbol_name]
                self.assertIn(symbol['java_expr'], (ROOT / 'mindustry-upstream' / symbol['java_source']).read_text(encoding='utf-8'))
                self.assertTrue(symbol['godot_owner'].startswith('SourceMapsState.source_maps_save_map_state'))
        upstream = (ROOT / 'mindustry-upstream' / 'core/src/mindustry/maps/Maps.java').read_text(encoding='utf-8')
        for expr in EXPECTED_EXPRS:
            with self.subTest(expr=expr):
                self.assertIn(expr, ledger['N2763']['exact_exprs'], expr)
                self.assertIn(expr, upstream, expr)

    def test_maps_save_map_state(self):
        state = STATE_FILE.read_text(encoding="utf-8")
        self.assertIn('static func source_maps_save_map_state(base_tags: Dictionary, saved_map: Variant) -> Dictionary:', state)
        self.assertLess(
            state.index("static func source_maps_reload_state("),
            state.index("static func source_maps_save_map_state("),
        )
        proof = PROOF.read_text(encoding="utf-8")
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertIn(key, proof)

    def test_reference_graph_and_actual_c08_maps_save_map(self):
        godot = shutil.which('Godot_v4.6.2-stable_win64_console.exe') or shutil.which('godot')
        self.assertIsNotNone(godot)
        result = subprocess.run([godot, '--headless', '--path', str(ROOT / 'godot-mindustry'), '--scene', 'tools/runtime_proofs/C08MapsSaveMapProof.tscn', '--quit-after', '300'], capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=180)
        output = result.stdout + result.stderr
        self.assertEqual(result.returncode, 0, output)
        self.assertNotIn('ERROR:', output)
        proofs = [json.loads(line.split(' ', 1)[1]) for line in output.splitlines() if line.startswith('C_08_MAPS_SAVE_MAP_PROOF ')]
        self.assertEqual(len(proofs), 1, output)
        self.assertTrue(proofs[0]['matches'], proofs[0])
        for key in PROOF_KEYS:
            with self.subTest(key=key):
                self.assertTrue(proofs[0][key], proofs[0])


if __name__ == '__main__':
    unittest.main()
